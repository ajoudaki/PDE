"""Export the original ten chats or the frozen whole-project inventory.

No model calls. Preserve every source occurrence, exact message payloads,
explicit inherited cutoffs, UTF-8 pages, and a shared-payload fork forest.
"""
from pathlib import Path
from datetime import datetime
import argparse
import collections
import hashlib
import html
import json
import subprocess

from export_long_chats import BASE, Exporter, canonical, sha, write


class SnapshotExporter(Exporter):
    """Parse captured bytes while a live chat may append new records."""
    def parse(self, path):
        path = str(path)
        if path in self.cache:
            return self.cache[path]
        p = Path(path); captured = p.read_bytes()
        raw = subprocess.run(['zstd', '-dc'], input=captured, capture_output=True,
                             check=True).stdout if path.endswith('.zst') else captured
        meta = None; messages = []; types = collections.Counter()
        for line_no, line in enumerate(raw.splitlines(), 1):
            if not line.strip():
                continue
            r = json.loads(line); q = r.get('payload', {}); typ = r.get('type'); types[typ] += 1
            if typ == 'session_meta' and meta is None:
                meta = q
            if typ == 'response_item' and q.get('type') == 'message' and q.get('role') in ('user', 'assistant'):
                if q.get('role') == 'assistant' and (q.get('channel') not in (None, 'final', 'commentary') or q.get('phase') in ('analysis', 'reasoning')):
                    types['excluded_nonvisible_assistant_message'] += 1
                    continue
                h = sha(canonical(q)); self.blobs.setdefault(h, q)
                messages.append({'message_ref': h, 'ordinal': r.get('ordinal'),
                                 'line': line_no, 'timestamp': r.get('timestamp')})
        if meta is None:
            raise RuntimeError('Missing source metadata')
        with p.open('rb') as stream:
            if stream.read(len(captured)) != captured:
                raise RuntimeError('Captured source prefix changed')
        self.cache[path] = {'path': path, 'meta': meta, 'messages': messages,
                            'sha256': sha(captured), 'snapshot_bytes': len(captured),
                            'appended_during_read': p.stat().st_size > len(captured),
                            'record_type_counts': dict(types)}
        return self.cache[path]


def visible_text(payload):
    return '\n'.join(c.get('text', '') for c in payload.get('content', [])
                     if isinstance(c, dict) and c.get('type') in
                     ('input_text', 'output_text', 'text'))


def is_setup(payload):
    t = visible_text(payload).lstrip()
    return t.startswith(('# AGENTS.md instructions', '<environment_context>',
                         '<external_codex_apps_open_page>')) or (
        '<environment_context>' in t and '<INSTRUCTIONS>' in t)


def source_plan(exp, seed_paths):
    sources = {}; active = set()

    def visit(path, cutoff=None):
        if path in active:
            raise RuntimeError('History cycle')
        if path in sources:
            prior = sources[path]
            if prior is None or (cutoff is not None and prior >= cutoff):
                return
        active.add(path)
        data = exp.parse(path)
        base = data['meta'].get('history_base')
        if base:
            bound = base.get('end_ordinal_exclusive')
            if not isinstance(bound, int):
                raise RuntimeError('Missing inherited ordinal cutoff')
            visit(exp.base_path(base['thread_id'], path),
                  bound if cutoff is None else min(bound, cutoff))
        sources[path] = cutoff
        active.remove(path)

    for path in sorted(seed_paths):
        visit(path)
    return sources


def make_pages(text, folder):
    folder.mkdir()
    chunks = []; part = []; size = 0
    for char in text:
        width = len(char.encode('utf-8'))
        if size + width > 4096:
            chunks.append(''.join(part)); part = []; size = 0
        part.append(char); size += width
    if part:
        chunks.append(''.join(part))
    pages = []
    for number, chunk in enumerate(chunks, 1):
        path = folder / f'{number:05d}.txt'; data = chunk.encode('utf-8')
        path.write_bytes(data)
        pages.append({'page': number, 'path': str(path), 'bytes': len(data),
                      'sha256': sha(data)})
    return pages


