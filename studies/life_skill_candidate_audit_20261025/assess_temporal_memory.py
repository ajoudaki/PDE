"""Record the lead's scoped retrospective relevance judgments and check time."""
from pathlib import Path
from datetime import datetime
import collections
import html
import json

ROOT = Path('/home/amir/Codes/PDE')
RUN = ROOT / 'data/generated/life_skill_candidate_audit_20261025/memory_instances_ten_20261025_01'

# These are explicit human/model judgments, not keyword-derived causal results.
# The lead inspected every candidate capsule and the original user signals in
# both ends of these pairs. Full assistant context was read by the assigned Sol
# reviewer and is retained, unshortened, beside every candidate.
LINKS = [
    ('S02-003','S05-002','canonical_notation','recurring_correction',
     'The August 5 correction asks for conventional network symbols; the August 24 user again corrects minimal/canonical notation and rendering. Earlier notation guidance was relevant before that later answer.'),
    ('S02-003','S07-030','canonical_notation','recurring_correction',
     'The later user again objects to noncanonical symbols and a special-coordinate explanation. The earlier request could have guided the initial representation.'),
    ('S02-004','S07-030','canonical_notation','recurring_correction',
     'Avoiding unnecessary aliases and expanding secondary expressions was requested on August 5 and is specifically requested again in September.'),
    ('S02-004','S08-008','canonical_notation','later_explicit_request',
     'The September 26 request again limits notation to canonical basics and genuinely necessary additions. This is a later application opportunity, not proof of an avoidable error.'),
    ('S02-007','S08-001','defined_self_contained_objects','recurring_correction',
     'The earlier user asks what an auxiliary field actually is and how it is constructed. The later user is again unsure whether a proposed clock object was constructed or merely hypothesized.'),
    ('S02-007','S08-008','defined_self_contained_objects','later_explicit_request',
     'The later explanation request explicitly includes setup and self-containment. The earlier field/clock clarification gives concrete guidance on the needed definitions and relations.'),
    ('S02-013','S07-029','defined_self_contained_objects','recurring_correction',
     'The user first reports that an elaborate explanation was not understood and asks for tangible self-contained examples; later the user again reports no concrete understanding and clarifies that clarity must retain substance.'),
    ('S04-001','S09-001','usable_explicit_calculus','later_explicit_request',
     'The earlier user asks whether MFP supplies an executable accepted computation scheme. The later user asks for an explicit admissible derivative language. The transfer is a usable contract, not a claim about which language is mathematically valid.'),
    ('S04-001','S09-006','usable_explicit_calculus','later_explicit_request',
     'Both exchanges ask what a symbolic tool actually accepts, computes and returns. An earlier concrete input/output demonstration could prepare the later compiler explanation.'),
    ('S04-003','S09-002','usable_explicit_calculus','later_explicit_request',
     'The earlier requirement is actual Gaussian activation-moment expressions. The October request again specifies explicit recursive Gaussian expectations. The old flattened one-dimensional specialization is not imposed on the later multivariate task.'),
    ('S04-006','S09-002','usable_explicit_calculus','later_explicit_request',
     'The earlier user rejects unnamed operators standing in for a calculation. The reusable portion is explicit executable transitions and defined outputs; old restrictions against multivariate atoms are task-local and do not transfer.'),
    ('S04-008','S09-004','usable_explicit_calculus','later_explicit_request',
     'The earlier user requests semantic meanings for backbone states and readout heads. Later the user explicitly adopts a rulebook and worked transformations to make the method usable.'),
    ('S04-008','S09-006','usable_explicit_calculus','later_explicit_request',
     'The semantic graph guide is relevant to the later request to see an MLP query go through the actual compiler. This supports a concrete worked path, not automatic code generality.'),
    ('S07-025','S08-013','non_growing_state','recurring_correction',
     'The September 11 user rejects a representation whose description grows over time. The September 26 followup again adds constant, nongrowing size and complexity to a proposed matrix-action representation.'),
    ('S07-026','S08-013','non_growing_state','recurring_correction',
     'The earlier clarification permits poor accuracy dependence but rejects history/horizon growth. The later request repeats the nongrowth component; it does not independently restate every accuracy quantifier.'),
    ('S02-015','S07-031','verified_model_bridges','recurring_correction',
     'The earlier user warns that a surprising conclusion may come from unvalidated effective equations. Later the user objects that MFP is invoked for crucial bridges without checking the actual chapter. Both demand the actual model-to-claim bridge before conclusions.'),
    ('S06-002','S07-031','verified_model_bridges','recurring_correction',
     'The earlier request requires reading a theorem and proof when it does heavy lifting. The later user asks for exactly that source-grounded check of an internal MFP bridge. No scientific result is transferred as established.'),
    ('S07-020','S10-017','evidence_based_strategy','recurring_correction',
     'The earlier user rejects a best-route recommendation unsupported by a credible bridge. In October the user again challenges whether a proposed argument reflects genuine model-specific thought. Memory could prompt concrete checking and candid qualification, not a promised proof.'),
    ('S04-009','S08-011','authoritative_consolidation','later_explicit_request',
     'The earlier request puts core theory and proofs in the authoritative research account. The later request consolidates component reports and important historical context in one README. Historical filenames and broad old commit authorization do not transfer.'),
    ('S03-001','S07-004','shared_checkout','later_explicit_request',
     'The user rejects duplicating the directory in the August account setup. The September task explicitly says both credentials access the same checkout and forbids cloning/copying. This is a repeated project constraint already encoded in current instructions.'),
    ('S07-016','S08-005','whole_predictor_target','later_explicit_request',
     'The earlier strategic request centers the dataset-to-entire-predicted-function map. The later scalar-compression request again asks for output over the whole circle after fitting. Relevance concerns the target observable, not a previously proved decoder.'),
]


