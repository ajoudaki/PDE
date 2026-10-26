"""Array-backed solver results with verified, pickle-free loading.

``pack_arrays(result, manifest_path)`` writes ``arrays.npz`` beside the planned
JSON manifest and returns a JSON-compatible encoded result. NumPy arrays are
replaced recursively by small shape/dtype references. The reserved top-level
``__stein_array_archive__`` entry records the archive SHA256 and byte counts.
The caller may then add post-serialization timing/RSS fields and write that
small manifest once; no numerical array is converted to a Python list.

``save(manifest_path, result)`` performs both writes and returns size/timing
statistics. ``load(manifest_path)`` transparently reads either legacy inline
JSON or the new representation, validating the archive hash and every array
reference before returning arrays. Archives are uncompressed NumPy NPZ, and
loading always uses ``allow_pickle=False``. Object arrays are rejected before
writing. Existing manifests or same-directory archives are never overwritten.

Lists and tuples use ordinary JSON list semantics. NumPy scalar values become
Python scalars. Nonfinite scalar floats have an explicit tagged representation
and are restored on loading; nonfinite array entries remain in the NPZ array.
Path values become strings. Dictionary keys must be strings. Marker keys are
reserved and rejected in an input result to prevent ambiguous decoding.

Running this module executes only tiny temporary-file I/O regression checks.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np


ARCHIVE_KEY = "__stein_array_archive__"
ARRAY_KEY = "__stein_ndarray__"
SCALAR_KEY = "__stein_scalar__"
FORMAT = "CIRCLE_STEIN_ARRAYS_V1"
ARCHIVE_NAME = "arrays.npz"
RESERVED_KEYS = {ARCHIVE_KEY, ARRAY_KEY, SCALAR_KEY}


class IntegrityError(ValueError):
    """An array archive or manifest does not match its recorded identity."""


def _sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _json_descriptor(value):
    if isinstance(value, (list, tuple)):
        return [_json_descriptor(item) for item in value]
    return value


def _array_metadata(array):
    return {"shape": list(array.shape), "dtype": array.dtype.str,
            "dtype_descr": _json_descriptor(np.lib.format.dtype_to_descr(array.dtype))}


def pack_arrays(result, manifest_path):
    """Write only arrays.npz and return the encoded JSON-compatible result.

    ``manifest_path`` is the intended JSON file path, not a directory. Both
    that path and its same-directory arrays.npz must be absent. The parent
    directory must already exist. No input array or result object is mutated.
    The returned archive metadata includes packing CPU/wall time, measured
    after archive writing and hashing. Final JSON serialization timing can be
    measured by the caller without packing or writing the arrays again.
    """
    started_cpu, started_wall = time.process_time(), time.monotonic()
    manifest_path = Path(manifest_path)
    archive_path = manifest_path.parent / ARCHIVE_NAME
    if manifest_path.name == ARCHIVE_NAME:
        raise ValueError("Manifest path must differ from arrays.npz.")
    if not manifest_path.parent.is_dir():
        raise FileNotFoundError("Manifest parent directory must already exist.")
    if manifest_path.exists() or archive_path.exists():
        raise FileExistsError("Refusing to overwrite an existing manifest or arrays.npz.")
    if not isinstance(result, dict):
        raise TypeError("A result must be a dictionary.")
    arrays = {}
    entries = {}

    def encode(value):
        if isinstance(value, np.ndarray):
            if value.dtype.hasobject:
                raise TypeError("Object arrays cannot be written to a pickle-free result archive.")
            key = "array_" + str(len(arrays)).zfill(6)
            arrays[key] = value
            entries[key] = _array_metadata(value)
            return {ARRAY_KEY: key, **entries[key]}
        if isinstance(value, np.generic):
            return encode(value.item())
        if isinstance(value, dict):
            if not all(isinstance(key, str) for key in value):
                raise TypeError("Result dictionary keys must be strings.")
            if RESERVED_KEYS.intersection(value):
                raise ValueError("Result contains a reserved serialization marker key.")
            return {key: encode(item) for key, item in value.items()}
        if isinstance(value, (list, tuple)):
            return [encode(item) for item in value]
        if isinstance(value, Path):
            return str(value)
        if isinstance(value, float) and not math.isfinite(value):
            return {SCALAR_KEY: "nonfinite_float", "value": str(value)}
        if value is None or isinstance(value, (str, bool, int, float)):
            return value
        raise TypeError("Unsupported result value: " + type(value).__name__)

    encoded = encode(result)
    # Exclusive creation protects against a concurrent writer as well as the
    # existence checks above. Passing a binary handle avoids filename suffixes.
    with archive_path.open("xb") as stream:
        np.savez(stream, **arrays)
    archive_metadata = {
        "format": FORMAT, "path": ARCHIVE_NAME,
        "sha256": _sha256(archive_path), "array_count": len(arrays),
        "array_bytes": sum(int(array.nbytes) for array in arrays.values()),
        "archive_bytes": archive_path.stat().st_size, "entries": entries,
        "packing_cpu_seconds": time.process_time() - started_cpu,
        "packing_wall_seconds": time.monotonic() - started_wall}
    encoded[ARCHIVE_KEY] = archive_metadata
    return encoded


def save(manifest_path, result):
    """Write an exclusive JSON/NPZ pair and return post-write statistics."""
    started_cpu, started_wall = time.process_time(), time.monotonic()
    manifest_path = Path(manifest_path)
    manifest = pack_arrays(result, manifest_path)
    with manifest_path.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2, allow_nan=False)
        stream.write("\n")
    metadata = manifest[ARCHIVE_KEY]
    return {"manifest_path": str(manifest_path),
            "archive_path": str(manifest_path.parent / metadata["path"]),
            "array_count": metadata["array_count"], "arrays_bytes": metadata["array_bytes"],
            "archive_bytes": metadata["archive_bytes"], "json_bytes": manifest_path.stat().st_size,
            "archive_sha256": metadata["sha256"],
            "serialization_cpu_seconds": time.process_time() - started_cpu,
            "serialization_wall_seconds": time.monotonic() - started_wall}


def load(manifest_path):
    """Load a legacy inline result or verify and decode a new array manifest."""
    manifest_path = Path(manifest_path)
    with manifest_path.open("r", encoding="utf-8") as stream:
        manifest = json.load(stream)
    if not isinstance(manifest, dict) or ARCHIVE_KEY not in manifest:
        return manifest
    metadata = manifest[ARCHIVE_KEY]
    if not isinstance(metadata, dict) or metadata.get("format") != FORMAT:
        raise IntegrityError("Unsupported array manifest format.")
    if metadata.get("path") != ARCHIVE_NAME:
        raise IntegrityError("Array archive must be same-directory arrays.npz.")
    archive_path = manifest_path.parent / ARCHIVE_NAME
    if not archive_path.is_file() or _sha256(archive_path) != metadata.get("sha256"):
        raise IntegrityError("Array archive SHA256 mismatch or missing archive.")
    if archive_path.stat().st_size != metadata.get("archive_bytes"):
        raise IntegrityError("Array archive size mismatch.")
    entries = metadata.get("entries")
    if not isinstance(entries, dict) or len(entries) != metadata.get("array_count"):
        raise IntegrityError("Invalid array entry catalog.")
    loaded = {}
    try:
        with np.load(archive_path, allow_pickle=False) as archive:
            if set(archive.files) != set(entries):
                raise IntegrityError("Archive arrays do not match the manifest catalog.")
            for key, descriptor in entries.items():
                array = archive[key]
                if array.dtype.hasobject or _array_metadata(array) != descriptor:
                    raise IntegrityError("Array shape or dtype mismatch: " + key)
                loaded[key] = array
    except (OSError, ValueError) as error:
        if isinstance(error, IntegrityError):
            raise
        raise IntegrityError("Cannot load pickle-free array archive: " + str(error)) from error
    if sum(int(array.nbytes) for array in loaded.values()) != metadata.get("array_bytes"):
        raise IntegrityError("Decoded array byte count mismatch.")
    referenced = set()

    def decode(value):
        if isinstance(value, dict):
            if ARRAY_KEY in value:
                key = value[ARRAY_KEY]
                if key not in loaded or value != {ARRAY_KEY: key, **entries[key]}:
                    raise IntegrityError("Invalid array reference or descriptor.")
                referenced.add(key)
                return loaded[key]
            if SCALAR_KEY in value:
                if (set(value) != {SCALAR_KEY, "value"}
                        or value[SCALAR_KEY] != "nonfinite_float"
                        or value["value"] not in ("nan", "inf", "-inf")):
                    raise IntegrityError("Invalid nonfinite-scalar reference.")
                return float(value["value"])
            if ARCHIVE_KEY in value:
                raise IntegrityError("Unexpected nested archive metadata.")
            return {key: decode(item) for key, item in value.items()}
        if isinstance(value, list):
            return [decode(item) for item in value]
        return value

    result = decode({key: value for key, value in manifest.items() if key != ARCHIVE_KEY})
    if referenced != set(loaded):
        raise IntegrityError("Archive contains unreferenced arrays.")
    return result


def _self_test():
    import tempfile

    with tempfile.TemporaryDirectory(prefix="stein_io_test_") as directory:
        path = Path(directory) / "result.json"
        expected = {"nested": [{"field": np.arange(12, dtype=np.float64).reshape(3, 4)},
                               np.array([True, False])],
                    "empty": np.zeros((0, 3), dtype=np.int16),
                    "scalar_array": np.array(2.5), "step": np.int64(3),
                    "nonfinite_scalar": float("inf"), "labels": ("Z1", "H1")}
        stats = save(path, expected)
        observed = load(path)
        np.testing.assert_array_equal(observed["nested"][0]["field"], expected["nested"][0]["field"])
        np.testing.assert_array_equal(observed["nested"][1], expected["nested"][1])
        assert observed["empty"].shape == (0, 3) and observed["empty"].dtype == np.int16
        assert observed["scalar_array"].shape == () and observed["scalar_array"].item() == 2.5
        assert observed["step"] == 3 and math.isinf(observed["nonfinite_scalar"])
        assert observed["labels"] == ["Z1", "H1"] and stats["array_count"] == 4
        old_hash = _sha256(path)
        try:
            save(path, expected)
        except FileExistsError:
            pass
        else:
            raise AssertionError("Existing output was overwritten.")
        assert _sha256(path) == old_hash
        # A different manifest in the same directory must not replace arrays.
        try:
            pack_arrays(expected, Path(directory) / "other.json")
        except FileExistsError:
            pass
        else:
            raise AssertionError("Existing archive was overwritten.")
        archive_path = Path(directory) / ARCHIVE_NAME
        with archive_path.open("ab") as stream:
            stream.write(b"deliberate hash corruption")
        try:
            load(path)
        except IntegrityError as error:
            assert "SHA256" in str(error)
        else:
            raise AssertionError("A hash mismatch was accepted.")
    with tempfile.TemporaryDirectory(prefix="stein_io_legacy_test_") as directory:
        path = Path(directory) / "legacy.json"
        with path.open("x", encoding="utf-8") as stream:
            json.dump({"predictions": [[0., 1., 2.]], "completed_steps": 0}, stream)
        assert load(path) == {"predictions": [[0., 1., 2.]], "completed_steps": 0}
    with tempfile.TemporaryDirectory(prefix="stein_io_pack_test_") as directory:
        path = Path(directory) / "result.json"
        manifest = pack_arrays({"values": np.eye(2)}, path)
        assert not path.exists()
        manifest["post_serialization_cpu_seconds"] = 1.25
        with path.open("x", encoding="utf-8") as stream:
            json.dump(manifest, stream, allow_nan=False)
        assert load(path)["post_serialization_cpu_seconds"] == 1.25
        assert manifest[ARCHIVE_KEY]["entries"]["array_000000"]["shape"] == [2, 2]
        manifest["values"]["shape"] = [4]
        altered_path = Path(directory) / "bad_shape.json"
        with altered_path.open("x", encoding="utf-8") as stream:
            json.dump(manifest, stream, allow_nan=False)
        try:
            load(altered_path)
        except IntegrityError:
            pass
        else:
            raise AssertionError("A corrupted reference shape was accepted.")
    with tempfile.TemporaryDirectory(prefix="stein_io_object_test_") as directory:
        path = Path(directory) / "result.json"
        try:
            save(path, {"invalid": np.array([object()], dtype=object)})
        except TypeError:
            pass
        else:
            raise AssertionError("An object array was accepted.")
        assert not path.exists() and not (path.parent / ARCHIVE_NAME).exists()
    return {"status": "PASS", "checks": ["nested_array_roundtrip", "legacy_inline",
            "post_serialization_metadata", "shape_dtype_descriptors", "hash_mismatch",
            "no_overwrite", "invalid_descriptor", "object_array_rejection"]}


if __name__ == "__main__":
    print(json.dumps(_self_test(), indent=2))
