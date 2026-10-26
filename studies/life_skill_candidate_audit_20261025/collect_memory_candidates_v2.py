"""Check original references and collect individual interactions, without pairs."""
from pathlib import Path
from datetime import datetime
from collections import Counter
import argparse
import hashlib
import html
import json
import re
from collect_memory_instances import adjacent_exchanges, origin

ROOT = Path('/home/amir/Codes/PDE')
STUDY = ROOT / 'studies/life_skill_candidate_audit_20261025'
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_sample(sample):
    pp = Path(sample['packet_path'])
    report_path = Path(sample['report_path'])
    packet = json.loads(pp.read_text())
    report = json.loads(report_path.read_text())
    assert report['sample'] == sample['sample']
    assert report['packet_sha256'] == sample['packet_sha256'] == digest(pp)
    original_path = Path(sample['source_conversation'])
    assert digest(original_path) == sample['source_sha256']
    messages = packet['messages']
    original = json.loads(original_path.read_text())['messages']
    assert len(messages) == len(original)
    for i, (m, source) in enumerate(zip(messages, original), 1):
        assert m['index'] == i and m['original_payload'] == source['payload']
        assert m['payload_sha256'] == source['payload_sha256']
    lookup = {m['index']: m for m in messages}
    users = [m['index'] for m in messages if m['role'] == 'user' and not m['is_setup']]
    assistants = [m['index'] for m in messages if m['role'] == 'assistant']
    pages = json.loads((pp.parent / 'page_manifest.json').read_text())
    for p in pages:
        path = Path(p['path'])
        assert digest(path) == p['sha256'] and path.stat().st_size == p['bytes'] <= 12000
    coverage = report['coverage']
    assert coverage['full_discussion_read']
    assert sorted(coverage['read_pages']) == list(range(1, len(pages)+1))
    assert sorted(coverage['substantive_user_indices']) == users
    assert sorted(coverage['assistant_indices']) == assistants
    outputs = []
    seen = set()
    for record in report['interactions']:
        cid = record['local_id']
        assert re.fullmatch(sample['sample'] + r'-\d{3}', cid) and cid not in seen
        seen.add(cid)
        signals = record['signal_indices']
        assert signals and all(i in users for i in signals), (cid, 'invalid user signal')
        available = record['availability_after_index']
        assert available in users and available >= max(signals), (cid, 'availability')
        first = record.get('initial_user_index')
        last = record.get('followup_user_index')
        answers = record.get('assistant_answer_indices', [])
        assert first is None or first in users
        assert last is None or last in users
        assert len(answers) == len(set(answers)) and all(i in assistants for i in answers)
        if first is not None and answers:
            assert first < min(answers), (cid, 'answer before request')
        if last is not None and answers:
            assert max(answers) < last, (cid, 'answer after followup')
        if first is not None and last is not None:
            assert first < last, (cid, 'request/followup order')
        before = record.get('context_before_indices', [])
        assert all(i < (first if first is not None else min(signals)) for i in before), (cid, 'hindsight context')
        refs = set(signals + answers + before + record.get('other_context_indices', [])
            + record.get('duplicate_or_revision_indices', []) + record.get('later_update_indices', [])
            + [available] + [i for i in [first, last] if i is not None])
        assert refs.issubset(lookup), (cid, 'unknown original reference')
        assert not any(lookup[i]['is_setup'] for i in signals)
        hypotheses = record['lesson_hypotheses']
        assert hypotheses, (cid, 'no tentative lesson')
        for lesson in hypotheses:
            for field in ['lesson','future_trigger','response_change','persistence_reason','scope','uncertainty']:
                assert isinstance(lesson[field], str) and lesson[field].strip(), (cid, field)
        for field in ['interaction_summary', 'signal_attribution', 'confidence']:
            assert isinstance(record[field], str) and record[field].strip(), (cid, field)
        outputs.append(dict(record, sample=sample['sample'], export_sample=sample['export_sample'],
            thread_id=sample['thread_id'], forest_root_id=sample['forest_root_id'],
            project=sample['project'], observation_time_utc=lookup[available]['timestamp_utc'],
            observation_time_local=lookup[available]['timestamp_local'],
            signal_origins=sorted({origin(lookup[i]) for i in signals}),
            original_messages=[lookup[i] for i in sorted(refs)],
            adjacent_original_exchanges=adjacent_exchanges(lookup, record),
            reference_repairs=[x for x in report.get('reference_repairs', []) if x['record'] in [cid, 'coverage']],
            original_report_before_reference_repair=report.get('original_report_before_reference_repair'),
            extractor_role=report.get('extractor_role', 'scoped_agent'),
            packet_sha256=sample['packet_sha256'], report_sha256=digest(report_path)))
    return outputs, {'sample': sample['sample'], 'interactions': len(outputs),
        'lesson_hypotheses': sum(len(x['lesson_hypotheses']) for x in outputs),
        'original_messages_compared': len(messages), 'pages_rehashed': len(pages),
        'user_messages_reported_read': len(users), 'assistant_messages_reported_read': len(assistants),
        'reference_checks_pass': True, 'reference_metadata_repairs': len(report.get('reference_repairs', [])),
        'original_report_before_reference_repair': report.get('original_report_before_reference_repair'),
        'extractor_role': report.get('extractor_role', 'scoped_agent'),
        'reported_reading_limitations': coverage.get('limitations', []),
        'report_sha256': digest(report_path)}