def parse_time(text):
    return datetime.fromisoformat(text.replace('Z', '+00:00'))


def main():
    source = json.loads((RUN / 'instances_chronological.json').read_text())
    assert source['status'] == 'complete'
    instances = source['instances']; lookup = {i['local_id']: i for i in instances}
    links = []; used_pairs = set()
    for earlier_id, later_id, theme, kind, rationale in LINKS:
        earlier = lookup[earlier_id]; later = lookup[later_id]
        assert (earlier_id, later_id) not in used_pairs; used_pairs.add((earlier_id, later_id))
        assert earlier['thread_id'] != later['thread_id']
        assert earlier['forest_root_id'] != later['forest_root_id']
        assert later['initial_request_time_utc'] is not None
        assert parse_time(earlier['observation_time_utc']) < parse_time(later['initial_request_time_utc']), (earlier_id, later_id)
        assert earlier['signal_origins'] == ['user_role_record']
        assert later['signal_origins'] in (['user_role_record'], ['voice_handoff_requires_input_attribution'])
        links.append({'earlier_id': earlier_id, 'later_id': later_id, 'theme': theme,
                      'kind': kind, 'rationale': rationale,
                      'earlier_available_utc': earlier['observation_time_utc'],
                      'later_initial_request_utc': later['initial_request_time_utc'],
                      'later_user_signal_utc': later['observation_time_utc'],
                      'different_chats_and_roots': True, 'strict_time_check_pass': True,
                      'lead_checked_original_user_signals': True,
                      'status': 'plausible_relevance_no_causal_test'})
    links.sort(key=lambda x: (parse_time(x['earlier_available_utc']), parse_time(x['later_initial_request_utc']), x['earlier_id']))
    earlier_ids = {x['earlier_id'] for x in links}; later_ids = {x['later_id'] for x in links}
    assessments = []
    for item in instances:
        outgoing = [l['later_id'] for l in links if l['earlier_id'] == item['local_id']]
        if outgoing:
            status = 'specific_later_match_identified'
        elif 'delegated_assignment' in item['signal_origins']:
            status = 'delegated_evidence_not_a_direct_human_preference'
        elif not any(j['initial_request_time_utc'] and j['thread_id'] != item['thread_id'] and parse_time(item['observation_time_utc']) < parse_time(j['initial_request_time_utc']) for j in instances):
            status = 'no_later_initial_request_in_sample'
        else:
            status = 'no_specific_later_match_identified_in_this_pass'
        assessments.append({'instance_id': item['local_id'], 'status': status, 'later_matches': outgoing,
                            'interpretation': 'An unlinked candidate is not judged useless; scope, later coverage or strength of evidence may limit a supported match.'})
    themes = sorted({l['theme'] for l in links})
    summary = {'candidate_records': len(instances), 'earlier_records_with_identified_later_use': len(earlier_ids),
               'later_records_matched': len(later_ids), 'cross_chat_links': len(links),
               'recurring_correction_links': sum(l['kind'] == 'recurring_correction' for l in links),
               'later_explicit_request_links': sum(l['kind'] == 'later_explicit_request' for l in links),
               'themes': len(themes), 'assessment_counts': dict(collections.Counter(a['status'] for a in assessments)),
               'all_links_strictly_chronological': True,
               'effect_estimate': None, 'replay_performed': False,
               'interpretation': 'Retrospective relevance judgments. These are not demonstrated prevented mistakes, a causal effect, an exhaustive estimate of all possible uses, or an estimate of memory success rate.'}
    scope_guards = [
        {'earlier_id': 'S04-006', 'later_id': 'S09-002', 'type': 'task_local_representation_constraint',
         'finding': 'The earlier flattened-result task excluded multivariate Gaussian atoms from its final form; the later master-theorem task explicitly requested multivariate Gaussian expectations. Transfer explicit computational definitions, not a global ban on multivariate terms.'},
        {'earlier_id': 'S04-011', 'later_id': 'S07-035', 'type': 'different_training_targets',
         'finding': 'A request for an exact finite gradient-descent step does not make every subsequent task discrete-time. The later response-hierarchy discussion explicitly concerns continuous gradient flow. Keep each training target with its task.'},
        {'earlier_id': 'S06-008', 'later_id': 'S06-009', 'type': 'explicit_stop_supersedes_campaign_persistence',
         'finding': 'The earlier user asked to persist until resolution; a later user message in that same campaign explicitly stopped it and requested preservation of results. An updating memory must retain the later stop rather than keep the earlier campaign authorization active.'},
    ]
    for guard in scope_guards:
        assert parse_time(lookup[guard['earlier_id']]['observation_time_utc']) < parse_time(lookup[guard['later_id']]['observation_time_utc'])
        guard['earlier_available_utc'] = lookup[guard['earlier_id']]['observation_time_utc']
        guard['later_evidence_utc'] = lookup[guard['later_id']]['observation_time_utc']
    output = {'method': 'Lead reviewed all 157 lesson/trigger/scope capsules and checked original user evidence for both ends of the 21 retained links. Sol reviewers read each full non-setup discussion. Eligibility requires the earlier supporting user evidence to precede the later initial request, in a different root. No later feedback may create an earlier memory.',
              'summary': summary, 'links': links, 'scope_and_supersession_checks': scope_guards,
              'candidate_assessments': assessments}
    (RUN / 'temporal_usefulness.json').write_text(json.dumps(output, ensure_ascii=False, indent=2))
    esc = html.escape; rows = []
    for l in links:
        a = lookup[l['earlier_id']]; b = lookup[l['later_id']]
        rows.append('<tr><td><a href="cases/' + l['earlier_id'] + '.html">' + l['earlier_id'] + '</a><br>' + esc(a['observation_time_local']) + '</td><td><a href="cases/' + l['later_id'] + '.html">' + l['later_id'] + '</a><br>' + esc(b['initial_prompt']['timestamp_local']) + '</td><td>' + esc(l['theme']) + '<br><small>' + esc(l['kind']) + '</small></td><td>' + esc(l['rationale']) + '</td></tr>')
    page = '<!doctype html><meta charset="utf-8"><title>Earlier lessons and later uses</title><style>body{font:16px system-ui;max-width:1250px;margin:35px auto;padding:20px}td,th{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid #ddd}small{color:#667}</style><p><a href="index.html">All chronological candidates</a> · <a href="temporal_usefulness.json">Assessment JSON</a></p><h1>Earlier lessons with later application opportunities</h1><p>' + str(len(earlier_ids)) + ' earlier candidate records; ' + str(len(later_ids)) + ' later records; ' + str(len(links)) + ' checked chronological links in ' + str(len(themes)) + ' themes.</p><p>Some links show a repeated correction; others show a later explicit request. This is qualitative evidence of relevance, not a tested claim that memory would have prevented an error. No model replay or memory installation has run.</p><table><tr><th>Earlier evidence available</th><th>Later task began</th><th>Theme / evidence</th><th>Why the earlier lesson could help</th></tr>' + ''.join(rows) + '</table>'
    page += '<h2>Scope and updates matter</h2><ul>' + ''.join('<li><a href="cases/' + g['earlier_id'] + '.html">' + g['earlier_id'] + '</a> → <a href="cases/' + g['later_id'] + '.html">' + g['later_id'] + '</a>: ' + esc(g['finding']) + '</li>' for g in scope_guards) + '</ul>'
    (RUN / 'temporal_usefulness.html').write_text(page)
    index = RUN / 'index.html'; text = index.read_text()
    banner = '<p id="temporal-summary"><a href="temporal_usefulness.html">Earlier-to-later relevance: ' + str(len(earlier_ids)) + ' earlier candidates, ' + str(len(links)) + ' checked links</a></p>'
    if 'id="temporal-summary"' not in text:
        text = text.replace('<input id="filter"', banner + '<input id="filter"')
    index.write_text(text)
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
