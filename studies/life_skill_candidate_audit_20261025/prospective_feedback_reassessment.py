"""Retain the manual reassessment under the user's prospective-feedback rule.

This is a reproducible assembly/provenance check of qualitative judgments, not
an automated classifier or a causal memory evaluation. No model calls are made.
"""
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path('/home/amir/Codes/PDE')
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'
SOURCE = BASE / 'memory_instances_ten_20261025_01'

PATTERNS = {
    'notation': {
        'lesson': 'Use conventional network notation and minimize new aliases.',
        'change': 'Keep architectural relationships visible; expand secondary expressions instead of naming them.',
        'occurrences': ['S02-003', 'S02-004', 'S05-002', 'S07-030']},
    'defined_objects': {
        'lesson': 'Define a central object concretely before building an explanation around it.',
        'change': 'Give its actual definition, role and relation to known objects; mark an unchosen placeholder explicitly.',
        'occurrences': ['S02-007', 'S07-032', 'S08-001']},
    'substantive_explanation': {
        'lesson': 'Expose the core construction rather than assuming a long technical answer establishes understanding.',
        'change': 'Present its concrete objects, operations and argument, retaining mathematical substance.',
        'occurrences': ['S02-013', 'S07-024', 'S07-029']},
    'inventory': {
        'lesson': 'Check requested-set coverage before presenting work as completed or consolidated.',
        'change': 'Track the inventory, verify each requested part and explain omissions or unresolved coverage.',
        'occurrences': ['S01-004', 'S06-011']},
    'claim_status': {
        'lesson': 'Preserve the distinction between an established result and an unsupported model or proof bridge.',
        'change': 'Verify what supports the bridge and retain the qualification wherever the claim is used.',
        'occurrences': ['S02-015', 'S02-016', 'S07-031']},
    'grounded_recommendation': {
        'lesson': 'Substantiate a promising research recommendation with problem-specific checking.',
        'change': 'Show what was actually checked; distinguish a possible proof framework from a supported mechanism.',
        'occurrences': ['S07-020', 'S10-017']},
    'partial_work': {
        'lesson': 'Continue authorized work beyond an intermediate inventory or arbitrary batch.',
        'change': 'Treat partial progress as an intermediate result and continue the substantive investigation within current authorization.',
        'occurrences': ['S07-002', 'S10-004']},
    'actual_interface': {
        'lesson': 'Verify success in the interface where the user needs the result.',
        'change': 'Distinguish host, filesystem or CLI checks from the requested desktop-visible outcome.',
        'occurrences': ['S01-003', 'S03-008']},
}

# Each row is one earlier-feedback -> later-response opportunity, with the actual
# later feedback anchor used to choose its original adjacent exchange.
PAIRS = [
    ('notation', ['S02-003', 'S02-004'], 'S05-002', 15, 'clearer'),
    ('notation', ['S02-003', 'S02-004'], 'S07-030', 212, 'clearer'),
    ('defined_objects', ['S02-007'], 'S07-032', 220, 'clearer'),
    ('defined_objects', ['S07-032'], 'S08-001', 13, 'clearer'),
    ('substantive_explanation', ['S02-013'], 'S07-024', 173, 'clearer'),
    ('substantive_explanation', ['S02-013'], 'S07-029', 203, 'clearer'),
    ('inventory', ['S01-004'], 'S06-011', 183, 'clearer'),
    ('claim_status', ['S02-015', 'S02-016'], 'S07-031', 215, 'tentative'),
    ('grounded_recommendation', ['S07-020'], 'S10-017', 224, 'tentative'),
    ('partial_work', ['S07-002'], 'S10-004', 23, 'tentative'),
    ('actual_interface', ['S01-003'], 'S03-008', 70, 'tentative'),
]