def render(run, records, coverage):
    esc = html.escape
    cases = run / 'cases'
    cases.mkdir(exist_ok=True)
    cards = []
    for r in records:
        parts = [f'<h1>{esc(r["local_id"])}</h1><p>{esc(r["interaction_summary"])}</p>',
                 '<p>Candidate interaction only; lessons, durability and future usefulness remain unaccepted hypotheses.</p>']
        for label, value in [('Signal attribution', r['signal_attribution']),
                             ('Extractor confidence', r['confidence']),
                             ('Available after', r['observation_time_local']),
                             ('Extractor role', r['extractor_role'])]:
            parts.append('<p><b>' + esc(label) + ':</b> ' + esc(value) + '</p>')
        if r.get('limitations'):
            parts.append('<p><b>Interaction limitations:</b> ' + esc(' '.join(r['limitations'])) + '</p>')
        for lesson in r['lesson_hypotheses']:
            parts.append('<h2>Tentative lesson</h2>')
            for key, value in lesson.items():
                parts.append('<p><b>' + esc(key.replace('_',' ')) + ':</b> ' + esc(value) + '</p>')
        parts.append('<h2>Original referenced messages</h2>')
        for m in r['original_messages']:
            parts.append('<h3>' + esc(f'M{m["index"]} · {m["role"]} · {m["timestamp_local"]} · {m["id"]}') + '</h3><pre>' + esc(m['text']) + '</pre>')
        page = '<!doctype html><meta charset="utf-8"><style>body{font:16px system-ui;max-width:1050px;margin:35px auto;padding:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f7f9;padding:15px}p{line-height:1.5}</style><p><a href="../index.html">Candidate list</a></p>' + ''.join(parts)
        (cases / (r['local_id'] + '.html')).write_text(page)
        lessons = '; '.join(x['lesson'] for x in r['lesson_hypotheses'])
        cards.append('<details><summary>' + esc(r['observation_time_local'][:10] + ' · ' + r['local_id'] + ' · ' + lessons) + '</summary><p>' + esc(r['interaction_summary']) + '</p><p><a href="cases/' + esc(r['local_id']) + '.html">Original context, request, answer, feedback and tentative lessons</a></p></details>')
    page = '<!doctype html><meta charset="utf-8"><title>Individual memory candidates, revised extraction</title><style>body{font:16px system-ui;max-width:1100px;margin:35px auto;padding:20px}summary{cursor:pointer;padding:12px}details{border-bottom:1px solid #ddd}p{line-height:1.5}input{width:95%;padding:12px}</style><h1>Individual candidate interactions</h1><p>' + esc(f'{coverage["reviewed_chats"]}/{coverage["expected_chats"]} chats completed; {len(records)} candidate interactions. No pairing, clustering or memory installation.') + '</p><p><a href="interactions_chronological.json">Full JSON</a> · <a href="coverage_report.json">Coverage and reference checks</a> · <a href="selection.json">Frozen sample</a></p><input id="q" placeholder="Search candidate interactions"><main>' + ''.join(cards) + '</main><script>document.getElementById("q").oninput=e=>document.querySelectorAll("details").forEach(x=>x.hidden=!x.textContent.toLowerCase().includes(e.target.value.toLowerCase()))</script>'
    (run / 'index.html').write_text(page)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--allow-partial', action='store_true')
    args = parser.parse_args()
    run = args.run.resolve()
    assert run.is_relative_to(BASE)
    selection = json.loads((run / 'selection.json').read_text())['selection']
    records = []
    checks = []
    missing = []
    for sample in selection:
        if not Path(sample['report_path']).exists():
            missing.append(sample['sample']); continue
        output, check = check_sample(sample)
        records.extend(output); checks.append(check)
    assert args.allow_partial or not missing, missing
    records.sort(key=lambda x: (datetime.fromisoformat(x['observation_time_utc'].replace('Z','+00:00')), x['sample'], x['local_id']))
    assert len({x['local_id'] for x in records}) == len(records)
    locations = {(x['sample'], x['availability_after_index']) for x in records}
    coverage = {'status': 'partial' if missing else 'complete', 'expected_chats': len(selection),
        'reviewed_chats': len(checks), 'missing_reports': missing,
        'candidate_interactions': len(records), 'distinct_source_locations': len(locations),
        'tentative_lesson_hypotheses': sum(len(x['lesson_hypotheses']) for x in records),
        'full_user_messages_reported_read': sum(x['user_messages_reported_read'] for x in checks),
        'full_assistant_messages_reported_read': sum(x['assistant_messages_reported_read'] for x in checks),
        'reading_pages_rehashed': sum(x['pages_rehashed'] for x in checks),
        'sample_checks': checks, 'pair_search_performed': False,
        'limits': 'Source/reference/coverage checks do not prove comprehension, durability, scientific correctness or causal benefit. Uncertain individual interactions are intentionally retained.'}
    (run / 'interactions_chronological.json').write_text(json.dumps({'status': coverage['status'],
        'interactions': records}, ensure_ascii=False, indent=2))
    capsules = [{k: v for k, v in r.items() if k not in
                 ['original_messages', 'adjacent_original_exchanges']}
                for r in records]
    (run / 'candidate_capsules.json').write_text(json.dumps({'status': coverage['status'],
        'interactions': capsules}, ensure_ascii=False, indent=2))
    (run / 'coverage_report.json').write_text(json.dumps(coverage, indent=2))
    render(run, records, coverage)
    print(json.dumps({k: v for k,v in coverage.items() if k != 'sample_checks'}, indent=2))


if __name__ == '__main__':
    main()
