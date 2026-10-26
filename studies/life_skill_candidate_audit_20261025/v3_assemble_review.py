"""Assemble the lead's manual judgments; does not classify or match text."""
import collections
import csv
import hashlib
import json
import runpy
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'
INPUT = BASE / 'memory_candidates_v2_thirty_20261025_01'
RUN = BASE / 'sequential_completion_v3_20261025_01'


def table(path):
    return list(csv.DictReader(path.open(), delimiter='\t'))


def main():
    capsules_path = INPUT / 'candidate_capsules.json'
    cs = json.loads(capsules_path.read_text())['interactions']
    by_id = {c['local_id']: c for c in cs}
    position = {c['local_id']: i for i, c in enumerate(cs)}
    decisions = table(HERE / 'v3_sequential_decisions.tsv')
    assert len(cs) == len(decisions) == 412
    assert [c['local_id'] for c in cs] == [r['id'] for r in decisions]
    assert [c['observation_time_utc'] for c in cs] == sorted(c['observation_time_utc'] for c in cs)
    manifest = json.loads((RUN / 'manifest.json').read_text())
    assert hashlib.sha256(capsules_path.read_bytes()).hexdigest() == manifest['capsule_sha256']
    selection = {s['sample']: s for s in json.loads((INPUT / 'selection.json').read_text())['selection']}
    packets = {}
    for key, s in selection.items():
        p = Path(s['packet_path'])
        assert hashlib.sha256(p.read_bytes()).hexdigest() == s['packet_sha256']
        packets[key] = {m['index']: m for m in json.loads(p.read_text())['messages']}
    ds = {r['id']: r for r in decisions}
    raw_labels = {x for r in decisions for x in r['sets'].split(',') if x}
    definitions = runpy.run_path(str(HERE / 'v3_lesson_catalog.py'))['LESSONS']
    mapped = [x for d in definitions for x in d[1].split(',')]
    assert len(mapped) == len(set(mapped)) and set(mapped) == raw_labels
    groups = []
    for title, labels, cue, action, scope, kind in definitions:
        labels = set(labels.split(','))
        members = [r for r in decisions if labels.intersection(r['sets'].split(','))]
        strong = [r for r in members if r['decision'] == 'retain']
        roots = {by_id[r['id']]['forest_root_id'] for r in strong}
        locations = {(by_id[r['id']]['thread_id'], by_id[r['id']]['availability_after_index']) for r in strong}
        status = 'cross_chat_recurrence' if len(roots) > 1 else 'within_chat_recurrence' if len(locations) > 1 else 'provisional_singleton'
        groups.append({'title': title, 'labels': sorted(labels), 'future_cue': cue, 'response_change': action,
                       'qualification': scope, 'kind': kind, 'status': status,
                       'first_observed': members[0]['id'], 'first_supported': strong[0]['id'],
                       'supported_records': len(strong), 'supported_locations': len(locations), 'distinct_chats': len(roots),
                       'tentative_records': len(members)-len(strong), 'occurrences': [r['id'] for r in members]})
    groups.sort(key=lambda g: (position[g['first_observed']], g['title']))
    for i, g in enumerate(groups, 1):
        g['id'] = f'L{i:02d}'
    examples = table(HERE / 'v3_temporal_examples.tsv')
    for e in examples:
        old, new = by_id[e['earlier']], by_id[e['later']]
        pm = packets[new['sample']]
        q, a, f = (int(e[k]) for k in ['request_index', 'answer_index', 'feedback_index'])
        assert q < a < f
        assert pm[q]['role'] == pm[f]['role'] == 'user' and pm[a]['role'] == 'assistant'
        assert f in new['signal_indices']
        assert old['observation_time_utc'] < pm[q]['timestamp_utc']
        e['earlier_available_utc'] = old['observation_time_utc']
        e['later_request_utc'] = pm[q]['timestamp_utc']
        e['cross_chat'] = old['forest_root_id'] != new['forest_root_id']
        e['original_message_ids'] = {k: pm[i]['id'] for k, i in [('request', q), ('answer', a), ('feedback', f)]}
    all_locations = {(c['thread_id'], c['availability_after_index']) for c in cs}
    counts = collections.Counter(r['decision'] for r in decisions)
    statuses = collections.Counter(g['status'] for g in groups)
    signals = {(c['sample'], i): packets[c['sample']][i] for c in cs for i in c['signal_indices']}
    source_reading = {'distinct_original_signal_messages': len(signals),
                      'signal_messages_at_most_4000_characters': sum(len(m['text']) <= 4000 for m in signals.values()),
                      'long_signal_messages_read_as_marked_excerpts': sum(len(m['text']) > 4000 for m in signals.values()),
                      'limits': 'All capsule interaction summaries and proposed lesson statements read; original feedback anchors checked. Long signals and selected long assistant responses use explicitly marked excerpts. This is not a fresh full read of all 5,713 original packet records or a scientific audit.'}
    summary = {'screened_records': len(cs), 'distinct_input_locations': len(all_locations), 'dispositions': dict(counts),
               'lesson_sets': len(groups), 'set_statuses': dict(statuses),
               'source_reading': source_reading, 'temporal_examples': len(examples),
               'example_assessments': dict(collections.Counter(e['assessment'] for e in examples)),
               'benefit': 'No causal benefit, avoided-complaint percentage or exhaustive all-pairs opportunity count is asserted.'}
    (RUN / 'findings.json').write_text(json.dumps({'summary': summary, 'lesson_sets': groups, 'temporal_examples': examples}, ensure_ascii=False, indent=2)+'\n')
    (RUN / 'verification.json').write_text(json.dumps({'status': 'PASS', 'capsule_sha256': manifest['capsule_sha256'],
         'checks': ['412 unique decisions in exact input chronology', 'all raw sets mapped once into manually defined groups',
                    '30 frozen packet hashes', 'all temporal examples have user/assistant/user order and exact source IDs',
                    'earlier conservative availability strictly before every selected later request'],
         'scope': 'Mechanical source/order/count validation; does not certify semantic judgments or historical scientific claims.'}, indent=2)+'\n')

    def link(cid):
        path = INPUT / 'cases' / f'{cid}.html'
        assert path.exists()
        return f'[{cid}]({path})'

    def anchor(g):
        return g['id'].lower() + '-' + re.sub(r'[^a-z0-9 -]', '', g['title'].lower()).replace(' ', '-')

    lines = ['# Completed chronological qualitative lesson review', '',
      f"All **412 candidate records at 409 source locations** received a lead-written decision in recorded chronological order. The final grouping contains **{len(groups)} candidate lesson sets**: **{statuses['cross_chat_recurrence']} recur across sampled chats**, **{statuses['within_chat_recurrence']} recur only within one chat**, and **{statuses['provisional_singleton']} are provisional singletons**.", '',
      f"The record-level screen retains **{counts['retain']} supporting occurrences**, keeps **{counts['tentative']} tentative**, and excludes **{counts['exclude']}**. These are source occurrences, not that many memories or preventable complaints. Some retained occurrences are explicit instructions supporting an existing lesson, rather than failures. Memberships overlap and must not be summed as coverage.", '',
      'The history supports pursuing a scoped reusable-lesson collection. The strongest evidence concerns concrete response and work decisions; prompting/problem-solving strategies also have identifiable examples. It does not establish that installing any collection improves future answers.', '',
      '## What was completed', '',
      'The frozen extraction was reused. The interrupted 208-record screen and stopped reviewer slices were preserved; the latter were not used for judgments. This lead reread the 412 summaries and all proposed lesson titles in one sequence, recorded add/tentative/reject decisions, then checked original feedback and selected response contexts. No subagents performed this assessment. No additional chats were extracted, no replay ran, and no memory or skill was installed.', '',
      'Each set below has a recognizable cue, a concrete action and a scope limit. Related working labels were merged only after the chronological pass; all original memberships remain in the decision table. The occurrence lists are complete for this screen and sorted by recorded feedback time. A question is not relabeled as anger, an adopted handoff is not spontaneous personal feedback, and a later explicit instruction is not automatically evidence of incremental memory benefit.', '',
      f"Original-source reading covered **{len(signals)} distinct referenced signal messages**; **{source_reading['signal_messages_at_most_4000_characters']}** were short enough for full display and **{source_reading['long_signal_messages_read_as_marked_excerpts']}** were examined through marked excerpts, supplemented by targeted contexts. Selected assistant responses were read in full or through marked beginning/end windows. Full originals remain linked in each case. Historical proofs, screenshots and claimed execution results were not independently certified.", '',
      '## Lesson sets in order of first observed support', '',
      '| Set | Reusable decision | Supported occurrences | Tentative | Chats | Evidence status |',
      '|---|---|---:|---:|---:|---|']
    status_names = {'cross_chat_recurrence': 'Across chats', 'within_chat_recurrence': 'Within one chat', 'provisional_singleton': 'Provisional singleton'}
    for g in groups:
        lines.append(f"| {g['id']} | [{g['title']}](#{anchor(g)}) | {g['supported_records']} | {g['tentative_records']} | {g['distinct_chats']} | {status_names[g['status']]} |")
    for g in groups:
        lines += ['', f"### {g['id']}. {g['title']}", '',
                  f"**Future cue:** {g['future_cue']}", '', f"**Response/work change:** {g['response_change']}", '',
                  f"**Scope and qualifications:** {g['qualification']}", '',
                  f"**Evidence:** {status_names[g['status']]}; first observed {link(g['first_observed'])}; first retained support {link(g['first_supported'])}.", '',
                  '**All retained and tentative occurrences, chronologically:**', '']
        for cid in g['occurrences']:
            c = by_id[cid]
            mark = ' — tentative' if ds[cid]['decision'] == 'tentative' else ''
            lines.append(f"- {c['observation_time_local'][:10]} · {link(cid)}{mark}: {ds[cid]['reason']}")

    lines += ['', '## Source-checked earlier-to-later examples', '',
      'These are **17 illustrative checked links**, not an exhaustive all-pairs search or an effectiveness estimate. Twelve are plausible opportunities to carry an earlier lesson into a later response/work decision. Two have more qualified transfer, two already repeat the method/scope in the current request, and one is within-chat reinforcement. Exact request/answer/reaction indices are reconstructed where needed: some extractor fields start at the feedback itself rather than the answer that prompted it.', '',
      '| Earlier → later | Assessment | Recognizable cue and concrete change | Limits |', '|---|---|---|---|']
    for e in examples:
        lines.append(f"| {link(e['earlier'])} → {link(e['later'])} | {e['assessment'].replace('_',' ')} | {e['cue_and_response_change']} | {e['qualification']} |")
    lines += ['', 'Exact original message IDs, conservative availability times and selected request/answer/reaction indices are in `v3_temporal_examples.tsv` and the generated findings JSON. Temporal ordering is checked against the original later request, not merely the later complaint.', '',
      '## Praise and preceding prompts', '',
      'Praise was revisited in its preceding context, not automatically accepted or discarded. The clearest prompting case is C27-015: the user specified a meaningful affirmative bound or constructive negative alternative, explained how obstacles should redirect the search, then praised the reported result and explicitly asked whether the prompt helped. This is an observed association, not proof of causation or a fresh proof audit.', '',
      '| Case | Candidate transferable strategy | Judgment | Qualification |', '|---|---|---|---|']
    for p in table(HERE / 'v3_praise_cases.tsv'):
        lines.append(f"| {link(p['id'])} | {p['transferable_strategy']} | {p['assessment']} | {p['qualification']} |")
    lines += ['', '## Revisions and safeguards', '',
      'Original-context checking narrowed or rejected several capsule-based impressions. C22-002 is ordinary result praise without a distinct reusable strategy. C27-014 asks to broaden a restriction that was already disclosed. C19-001 already had an availability caveat. C28-002 is weaker evidence of prohibited route substitution than C26-007. All are preserved in the source-refinement table.', '',
      'The following are not installed as permanent preferences: a particular activation or calculus, an eternal ban on recursion or normalization, compulsory one-step lessons, an exact page count, mandatory two-GPU use, forced reviewer consensus, a specific axis scale, or a numerical fitting threshold. Later reversals and task-specific scope remain part of each lesson.', '',
      '## Excluded records', '']
    for r in decisions:
        if r['decision'] == 'exclude': lines.append(f"- {link(r['id'])}: {r['reason']}")
    lines += ['', '## Audit files and reproduction', '',
      f"- [All 412 manual decisions]({HERE / 'v3_sequential_decisions.tsv'})", 
      f"- [Manual lesson definitions and grouping]({HERE / 'v3_lesson_catalog.py'})",
      f"- [Original-context refinements]({HERE / 'v3_source_refinements.tsv'})",
      f"- [Temporal examples]({HERE / 'v3_temporal_examples.tsv'})",
      f"- [Praise-case judgments]({HERE / 'v3_praise_cases.tsv'})",
      f"- [Generated findings, IDs and source dates]({RUN / 'findings.json'})",
      f"- [Mechanical validation]({RUN / 'verification.json'})", '',
      'Reassemble with `python studies/life_skill_candidate_audit_20261025/v3_assemble_review.py`. This reuses the persisted human judgments; it does not redo semantic assessment. The reading helper is `v3_review.py`. Mechanical checks validate sources, chronology and counts, not the correctness of the qualitative judgments.', '',
      'The sample is purposive, not representative of all chats or all dissatisfaction. Different fork roots do not make copied text independent evidence. Current-field exposure and prior reading of the interrupted discussion mean this is a retrospective synthesis, not a blinded online test. No causal reduction in dissatisfaction, automated semantic clustering, new training campaign or scientific promotion is asserted.', '']
    report = HERE / 'V3_COMPLETED_LESSON_REVIEW.md'
    report.write_text('\n'.join(lines))
    (RUN / 'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    manifest['status'] = 'complete'
    manifest['report'] = str(report)
    manifest['report_sha256'] = hashlib.sha256(report.read_bytes()).hexdigest()
    manifest['source_hashes'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.glob('v3_*') if p.is_file()}
    (RUN / 'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
