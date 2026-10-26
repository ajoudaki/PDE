"""Follow only explicit history-base pointers of selected conversations.

Retain fork cutoffs, and recover original timestamped messages. Scientific text
is evidence of interactions, not an input to mathematical research.
"""
from pathlib import Path
import json, subprocess, collections, hashlib
from extract_threads import OUT, ACCOUNTS, records, text_of, write_json

def file_index():
    result=[]
    for account in ACCOUNTS:
        result.extend(subprocess.check_output(['rg','--files',f'/home/{account}/.codex/sessions',f'/home/{account}/.codex/archived_sessions'],text=True).splitlines())
    return result

def main():
    index=file_index()
    manifest=json.loads((OUT/'thread_manifest.json').read_text())
    for entry in manifest:
        sources={};missing=[];visiting=set()
        def visit(path, cutoff=None):
            path=str(path)
            previous=sources.get(path,'absent')
            if previous!='absent' and (previous is None or (cutoff is not None and previous>=cutoff)):return
            if path in visiting:raise RuntimeError('History pointer cycle')
            visiting.add(path)
            try:
                first=next(records(path))[1]
                meta=first.get('payload',{}) if first.get('type')=='session_meta' else {}
                base=meta.get('history_base')
                if base:
                    ref=base.get('thread_id');matches=[p for p in index if ref and ref in Path(p).name]
                    # A history_base points to a physical rollout ID, not all
                    # later fragments sharing the same logical conversation ID.
                    exact=[p for p in matches if Path(p).name.endswith(ref+'.jsonl') or Path(p).name.endswith(ref+'.jsonl.zst')]
                    matches=exact or matches
                    if len(matches)==1:visit(matches[0],base.get('end_ordinal_exclusive'))
                    else:missing.append({'history_reference':ref,'matches':len(matches),'from':path})
                sources[path]=cutoff
            except (OSError,StopIteration) as e:missing.append({'path':path,'error':type(e).__name__})
            visiting.remove(path)
        for path in entry['paths']:visit(path)
        msgs={};event_types=collections.Counter()
        for path,cutoff in sources.items():
            turn=None
            for line,o in records(path):
                if cutoff is not None and o.get('ordinal',-1)>=cutoff:break
                p=o.get('payload',{});typ=o.get('type');event_types[typ]+=1
                if typ=='turn_context':turn=p.get('turn_id')
                if typ=='response_item' and p.get('type')=='message' and p.get('role') in ('user','assistant'):
                    txt=text_of(p);key=p.get('id') or hashlib.sha256((str(o.get('timestamp'))+p.get('role','')+txt).encode()).hexdigest()
                    msgs.setdefault(key,{'message_id':key,'timestamp':o.get('timestamp'),'role':p.get('role'),'phase':p.get('phase'),'text':txt,'turn_id':turn,'source_path':path,'source_line':line,'ordinal':o.get('ordinal')})
        ordered=sorted(msgs.values(),key=lambda m:(m.get('timestamp') or '',m['source_path'],m['source_line']))
        write_json(OUT/entry['sample_id']/'resolved_messages.json',ordered)
        write_json(OUT/entry['sample_id']/'history_manifest.json',{'sources':[{'path':p,'end_ordinal_exclusive':c} for p,c in sources.items()],'missing':missing,'record_type_counts':dict(event_types)})
        print(json.dumps({'thread':entry['sample_id'],'history_sources':len(sources),'messages':len(ordered),'user_messages':sum(m['role']=='user' for m in ordered),'missing_pointers':len(missing)}),flush=True)

if __name__=='__main__':main()
