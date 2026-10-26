"""Read-only chat-log extraction; write audit products only to this study's data."""
from pathlib import Path
import collections
import hashlib
import json
import re
import sqlite3
import subprocess

ROOT = Path('/home/amir/Codes/PDE')
OUT = ROOT / 'data/generated/life_skill_candidate_audit_20261025/run_01'
ACCOUNTS = {'amir': 'PDE', 'codex-b': 'PDE-2', 'codex-c': 'PDE-3'}

def records(path):
    proc = None
    if str(path).endswith('.zst'):
        proc = subprocess.Popen(['zstd', '-dc', str(path)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        stream = proc.stdout
    else:
        stream = open(path, 'rb')
    try:
        for n, line in enumerate(stream, 1):
            try:
                yield n, json.loads(line)
            except (ValueError, UnicodeDecodeError):
                continue
    finally:
        stream.close()
        if proc:
            proc.terminate()
            proc.wait()

def text_of(item):
    return '\n'.join(c.get('text', '') for c in item.get('content', []) if isinstance(c, dict) and c.get('type') in ('input_text', 'output_text', 'text'))

def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2))

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pool = []
    for account, project in ACCOUNTS.items():
        db = sqlite3.connect(f'file:/home/{account}/.codex/state_5.sqlite?mode=ro', uri=True)
        db.row_factory = sqlite3.Row
        for r in db.execute('SELECT id,title,rollout_path,tokens_used,created_at,updated_at,archived FROM threads WHERE cwd LIKE "%/PDE" AND thread_source="user" ORDER BY tokens_used DESC LIMIT 15'):
            pool.append(dict(r, account=account, project=project))
        db.close()
    pool.sort(key=lambda r: r['tokens_used'], reverse=True)
    selected = pool[:10]
    for project in ACCOUNTS.values():
        if not any(r['project'] == project for r in selected):
            counts = collections.Counter(r['project'] for r in selected)
            victim = next(r for r in reversed(selected) if counts[r['project']] > 1)
            selected.remove(victim)
            selected.append(next(r for r in pool if r['project'] == project))
    selected.sort(key=lambda r: r['tokens_used'], reverse=True)
    files = {}
    for account in ACCOUNTS:
        cmd = ['rg', '--files', f'/home/{account}/.codex/sessions', f'/home/{account}/.codex/archived_sessions']
        files[account] = subprocess.check_output(cmd, text=True).splitlines()
    manifest = []
    for ix, row in enumerate(selected, 1):
        tid = row['id']; sid = f'T{ix:02d}'
        paths = sorted(p for p in files[row['account']] if tid in Path(p).name and (p.endswith('.jsonl') or p.endswith('.jsonl.zst')))
        if not paths:
            paths = [row['rollout_path']]
        unique = {}; compact_user = {}; errors=[]; compactions=0
        for path in paths:
            turn = None
            try:
                for line, rec in records(path):
                    p=rec.get('payload', {}); typ=rec.get('type')
                    if typ=='turn_context':turn=p.get('turn_id')
                    if typ=='compacted':
                        compactions += 1
                        for item in p.get('replacement_history') or []:
                            if item.get('type')=='message' and item.get('role')=='user':
                                txt=text_of(item)
                                key=item.get('id') or hashlib.sha256(txt.encode()).hexdigest()
                                compact_user.setdefault(key, (item,path,line,rec.get('timestamp')))
                    if typ!='response_item' or p.get('type')!='message' or p.get('role') not in ('user','assistant'):continue
                    txt=text_of(p)
                    key=p.get('id') or hashlib.sha256((str(rec.get('timestamp'))+p.get('role','')+txt).encode()).hexdigest()
                    unique.setdefault(key, {'message_id':key,'timestamp':rec.get('timestamp'),'role':p.get('role'),'phase':p.get('phase'),'text':txt,'turn_id':turn,'source_path':path,'source_line':line,'ordinal':rec.get('ordinal')})
            except (OSError, PermissionError) as exc:errors.append({'path':path,'error':type(exc).__name__})
        # Original timestamped records win. Retained messages not found in originals
        # are included for screening but explicitly lack an original event timestamp.
        for key,(item,path,line,ts) in compact_user.items():
            if key not in unique:
                txt=text_of(item)
                if not any(m['role']=='user' and m['text']==txt for m in unique.values()):
                    unique[key]={'message_id':key,'timestamp':None,'role':'user','phase':None,'text':txt,'turn_id':None,'source_path':path,'source_line':line,'retained_only':True,'observed_by':ts}
        msgs=sorted(unique.values(),key=lambda m:(m.get('timestamp') or m.get('observed_by') or '',m['source_path'],m['source_line']))
        user=[]
        for m in msgs:
            if m['role']!='user' or not m['text'].strip():continue
            txt=m['text'].lstrip()
            if txt.startswith(('# AGENTS.md instructions','<environment_context>','<external_codex_apps_open_page>')):continue
            if '<environment_context>' in txt and '<INSTRUCTIONS>' in txt:continue
            m['user_index']=len(user)+1
            user.append(m)
        folder=OUT/sid;folder.mkdir(exist_ok=True)
        write_json(folder/'messages.json',msgs)
        chunks=[];current=[];chars=0
        for m in user:
            entry={k:m.get(k) for k in ('user_index','message_id','timestamp','retained_only','text')}
            size=len(json.dumps(entry,ensure_ascii=False))
            if current and chars+size>60000:
                chunks.append(current);current=[];chars=0
            current.append(entry);chars+=size
        if current:chunks.append(current)
        chunk_paths=[]
        for j,chunk in enumerate(chunks,1):
            cp=folder/f'users_{j:02d}.json';write_json(cp,{'thread':sid,'title':row['title'],'messages':chunk});chunk_paths.append(str(cp))
        entry=dict(row,sample_id=sid,paths=paths,user_messages=len(user),conversation_messages=len(msgs),compaction_records=compactions,screening_chunks=chunk_paths,errors=errors)
        manifest.append(entry)
        print(json.dumps({k:entry[k] for k in ('sample_id','project','title','user_messages','conversation_messages','compaction_records','errors')},ensure_ascii=False),flush=True)
    write_json(OUT/'thread_manifest.json',manifest)
    jobs=[[] for _ in range(3)]
    sizes=[0,0,0]
    for entry in sorted(manifest,key=lambda e:sum(Path(p).stat().st_size for p in e['screening_chunks']),reverse=True):
        k=min(range(3),key=lambda j:sizes[j]);jobs[k].append({k:entry[k] for k in ('sample_id','project','title','screening_chunks','user_messages')});sizes[k]+=sum(Path(p).stat().st_size for p in entry['screening_chunks'])
    for k,job in enumerate(jobs,1):write_json(OUT/f'luna_batch_{k}.json',job)
    print(json.dumps({'selected_threads':len(manifest),'total_user_messages':sum(e['user_messages'] for e in manifest),'screening_bytes_by_batch':sizes}))

if __name__=='__main__':main()
