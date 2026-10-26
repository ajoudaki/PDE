"""Freeze ten disjoint conversations for contextual memory-instance review."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import collections
import hashlib
import json
import re

ROOT = Path('/home/amir/Codes/PDE')
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'
EXPORT = BASE / 'export_all_project_20261025_01'
RUN = BASE / 'memory_instances_ten_20261025_01'
CHOSEN = ['T11', 'T20', 'T26', 'T92', 'T109', 'T125', 'T131', 'T151', 'T10', 'T77']


def digest(data):
    return hashlib.sha256(data).hexdigest()


def text_of(payload):
    return '\n'.join(c.get('text', '') for c in payload.get('content', [])
                     if isinstance(c, dict) and c.get('type') in ('text', 'input_text', 'output_text'))


def setup(payload):
    if payload.get('role') != 'user':
        return False
    text = text_of(payload).lstrip()
    return text.startswith(('# AGENTS.md instructions', '<environment_context>',
        '<external_codex_apps_open_page>', '<skill>', '<user_instructions>',
        '<recommended_plugins>', '<codex_internal_context', '<skills_instructions>',
        '<permissions ')) or ('<environment_context>' in text and '<INSTRUCTIONS>' in text)


def main():
    RUN.mkdir(exist_ok=False)
    archive = json.loads((EXPORT / 'archive.json').read_text())
    manifest = json.loads((EXPORT / 'manifest.json').read_text())
    samples = {s['sample_id']: s for s in manifest['samples']}
    earliest = {}
    for sample in manifest['samples']:
        source = json.loads((EXPORT / sample['sample_id'] / 'conversation.json').read_text())
        for message in source['messages']:
            h = message['payload_sha256']
            for ref in message['sources']:
                t = ref.get('timestamp')
                if t and (h not in earliest or t < earliest[h]):
                    earliest[h] = t
    selection = []; payload_sets = {}; text_sets = {}; windows = {}; roots = set()
    for ordinal, sid in enumerate(CHOSEN, 1):
        sample = samples[sid]; tid = sample['thread_id']; root = tid
        while archive['threads'][root].get('parent_thread_id'):
            root = archive['threads'][root]['parent_thread_id']
        assert root not in roots; roots.add(root)
        path = EXPORT / sid / 'conversation.json'
        original = json.loads(path.read_text()); messages = []; user_number = 0
        payload_sets[sid] = set(); text_sets[sid] = set(); windows[sid] = set()
        for index, message in enumerate(original['messages'], 1):
            p = message['payload']; auto = setup(p); text = text_of(p); h = message['payload_sha256']
            payload_sets[sid].add(h)
            if p['role'] == 'user' and not auto:
                user_number += 1
            timestamp = earliest[h]
            messages.append({'index': index, 'id': p.get('id'), 'payload_sha256': h,
                'role': p['role'], 'phase': p.get('phase'), 'timestamp_utc': timestamp,
                'timestamp_local': datetime.fromisoformat(timestamp.replace('Z', '+00:00')).astimezone(ZoneInfo('Europe/Zurich')).isoformat(),
                'is_setup': auto, 'substantive_user_ordinal': user_number if p['role'] == 'user' and not auto else None,
                'text': text, 'original_payload': p, 'sources': message['sources']})
            if not auto:
                normalized = ' '.join(text.split())
                if len(normalized) >= 120:
                    text_sets[sid].add(digest(normalized.encode()))
                words = re.findall(r'\S+', text)
                for j in range(len(words) - 31):
                    windows[sid].add(digest(' '.join(words[j:j+32]).encode()))
        folder = RUN / f'S{ordinal:02d}'; folder.mkdir(); pages = folder / 'read_pages'; pages.mkdir()
        packet = {'sample': f'S{ordinal:02d}', 'export_sample': sid, 'thread_id': tid,
                  'project': sample['project'], 'forest_root_id': root,
                  'source_conversation': str(path), 'source_sha256': digest(path.read_bytes()),
                  'substantive_user_messages': user_number, 'messages': messages,
                  'timestamp_rule': 'Earliest saved occurrence of this exact payload across the frozen project export; original per-source timestamps are retained.'}
        packet_path = folder / 'packet.json'; packet_path.write_text(json.dumps(packet, ensure_ascii=False, indent=2))
        rendered = ''.join(f'\n=== M{m["index"]} | {m["id"]} | {m["role"]} | {m["phase"]} | {m["timestamp_utc"]} | user ordinal {m["substantive_user_ordinal"]} ===\n' +
                           ('[Automatic setup record; not user feedback. Original payload retained in packet.]' if m['is_setup'] else m['text']) + '\n' for m in messages)
        chunks = []; part = []; size = 0
        for char in rendered:
            width = len(char.encode())
            if size + width > 6000:
                chunks.append(''.join(part)); part = []; size = 0
            part.append(char); size += width
        if part:
            chunks.append(''.join(part))
        page_manifest = []
        for page_number, chunk in enumerate(chunks, 1):
            page = pages / f'{page_number:04d}.txt'; page.write_text(chunk)
            page_manifest.append({'page': page_number, 'path': str(page), 'bytes': len(chunk.encode()), 'sha256': digest(chunk.encode())})
        (folder / 'page_manifest.json').write_text(json.dumps(page_manifest, indent=2))
        selection.append({k: packet[k] for k in ('sample', 'export_sample', 'thread_id', 'project', 'forest_root_id', 'source_conversation', 'source_sha256', 'substantive_user_messages')} |
                         {'packet_path': str(packet_path), 'packet_sha256': digest(packet_path.read_bytes()),
                          'messages': len(messages), 'read_pages': len(chunks),
                          'first_event': min(m['timestamp_utc'] for m in messages if not m['is_setup']),
                          'last_event': max(m['timestamp_utc'] for m in messages if not m['is_setup'])})
    overlap = []
    for i, x in enumerate(CHOSEN):
        for y in CHOSEN[i+1:]:
            report = {'a': x, 'b': y, 'shared_payloads': len(payload_sets[x] & payload_sets[y]),
                      'shared_substantive_texts_120_chars': len(text_sets[x] & text_sets[y]),
                      'shared_substantive_32_word_windows': len(windows[x] & windows[y])}
            assert not any(report[k] for k in ('shared_payloads', 'shared_substantive_texts_120_chars', 'shared_substantive_32_word_windows')), report
            overlap.append(report)
    (RUN / 'selection.json').write_text(json.dumps({'scope': 'Ten distinct chats from ten forest roots, selected for temporal spread, excluding the previously reviewed T08 and current audit chats. No candidate quota.',
        'selection': selection, 'pairwise_overlap': overlap, 'forest_roots': len(roots),
        'setup_policy': 'Platform setup/skills/plugin/internal-context wrappers retained in raw inputs but excluded as behavioral evidence.'}, indent=2))
    print(json.dumps({'selected_chats': len(selection), 'forest_roots': len(roots),
                     'shared_substantive_windows': 0, 'samples': selection}, indent=2))


if __name__ == '__main__':
    main()
