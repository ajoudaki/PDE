"""Check integer and rational inequalities in the full-history cubature bound."""

import json
import argparse
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path


def check_bounds():
    d = Fraction(3, 20)
    log_inverse_tolerance = 10**16
    log_clip = 10**14
    log_derivative = 211 * (3**23 - 1) // 2
    log_drift_ceiling = 2 + 207 + 2 * log_derivative  # round 75 up to 100
    assert log_drift_ceiling + 1 < log_clip
    assert (1 + 72 * 1600 * 5) < 10**6
    assert 3 * 24 * Fraction(671, 100) ** 2 < 57**2
    assert 27 * 57 < 1600
    assert 27 * (1 + 57 * 200) + 1600**2 < 10**7
    assert 3 + 72 * d * (1 + 2 * 1600) < 4 * 10**4
    assert 1 + 57 * 4 * 10**4 < 3 * 10**6
    assert 27 + 57 * (3 * 10**6 + 27 * 4 * 10**4) < 3 * 10**8
    assert 1 + 3 * d * (3 * 10**6 + 27 * 4 * 10**4) < 3 * 10**6
    back_charge = 2 * 3 * 10**8 + 1600 + 72 * d * (
        1600**2 + 1600 * (1 + 3 * 10**8)
    )
    assert back_charge < 10**13
    tail_t = Fraction(10**13, 1600)
    assert tail_t > 10**9
    assert 1600**2 * 2 * (tail_t + 1 / tail_t) < 10**18
    assert Fraction(10**18, 12) > log_inverse_tolerance + 10
    log10_error_ceiling = 1 + 25 * (1 + log_clip) - log_inverse_tolerance
    assert log10_error_ceiling <= -4
    assert Fraction(138 + 6, 10000) == Fraction(144, 10000)
    return {
        "largest_log10_derivative_bound_before_backward_query": log_derivative,
        "log10_drift_ceiling": log_drift_ceiling,
        "matrix_back_charge": str(back_charge),
        "log10_full_block_error_ceiling": log10_error_ceiling,
        "initial_product_log10_cardinality_lower_bound": 2 * log_inverse_tolerance,
        "original_signed_block_to_rational_center": "not enclosed",
    }


def integrate_first_trained_block():
    study = Path(__file__).resolve().parent
    source = (study / "trained_certificate.cpp").read_text()
    marker = '    show("max allowed readout RMS",d*root(dot(wn,yr)));'
    if source.count(marker) != 1:
        raise ValueError("The coefficient-generation source changed")
    # Reuse the two-step certificate verbatim through its last coefficient.
    # Only the final observables of the three-dimensional integral change.
    program = source.split(marker)[0] + (study / "late-cert-nov23.cpp").read_text() + "\n}\n"
    with tempfile.TemporaryDirectory(prefix="pde-first-trained-cross-") as directory:
        cpp = Path(directory) / "block.cpp"
        binary = Path(directory) / "block"
        cpp.write_text(program)
        subprocess.run(["g++", "-std=c++17", "-O3", "-ffp-contract=off", str(cpp), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-trained-block", action="store_true")
    args = parser.parse_args()
    if args.first_trained_block:
        integrate_first_trained_block()
    else:
        print(json.dumps(check_bounds(), indent=2))
