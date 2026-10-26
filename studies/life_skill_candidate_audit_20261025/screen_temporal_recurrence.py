"""Assemble the bounded, source-checked recurrence screen (no model calls).

The user deferred the full four-part rewrite in favor of checking the existing
chronological lesson capsules and a small proposed edge shortlist. Original
candidate records remain unchanged. Reviewer judgments are retained as inputs.
"""
from collections import Counter
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path('/home/amir/Codes/PDE')
STUDY = ROOT / 'studies/life_skill_candidate_audit_20261025'
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'
SOURCE = BASE / 'memory_instances_ten_20261025_01'


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def write_new(path, value):
    """Permit identical reruns, never replace a different consumed artifact."""
    text = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    if path.exists():
        assert json.loads(path.read_text()) == value, f'Refusing overwrite: {path}'
    else:
        path.write_text(text)


def moment(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run', type=Path, required=True)
    args = parser.parse_args()
    run = args.run.resolve()
    assert run.is_relative_to(BASE)
    records = read(SOURCE / 'instances_chronological.json')['instances']
    source_hash = digest(SOURCE / 'instances_chronological.json')
    manifest = read(run / 'manifest.json')
    assert source_hash == manifest['source_sha256']
    ordered = sorted(records, key=lambda x: (
        moment(x['observation_time_utc']), x['sample'], x['local_id']))
    assert [x['local_id'] for x in ordered] == [x['local_id'] for x in records]
    by_id = {x['local_id']: x for x in records}
    capsules = [{k: x[k] for k in (
        'local_id', 'sample', 'thread_id', 'forest_root_id', 'lesson', 'scope',
        'kind', 'future_trigger', 'rationale', 'observation_time_utc',
        'observation_time_local', 'availability_after_index', 'signal_origins')}
        for x in ordered]
    write_new(run / 'chronological_lesson_capsules.json', capsules)

    proposals = read(SOURCE / 'temporal_usefulness.json')['links']
    checks = []
    provenance = []
    allowed_verdicts = {'retain', 'narrow', 'reject'}
    allowed_relations = {
        'repeated_correction', 'repeated_explicit_requirement',
        'related_but_scope_limited', 'not_supported'}
    for part in range(1, 4):
        packet_path = run / f'edge_screen_part{part}.json'
        report_path = STUDY / f'stage2_edge_screen_part{part}.json'
        packet = read(packet_path)
        report = read(report_path)
        assert report['part'] == part
        assert len(packet) == len(report['edges']) == 7
        items = {x['edge_number']: x for x in report['edges']}
        for edge in packet:
            number = edge['edge_number']
            judgment = items[number]
            proposal = proposals[number - 1]
            assert edge['proposed_link'] == proposal
            assert judgment['earlier_id'] == proposal['earlier_id']
            assert judgment['later_id'] == proposal['later_id']
            assert judgment['verdict'] in allowed_verdicts
            assert judgment['relation'] in allowed_relations
            for side in ('earlier', 'later'):
                endpoint = edge['endpoints'][side]
                original = by_id[endpoint['local_id']]
                originals = {m['index']: m for m in original['signal_messages']
                    + original['assistant_answers']
                    + [m for m in [original['initial_prompt'],
                        original['followup_prompt']] if m is not None]}
                for m in endpoint['messages']:
                    assert all(originals[m['index']].get(k) == v
                               for k, v in m.items())
                claimed = judgment[side + '_signal_indices']
                assert claimed and set(claimed).issubset(original['signal_indices'])
            earlier = by_id[judgment['earlier_id']]
            later = by_id[judgment['later_id']]
            assert moment(earlier['observation_time_utc']) < moment(
                later['initial_request_time_utc'])
            assert earlier['thread_id'] != later['thread_id']
            assert earlier['forest_root_id'] != later['forest_root_id']
            checks.append(dict(judgment,
                theme=proposal['theme'],
                earlier_available_utc=earlier['observation_time_utc'],
                later_initial_request_utc=later['initial_request_time_utc'],
                later_signal_utc=later['observation_time_utc'],
                earlier_location=[earlier['sample'], earlier['availability_after_index']],
                later_location=[later['sample'], later['availability_after_index']],
                earlier_evidence=str(SOURCE / 'cases' / (earlier['local_id'] + '.html')),
                later_evidence=str(SOURCE / 'cases' / (later['local_id'] + '.html')),
                exact_input_check=True, strict_temporal_check=True,
                different_chats_and_fork_roots=True))
        provenance.append({'part': part, 'input': str(packet_path),
            'input_sha256': digest(packet_path), 'report': str(report_path),
            'report_sha256': digest(report_path)})

    assert sorted(x['edge_number'] for x in checks) == list(range(1, 22))
    checks.sort(key=lambda x: x['edge_number'])
    supported = [x for x in checks if x['verdict'] != 'reject']
    retained = [x for x in checks if x['verdict'] == 'retain']
    correction = [x for x in supported if x['relation'] == 'repeated_correction']
    event_groups = {}
    for edge in supported:
        key = (edge['theme'], *edge['later_location'])
        event_groups.setdefault(key, []).append(edge['edge_number'])
    output = {
        'status': 'complete_bounded_screen',
        'source_candidate_count': len(records),
        'source_location_count': len({(x['sample'], x['availability_after_index'])
                                      for x in records}),
        'all_capsules_chronological': True,
        'proposed_edges': len(checks),
        'verdict_counts': dict(Counter(x['verdict'] for x in checks)),
        'relation_counts': dict(Counter(x['relation'] for x in supported)),
        'supported_edges_including_narrowed': len(supported),
        'retained_edges_without_narrowed': len(retained),
        'retained_distinct_later_locations': len({tuple(x['later_location'])
                                                 for x in retained}),
        'retained_distinct_earlier_candidates': len({x['earlier_id'] for x in retained}),
        'supported_earlier_candidates': len({x['earlier_id'] for x in supported}),
        'supported_later_candidates': len({x['later_id'] for x in supported}),
        'supported_distinct_later_locations': len({tuple(x['later_location'])
                                                  for x in supported}),
        'correction_edges': len(correction),
        'distinct_later_correction_locations': len({tuple(x['later_location'])
                                                   for x in correction}),
        'supported_distinct_location_pairs': len({
            tuple(x['earlier_location'] + x['later_location']) for x in supported}),
        'supported_distinct_theme_and_later_location_groups': len(event_groups),
        'shared_endpoint_groups': [
            {'theme': k[0], 'later_location': list(k[1:]), 'edge_numbers': numbers}
            for k, numbers in event_groups.items() if len(numbers) > 1],
        'themes': sorted({x['theme'] for x in supported}),
        'limits': [
            'A bounded qualitative screen, not an exhaustive pairwise search.',
            'Shared endpoints are not independent later incidents.',
            'A repeated request does not by itself show dissatisfaction.',
            'Retrospective relevance does not establish causal improvement.',
            'Historical scientific claims are interaction evidence only.',
            'Reviewers saw the proposed rationale; this is source checking, not blind review.',
            'The requested full four-part rewrite was deferred by the user.'],
        'source_sha256': source_hash, 'review_provenance': provenance,
        'edges': checks}
    write_new(run / 'recurrence_screen.json', output)
    print(json.dumps({k: v for k, v in output.items() if k not in
                     ('edges', 'review_provenance', 'limits')}, indent=2))


if __name__ == '__main__':
    main()
