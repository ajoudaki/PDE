"""One-thread test: preserve visible conversation records without shortening.

This is an extraction integrity check, not a replay or a sentiment screen.
Private reasoning and runtime instructions are not part of the visible export.
"""
from pathlib import Path
import json, hashlib, collections
from extract_threads import OUT, records, write_json, text_of

DEST = OUT / 'one_thread_export_01'

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    DEST.mkdir(exist_ok=True)
    sample=next(r for r in json.loads((OUT/'thread_manifest.json').read_text()) if r['sample_id']=='T08')
    sources=json.loads((OUT/'T08/history_manifest.json').read_text())
    if sources['missing']:
        raise RuntimeError('Unresolved history sources')
    raw=[]; unique={}; tool_counts=collections.Counter(); source_manifest=[]
    for spec in sources['sources']:
        path=Path(spec['path']);before=digest(path.read_bytes());count=0
        for line, rec in records(path):
            if spec['end_ordinal_exclusive'] is not None and rec.get('ordinal',-1)>=spec['end_ordinal_exclusive']:
                break
            p=rec.get('payload',{})
            if rec.get('type')=='response_item' and p.get('type') in ('function_call','function_call_output','custom_tool_call','custom_tool_call_output','agent_message'):
                tool_counts[p['type']]+=1
            if rec.get('type')!='response_item' or p.get('type')!='message' or p.get('role') not in ('user','assistant'):
                continue
            blob=canonical(p); h=digest(blob)
            ref={'source_path':str(path),'source_line':line,'ordinal':rec.get('ordinal'),'timestamp':rec.get('timestamp')}
            raw.append({'source':ref,'payload':p,'payload_sha256':h});count+=1
            if h not in unique:
                unique[h]={'payload':p,'payload_sha256':h,'sources':[]}
            unique[h]['sources'].append(ref)
        after=digest(path.read_bytes())
        if before!=after:raise RuntimeError('Source changed during extraction')
        source_manifest.append(dict(spec,sha256=before,file_bytes=path.stat().st_size,message_occurrences=count))
    with (DEST/'message_occurrences.jsonl').open('w') as f:
        for item in raw:f.write(json.dumps(item,ensure_ascii=False)+'\n')
    conversation=sorted(unique.values(),key=lambda x:(min(r.get('timestamp') or '' for r in x['sources']),x['sources'][0]['source_path'],x['sources'][0]['source_line']))
    write_json(DEST/'conversation.json',{'source_sample':'T08','source_thread_id':sample['id'],'project':sample['project'],'scope':'All saved user and visible assistant response_item/message payloads in the explicitly resolved thread history. Identical payloads deduplicated; all occurrences retained separately.','messages':conversation})
    # Compact text view is lossless with respect to each message's visible text.
    parts=[]
    for i,m in enumerate(conversation,1):
        p=m['payload'];parts.append(f'\n=== MESSAGE {i} | {p.get("role")} | {p.get("phase")} | {p.get("id")} ===\n'+text_of(p)+'\n')
    text=''.join(parts);encoded=text.encode('utf-8')
    (DEST/'conversation.txt').write_bytes(encoded)
    pages=DEST/'pages';pages.mkdir(exist_ok=True)
    chunks=[];current=[];size=0
    for ch in text:
        n=len(ch.encode('utf-8'))
        if size+n>4096:
            chunks.append(''.join(current));current=[];size=0
        current.append(ch);size+=n
    if current:chunks.append(''.join(current))
    page_manifest=[]
    for i,ch in enumerate(chunks,1):
        p=pages/f'{i:05d}.txt';b=ch.encode('utf-8');p.write_bytes(b)
        page_manifest.append({'page':i,'path':str(p),'bytes':len(b),'sha256':digest(b)})
    reassembled=b''.join(Path(p['path']).read_bytes() for p in page_manifest)
    assert reassembled==encoded
    # Independent parse-back: every source occurrence must retain the exact
    # payload and text, not just a matching count.
    exported=[json.loads(line) for line in (DEST/'message_occurrences.jsonl').open()]
    assert len(exported)==len(raw)
    assert all(a==b and digest(canonical(b['payload']))==b['payload_sha256'] for a,b in zip(raw,exported))
    restored=json.loads((DEST/'conversation.json').read_text())['messages']
    assert {m['payload_sha256'] for m in restored}==set(unique)
    roles=collections.Counter(m['payload']['role'] for m in restored)
    phases=collections.Counter(m['payload'].get('phase') or 'unspecified' for m in restored if m['payload']['role']=='assistant')
    report={'sample':'T08','source_files':len(source_manifest),'source_occurrences':len(raw),'distinct_message_payloads':len(restored),'roles':dict(roles),'assistant_phases':dict(phases),'conversation_text_bytes':len(encoded),'pages':len(page_manifest),'maximum_page_bytes':max(p['bytes'] for p in page_manifest),'source_payload_equality_pass':True,'page_reassembly_equality_pass':True,'extraction_added_truncation':False,'tool_context_records_remaining_in_original_sources':dict(tool_counts),'limitations':['This proves lossless extraction of the saved visible message records, not that the historical application recorded every original input.','Private reasoning and runtime instructions are outside this visible conversation export.','Original tool results can already contain historical truncation; this test does not restore missing original material.','No Luna rescreening or replay was performed.']}
    write_json(DEST/'source_manifest.json',source_manifest);write_json(DEST/'page_manifest.json',page_manifest);write_json(DEST/'integrity_report.json',report)
    print(json.dumps(report))

if __name__=='__main__':main()
