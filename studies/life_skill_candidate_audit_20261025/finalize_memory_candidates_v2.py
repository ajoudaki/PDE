"""Assemble and verify the authorized thirty-chat extraction, without synthesis."""
from pathlib import Path
from datetime import datetime, timezone
from html.parser import HTMLParser
import ast
import hashlib
import json
import subprocess
import sys
from prepare_memory_instances import text_of

ROOT = Path('/home/amir/Codes/PDE')
STUDY = ROOT / 'studies/life_skill_candidate_audit_20261025'
RUN = ROOT / 'data/generated/life_skill_candidate_audit_20261025/memory_candidates_v2_thirty_20261025_01'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.extend(value for key, value in attrs if key == 'href')


def main():
    subprocess.run([sys.executable, str(STUDY / 'collect_memory_candidates_v2.py'),
                    '--run', str(RUN)], check=True, cwd=ROOT)
    selection_path = RUN / 'selection.json'
    frozen = json.loads(selection_path.read_text())
    selection = frozen['selection']
    coverage = json.loads((RUN / 'coverage_report.json').read_text())
    assert len(selection) == coverage['reviewed_chats'] == 30
    assert coverage['status'] == 'complete' and not coverage['missing_reports']
    assert len({s['forest_root_id'] for s in selection}) == 30
    assert frozen['overlap_with_previous_eleven_roots'] == 0
    assert not coverage['pair_search_performed']
    for sample in selection:
        folder = Path(sample['packet_path']).parent
        packet = json.loads((folder / 'packet.json').read_text())
        manifest = json.loads((folder / 'page_manifest.json').read_text())
        blocks = []
        for message in packet['messages']:
            assert message['text'] == text_of(message['original_payload'])
            blocks.append(f'\n=== M{message["index"]} | {message["role"]} | {message["phase"]} | {message["timestamp_utc"]} ===\n'
                          + ('[Automatic setup, not behavioral evidence; original retained.]'
                             if message['is_setup'] else message['text']) + '\n')
        assert ''.join(Path(p['path']).read_text() for p in manifest) == ''.join(blocks)
    assert coverage['reading_pages_rehashed'] == sum(s['read_pages'] for s in selection) == 453
    assert coverage['full_user_messages_reported_read'] == sum(s['substantive_user_messages'] for s in selection) == 1264
    assert coverage['full_assistant_messages_reported_read'] == sum(s['substantive_assistant_messages'] for s in selection) == 4449
    records = json.loads((RUN / 'interactions_chronological.json').read_text())['interactions']
    times = [datetime.fromisoformat(r['observation_time_utc'].replace('Z', '+00:00')) for r in records]
    assert times == sorted(times)
    assert len(list((RUN / 'cases').glob('*.html'))) == len(records)
    report_snapshot = RUN / 'report_snapshot_final'
    report_snapshot.mkdir(exist_ok=True)
    report_hashes = {}
    for sample in selection:
        source = Path(sample['report_path'])
        paths = [source]
        report = json.loads(source.read_text())
        if report.get('original_report_before_reference_repair'):
            paths.append(Path(report['original_report_before_reference_repair']))
        for original in paths:
            target = report_snapshot / original.name
            if target.exists():
                assert target.read_bytes() == original.read_bytes(), 'Frozen report changed'
            else:
                target.write_bytes(original.read_bytes())
            report_hashes[original.name] = digest(original)
    link_count = 0
    for page in [RUN / 'index.html', *sorted((RUN / 'cases').glob('*.html'))]:
        parser = Links()
        parser.feed(page.read_text())
        for target in parser.links:
            assert (page.parent / target).resolve().is_file(), (page, target)
            link_count += 1
    sources = ['memory_candidate_extraction_v2.md', 'prepare_memory_candidates_v2.py',
               'collect_memory_candidates_v2.py', 'repair_candidate_references_v2.py',
               'prepare_memory_instances.py', 'collect_memory_instances.py',
               'finalize_memory_candidates_v2.py']
    snapshot = RUN / 'source_snapshot_final'
    snapshot.mkdir(exist_ok=True)
    hashes = {}
    for name in sources:
        source = STUDY / name
        if source.suffix == '.py':
            ast.parse(source.read_text(), filename=name)
        target = snapshot / name
        if target.exists():
            assert target.read_bytes() == source.read_bytes(), 'Frozen source changed'
        else:
            target.write_bytes(source.read_bytes())
        hashes[name] = digest(source)
    info_path = RUN / 'run_info.json'
    info = json.loads(info_path.read_text())
    assert info['selection_sha256'] == digest(selection_path)
    result = {'status': 'pass', 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
              'chats': 30, 'candidate_interactions': len(records),
              'distinct_source_locations': coverage['distinct_source_locations'],
              'tentative_lesson_hypotheses': coverage['tentative_lesson_hypotheses'],
              'reading_pages_reassembled': 453, 'local_html_links_checked': link_count,
              'source_reference_checks': True, 'chronological_sort_checked': True,
              'source_sha256': hashes, 'report_sha256': report_hashes,
              'selection_sha256': digest(selection_path),
              'command': f'python {STUDY / "finalize_memory_candidates_v2.py"}',
              'cwd': str(ROOT), 'python_version': sys.version,
              'limits': coverage['limits']}
    (RUN / 'verification_report.json').write_text(json.dumps(result, indent=2) + '\n')
    info.update(status='extraction_complete', completed_at_utc=result['completed_at_utc'],
                final_source_sha256=hashes, final_source_snapshot=str(snapshot),
                final_report_snapshot=str(report_snapshot),
                candidate_interactions=len(records),
                distinct_source_locations=coverage['distinct_source_locations'],
                tentative_lesson_hypotheses=coverage['tentative_lesson_hypotheses'],
                contributors={'fresh_scoped_extractors': 24, 'coordinator_chats':
                              ['C07', 'C10', 'C16', 'C17', 'C19', 'C30']},
                next_stage='Deferred: no clustering, pairing, accepted memory or installation',
                additional_twenty='Canceled before extraction; excluded')
    info_path.write_text(json.dumps(info, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ['source_sha256', 'report_sha256', 'command', 'cwd', 'python_version']}, indent=2))


if __name__ == '__main__':
    main()
