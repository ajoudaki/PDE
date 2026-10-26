"""Repair unambiguous reference metadata after an extractor has finished.

Preserves the original report and every referenced message. Does not alter
candidate summaries, hypotheses, sentiment, or lesson selection.
"""
from pathlib import Path
import argparse
import copy
import json

ROOT = Path('/home/amir/Codes/PDE')
STUDY = ROOT / 'studies/life_skill_candidate_audit_20261025'
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', type=Path, required=True)
    ap.add_argument('--sample', required=True)
    args = ap.parse_args()
    selection = json.loads((args.run / 'selection.json').read_text())['selection']
    sample = next(s for s in selection if s['sample'] == args.sample)
    path = Path(sample['report_path'])
    report = json.loads(path.read_text())
    original = copy.deepcopy(report)
    lookup = {m['index']: m for m in json.loads(Path(sample['packet_path']).read_text())['messages']}
    repairs = []
    def change(obj, key, value, owner):
        if obj.get(key) != value:
            repairs.append({'record': owner, 'field': key, 'before': obj.get(key), 'after': value})
            obj[key] = value
    page_numbers = [int(Path(str(x)).stem) for x in report['coverage']['read_pages']]
    change(report['coverage'], 'read_pages', page_numbers, 'coverage')
    for item in report['interactions']:
        cid = item['local_id']
        signals = item['signal_indices']
        assert signals and all(i in lookup and lookup[i]['role'] == 'user' and not lookup[i]['is_setup'] for i in signals)
        first = item.get('initial_user_index')
        last = item.get('followup_user_index')
        answers = item.get('assistant_answer_indices', [])
        kept = [i for i in answers if lookup[i]['role'] == 'assistant'
                and (first is None or i > first) and (last is None or i < last)]
        before = item.get('context_before_indices', [])
        valid_before = [i for i in before if i < (first if first is not None else min(signals))]
        moved = set(answers) - set(kept) | (set(before) - set(valid_before))
        if moved:
            change(item, 'other_context_indices', sorted(set(item.get('other_context_indices', [])) | moved), cid)
        change(item, 'assistant_answer_indices', kept, cid)
        change(item, 'context_before_indices', valid_before, cid)
        available = item['availability_after_index']
        assert available in lookup
        if lookup[available]['role'] != 'user' or lookup[available]['is_setup']:
            # A behavioral hypothesis becomes eligible after its supporting
            # human signal, not after a subsequent assistant's factual answer.
            available = max(i for i, m in lookup.items() if i <= available
                            and m['role'] == 'user' and not m['is_setup'])
        change(item, 'availability_after_index', max(available, max(signals)), cid)
    if repairs:
        backup = STUDY / f'v2_candidates_{args.sample}_original_references.json'
        assert not backup.exists(), 'Original backup already exists; inspect before changing again'
        backup.write_text(json.dumps(original, ensure_ascii=False, indent=2) + '\n')
        report['reference_repairs'] = repairs
        report['original_report_before_reference_repair'] = str(backup)
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'sample': args.sample, 'metadata_repairs': len(repairs),
        'candidate_interactions_unchanged': len(report['interactions'])}))


if __name__ == '__main__':
    main()
