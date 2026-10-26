"""Validate reviewer references and materialize exact chronological exchanges."""
from pathlib import Path
from datetime import datetime
import argparse
import hashlib
import html
import json
import re

ROOT = Path('/home/amir/Codes/PDE')
STUDY = ROOT / 'studies/life_skill_candidate_audit_20261025'
RUN = ROOT / 'data/generated/life_skill_candidate_audit_20261025/memory_instances_ten_20261025_01'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def origin(message):
    text = message['text'].lstrip()
    if text.startswith('<codex_delegation'):
        return 'delegated_assignment'
    if text.startswith('<realtime_delegation'):
        return 'voice_handoff_requires_input_attribution'
    if text.startswith(('Message from ', 'Message Type:')):
        return 'agent_message_wrapper'
    return 'user_role_record'


def adjacent_exchanges(lookup, instance):
    users = [i for i, m in lookup.items() if m['role'] == 'user' and not m['is_setup']]
    exchanges = []; seen = set()
    for signal in instance['signal_indices']:
        pos = users.index(signal); possibilities = []
        if pos:
            possibilities.append((users[pos-1], signal, 'followup'))
        if pos + 1 < len(users):
            possibilities.append((signal, users[pos+1], 'initial_request'))
        if signal == instance.get('initial_user_index') and signal != instance.get('followup_user_index'):
            possibilities.sort(key=lambda x: x[2] != 'initial_request')
        for first, followup, position in possibilities:
            answers = [lookup[i] for i in range(first+1, followup) if lookup[i]['role'] == 'assistant']
            if not answers:
                continue
            key = (first, followup)
            if key not in seen:
                exchanges.append({'initial_prompt': lookup[first], 'assistant_answers': answers,
                                  'followup_prompt': lookup[followup], 'signal_position': position,
                                  'source_signal_index': signal})
                seen.add(key)
            break
    return exchanges


def validate(sample, report):
    folder = RUN / sample['sample']; packet_path = folder / 'packet.json'
    packet = json.loads(packet_path.read_text()); messages = packet['messages']
    lookup = {m['index']: m for m in messages}
    assert digest(packet_path.read_bytes()) == sample['packet_sha256'] == report['packet_sha256'], 'Packet hash changed'
    assert digest(Path(sample['source_conversation']).read_bytes()) == sample['source_sha256'], 'Export source changed'
    expected_pages = list(range(1, sample['read_pages'] + 1))
    coverage = report['coverage']
    assert report['sample'] == sample['sample']
    assert coverage['full_discussion_read']
    assert sorted(coverage['read_pages']) == expected_pages, 'Page coverage gap or duplicate'
    user_indices = [m['index'] for m in messages if m['role'] == 'user' and not m['is_setup']]
    assistant_indices = [m['index'] for m in messages if m['role'] == 'assistant']
    assert sorted(coverage['substantive_user_indices']) == user_indices, 'User coverage gap or duplicate'
    assert sorted(coverage['assistant_indices']) == assistant_indices, 'Assistant coverage gap or duplicate'
    seen = set(); results = []
    for instance in report['instances']:
        cid = instance['local_id']
        assert re.fullmatch(sample['sample'] + r'-\d{3}', cid) and cid not in seen
        seen.add(cid)
        u1 = instance.get('initial_user_index'); u2 = instance.get('followup_user_index')
        answers = instance.get('assistant_answer_indices', [])
        signals = instance['signal_indices']; available = instance['availability_after_index']
        assert signals and all(i in lookup and lookup[i]['role'] == 'user' and not lookup[i]['is_setup'] for i in signals)
        assert available in lookup and lookup[available]['role'] == 'user' and not lookup[available]['is_setup']
        assert available >= max(signals), 'Availability precedes user evidence'
        for u in (u1, u2):
            assert u is None or (u in lookup and lookup[u]['role'] == 'user' and not lookup[u]['is_setup'])
        assert all(i in lookup and lookup[i]['role'] == 'assistant' for i in answers)
        assert len(answers) == len(set(answers))
        if u1 is not None and answers:
            assert u1 < min(answers), 'Answer precedes prompt'
        if u2 is not None and answers:
            assert max(answers) < u2, 'Followup precedes answer'
        if u1 is not None and u2 is not None:
            assert u1 < u2
        context = sorted(set(instance.get('context_indices', [])))
        needed = set(signals + answers + [available] + [u for u in (u1, u2) if u is not None])
        added_core = sorted(needed - set(context))
        context = sorted(set(context) | needed)
        assert all(i in lookup for i in context), 'Invalid context reference: ' + cid
        setup_context = [i for i in context if lookup[i]['is_setup']]
        context = [i for i in context if not lookup[i]['is_setup']]
        assert all(isinstance(instance[k], str) and instance[k].strip() for k in ('lesson', 'future_trigger', 'scope', 'rationale'))
        full_context = [lookup[i] for i in context]
        signal_origins = sorted({origin(lookup[i]) for i in signals})
        exact_exchanges = adjacent_exchanges(lookup, instance)
        results.append(dict(instance, sample=sample['sample'], export_sample=sample['export_sample'],
            thread_id=sample['thread_id'], project=sample['project'], forest_root_id=sample['forest_root_id'],
            packet_sha256=sample['packet_sha256'], signal_origins=signal_origins,
            excluded_automatic_setup_context_indices=setup_context,
            added_core_exchange_context_indices=added_core,
            observation_time_utc=lookup[available]['timestamp_utc'], observation_time_local=lookup[available]['timestamp_local'],
            initial_request_time_utc=lookup[u1]['timestamp_utc'] if u1 is not None else None,
            initial_prompt=lookup[u1] if u1 is not None else None,
            assistant_answers=[lookup[i] for i in answers],
            followup_prompt=lookup[u2] if u2 is not None else None,
            signal_messages=[lookup[i] for i in signals], context_messages=full_context,
            evidence_exchanges=exact_exchanges,
            intervening_user_indices=[i for i in range(u1+1, u2) if lookup[i]['role'] == 'user' and not lookup[i]['is_setup']] if u1 is not None and u2 is not None else [],
            complete_triple=u1 is not None and bool(answers) and u2 is not None))
    return results, {'sample': sample['sample'], 'instances': len(results),
                     'user_messages_covered': len(user_indices), 'assistant_messages_covered': len(assistant_indices),
                     'pages_covered': len(expected_pages), 'report_sha256': digest(json.dumps(report, sort_keys=True).encode()),
                     'packet_sha256': sample['packet_sha256'], 'reference_checks_pass': True}