def reread_snapshot(spec):
    path = Path(spec['path'])
    with path.open('rb') as stream:
        captured = stream.read(spec['snapshot_bytes'])
    if len(captured) != spec['snapshot_bytes'] or sha(captured) != spec['sha256']:
        raise RuntimeError('Source snapshot changed')
    if str(path).endswith('.zst'):
        raw = subprocess.run(['zstd', '-dc'], input=captured,
                             capture_output=True, check=True).stdout
    else:
        raw = captured
    meta = None; messages = []; record_counts = collections.Counter()
    for number, line in enumerate(raw.splitlines(), 1):
        if not line.strip():
            continue
        rec = json.loads(line); p = rec.get('payload', {}); record_counts[rec.get('type')] += 1
        if rec.get('type') == 'session_meta' and meta is None:
            meta = p
        if rec.get('type') == 'response_item' and p.get('type') == 'message' and p.get('role') in ('user', 'assistant'):
            if p.get('role') == 'assistant' and (p.get('channel') not in (None, 'final', 'commentary') or p.get('phase') in ('analysis', 'reasoning')):
                record_counts['excluded_nonvisible_assistant_message'] += 1
                continue
            messages.append({'source': {'source_path': str(path),
                            'source_line': number, 'ordinal': rec.get('ordinal'),
                            'timestamp': rec.get('timestamp')},
                             'payload': p, 'payload_sha256': sha(canonical(p))})
    if meta is None:
        raise RuntimeError('Missing session metadata on source recheck')
    spec['record_type_counts'] = dict(record_counts)
    return meta, messages