def moment(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-name', required=True)
    args = parser.parse_args()
    assert Path(args.run_name).name == args.run_name
    run = BASE / args.run_name
    run.mkdir(exist_ok=False)
    source_path = SOURCE / 'instances_chronological.json'
    records = json.loads(source_path.read_text())['instances']
    assert records == sorted(records, key=lambda x: (
        moment(x['observation_time_utc']), x['sample'], x['local_id']))
    by_id = {x['local_id']: x for x in records}
    output_pairs = []
    for n, (pattern, earlier_ids, later_id, signal, confidence) in enumerate(PAIRS, 1):
        later = by_id[later_id]
        assert signal in later['signal_indices']
        exchange = next(e for e in later['evidence_exchanges']
                        if e['source_signal_index'] == signal and e['signal_position'] == 'followup')
        first = exchange['initial_prompt']
        assert exchange['followup_prompt']['index'] == signal
        assert exchange['assistant_answers']
        for earlier_id in earlier_ids:
            earlier = by_id[earlier_id]
            assert moment(earlier['observation_time_utc']) < moment(first['timestamp_utc'])
            assert earlier['forest_root_id'] != later['forest_root_id']
        output_pairs.append({
            'pair_number': n, 'pattern': pattern, 'earlier_ids': earlier_ids,
            'later_id': later_id, 'confidence': confidence,
            'earlier_available_after_utc': max(by_id[x]['observation_time_utc'] for x in earlier_ids),
            'later_initial_request_utc': first['timestamp_utc'],
            'later_feedback_utc': exchange['followup_prompt']['timestamp_utc'],
            'later_location': [later['sample'], later['availability_after_index']],
            'later_exchange_indices': {'initial_prompt': first['index'],
                'assistant_answers': [m['index'] for m in exchange['assistant_answers']],
                'feedback': signal},
            'response_change': PATTERNS[pattern]['change'],
            'evidence': {x: str(SOURCE / 'cases' / (x + '.html'))
                         for x in earlier_ids + [later_id]},
            'strict_chronology_and_distinct_root_checks': True})
    later_ids = {x['later_id'] for x in output_pairs}
    locations = {tuple(x['later_location']) for x in output_pairs}
    clearer = {x['later_id'] for x in output_pairs if x['confidence'] == 'clearer'}
    all_locations = {(x['sample'], x['availability_after_index']) for x in records}
    coverage = {'screened_candidate_descriptions': len(records),
        'original_distinct_locations': len(all_locations), 'patterns': len(PATTERNS),
        'candidate_pairs': len(output_pairs), 'distinct_later_candidates': len(later_ids),
        'distinct_later_locations': len(locations), 'clearer_later_candidates': len(clearer),
        'tentative_later_candidates': len(later_ids - clearer),
        'clearer_fraction_of_157_percent': round(100 * len(clearer) / len(records), 1),
        'inclusive_fraction_of_157_percent': round(100 * len(later_ids) / len(records), 1),
        'inclusive_fraction_of_locations_percent': round(100 * len(locations) / len(all_locations), 1),
        'interpretation': 'Retrospective response-improvement opportunities, not measured prevention or dissatisfaction reduction.'}
    included = {x for p in PATTERNS.values() for x in p['occurrences']}
    dispositions = [{'local_id': x['local_id'],
        'status': 'retained_occurrence' if x['local_id'] in included else 'not_retained_in_this_screen',
        'note': 'A non-retained capsule is not proved useless; no qualifying specific pair was retained for it in this bounded pass.'}
        for x in records]
    findings = {'criteria': [
        'Earlier user feedback must reveal a reusable response behavior.',
        'The later request/context must make that lesson applicable before the response.',
        'State a concrete response change without using the later complaint as prior information.',
        'A repeated deliverable, topic, temporary research constraint or ordinary request alone does not qualify.',
        'Count a later location once and group duplicated/revised sends.'],
        'coverage': coverage, 'patterns': PATTERNS, 'pairs': output_pairs,
        'scope': 'All 157 capsule descriptions screened; retained links checked against original interaction evidence. Not an exhaustive all-pairs search or a scientific audit.',
        'limits': [
            'Seven matches are clearer qualitative candidates; four remain tentative.',
            'The inventory example concerns reported omissions, not independently verified missing scientific results.',
            'Persistence never guarantees resolution or overrides a later stop instruction.',
            'The interface example contains corrective requests without explicit anger.',
            'Temporary compression and Gaussian-calculus choices are not installed as personal preferences.',
            'No new subagents, replay, memory installation or skill modification were used for this reassessment.'],
        'source_sha256': sha256(source_path.read_bytes()).hexdigest(),
        'assembly_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}
    for name, obj in [('findings.json', findings), ('coverage.json', coverage),
                      ('capsule_dispositions.json', dispositions)]:
        (run / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(coverage, indent=2))


if __name__ == '__main__':
    main()
