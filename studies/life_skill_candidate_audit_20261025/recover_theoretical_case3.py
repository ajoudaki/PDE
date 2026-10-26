"""Recover pre-request files from a historical clean HEAD and recorded patches.

This parses recorded text; it never executes commands from the historical log.
It makes no model calls and runs no research or evaluation experiments.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'data/generated/life_skill_candidate_audit_20261025/theoretical_replay_preparation_20261026_01/case3_pre_response_sources'
SOURCE = Path('/home/codex-b/.codex/sessions/2026/10/07/rollout-2026-10-07T12-32-12-01a115c7-685c-7590-ad83-1921097553ef_01a115eb-b9d8-7f51-94b8-7b7f1ef438ed.jsonl.zst')
BASE = 'ae6000482eea61174a63c99ddf5393f8c631917d'
START = 7798
CUTOFF = 8612
PREFIX = 'studies/integrated_general_compression_20261004/'
TARGETS = [PREFIX + n for n in ['RESULT.md', 'README.md', 'HARMONIC_SAMPLE_GAP_REFINEMENT.md', 'HARMONIC_SAMPLE_GAP_REFINEMENT_CHECK.md', 'LEGENDRE_LINEAR_SAMPLE_GAP_REFINEMENT.md', 'LEGENDRE_LINEAR_SAMPLE_GAP_REFINEMENT_CHECK.md', 'LEGENDRE_QUADRATIC_SAMPLE_GAP_REFINEMENT.md', 'LEGENDRE_QUADRATIC_SAMPLE_GAP_REFINEMENT_CHECK.md']]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def normalized(p):
    return p.removeprefix(str(ROOT) + '/')


def decode_js_string(literal):
    """Decode the recorded JavaScript string literal without executing it.

    JavaScript permits identity escapes such as ``\\q``; JSON does not. Those
    occur in a few historical TeX patches, so decode them as the runtime did.
    """
    try:
        return json.loads(literal)
    except json.JSONDecodeError:
        pass
    escapes = {'n': '\n', 'r': '\r', 't': '\t', 'b': '\b',
               'f': '\f', 'v': '\v', '0': '\0'}
    body = literal[1:-1]
    out = []
    i = 0
    while i < len(body):
        if body[i] != '\\':
            out.append(body[i])
            i += 1
            continue
        c = body[i+1]
        if c in ('x', 'u'):
            width = 2 if c == 'x' else 4
            digits = body[i+2:i+2+width]
            if len(digits) == width and all(d in '0123456789abcdefABCDEF' for d in digits):
                out.append(chr(int(digits, 16)))
                i += width+2
                continue
        out.append(escapes.get(c, c))
        i += 2
    return ''.join(out)


def apply_patch_to_memory(files, patch):
    lines = patch.splitlines()
    i = 1
    changed = []
    while i < len(lines) and lines[i] != '*** End Patch':
        header = lines[i]
        if header.startswith('*** Add File: '):
            path = normalized(header.removeprefix('*** Add File: '))
            i += 1
            content = []
            while i < len(lines) and not lines[i].startswith('*** '):
                if not lines[i].startswith('+'):
                    raise ValueError(('Invalid add line', path, lines[i]))
                content.append(lines[i][1:])
                i += 1
            if path.startswith(PREFIX):
                files[path] = '\n'.join(content) + '\n'
                changed.append(path)
        elif header.startswith('*** Delete File: '):
            path = normalized(header.removeprefix('*** Delete File: '))
            if path.startswith(PREFIX):
                files.pop(path, None)
                changed.append(path)
            i += 1
        elif header.startswith('*** Update File: '):
            path = normalized(header.removeprefix('*** Update File: '))
            i += 1
            dest = path
            if i < len(lines) and lines[i].startswith('*** Move to: '):
                dest = normalized(lines[i].removeprefix('*** Move to: '))
                i += 1
            chunks = []
            while i < len(lines) and not lines[i].startswith('*** '):
                if not lines[i].startswith('@@'):
                    raise ValueError(('Expected chunk', lines[i]))
                i += 1
                chunk = []
                while i < len(lines) and not lines[i].startswith(('@@', '*** ')):
                    chunk.append(lines[i])
                    i += 1
                chunks.append(chunk)
                if i < len(lines) and lines[i] == '*** End of File':
                    i += 1
            if not path.startswith(PREFIX):
                continue
            if path not in files:
                raise ValueError(('Missing base for update', path))
            original = files[path].splitlines()
            cursor = 0
            for chunk in chunks:
                old = [s[1:] for s in chunk if s.startswith((' ', '-'))]
                new = [s[1:] for s in chunk if s.startswith((' ', '+'))]
                positions = [j for j in range(cursor, len(original) - len(old) + 1) if original[j:j+len(old)] == old]
                if len(positions) != 1:
                    # Historical apply_patch accepts trailing-whitespace variants.
                    positions = [j for j in range(cursor, len(original) - len(old) + 1) if [s.rstrip() for s in original[j:j+len(old)]] == [s.rstrip() for s in old]]
                if len(positions) != 1:
                    raise ValueError(('Nonunique/missing context', path, len(positions), old[:3]))
                j = positions[0]
                original[j:j+len(old)] = new
                cursor = j + len(new)
            files[dest] = '\n'.join(original) + '\n'
            if dest != path:
                del files[path]
            changed.append(dest)
        else:
            raise ValueError(('Unknown patch header', header))
    return changed


def main():
    raw = subprocess.run(['zstd', '-dc', str(SOURCE)], capture_output=True, check=True).stdout
    records = [json.loads(line) for line in raw.splitlines()]
    outputs = {r['payload']['call_id']: r for r in records if r.get('type') == 'response_item' and r.get('payload', {}).get('type') == 'custom_tool_call_output'}
    files = {}
    for path in TARGETS:
        result = subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, capture_output=True)
        if result.returncode == 0:
            files[path] = result.stdout.decode()
    applied = []
    rejected = []
    literals = re.compile(r'"(?:[^"\\]|\\.)*"', re.S)
    for record in records:
        if not START < record.get('ordinal', -1) < CUTOFF:
            continue
        q = record.get('payload', {})
        if record.get('type') != 'response_item' or q.get('type') != 'custom_tool_call':
            continue
        code = q.get('input', '')
        if '*** Begin Patch' not in code:
            continue
        for match in literals.finditer(code):
            try:
                patch = decode_js_string(match.group())
            except json.JSONDecodeError:
                continue
            if not patch.startswith('*** Begin Patch') or PREFIX not in patch:
                continue
            output = outputs.get(q['call_id'], {})
            output_text = json.dumps(output.get('payload', {}).get('output', ''), ensure_ascii=False)
            # Failed patches do not alter the reconstructed state.
            if any(s in output_text for s in ['Invalid patch', 'Failed to find expected', 'Failed to read file', 'Invalid Line', 'Invalid Add File Line']):
                rejected.append({'ordinal': record['ordinal'], 'reason': output_text[:500]})
                continue
            before = dict(files)
            try:
                changes = apply_patch_to_memory(files, patch)
            except ValueError as error:
                files = before
                rejected.append({'ordinal': record['ordinal'], 'reason': str(error), 'tool_output': output_text[:500]})
                continue
            applied.append({'ordinal': record['ordinal'], 'timestamp': record['timestamp'], 'paths': changes, 'patch_sha256': sha(patch.encode())})
    expected = '89e62ea84a5a9f6b2a57cd65f57bee6e3a4452da705c53e142d80bc7dd34c571'
    actual = sha(files[PREFIX+'RESULT.md'].encode())
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {'historical_head': BASE, 'clean_head_observed_at_ordinal': START, 'request_cutoff_ordinal': CUTOFF, 'request_cutoff_utc': '2026-10-07T11:35:12.610Z', 'source_log': str(SOURCE), 'source_log_sha256': sha(SOURCE.read_bytes()), 'applied_patches': applied, 'skipped_or_failed_patches': rejected, 'expected_result_sha256': expected, 'actual_result_sha256': actual, 'result_hash_matches': actual == expected, 'files': []}
    for path, content in sorted(files.items()):
        dest = OUT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content)
        manifest['files'].append({'path': path, 'sha256': sha(content.encode()), 'recovered_path': str(dest), 'source_kind': 'historical clean HEAD plus successful pre-request recorded patches'})
    for path in ['docs/index.qmd', 'docs/notation.qmd']:
        b = subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, capture_output=True, check=True).stdout
        dest = OUT/path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(b)
        manifest['files'].append({'path': path, 'sha256': sha(b), 'recovered_path': str(dest), 'source_kind': 'historical clean HEAD'})
    (OUT/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
    print(json.dumps({'files': len(manifest['files']), 'applied_patches': len(applied), 'skipped_or_failed_patches': rejected, 'result_hash_matches': actual == expected, 'actual_result_sha256': actual}, indent=2))
    if actual != expected:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
