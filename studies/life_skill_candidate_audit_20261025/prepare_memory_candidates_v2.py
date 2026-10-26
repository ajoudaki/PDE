"""Freeze thirty new fork families for high-recall, unpaired extraction."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from collections import defaultdict
import argparse
import hashlib
import json
import re
from prepare_memory_instances import setup, text_of

ROOT = Path('/home/amir/Codes/PDE')
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'
EXPORT = BASE / 'export_all_project_20261025_01'
CHOSEN = ['T13', 'T18', 'T24', 'T19', 'T84', 'T93', 'T33', 'T35',
    'T41', 'T107', 'T44', 'T112', 'T117', 'T48', 'T52', 'T120',
    'T128', 'T132', 'T55', 'T62', 'T64', 'T141', 'T180', 'T67',
    'T149', 'T147', 'T69', 'T73', 'T173', 'T163']


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-name', required=True)
    ap.add_argument('--samples', nargs='+')
    ap.add_argument('--prefix', default='C')
    ap.add_argument('--exclude-selection', type=Path, action='append', default=[])
    args = ap.parse_args()
    assert Path(args.run_name).name == args.run_name
    run = BASE / args.run_name
    run.mkdir(exist_ok=False)
    archive = json.loads((EXPORT / 'archive.json').read_text())
    samples = {x['sample_id']: x for x in json.loads((EXPORT / 'manifest.json').read_text())['samples']}
    def root(tid):
        seen = set()
        while archive['threads'][tid].get('parent_thread_id'):
            assert tid not in seen
            seen.add(tid)
            tid = archive['threads'][tid]['parent_thread_id']
        return tid
    old = json.loads((BASE / 'memory_instances_ten_20261025_01/selection.json').read_text())['selection']
    old_roots = {x['forest_root_id'] for x in old} | {root(samples['T08']['thread_id'])}
    for previous in args.exclude_selection:
        old_roots.update(x['forest_root_id'] for x in json.loads(previous.read_text())['selection'])
    prepared = []
    for sid in args.samples or CHOSEN:
        sample = samples[sid]
        path = EXPORT / sid / 'conversation.json'
        original = json.loads(path.read_text())
        ms = []
        user_n = 0
        for index, item in enumerate(original['messages'], 1):
            payload = item['payload']
            body = text_of(payload)
            auto = setup(payload)
            ts = sorted(x['timestamp'] for x in item['sources'] if x.get('timestamp'))
            assert ts, (sid, index, 'missing original timestamp')
            if payload['role'] == 'user' and not auto:
                user_n += 1
            ms.append({'index': index, 'id': payload.get('id'),
                'role': payload['role'], 'phase': payload.get('phase'),
                'timestamp_utc': ts[0], 'timestamp_local': datetime.fromisoformat(ts[0].replace('Z', '+00:00')).astimezone(ZoneInfo('Europe/Zurich')).isoformat(),
                'is_setup': auto, 'text': body, 'original_payload': payload,
                'payload_sha256': item['payload_sha256'], 'sources': item['sources']})
        prepared.append((sid, sample, path, ms, user_n))
    prepared.sort(key=lambda x: (min(m['timestamp_utc'] for m in x[3] if not m['is_setup']), x[0]))
    roots = set()
    selection = []
    hashes = defaultdict(set)
    texts = defaultdict(set)
    for n, (sid, sample, path, messages, user_n) in enumerate(prepared, 1):
        cid = f'{args.prefix}{n:02d}'
        tid = sample['thread_id']
        r = root(tid)
        assert r not in roots and r not in old_roots
        roots.add(r)
        folder = run / cid
        folder.mkdir()
        pages_dir = folder / 'read_pages'
        pages_dir.mkdir()
        packet = {'sample': cid, 'export_sample': sid, 'thread_id': tid,
            'title': archive['threads'][tid].get('title', ''), 'project': sample['project'],
            'forest_root_id': r, 'source_conversation': str(path),
            'source_sha256': digest(path.read_bytes()), 'messages': messages,
            'timestamp_rule': 'Earliest retained timestamp among original provenance references for each payload.',
            'substantive_user_messages': user_n}
        pp = folder / 'packet.json'
        pp.write_text(json.dumps(packet, ensure_ascii=False, indent=2))
        blocks = []
        for m in messages:
            if not m['is_setup']:
                hashes[cid].add(m['payload_sha256'])
                norm = ' '.join(m['text'].split())
                if len(norm) >= 120:
                    texts[digest(norm.encode())].add(cid)
            blocks.append(f'\n=== M{m["index"]} | {m["role"]} | {m["phase"]} | {m["timestamp_utc"]} ===\n' +
                ('[Automatic setup, not behavioral evidence; original retained.]' if m['is_setup'] else m['text']) + '\n')
        rendered = ''.join(blocks)
        chunks = []
        part = []
        size = 0
        for char in rendered:
            width = len(char.encode())
            if size + width > 12000:
                chunks.append(''.join(part)); part = []; size = 0
            part.append(char); size += width
        if part:
            chunks.append(''.join(part))
        pm = []
        for j, chunk in enumerate(chunks, 1):
            p = pages_dir / f'{j:04d}.txt'
            p.write_text(chunk)
            pm.append({'page': j, 'path': str(p), 'bytes': p.stat().st_size,
                       'sha256': digest(p.read_bytes())})
        (folder / 'page_manifest.json').write_text(json.dumps(pm, indent=2))
        selection.append({k: packet[k] for k in ['sample', 'export_sample', 'thread_id',
            'title', 'project', 'forest_root_id', 'source_conversation', 'source_sha256', 'substantive_user_messages']} |
            {'packet_path': str(pp), 'packet_sha256': digest(pp.read_bytes()),
             'messages': len(messages), 'read_pages': len(pm),
             'substantive_assistant_messages': sum(m['role'] == 'assistant' for m in messages),
             'first_event': min(m['timestamp_utc'] for m in messages if not m['is_setup']),
             'last_event': max(m['timestamp_utc'] for m in messages if not m['is_setup']),
             'report_path': str(ROOT / 'studies/life_skill_candidate_audit_20261025' / f'v2_candidates_{cid}.json')})
    overlap = []
    for i, x in enumerate(selection):
        for y in selection[i+1:]:
            common = hashes[x['sample']] & hashes[y['sample']]
            assert not common, (x['sample'], y['sample'], len(common))
    repeated_texts = [{'text_sha256': h, 'samples': sorted(ss)} for h, ss in texts.items() if len(ss) > 1]
    result = {'status': 'frozen', 'selection': selection, 'chats': len(selection),
        'distinct_forest_roots': len(roots), 'overlap_with_previous_eleven_roots': 0,
        'pairwise_shared_nonsetup_payloads': 0, 'identical_long_texts_across_roots': repeated_texts,
        'scope': f'{len(selection)} newly selected roots, one branch per root. Full branch discussion retained. Individual interaction extraction only; no pair or cluster search.',
        'excluded_prior_root_count': len(old_roots),
        'additional_excluded_selections': [str(x.resolve()) for x in args.exclude_selection],
        'selection_note': 'Purposeful spread across dates, topics and three project labels. Empty tests, the current audit and a near-duplicate task specification were excluded. This is not a representative satisfaction sample.',
        'assignment': str(ROOT / 'studies/life_skill_candidate_audit_20261025/memory_candidate_extraction_v2.md')}
    (run / 'selection.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps({'chats': len(selection), 'roots': len(roots), 'new_root_overlap': 0,
        'shared_nonsetup_payloads': 0, 'repeated_long_texts': len(repeated_texts),
        'users': sum(s['substantive_user_messages'] for s in selection),
        'assistants': sum(s['substantive_assistant_messages'] for s in selection),
        'pages': sum(s['read_pages'] for s in selection), 'samples': [
            {k: (s[k][:100] if k == 'title' else s[k]) for k in ['sample','export_sample','title','read_pages','substantive_user_messages']}
            for s in selection]}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
