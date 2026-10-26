"""Re-read source snapshots independently and check the whole exported forest."""
from pathlib import Path
import json, hashlib, subprocess, collections, argparse

def blob_hash(obj):
    b=json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
    return hashlib.sha256(b).hexdigest()

def main():
    parser=argparse.ArgumentParser();parser.add_argument('directory',type=Path);args=parser.parse_args();dest=args.directory
    archive=json.loads((dest/'archive.json').read_text());expected={};metas={};source_count=0
    for spec in archive['source_snapshots']:
        p=Path(spec['path']);size=spec['snapshot_bytes']
        with p.open('rb') as stream:data=stream.read(size)
        assert len(data)==size and hashlib.sha256(data).hexdigest()==spec['sha256'],'Source snapshot hash mismatch'
        if str(p).endswith('.zst'):
            result=subprocess.run(['zstd','-dc',str(p)],capture_output=True)
            assert result.returncode==0,'Decompression failed'
            raw=result.stdout
        else:raw=data
        msgs=[]
        for number,line in enumerate(raw.splitlines(),1):
            if not line.strip():continue
            rec=json.loads(line);payload=rec.get('payload',{})
            if rec.get('type')=='session_meta':metas[str(p)]=payload
            if rec.get('type')!='response_item' or payload.get('type')!='message' or payload.get('role') not in ('user','assistant'):continue
            msgs.append({'message_ref':blob_hash(payload),'ordinal':rec.get('ordinal'),'line':number,'timestamp':rec.get('timestamp'),'source_path':str(p)})
        expected[str(p)]=msgs;source_count+=1
    all_occurrences=collections.defaultdict(list)
    for line in (dest/'source_occurrences.jsonl').open():
        o=json.loads(line);tid=o.pop('thread_id');all_occurrences[tid].append(o)
    unique_used=set();cutoff_sources=0;branch_checks=0
    for tid in archive['selected_thread_ids']:
        node=archive['threads'][tid];wanted=[]
        for source in node['sources']:
            path=source['path'];cut=source['end_ordinal_exclusive'];cutoff_sources+=cut is not None
            if cut is not None:assert isinstance(cut,int)
            if metas[path].get('id')!=tid:assert cut is not None,'Unbounded inherited parent source'
            for m in expected[path]:
                if cut is not None:
                    assert isinstance(m['ordinal'],int),'Unnumbered inherited message'
                    if m['ordinal']>=cut:continue
                wanted.append(m)
        assert all(m['timestamp'] for m in wanted)
        wanted.sort(key=lambda m:m['timestamp'])
        assert wanted==all_occurrences[tid],'Source occurrence mismatch'
        refs=list(dict.fromkeys(m['message_ref'] for m in wanted))
        assert refs==node['message_refs'],'Branch chronology or payload references differ'
        unique_used.update(refs);branch_checks+=1
    assert unique_used==set(archive['messages'])
    assert all(blob_hash(p)==h for h,p in archive['messages'].items())
    assert all(p.get('type')=='message' and p.get('role') in ('user','assistant') for p in archive['messages'].values())
    nodes=archive['threads'];seen=set();active=set();edges=0
    def visit(tid):
        nonlocal edges
        assert tid not in active,'Fork cycle'
        if tid in seen:return
        active.add(tid)
        for child in nodes[tid]['children']:
            assert nodes[child]['parent_thread_id']==tid
            edges+=1;visit(child)
        active.remove(tid);seen.add(tid)
    for root in archive['roots']:
        assert nodes[root]['parent_thread_id'] is None;visit(root)
    assert seen==set(nodes),'Disconnected or missing fork nodes'
    for path,meta in metas.items():
        tid=meta.get('id');parent=meta.get('forked_from_id')
        if tid in nodes and parent and parent!=tid:
            assert nodes[tid]['parent_thread_id']==parent,'Recorded fork parent mismatch'
    report={'source_snapshots_rehashed':source_count,'branches_compared_to_original_records':branch_checks,'inherited_source_cutoffs_checked':cutoff_sources,'source_occurrence_payload_and_order_equality':True,'all_shared_payload_hashes_match':True,'all_fork_nodes_reachable_and_acyclic':True,'fork_edges_checked':edges,'private_reasoning_or_runtime_message_roles_exported':False,'transcript_text_returned_to_model':False}
    (dest/'independent_verification.json').write_text(json.dumps(report,indent=2))
    p=dest/'integrity_report.json';overall=json.loads(p.read_text());overall['independent_source_recheck_pending']=False;overall['independent_source_recheck_pass']=True;p.write_text(json.dumps(overall,indent=2))
    print(json.dumps(report))

if __name__=='__main__':main()
