"""Mechanical reading/validation helpers; all semantic judgments are manual."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = Path(__file__).resolve().parent
INPUT = ROOT / 'data/generated/life_skill_candidate_audit_20261025/memory_candidates_v2_thirty_20261025_01'
RUN = ROOT / 'data/generated/life_skill_candidate_audit_20261025/sequential_completion_v3_20261025_01'
CAPSULES = json.loads((INPUT / 'candidate_capsules.json').read_text())['interactions']
BY_ID = {c['local_id']: c for c in CAPSULES}
SELECTION = {s['sample']: s for s in json.loads((INPUT / 'selection.json').read_text())['selection']}


def read_decisions():
    p = STUDY / 'v3_sequential_decisions.tsv'
    return list(csv.DictReader(p.open(), delimiter='\t')) if p.exists() else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('command', choices=['init', 'screen', 'evidence', 'reactions', 'anchors', 'edgeview', 'before', 'check'])
    ap.add_argument('args', nargs='*')
    ns = ap.parse_args()
    if ns.command == 'init':
        RUN.mkdir(exist_ok=False)
        manifest = {'input': str(INPUT), 'capsule_sha256': hashlib.sha256((INPUT / 'candidate_capsules.json').read_bytes()).hexdigest(),
                    'records': len(CAPSULES), 'method': 'Lead-only chronological qualitative assessment; prior extraction reused; prior 208 judgments preserved, not automatically accepted.',
                    'excluded': ['canceled review slices', 'canceled additional twenty chats'], 'status': 'in_progress'}
        (RUN / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
        print(json.dumps(manifest, indent=2))
    elif ns.command == 'screen':
        start, stop = map(int, ns.args)
        for n in range(start, stop + 1):
            c = CAPSULES[n - 1]
            print(f"\n{n}. {c['local_id']} | {c['observation_time_local']} | {c['signal_attribution']} | {','.join(c['signal_type'])}")
            print(c['interaction_summary'])
            for h in c['lesson_hypotheses']:
                print('HYPOTHESIS:', h['lesson'])
            if c['later_update_indices']:
                print('LATER UPDATES:', c['later_update_indices'])
    elif ns.command == 'reactions':
        start, stop = map(int, ns.args)
        receipts = []
        packets = {}
        for n in range(start, stop + 1):
            c = CAPSULES[n - 1]
            if c['sample'] not in packets:
                packets[c['sample']] = {m['index']: m for m in json.loads(Path(SELECTION[c['sample']]['packet_path']).read_text())['messages']}
            for i in c['signal_indices']:
                m = packets[c['sample']][i]
                s = m['text']
                shown = s if len(s) <= 4000 else s[:2000] + f'\n[EXCERPT: {len(s)-4000} middle characters omitted]\n' + s[-2000:]
                print(f"\n{n}. {c['local_id']} SIGNAL [{i}] {m['role']} {m['id']}\n{shown}")
                receipts.append({'id': c['local_id'], 'index': i, 'message_id': m['id'], 'text_sha256': hashlib.sha256(s.encode()).hexdigest(), 'read': 'full' if len(s) <= 4000 else 'prefix_and_suffix_excerpt', 'original_characters': len(s)})
        (RUN / f'reactions_{start:03d}_{stop:03d}.json').write_text(json.dumps(receipts, indent=2) + '\n')
    elif ns.command == 'before':
        receipts = []
        for spec in ns.args:
            cid, _, selected = spec.partition(':')
            c = BY_ID[cid]
            ms = {m['index']: m for m in json.loads(Path(SELECTION[c['sample']]['packet_path']).read_text())['messages']}
            signal = int(selected) if selected else c['signal_indices'][-1]
            answers = [i for i, m in ms.items() if i < signal and m['role'] == 'assistant' and m['phase'] == 'final_answer']
            answer = max(answers) if answers else None
            requests = [i for i, m in ms.items() if answer and i < answer and m['role'] == 'user' and not m['is_setup']]
            request = max(requests) if requests else None
            print('\nCASE', cid, 'REQUEST', request, 'ANSWER', answer, 'SIGNAL', signal)
            for i in [x for x in [request, answer, signal] if x is not None]:
                m = ms[i]; s = m['text']; limit = 1800 if m['role'] == 'assistant' else 5000
                shown = s if len(s) <= limit else s[:limit//2] + f'\n[EXCERPT: {len(s)-limit} middle characters omitted]\n' + s[-limit//2:]
                print(f"[{i}] {m['role']} ({len(s)} chars)\n{shown}")
                receipts.append({'id': cid, 'index': i, 'role': m['role'], 'message_id': m['id'], 'text_sha256': hashlib.sha256(s.encode()).hexdigest(), 'read': 'full' if len(s) <= limit else 'prefix_and_suffix_excerpt'})
        with (RUN / 'before_read_receipts.jsonl').open('a') as f:
            for receipt in receipts: f.write(json.dumps(receipt) + '\n')
    elif ns.command == 'edgeview':
        receipts = []
        for cid in ns.args:
            c = BY_ID[cid]
            ms = {m['index']: m for m in json.loads(Path(SELECTION[c['sample']]['packet_path']).read_text())['messages']}
            answers = [i for i in c['assistant_answer_indices'] if ms[i]['phase'] == 'final_answer']
            answer = answers[-1:] or c['assistant_answer_indices'][-1:]
            indices = sorted(set([c['initial_user_index']] if c['initial_user_index'] else set()) | set(answer) | set(c['signal_indices']))
            print('\nCASE', cid, 'REQUEST', c['initial_user_index'], 'SIGNALS', c['signal_indices'])
            for i in indices:
                m = ms[i]
                limit = 2000 if m['role'] == 'assistant' else 5000
                s = m['text']
                shown = s if len(s) <= limit else s[:limit//2] + f'\n[EXCERPT: {len(s)-limit} middle characters omitted]\n' + s[-limit//2:]
                print(f"[{i}] {m['role']} ({len(s)} chars)\n{shown}")
                receipts.append({'id': cid, 'index': i, 'role': m['role'], 'message_id': m['id'], 'text_sha256': hashlib.sha256(s.encode()).hexdigest(), 'read': 'full' if len(s) <= limit else 'prefix_and_suffix_excerpt'})
        with (RUN / 'edge_read_receipts.jsonl').open('a') as f:
            for receipt in receipts:
                f.write(json.dumps(receipt) + '\n')
    elif ns.command == 'anchors':
        receipts = []
        for cid in ns.args:
            c = BY_ID[cid]
            ms = {m['index']: m for m in json.loads(Path(SELECTION[c['sample']]['packet_path']).read_text())['messages']}
            indices = sorted(set([i for i in [c['initial_user_index'], c['followup_user_index']] if i is not None] + c['signal_indices'] + c['assistant_answer_indices']))
            print('\nCASE', cid, 'REQUEST', c['initial_user_index'], 'REACTION', c['followup_user_index'], 'SIGNALS', c['signal_indices'])
            for i in indices:
                m = ms[i]
                limit = 2400 if m['role'] == 'assistant' else 6000
                s = m['text']
                shown = s if len(s) <= limit else s[:limit//2] + f'\n[EXCERPT: {len(s)-limit} middle characters omitted]\n' + s[-limit//2:]
                print(f"\n[{i}] {m['role']} ({len(s)} chars)\n{shown}")
                receipts.append({'id': cid, 'index': i, 'role': m['role'], 'message_id': m['id'], 'text_sha256': hashlib.sha256(s.encode()).hexdigest(), 'read': 'full' if len(s) <= limit else 'prefix_and_suffix_excerpt'})
        with (RUN / 'anchor_read_receipts.jsonl').open('a') as f:
            for receipt in receipts:
                f.write(json.dumps(receipt) + '\n')
    elif ns.command == 'evidence':
        for cid in ns.args:
            c = BY_ID[cid]
            ms = {m['index']: m for m in json.loads(Path(SELECTION[c['sample']]['packet_path']).read_text())['messages']}
            indices = sorted(set(c['context_before_indices'] + [i for i in [c['initial_user_index'], c['followup_user_index']] if i is not None] + c['assistant_answer_indices'] + c['signal_indices'] + c['later_update_indices']))
            print('\nCASE', cid, 'REQUEST', c['initial_user_index'], 'REACTION', c['followup_user_index'], 'SIGNALS', c['signal_indices'])
            for i in indices:
                m = ms[i]
                print(f"\n[{i}] {m['role']} {m['timestamp_local']} {m['id']} ({len(m['text'])} characters)\n{m['text']}")
    else:
        ds = read_decisions()
        assert [r['id'] for r in ds] == [c['local_id'] for c in CAPSULES[:len(ds)]], 'Nonsequential or duplicate decision'
        assert all(r['decision'] in ['retain', 'tentative', 'exclude'] for r in ds)
        assert all(bool(r['sets']) == (r['decision'] != 'exclude') for r in ds)
        print(json.dumps({'decisions_in_order': len(ds), 'total': len(CAPSULES), 'last': ds[-1]['id'] if ds else None}, indent=2))


if __name__ == '__main__':
    main()
