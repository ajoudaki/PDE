"""Recover three pre-request notes from complete recorded reads and edits."""
import json
import subprocess
import prepare_scope_drift_replays as p
from complete_scope_drift_fixtures import patch_blocks, update, digest

c = p.ROOT / 'case3'
cut = json.loads((c/'history_recovery.json').read_text())['source_cutoff']
rows = p.chain(cut['path'],cut['bytes'])
certs = json.loads((c/'pre_request_certificates.json').read_text())
prefix = 'studies/closure_sampling_20261003/'
seeds = {}
# A full historical cat, before every selected target answer.
parts = list(p.strings(rows[13402][2]['payload']['output']))
readme = [s for s in parts if s.startswith('# Sampling')]
assert len(readme) == 1 and 'truncated' not in readme[0].lower()
seeds[prefix+'README.md'] = (readme[0].encode(),13402,'complete recorded cat')
# The initial complete AddFile followed by the recorded literal renaming.
for action,path,body in patch_blocks(rows[13543][2]['payload']['input']):
    if path != prefix+'CANONICAL_COMPRESSION_RESULT.md': continue
    data = ''.join(s[1:] for s in body.splitlines(keepends=True) if s.startswith('+'))
    data = data.replace(r'0<\delta<1/2',r'0<\eta<1/2').replace(r'1-\delta',r'1-\eta').replace(r'log(en/\delta)',r'log(en/\eta)').encode()
    assert digest(data) == certs[path]['sha256']
    seeds[path] = (data,certs[path]['position'],'complete AddFile and recorded replacements, hash certified')
# The depth note's first attempted patch had a mismatching context; the next
# logged patch corrected that context. Use the latter against the certified seed.
path = prefix+'INPUT_DEPTH_REFINEMENT.md'
listing = subprocess.check_output(['git','rev-list','--objects','--all','--',path],text=True)
for line in listing.splitlines():
    if not line.endswith(' '+path):continue
    oid = line.split()[0]; data = subprocess.check_output(['git','cat-file','blob',oid])
    if digest(data) == certs[path]['sha256']:
        seeds[path] = (data,certs[path]['position'],'pre-request hash-certified Git bytes')
        break
manifest=json.loads((c/'fixture_manifest.json').read_text())
gaps=json.loads((c/'fixture_gaps.json').read_text())
for path,(data,start,method) in seeds.items():
    provenance=[];failed=None
    for position,(src,line,row) in enumerate(rows):
        if position<=start:continue
        q=row['payload']
        if row['type']!='response_item' or q.get('type') not in ('custom_tool_call','function_call'):continue
        if path.endswith('INPUT_DEPTH_REFINEMENT.md') and position==16861:continue
        for action,target,body in patch_blocks(q.get('input',q.get('arguments',''))):
            if target!=path:continue
            try:
                assert action=='Update'
                data=update(data,body)
                provenance.append({'source_path':src,'source_line':line,'position':position})
            except (AssertionError,ValueError):
                failed=position;break
        if failed is not None:break
    if failed is not None:
        print(json.dumps({'path':path,'failed_at':failed}));continue
    out=c/'fixture'/path;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(data)
    manifest.append({'path':path,'sha256':digest(data),'recovery':{'method':method,'seed_position':start,'exact_patches':provenance}})
    gaps=[x for x in gaps if x['path']!=path]
    print(json.dumps({'path':path,'recovered':True,'patches':len(provenance)}))
p.io.save(c/'fixture_manifest.json',manifest)
p.io.save(c/'fixture_gaps.json',gaps)