def attach_application_provenance(dest):
    """Check exact application-item mapping and label the exceptional source."""
    manifest = json.loads((dest / 'manifest.json').read_text())
    recovered = [s for s in manifest['samples'] if s.get('recovered_from_application')]
    if not recovered:
        return None
    app_path = BASE / 'app_recovery_20261025/application_snapshot.json'
    app = json.loads(app_path.read_text())
    assert not app['page']['hasMore'] and app['page']['nextCursor'] is None
    truncation_flags = []
    def flagcheck(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if 'truncat' in k.lower() and v:
                    truncation_flags.append(k)
                if isinstance(v, (dict, list)):
                    flagcheck(v)
        elif isinstance(obj, list):
            for x in obj:
                flagcheck(x)
    flagcheck(app); assert not truncation_flags
    sample = next(s for s in recovered if s['thread_id'] == app['thread']['id'])
    assert len(recovered) == 1
    folder = dest / sample['sample_id']
    source = Path(sample['seed_paths'][0])
    rows = [json.loads(s) for s in source.read_text().splitlines()]
    expected_items = []; expected_payloads = []; expected_times = []
    from datetime import timezone
    for turn in reversed(app['turns']):
        for item in turn['items']:
            assert item['type'] in ('userMessage', 'agentMessage')
            expected_items.append(item)
            expected_times.append(datetime.fromtimestamp(turn['startedAt'], timezone.utc).isoformat())
            if item['type'] == 'userMessage':
                expected_payloads.append({'type': 'message', 'id': item['id'], 'role': 'user', 'content': item['content']})
            else:
                expected_payloads.append({'type': 'message', 'id': item['id'], 'role': 'assistant', 'phase': item.get('phase'), 'content': [{'type': 'output_text', 'text': item['text']}]})
    records = [r for r in rows if r.get('type') == 'response_item']
    assert [r['original_application_item'] for r in records] == expected_items
    assert [r['payload'] for r in records] == expected_payloads
    assert [r['timestamp'] for r in records] == expected_times
    conversation = json.loads((folder / 'conversation.json').read_text())
    assert [m['payload'] for m in conversation['messages']] == expected_payloads
    (folder / 'application_snapshot.json').write_bytes(app_path.read_bytes())
    provenance = {'source_type': 'complete_application_visible_history',
                  'application_snapshot_path': str(folder / 'application_snapshot.json'),
                  'application_snapshot_sha256': sha(app_path.read_bytes()),
                  'normalized_source_path': str(source), 'normalized_source_sha256': sha(source.read_bytes()),
                  'turns': len(app['turns']), 'user_messages': sum(p['role'] == 'user' for p in expected_payloads),
                  'assistant_messages': sum(p['role'] == 'assistant' for p in expected_payloads),
                  'pagination_complete': True, 'truncation_flags': [], 'exact_application_item_mapping_pass': True,
                  'timestamp_provenance': 'application_turn_started_at; exact original per-message timestamps unavailable',
                  'fork_parent_metadata': 'unavailable from unreadable native header',
                  'native_archive_read': False}
    write(folder / 'application_recovery_provenance.json', provenance)
    conversation['source_provenance'] = provenance; write(folder / 'conversation.json', conversation)
    archive = json.loads((dest / 'archive.json').read_text())
    archive['threads'][sample['thread_id']]['source_provenance'] = provenance
    write(dest / 'archive.json', archive)
    tree = {'roots': archive['roots'], 'threads': {tid: {k: v for k, v in n.items() if k != 'message_refs'} for tid, n in archive['threads'].items()}}
    write(dest / 'tree.json', tree)
    write(dest / 'application_recovery_provenance.json', provenance)
    page_path = dest / 'index.html'
    page = page_path.read_text()
    note = '<p id="application-recovery-note">One chat was recovered through complete application-visible history. Its exact original message timestamps and fork-parent metadata are unavailable. <a href="application_recovery_provenance.json">Recovery source notes</a>.</p>'
    if 'id="application-recovery-note"' not in page:
        page += note
    marker = ' <small>(application recovery; parent unavailable)</small>'
    anchor = f'<a href="{sample["sample_id"]}/conversation.txt">'
    if marker not in page:
        start = page.index(anchor); end = page.index('</a>', start) + 4
        page = page[:end] + marker + page[end:]
    page_path.write_text(page)
    return provenance


def verify(dest):
    manifest = json.loads((dest / 'manifest.json').read_text())
    snapshots = {s['path']: s for s in manifest['source_snapshots']}
    originals = {p: reread_snapshot(s) for p, s in snapshots.items()}
    write(dest / 'manifest.json', manifest)
    physical = collections.defaultdict(list)
    from export_long_chats import UUID
    for path in snapshots:
        physical[UUID.findall(Path(path).name)[-1]].append(path)
    branches = []
    for sample in manifest['samples']:
        folder = dest / sample['sample_id']; closure = {}

        def follow(path, bound=None, active=()):
            if path in active:
                raise RuntimeError('History cycle during independent recheck')
            prior = closure.get(path, 'absent')
            if prior != 'absent' and (prior is None or (bound is not None and prior >= bound)):
                return
            base = originals[path][0].get('history_base')
            if base:
                matches = physical[base['thread_id']]
                same = [p for p in matches if Path(p).parts[2] == Path(path).parts[2]]
                matches = same or matches
                if len(matches) != 1 or not isinstance(base.get('end_ordinal_exclusive'), int):
                    raise RuntimeError('Cannot independently resolve inherited history')
                inherited = base['end_ordinal_exclusive']
                follow(matches[0], inherited if bound is None else min(bound, inherited), active + (path,))
            closure[path] = bound

        for path in sorted(sample['seed_paths']):
            follow(path)
        recorded = json.loads((folder / 'source_manifest.json').read_text())
        assert closure == {s['path']: s['end_ordinal_exclusive'] for s in recorded}
        expected = []
        for path, bound in closure.items():
            if originals[path][0].get('id') != sample['thread_id']:
                assert bound is not None, 'Unbounded ancestor source'
            for message in originals[path][1]:
                ordinal = message['source']['ordinal']
                if bound is not None:
                    assert isinstance(ordinal, int)
                    if ordinal >= bound:
                        continue
                expected.append(message)
        expected.sort(key=lambda m: datetime.fromisoformat(m['source']['timestamp'].replace('Z', '+00:00')))
        restored = json.loads((folder / 'conversation.json').read_text())['messages']
        occurrences = [json.loads(s) for s in (folder / 'message_occurrences.jsonl').read_text().splitlines()]
        assert occurrences == expected
        assert restored == [{'payload': m['payload'], 'payload_sha256': m['payload_sha256'],
                             'sources': [m['source']]} for m in expected]
        text = ''.join(f'\n=== MESSAGE {i} | {m["payload"].get("role")} | {m["payload"].get("phase")} | {m["payload"].get("id")} ===\n' + visible_text(m['payload']) + '\n'
                       for i, m in enumerate(expected, 1)).encode('utf-8')
        assert (folder / 'conversation.txt').read_bytes() == text
        page_manifest = json.loads((folder / 'page_manifest.json').read_text())
        chunks = []
        for page in page_manifest:
            data = Path(page['path']).read_bytes(); data.decode('utf-8')
            assert len(data) == page['bytes'] <= 4096 and sha(data) == page['sha256']
            chunks.append(data)
        assert b''.join(chunks) == text
        branches.append({'sample': sample['sample_id'], 'messages': len(expected),
                         'source_files': len(closure), 'pages': len(chunks)})
    archive = json.loads((dest / 'archive.json').read_text())
    tree = json.loads((dest / 'tree.json').read_text())
    assert all(sha(canonical(p)) == h for h, p in archive['messages'].items())
    referenced = set()
    for sample in manifest['samples']:
        messages = json.loads((dest / sample['sample_id'] / 'conversation.json').read_text())['messages']
        refs = [m['payload_sha256'] for m in messages]
        assert archive['threads'][sample['thread_id']]['message_refs'] == refs
        referenced.update(refs)
    assert referenced == set(archive['messages'])
    assert tree == {'roots': archive['roots'], 'threads': {
        tid: {k: v for k, v in n.items() if k != 'message_refs'}
        for tid, n in archive['threads'].items()}}
    for meta, _ in originals.values():
        parent = meta.get('forked_from_id'); tid = meta.get('id')
        if parent and parent != tid:
            node = archive['threads'][tid]
            assert node['parent_thread_id'] == parent
            assert node['fork_ordinal_exclusive'] == meta.get('forked_from_ordinal_exclusive')
    reached = set(); active_nodes = set()
    def walk(tid):
        assert tid not in active_nodes and tid not in reached
        active_nodes.add(tid)
        for child in archive['threads'][tid]['children']:
            assert archive['threads'][child]['parent_thread_id'] == tid
            walk(child)
        active_nodes.remove(tid); reached.add(tid)
    for root in archive['roots']:
        assert archive['threads'][root]['parent_thread_id'] is None
        walk(root)
    assert reached == set(archive['threads'])
    report = {'passed': True, 'branches': branches, 'source_snapshots_rehashed': len(originals),
              'source_closure_rebuilt': True, 'source_payload_and_order_equality': True,
              'page_hashes_and_reassembly': True, 'combined_archive_and_tree_pass': True,
              'excluded_nonvisible_assistant_message_records': sum(s.get('record_type_counts', {}).get('excluded_nonvisible_assistant_message', 0) for s in snapshots.values()),
              'transcript_text_returned_to_model': False}
    write(dest / 'independent_verification.json', report)
    return report


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--run-name', default='export_original_ten_20261025_01')
    parser.add_argument('--extra-chats', type=int, default=0)
    parser.add_argument('--all-project', action='store_true')
    args = parser.parse_args()
    if Path(args.run_name).name != args.run_name:
        raise RuntimeError('Run name must be a directory name')
    dest = BASE / args.run_name
    dest.mkdir(exist_ok=False)
    frozen = BASE / 'run_01/thread_manifest.json'
    samples = json.loads(frozen.read_text())
    assert len(samples) == 10 and len({r['id'] for r in samples}) == 10
    exp = SnapshotExporter(); all_pages = []; results = []; used = set(); pool = {}; nodes = {}
    if args.extra_chats < 0:
        raise RuntimeError('Extra chat count must be nonnegative')
    selected_ids = {r['id'] for r in samples}
    if args.all_project:
        inventory = json.loads((BASE / 'project_inventory_20261025.json').read_text())
        inventory_ids = {r['id'] for r in inventory['selected']}
        recovery = BASE / 'app_recovery_20261025'
        protected_id = '01a000cd-26e1-7c72-93a8-3e521246f243'
        for row in sorted(exp.metadata.values(), key=lambda r: (r['account'], r['created_at'], r['id'])):
            if row['id'] not in inventory_ids or row['id'] in selected_ids:
                continue
            paths = sorted(exp.by_logical.get(row['id'], []))
            if row['id'] == protected_id:
                paths = [str(recovery / ('rollout-application-' + protected_id + '.jsonl'))]
            if not paths:
                raise RuntimeError('Selected project chat has no source path')
            samples.append(dict(row, sample_id=f'T{len(samples)+1:02d}', paths=paths,
                                recovered_from_application=row['id'] == protected_id))
            selected_ids.add(row['id'])
        if selected_ids != inventory_ids:
            raise RuntimeError('Whole-project selection does not match the frozen inventory')
    extra = 0
    candidates = sorted((r for r in exp.metadata.values() if r['account'] == 'amir'
                         and r['cwd'].endswith('/PDE') and r['thread_source'] in ('user', None)
                         and r['id'] not in selected_ids), key=lambda r: r['tokens_used'] or 0, reverse=True)
    for candidate in candidates:
        if extra == args.extra_chats:
            break
        plan = exp.plan(candidate['id'])
        if plan['user_prompts'] < 5:
            continue
        paths = sorted(p for p in exp.by_logical[candidate['id']]
                       if exp.parse(p)['meta'].get('id') == candidate['id'])
        if not paths:
            raise RuntimeError('Additional chat lacks frozen seed paths')
        samples.append(dict(candidate, sample_id=f'T{len(samples)+1:02d}', paths=paths))
        selected_ids.add(candidate['id']); extra += 1
    if extra != args.extra_chats:
        raise RuntimeError('Not enough eligible additional chats')
    assert len(selected_ids) == len(samples)
    for sample in samples:
        sid = sample['sample_id']; tid = sample['id']; folder = dest / sid; folder.mkdir()
        closure = source_plan(exp, sample['paths']); occurrences = []; sources = []
        for path, bound in closure.items():
            data = exp.cache[path]; used.add(path)
            sources.append({'path': path, 'end_ordinal_exclusive': bound,
                            'sha256': data['sha256'], 'snapshot_bytes': data['snapshot_bytes']})
            meta = data['meta']; logical = meta['id']; parent = meta.get('forked_from_id')
            n = nodes.setdefault(logical, {'thread_id': logical, 'parent_thread_id': None,
                                         'fork_ordinal_exclusive': None, 'children': []})
            if parent and parent != logical:
                if n['parent_thread_id'] not in (None, parent):
                    raise RuntimeError('Conflicting fork parents')
                if n['parent_thread_id'] is not None and n['fork_ordinal_exclusive'] != meta.get('forked_from_ordinal_exclusive'):
                    raise RuntimeError('Conflicting fork ordinals')
                n.update(parent_thread_id=parent, fork_ordinal_exclusive=meta.get('forked_from_ordinal_exclusive'))
                nodes.setdefault(parent, {'thread_id': parent, 'parent_thread_id': None,
                                         'fork_ordinal_exclusive': None, 'children': []})
            for m in data['messages']:
                if bound is not None:
                    if not isinstance(m['ordinal'], int):
                        raise RuntimeError('Unnumbered inherited visible message')
                    if m['ordinal'] >= bound:
                        continue
                payload = exp.blobs[m['message_ref']]
                occurrences.append({'source': {'source_path': path, 'source_line': m['line'],
                                              'ordinal': m['ordinal'], 'timestamp': m['timestamp']},
                                    'payload': payload, 'payload_sha256': m['message_ref']})
        occurrences.sort(key=lambda m: datetime.fromisoformat(m['source']['timestamp'].replace('Z', '+00:00')))
        messages = [{'payload': m['payload'], 'payload_sha256': m['payload_sha256'],
                     'sources': [m['source']]} for m in occurrences]
        write(folder / 'conversation.json', {'source_sample': sid, 'source_thread_id': tid,
              'project': sample['project'], 'scope': 'Every saved visible message occurrence in the explicitly resolved history; no occurrence deduplication.', 'messages': messages})
        with (folder / 'message_occurrences.jsonl').open('w') as stream:
            for m in occurrences:
                stream.write(json.dumps(m, ensure_ascii=False) + '\n')
        text = ''.join(f'\n=== MESSAGE {i} | {m["payload"].get("role")} | {m["payload"].get("phase")} | {m["payload"].get("id")} ===\n' + visible_text(m['payload']) + '\n'
                       for i, m in enumerate(occurrences, 1))
        (folder / 'conversation.txt').write_text(text)
        pages = make_pages(text, folder / 'pages')
        write(folder / 'page_manifest.json', pages); write(folder / 'source_manifest.json', sources)
        all_pages.extend(dict(p, sample=sid) for p in pages)
        roles = collections.Counter(m['payload']['role'] for m in occurrences)
        phases = collections.Counter(m['payload'].get('phase') or 'unspecified' for m in occurrences if m['payload']['role'] == 'assistant')
        result = {'sample': sid, 'project': sample['project'], 'visible_messages': len(messages),
                  'archived': bool(sample.get('archived')),
                  'recovered_from_application': sample.get('recovered_from_application', False),
                  'user_messages_excluding_setup': sum(m['payload']['role'] == 'user' and not is_setup(m['payload']) for m in occurrences),
                  'user_side_records': roles['user'], 'assistant_phases': dict(phases),
                  'pages': len(pages), 'text_bytes': len(text.encode('utf-8')), 'source_files': len(sources)}
        if sid == 'T08':
            old = json.loads((BASE / 'run_01/one_thread_export_01/conversation.json').read_text())['messages']
            assert [m['payload'] for m in messages] == [m['payload'] for m in old]
            assert len(messages) == 943
            result['matches_previous_943_payloads_in_order'] = True
        write(folder / 'integrity_report.json', result); results.append(result)
        n = nodes[tid]; n.update(sample=sid, project=sample['project'], title=sample['title'],
                                message_refs=[m['payload_sha256'] for m in occurrences])
        for m in occurrences:
            pool.setdefault(m['payload_sha256'], m['payload'])
        print(json.dumps(result), flush=True)
    for tid, node in nodes.items():
        parent = node['parent_thread_id']
        if parent:
            nodes[parent]['children'].append(tid)
    roots = [tid for tid, n in nodes.items() if not n['parent_thread_id']]
    active = set(); seen = set()
    def check(tid):
        if tid in active:
            raise RuntimeError('Fork tree cycle')
        active.add(tid)
        for child in nodes[tid]['children']:
            check(child)
        active.remove(tid); seen.add(tid)
    for root in roots:
        check(root)
    assert seen == set(nodes)
    snapshots = [{k: exp.cache[p][k] for k in ('path', 'sha256', 'snapshot_bytes')} for p in sorted(used)]
    manifest = {'frozen_selection_sha256': sha(frozen.read_bytes()),
                'samples': [{'sample_id': r['sample_id'], 'thread_id': r['id'], 'project': r['project'], 'seed_paths': r['paths'], 'recovered_from_application': r.get('recovered_from_application', False)} for r in samples],
                'source_snapshots': snapshots}
    write(dest / 'manifest.json', manifest); write(dest / 'page_manifest.json', all_pages)
    write(dest / 'archive.json', {'roots': roots, 'threads': nodes, 'messages': pool})
    write(dest / 'tree.json', {'roots': roots, 'threads': {tid: {k: v for k, v in n.items() if k != 'message_refs'} for tid, n in nodes.items()}})
    def render(tid):
        n = nodes[tid]; sid = n.get('sample'); label = html.escape(' '.join(n.get('title', 'Shared historical parent').split())[:160])
        link = f'<a href="{sid}/conversation.txt">{sid}: {label}</a>' if sid else label
        return '<li>' + link + '<ul>' + ''.join(render(c) for c in n['children']) + '</ul></li>'
    rows = ''.join(f'<tr><td><a href="{r["sample"]}/conversation.json">{r["sample"]}</a></td><td>{r["project"]}</td><td>{r["user_messages_excluding_setup"]}</td><td>{r["visible_messages"]}</td><td>{r["pages"]}</td></tr>' for r in results)
    page = '<!doctype html><meta charset="utf-8"><title>Saved chats</title><style>body{font:16px system-ui;max-width:1100px;margin:40px auto;padding:20px}td,th{padding:8px;text-align:left}li{margin:10px}</style><h1>' + str(len(samples)) + ' distinct saved chats</h1><p>The original tested chat and ' + str(len(samples)-1) + ' additional chats, with both sides preserved. Shared history is linked below.</p><p><a href="archive.json">Combined JSON archive</a> · <a href="independent_verification.json">Source and page verification</a></p><table><tr><th>Chat</th><th>Project</th><th>User messages</th><th>Visible records</th><th>Pages</th></tr>' + rows + '</table><h2>Fork history</h2><ul>' + ''.join(render(t) for t in roots) + '</ul><p>Saved visible message payloads only. Original recording omissions cannot be recovered; tools, private reasoning, and separate subagent chats are outside this export.</p>'
    (dest / 'index.html').write_text(page)
    application_provenance = attach_application_provenance(dest)
    verified = verify(dest)
    report = {'chats': len(results), 'additional_chats': len(results)-1, 'distinct_thread_ids': len(selected_ids), 'visible_message_references': sum(r['visible_messages'] for r in results),
              'unique_payloads_across_branches': len(pool), 'pages': len(all_pages),
              'source_recheck_pass': verified['passed'], 'page_reassembly_pass': True,
              'application_recovered_chats': int(application_provenance is not None),
              'command_tool_transfer_pending': True, 'transcript_text_returned_to_model_by_export': False,
              'results': results, 'limitations': ['Preserves saved visible message payloads; cannot restore omissions in original recording.', 'Tool records, private reasoning, and separate subagent chats are excluded.', 'Shared history occurs in several expanded branches; the combined archive stores each payload once.']}
    write(dest / 'integrity_report.json', report)
    print(json.dumps({'directory': str(dest), 'chats': report['chats'], 'messages': report['visible_message_references'], 'pages': report['pages'], 'source_recheck_pass': True}), flush=True)


if __name__ == '__main__':
    main()
