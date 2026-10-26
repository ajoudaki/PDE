"""Validate Luna references against frozen screening inputs; no model calls."""
from pathlib import Path
import json, re, hashlib, difflib
from extract_threads import OUT, write_json

def norm(s):
    return ' '.join(s.lower().split())

def main():
    results=[]
    for batch in (1,2,3):
        source=json.loads((OUT/f'luna_screen_{batch}.json').read_text())
        for j,c in enumerate(source['candidates'],1):
            msgs=[m for m in json.loads((OUT/c['sample_id']/'messages.json').read_text()) if m.get('user_index')]
            quote=norm(c['quote']);parts=[norm(p) for p in re.split(r'\.{3}|…',c['quote']) if len(norm(p))>8]
            exact=[m for m in msgs if quote in norm(m['text'])]
            split=[m for m in msgs if parts and all(p in norm(m['text']) for p in parts)]
            matches=exact or split
            method='literal' if exact else 'excerpt_fragments'
            if not matches:
                method='fuzzy_requires_review'
                def score(m):
                    s=norm(m['text'])
                    hit=difflib.SequenceMatcher(None,quote,s,autojunk=False).find_longest_match(0,len(quote),0,len(s)).size
                    return hit/max(len(quote),1)
                matches=sorted(msgs,key=score,reverse=True)[:1]
            chosen=min(matches,key=lambda m:abs(m['user_index']-c['user_index']))
            results.append({'candidate_key':f'B{batch}-{j:02d}','luna':c,'resolution_method':method,'message_id_correct':chosen['message_id']==c['message_id'],'user_index_correct':chosen['user_index']==c['user_index'],'resolved_message':chosen,'event_text_hash':hashlib.sha256(norm(chosen['text']).encode()).hexdigest()})
    groups={}
    for r in results:groups.setdefault(r['event_text_hash'],[]).append(r['candidate_key'])
    for r in results:r['duplicate_candidate_keys']=groups[r['event_text_hash']]
    write_json(OUT/'resolved_candidates.json',results)
    for r in results:
        if r['candidate_key']!=r['duplicate_candidate_keys'][0]:continue
        m=r['resolved_message']
        print(json.dumps({'key':r['candidate_key'],'duplicates':r['duplicate_candidate_keys'],'thread':r['luna']['sample_id'],'index':m['user_index'],'date':m.get('timestamp'),'resolution':r['resolution_method'],'length':len(m['text']),'text':m['text'][:2200]},ensure_ascii=False))
    print(json.dumps({'candidate_count':len(results),'unique_events':len(groups),'message_id_errors':sum(not r['message_id_correct'] for r in results),'index_errors':sum(not r['user_index_correct'] for r in results),'fuzzy':sum(r['resolution_method']=='fuzzy_requires_review' for r in results)}))

if __name__=='__main__':main()