def render(instances, coverage):
    esc = html.escape; cards = []; case_folder = RUN / 'cases'; case_folder.mkdir(exist_ok=True)
    for item in instances:
        messages = []
        for m in item['context_messages']:
            label = f'M{m["index"]} · {m["role"]} · {m.get("phase") or ""} · {m["timestamp_local"]} · {m["id"]}'
            messages.append('<article><h4>' + esc(label) + '</h4><pre>' + esc(m['text']) + '</pre></article>')
        summary = esc(item['observation_time_local'] + ' · ' + item['local_id'] + ' · ' + item['lesson'])
        extra = '<p><b>Future trigger:</b> ' + esc(item['future_trigger']) + '</p><p><b>Scope:</b> ' + esc(item['scope']) + '</p><p><b>Evidence:</b> ' + esc(', '.join(item['kind'])) + ' · ' + esc(', '.join(item['signal_origins'])) + '</p>'
        case_path = case_folder / (item['local_id'] + '.html')
        case_page = '<!doctype html><meta charset="utf-8"><title>' + esc(item['local_id']) + '</title><style>body{font:16px system-ui;max-width:1100px;margin:30px auto;padding:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f7f9;padding:14px}h4{font-size:13px}</style><p><a href="../index.html#' + esc(item['local_id'], quote=True) + '">Back to timeline</a></p><h1>' + esc(item['local_id']) + '</h1><p>' + esc(item['lesson']) + '</p>' + extra
        for number, exchange in enumerate(item['evidence_exchanges'], 1):
            case_page += '<h2>Exact prompt–answer–followup ' + str(number) + '</h2><p>User signal occurs in: ' + esc(exchange['signal_position']) + '.</p>'
            for label, group in [('Initial user prompt', [exchange['initial_prompt']]), ('Actual assistant answer', exchange['assistant_answers']), ('Following user response', [exchange['followup_prompt']])]:
                case_page += '<h3>' + label + '</h3>'
                for m in group:
                    case_page += '<h4>' + esc(str(m['id']) + ' · ' + m['timestamp_local'] + ' · M' + str(m['index'])) + '</h4><pre>' + esc(m['text']) + '</pre>'
        case_page += '<details><summary>All reviewer-selected surrounding context</summary>' + ''.join(messages) + '</details><p>Limits: ' + esc('; '.join(item.get('limitations', []))) + '</p>'
        case_path.write_text(case_page)
        cards.append('<details class="instance" id="' + esc(item['local_id'], quote=True) + '"><summary>' + summary + '</summary>' + extra + '<p>' + esc(item['rationale']) + '</p><p><a href="cases/' + esc(item['local_id'], quote=True) + '.html">Exact original prompt, answer, followup, IDs and dates</a></p></details>')
    status = f'{len(coverage)}/10 chats reviewed; {len(instances)} candidate instances.'
    page = '<!doctype html><meta charset="utf-8"><title>Chronological memory instances</title><style>body{font:16px system-ui;max-width:1150px;margin:35px auto;padding:20px}summary{cursor:pointer;padding:12px}.instance{border-bottom:1px solid #ccc}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f7f9;padding:12px}h4{font-size:13px}p{line-height:1.5}input{width:95%;padding:12px;margin:15px 0}</style><h1>Chronological memory candidates</h1><p>' + status + '</p><p>Ten distinct fork-tree roots; no shared substantive 32-word passages. Candidates preserve original exchanges. Lessons and later-usefulness judgments are proposals, not installed memory or demonstrated causal improvements.</p><p><a href="instances_chronological.json">Complete JSON with full exchanges</a> · <a href="coverage_report.json">Coverage and source checks</a> · <a href="selection.json">Sample and overlap checks</a></p><input id="filter" placeholder="Filter lessons, triggers or original exchanges"><main>' + ''.join(cards) + '</main><script>document.getElementById("filter").addEventListener("input",e=>{const q=e.target.value.toLowerCase();document.querySelectorAll(".instance").forEach(n=>n.hidden=!n.textContent.toLowerCase().includes(q))})</script>'
    (RUN / 'index.html').write_text(page)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--allow-partial', action='store_true'); args = parser.parse_args()
    selection = json.loads((RUN / 'selection.json').read_text())['selection']
    all_instances = []; checked = []; missing = []
    for sample in selection:
        report_path = STUDY / ('instances_' + sample['sample'] + '.json')
        if not report_path.exists():
            missing.append(sample['sample']); continue
        report = json.loads(report_path.read_text())
        instances, result = validate(sample, report)
        result['report_canonical_sha256'] = result.pop('report_sha256')
        result['report_sha256'] = digest(report_path.read_bytes())
        all_instances.extend(instances); checked.append(result)
    assert args.allow_partial or not missing, 'Missing reviewer reports: ' + ', '.join(missing)
    all_instances.sort(key=lambda x: (datetime.fromisoformat(x['observation_time_utc'].replace('Z', '+00:00')), x['sample'], x['local_id']))
    assert len({i['local_id'] for i in all_instances}) == len(all_instances)
    episodes = {}; observations = {}
    for item in all_instances:
        key = (item['sample'], item.get('initial_user_index'), item.get('followup_user_index'))
        if key[1] is None or key[2] is None:
            key = (item['sample'], 'standalone', item['availability_after_index'])
        if key not in episodes:
            episodes[key] = 'E' + str(len(episodes)+1).zfill(3)
        item['episode_id'] = episodes[key]
        obs = (item['sample'], tuple(item['signal_indices']))
        observations.setdefault(obs, []).append(item['local_id'])
    output = {'schema_version': 1, 'status': 'partial' if missing else 'complete',
              'ordering': 'Observation/availability time, not chat creation date. Earlier lessons become eligible only after their actual supporting user evidence.',
              'instances': all_instances}
    (RUN / 'instances_chronological.json').write_text(json.dumps(output, ensure_ascii=False, indent=2))
    coverage = {'status': output['status'], 'reviewed_chats': len(checked), 'expected_chats': 10,
                'instances': len(all_instances), 'complete_triples': sum(i['complete_triple'] for i in all_instances),
                'distinct_contextual_episodes': len(episodes), 'distinct_signal_sets': len(observations),
                'instances_with_exact_adjacent_exchange': sum(bool(i['evidence_exchanges']) for i in all_instances),
                'distinct_memory_locations': len({(i['sample'], i['availability_after_index']) for i in all_instances}),
                'minimum_locations_requested': 50,
                'minimum_location_count_met': len({(i['sample'], i['availability_after_index']) for i in all_instances}) >= 50,
                'missing_reports': missing, 'sample_checks': checked, 'all_available_reference_checks_pass': True,
                'total_substantive_users_covered': sum(c['user_messages_covered'] for c in checked),
                'total_assistants_covered': sum(c['assistant_messages_covered'] for c in checked)}
    (RUN / 'coverage_report.json').write_text(json.dumps(coverage, indent=2))
    render(all_instances, checked)
    print(json.dumps({k: coverage[k] for k in ('status', 'reviewed_chats', 'instances', 'complete_triples', 'missing_reports')}))


if __name__ == '__main__':
    main()
