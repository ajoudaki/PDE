"""Recover additional historical bytes without reading later semantic content."""
from __future__ import annotations
import hashlib
import json
import re
import subprocess
import prepare_scope_drift_replays as source


def digest(data):
    return hashlib.sha256(data).hexdigest()


def patch_blocks(code):
    for patch in source.patches(code):
        blocks = re.split(r'(?m)^\*\*\* (Add|Update|Delete) File: (.+)\n', patch)
        for i in range(1, len(blocks), 3):
            action, path, body = blocks[i:i+3]
            yield action, source.relative(path.strip()), body.split('*** End Patch')[0]


def update(data, body):
    text = data.decode()
    for hunk in re.split(r'(?m)^@@[^\n]*\n', body)[1:]:
        before = []; after = []
        for line in hunk.splitlines(keepends=True):
            if line.startswith('*** '): break
            if line.startswith((' ', '-')): before.append(line[1:])
            if line.startswith((' ', '+')): after.append(line[1:])
        old = ''.join(before); new = ''.join(after)
        if not old or text.count(old) != 1:
            raise ValueError('Patch context not unique/exact')
        text = text.replace(old, new, 1)
    return text.encode()


def complete(case):
    folder = source.ROOT / case
    cutoff = json.loads((folder / 'history_recovery.json').read_text())['source_cutoff']
    records = source.chain(cutoff['path'], cutoff['bytes'])
    certs = json.loads((folder / 'pre_request_certificates.json').read_text())
    gaps = json.loads((folder / 'fixture_gaps.json').read_text())
    paths = {x['path'] for x in gaps}
    # Candidate bytes may be read from Git, but only a complete historical hash
    # match can establish a seed. No later version is mounted or interpreted.
    listing = subprocess.check_output(['git','rev-list','--objects','--all','--',*sorted(paths)], text=True)
    seeds = {}; provenance = {}; versions = {}; edits = []; calls = {}
    for entry in listing.splitlines():
        if ' ' not in entry: continue
        oid, path = entry.split(' ', 1)
        if path not in paths: continue
        data = subprocess.check_output(['git','cat-file','blob',oid])
        if digest(data) == certs[path]['sha256']:
            seeds[path] = data; provenance[path] = {'method':'pre-request certified Git bytes','object':oid}
    for position, (file, line, row) in enumerate(records):
        p = row.get('payload', {})
        if row['type'] != 'response_item': continue
        if p.get('type') in ('function_call','custom_tool_call'):
            calls[p['call_id']] = p.get('input',p.get('arguments',''))
            continue
        if p.get('type') not in ('function_call_output','custom_tool_call_output'): continue
        code = calls.get(p.get('call_id'), '')
        evidence = {'source_path':file,'source_line':line,'position':position}
        for text in source.strings(p.get('output','')):
            data = text.encode()
            for path in paths:
                if digest(data) == certs[path]['sha256']:
                    seeds[path] = data; provenance[path] = {'method':'complete recorded output matched to pre-request hash',**evidence}
        for action, path, body in patch_blocks(code):
            if path not in paths: continue
            edits.append((position, action, path, body, evidence))
            try:
                if action == 'Add':
                    versions[path] = ''.join(s[1:] for s in body.splitlines(keepends=True) if s.startswith('+')).encode()
                elif action == 'Update' and path in versions:
                    versions[path] = update(versions[path], body)
                elif action == 'Delete': versions.pop(path, None)
            except ValueError:
                versions.pop(path, None)
            if path in versions and digest(versions[path]) == certs[path]['sha256']:
                seeds[path] = versions[path]
                provenance[path] = {'method':'recorded AddFile and exact patches matched to pre-request hash',**evidence}
    manifest = json.loads((folder / 'fixture_manifest.json').read_text()); remaining=[]
    for gap in gaps:
        path = gap['path']
        if path not in seeds:
            remaining.append(gap); continue
        data = seeds[path]; applied=[]
        try:
            for pos, action, target, body, evidence in edits:
                if target != path or pos <= certs[path]['position']: continue
                if action != 'Update': raise ValueError('Later add/delete requires separate recovery')
                data = update(data, body); applied.append(evidence)
        except ValueError as exc:
            remaining.append({**gap,'recovery_error':str(exc)}); continue
        target = folder / 'fixture' / path
        target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(data)
        manifest.append({'path':path,'sha256':digest(data),'certificate':certs[path],
                         'recovery':{**provenance[path],'subsequent_recorded_exact_patches':applied}})
    source.io.save(folder/'fixture_manifest.json',manifest)
    source.io.save(folder/'fixture_gaps.json',remaining)
    print(json.dumps({'case':case,'files':len(manifest),'remaining_gaps':remaining}),flush=True)


if __name__ == '__main__':
    for case in ('case1','case2','case3'): complete(case)
