"""Export twenty long PDE chats without sending transcript text to a model.

Visible user/assistant payloads are stored once by content hash. Each chat keeps
its ordered message references, explicit source cutoffs and fork parent. Runtime
instructions/private reasoning and separate subagent conversations are excluded.
"""
from pathlib import Path
import collections
import hashlib
import html
import json
import re
import sqlite3
import subprocess
import time
import argparse

ROOT = Path('/home/amir/Codes/PDE')
STUDY = ROOT / 'studies/life_skill_candidate_audit_20261025'
BASE = ROOT / 'data/generated/life_skill_candidate_audit_20261025'
UUID = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}')
ACCOUNTS = {'amir':'PDE','codex-b':'PDE-2','codex-c':'PDE-3'}

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',',':')).encode('utf-8')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2))

def user_prompt(payload):
    if payload.get('role')!='user':return False
    txt='\n'.join(x.get('text','') for x in payload.get('content',[]) if isinstance(x,dict)).lstrip()
    return bool(txt) and not txt.startswith(('# AGENTS.md instructions','<environment_context>','<external_codex_apps_open_page>')) and not ('<environment_context>' in txt and '<INSTRUCTIONS>' in txt)

class Exporter:
    def __init__(self):
        self.files=[];self.by_physical=collections.defaultdict(list);self.by_logical=collections.defaultdict(list)
        self.cache={};self.metadata={};self.blobs={}
        for account,project in ACCOUNTS.items():
            paths=subprocess.check_output(['rg','--files',f'/home/{account}/.codex/sessions',f'/home/{account}/.codex/archived_sessions'],text=True).splitlines()
            for p in paths:
                if not p.endswith(('.jsonl','.jsonl.zst')):continue
                ids=UUID.findall(Path(p).name)
                if not ids:continue
                self.files.append(p);self.by_physical[ids[-1]].append(p);self.by_logical[ids[0]].append(p)
            db=sqlite3.connect(f'file:/home/{account}/.codex/state_5.sqlite?mode=ro',uri=True);db.row_factory=sqlite3.Row
            for r in db.execute('SELECT id,title,rollout_path,tokens_used,archived,created_at,updated_at,cwd,thread_source FROM threads'):
                self.metadata.setdefault(r['id'],dict(r,account=account,project=project))
            db.close()

    def parse(self,path):
        path=str(path)
        if path in self.cache:return self.cache[path]
        p=Path(path);initial=p.stat();before=sha(p.read_bytes())
        proc=None
        if path.endswith('.zst'):
            proc=subprocess.Popen(['zstd','-dc',path],stdout=subprocess.PIPE,stderr=subprocess.PIPE);stream=proc.stdout
        else:stream=p.open('rb')
        meta=None;messages=[];invalid=[];types=collections.Counter();offset=0
        try:
            for line_no,line in enumerate(stream,1):
                # For an appendable JSONL file, consume only its initial byte prefix.
                if not proc and offset+len(line)>initial.st_size:break
                offset+=len(line)
                if not line.strip():continue
                try:r=json.loads(line)
                except (ValueError,UnicodeDecodeError):invalid.append(line_no);continue
                q=r.get('payload',{});typ=r.get('type');types[typ]+=1
                if typ=='session_meta' and meta is None:meta=q
                if typ=='response_item' and q.get('type')=='message' and q.get('role') in ('user','assistant'):
                    h=sha(canonical(q));self.blobs.setdefault(h,q)
                    messages.append({'message_ref':h,'ordinal':r.get('ordinal'),'line':line_no,'timestamp':r.get('timestamp')})
        finally:
            stream.close()
            if proc:
                err=proc.stderr.read();code=proc.wait()
                if code:raise RuntimeError(f'Cannot decompress source: {p.name} (exit {code})')
        final=p.stat()
        if path.endswith('.zst'):
            if final.st_size!=initial.st_size or sha(p.read_bytes())!=before:raise RuntimeError('Compressed source changed during extraction')
        else:
            with p.open('rb') as f:prefix=f.read(initial.st_size)
            if sha(prefix)!=before:raise RuntimeError('Source prefix changed during extraction')
        if invalid:raise RuntimeError(f'Invalid JSON records in {p.name}: {invalid[:3]}')
        if meta is None:raise RuntimeError(f'Missing session metadata in {p.name}')
        self.cache[path]={'path':path,'meta':meta,'messages':messages,'sha256':before,'snapshot_bytes':initial.st_size,'appended_during_read':final.st_size>initial.st_size,'record_type_counts':dict(types)}
        return self.cache[path]

    def base_path(self,ref,current_path):
        candidates=self.by_physical.get(ref,[])
        same=[p for p in candidates if Path(p).parts[2]==Path(current_path).parts[2]]
        candidates=same or candidates
        if len(candidates)!=1:raise RuntimeError(f'History pointer has {len(candidates)} candidates: {ref}')
        return candidates[0]

    def plan(self,tid):
        paths=self.by_logical.get(tid,[])
        if not paths:
            p=self.metadata[tid]['rollout_path'];paths=[p if Path(p).exists() else p+'.zst']
        sources={};visiting=set()
        def visit(path,cutoff=None):
            if path in sources:
                prior=sources[path]
                if prior is None or (cutoff is not None and prior>=cutoff):return
            if path in visiting:raise RuntimeError('Cycle in history pointers')
            visiting.add(path);data=self.parse(path);base=data['meta'].get('history_base')
            if base:
                if not isinstance(base.get('end_ordinal_exclusive'),int):
                    raise RuntimeError('History base lacks a precise ordinal cutoff')
                visit(self.base_path(base['thread_id'],path),base.get('end_ordinal_exclusive'))
            sources[path]=cutoff;visiting.remove(path)
        for p in sorted(paths):
            data=self.parse(p)
            if data['meta'].get('id')==tid:visit(p)
        occurrences=[]
        for path,cut in sources.items():
            for m in self.cache[path]['messages']:
                if cut is not None:
                    if m['ordinal'] is None:raise RuntimeError('Cannot apply fork cutoff to an unnumbered record')
                    if m['ordinal']>=cut:continue
                occurrences.append(dict(m,source_path=path))
        if any(not m['timestamp'] for m in occurrences):
            raise RuntimeError('Visible record lacks a timestamp for chronological export')
        occurrences.sort(key=lambda m:m['timestamp'])
        # Timestamp order is stable for ties: dependency-first source and line order.
        # Identical payloads are deduplicated, with every source occurrence retained.
        refs=[];seen=set()
        for m in occurrences:
            if m['message_ref'] not in seen:refs.append(m['message_ref']);seen.add(m['message_ref'])
        counts=collections.Counter(self.blobs[h]['role'] for h in refs)
        return {'sources':[{'path':p,'end_ordinal_exclusive':c} for p,c in sources.items()],'message_refs':refs,'occurrences':occurrences,'user_prompts':sum(user_prompt(self.blobs[h]) for h in refs),'user_side_records':counts['user'],'assistant_records':counts['assistant']}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--run-name',default='export_20_long_PDE_02');args=parser.parse_args()
    if Path(args.run_name).name!=args.run_name:raise RuntimeError('Run name must be a directory name')
    dest=BASE/args.run_name
    if dest.exists():raise RuntimeError('Destination exists; choose a fresh run name')
    dest.mkdir(parents=True)
    prior=json.loads((BASE/'run_01/one_thread_export_01/conversation.json').read_text())['source_thread_id']
    exp=Exporter()
    candidates=sorted((r for r in exp.metadata.values() if r['account']=='amir' and r['cwd'].endswith('/PDE') and r['thread_source'] in ('user',None) and r['id']!=prior),key=lambda r:r['tokens_used'] or 0,reverse=True)
    selected=[];plans={};skipped=[]
    for row in candidates:
        try:plan=exp.plan(row['id'])
        except (OSError,RuntimeError) as e:
            skipped.append({'thread_id':row['id'],'reason':str(e)});continue
        if plan['user_prompts']<5:
            skipped.append({'thread_id':row['id'],'reason':'Fewer than five extracted user prompts'});continue
        selected.append(row);plans[row['id']]=plan
        print(json.dumps({'selected':len(selected),'user_prompts':plan['user_prompts'],'message_records':len(plan['message_refs']),'source_files':len(plan['sources'])}),flush=True)
        if len(selected)==20:break
    if len(selected)!=20:raise RuntimeError('Fewer than twenty eligible exportable chats')
    used_paths={s['path'] for p in plans.values() for s in p['sources']}
    needed={h for p in plans.values() for h in p['message_refs']}
    nodes={};conflicts=[]
    def node(tid):
        if tid not in nodes:
            m=exp.metadata.get(tid,{})
            nodes[tid]={'thread_id':tid,'title':m.get('title') or 'Historical parent conversation','project':m.get('project'),'selected':tid in plans,'parent_thread_id':None,'fork_ordinal_exclusive':None,'children':[]}
        return nodes[tid]
    for path in sorted(used_paths):
        meta=exp.cache[path]['meta'];tid=meta.get('id')
        if not tid:continue
        n=node(tid);parent=meta.get('forked_from_id')
        if parent and parent!=tid:
            if n['parent_thread_id'] and n['parent_thread_id']!=parent:
                conflicts.append({'thread_id':tid,'parents':[n['parent_thread_id'],parent]})
            else:n['parent_thread_id']=parent;n['fork_ordinal_exclusive']=meta.get('forked_from_ordinal_exclusive');node(parent)
    # Include exact parent links of referenced ancestor stubs when their own source
    # metadata is already in the resolved history; never expand unrelated history.
    for tid,p in plans.items():
        n=node(tid);n.update({k:p[k] for k in ('message_refs','user_prompts','user_side_records','assistant_records')})
        n['sources']=p['sources'];n['occurrence_count']=len(p['occurrences'])
        n['archived']=bool(exp.metadata[tid]['archived'])
    for tid,n in list(nodes.items()):
        if n['parent_thread_id']:
            node(n['parent_thread_id'])['children'].append(tid)
    roots=[tid for tid,n in nodes.items() if not n['parent_thread_id']]
    visited=set();stack=set()
    def cyclecheck(tid):
        if tid in stack:raise RuntimeError('Cycle in fork tree')
        if tid in visited:return
        stack.add(tid)
        for child in nodes[tid]['children']:cyclecheck(child)
        stack.remove(tid);visited.add(tid)
    for tid in nodes:cyclecheck(tid)
    if conflicts:raise RuntimeError('Conflicting fork parents in recorded metadata')
    sources=[]
    for path in sorted(used_paths):
        d=exp.cache[path]
        sources.append({k:d[k] for k in ('path','sha256','snapshot_bytes','appended_during_read','record_type_counts')})
    archive={'schema_version':1,'project':'PDE','created_at_unix':int(time.time()),'scope':'Twenty additional saved top-level PDE chats with at least five extracted user prompts, ranked by recorded cumulative token usage. Previous one-thread export excluded.','selected_thread_ids':[r['id'] for r in selected],'roots':roots,'threads':nodes,'messages':{h:exp.blobs[h] for h in sorted(needed)},'source_snapshots':sources,'limitations':['Visible user and assistant message payloads only; private reasoning/runtime instructions and separate agent conversations are excluded.','Saved history may itself have omissions; source completeness is not a claim about every original model request.','Each branch uses the explicit historical cutoff of its inherited source; later parent messages are not imported.','Ancestor nodes can be metadata-only when the saved history contains only a parent reference.']}
    write(dest/'archive.json',archive)
    with (dest/'source_occurrences.jsonl').open('w') as f:
        for tid,p in plans.items():
            for m in p['occurrences']:f.write(json.dumps(dict(m,thread_id=tid),ensure_ascii=False)+'\n')
    tree={'project':'PDE','selected_thread_ids':archive['selected_thread_ids'],'roots':roots,'threads':{tid:{k:v for k,v in n.items() if k not in ('message_refs','sources')} for tid,n in nodes.items()}}
    write(dest/'tree.json',tree);write(dest/'selection.json',{'selected':selected,'previously_exported_excluded':prior,'skipped':skipped,'minimum_user_prompts':5})
    lines=[]
    def draw(tid,prefix='',last=True):
        n=nodes[tid];label=' '.join(n['title'].split())
        lines.append(prefix+('└─ ' if last else '├─ ')+('[selected] ' if n['selected'] else '[ancestor] ')+label+(' — '+str(n['user_prompts'])+' user prompts' if n['selected'] else ''))
        for i,child in enumerate(n['children']):draw(child,prefix+('   ' if last else '│  '),i==len(n['children'])-1)
    for i,tid in enumerate(roots):draw(tid,'',i==len(roots)-1)
    (dest/'tree.txt').write_text('\n'.join(lines)+'\n')
    def render(tid):
        n=nodes[tid];title=' '.join(n['title'].split());short=title if len(title)<=150 else title[:147]+'…'
        badge=f"{n.get('user_prompts',0)} user prompts · {n.get('assistant_records',0)} assistant messages" if n['selected'] else 'shared ancestor · metadata/history reference'
        return '<details open><summary><span class="tag">'+('EXPORTED' if n['selected'] else 'ANCESTOR')+'</span> <span title="'+html.escape(title,quote=True)+'">'+html.escape(short)+'</span><small>'+html.escape(badge)+'</small></summary><div class="children">'+''.join(render(c) for c in n['children'])+'</div></details>'
    page='<!doctype html><meta charset="utf-8"><title>PDE conversation export</title><style>body{font:16px system-ui;max-width:1150px;margin:40px auto;padding:0 20px;color:#1c2838}summary{padding:10px;cursor:pointer}small{display:block;color:#526172;margin:5px 0 0 80px}.children{margin-left:25px;border-left:1px solid #ccd6df;padding-left:12px}.tag{font-size:11px;font-weight:700;background:#e3edf9;padding:4px;border-radius:4px}a{color:#1657a0}</style><h1>20 additional PDE chats</h1><p>Fork parents and inherited history are linked. Message payloads are stored once by content hash in the JSON archive. Expand or collapse branches below.</p><p><a href="archive.json">Complete JSON archive</a> · <a href="tree.json">Tree data</a> · <a href="integrity_report.json">Integrity report</a></p>'+''.join(render(r) for r in roots)
    (dest/'index.html').write_text(page)
    # Parse back every payload, every reference and every source occurrence.
    restored=json.loads((dest/'archive.json').read_text())
    assert set(restored['messages'])==needed
    assert all(sha(canonical(p))==h for h,p in restored['messages'].items())
    assert all(restored['threads'][tid]['message_refs']==p['message_refs'] for tid,p in plans.items())
    with (dest/'source_occurrences.jsonl').open() as f:
        for line in f:
            occ=json.loads(line);assert occ['message_ref'] in restored['messages']
    report={'selected_chats':20,'selected_present':sum(not r['archived'] for r in selected),'selected_archived':sum(bool(r['archived']) for r in selected),'ancestor_nodes':sum(not n['selected'] for n in nodes.values()),'fork_edges':sum(bool(n['parent_thread_id']) for n in nodes.values()),'roots':len(roots),'physical_source_snapshots':len(sources),'unique_visible_message_payloads':len(needed),'expanded_message_references':sum(len(p['message_refs']) for p in plans.values()),'user_prompts_across_branches_including_shared_history':sum(p['user_prompts'] for p in plans.values()),'minimum_user_prompts_in_selected_chat':min(p['user_prompts'] for p in plans.values()),'user_prompt_count_method':'Text-bearing user-role records excluding known setup wrappers; a selection heuristic, not a count of completed turns. All payload content types remain in the archive.','payload_hashes_pass':True,'all_branch_references_present':True,'fork_tree_acyclic':True,'extraction_added_truncation':False,'transcript_text_returned_to_model':False,'previous_export_excluded':True,'skipped_candidates':len(skipped),'archive_bytes':(dest/'archive.json').stat().st_size,'archive_sha256':sha((dest/'archive.json').read_bytes()),'source_cutoffs_recorded':True,'independent_source_recheck_pending':True}
    write(dest/'integrity_report.json',report)
    print(json.dumps({'finished':True,'directory':str(dest),'report':report}),flush=True)

if __name__=='__main__':main()
