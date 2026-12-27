"""Check the exact final wording delta without treating file identities as source-reading evidence.
Usage: python3 -I -B verify_description_delta.py V2_ROOT V3_ROOT
No model or repository mutation. V2 is the full operational replay baseline; V3 fixes record wording only.
"""
import ast, csv, hashlib, json, sys
from pathlib import Path
old,new=(Path(x).resolve()/"docs/plans" for x in sys.argv[1:3])
oldsrc,newsrc=(p.joinpath('workflow.py').read_text() for p in (old,new))
# Expected description correction and narrower comments; check no other executable source change.
oldnote='"to the next family\'s primary score and this family\'s comparator, floor and audit scores", f)'
newnote='("to the next family\'s primary score and this family\'s comparator, floor and audit scores" if f == "lfm2" else "to this family\'s comparator, floor and audit scores"), f)'
assert newsrc.count(newnote)==oldsrc.count(oldnote)==1
back=newsrc.replace(newnote,oldnote)
assert ast.dump(ast.parse(back),include_attributes=False)==ast.dump(ast.parse(oldsrc),include_attributes=False)
print('PASS executable AST identical after reversing only the RECEIPT.lfm3 description expression')
a,b=(json.loads(p.joinpath('workflow.json').read_text()) for p in (old,new))
assert a['declarations']==b['declarations']
assert set(a['nodes'])==set(b['nodes']) and len(a['nodes'])==693
assert a['nodes']['RECEIPT.lfm3']['what']=="fixed-schema status-free receipt of lfm3 (to the next family's primary score and this family's comparator, floor and audit scores)"
assert b['nodes']['RECEIPT.lfm3']['what']=="fixed-schema status-free receipt of lfm3 (to this family's comparator, floor and audit scores)"
a['nodes']['RECEIPT.lfm3']['what']=b['nodes']['RECEIPT.lfm3']['what']; assert a==b
print('PASS graph/declarations equal except LFM3 receipt description; all',sum(len(n['deps']) for n in b['nodes'].values()),'edges identical')
expected={'lfm2':{'A5.lfm2.floorscore','A5.lfm3.score','AUDITSCORE.lfm2','T6_CMP.lfm2'},'lfm3':{'A5.lfm3.floorscore','AUDITSCORE.lfm3','T6_CMP.lfm3'}}
for fam, targets in expected.items():
 key='RECEIPT.'+fam
 for p in (old,new):
  graph=json.loads(p.joinpath('workflow.json').read_text())['nodes']; actual={k for k,n in graph.items() if {'on':key,'need':'receipt'} in n['deps']}; assert actual==targets
 print('PASS',key,'exact unchanged recipients:',sorted(targets))
with old.joinpath('reviewed-scopes.tsv').open() as f: x=list(csv.DictReader(f,delimiter='\t'))
with new.joinpath('reviewed-scopes.tsv').open() as f: y=list(csv.DictReader(f,delimiter='\t'))
assert len(x)==len(y)==693
changed=[(i,r,s) for i,(r,s) in enumerate(zip(x,y)) if r!=s]; assert len(changed)==1
_,r,s=changed[0];assert r['node']==s['node']=='RECEIPT.lfm3' and r['purpose']!=s['purpose'] and s['purpose']==b['nodes']['RECEIPT.lfm3']['what']; r['purpose']=s['purpose'];assert r==s
print('PASS one scope-purpose field modified; all 692 other scope records, source and roles unchanged')
for key in ('catalogue.py','contract.py','crosswalk.md','reviewed-dependencies.tsv','reviewed-operands.tsv','reviewed-source-claims.tsv','research_citations.py','register_grounding.py','research-amendments.json','research-citation-register.json','shared-rules.md','map-track.md','conversion-track.md','inventory.md'):
 assert old.joinpath(key).read_bytes()==new.joinpath(key).read_bytes(),key
print('PASS governing scientific plans, catalogue, contract and other registers byte-identical')
# Historical code-removal anchors and named refusal tables are identical across the wording correction.
def table(file,n):
 t=ast.parse(file.read_text());return next(ast.literal_eval(x.value) for x in t.body if isinstance(x,ast.Assign) and getattr(x.targets[0],'id',None)==n)
root=new.parents[1]; scripts=[('docs/research/consensus-20-replay/p10_make_mutant.py',range(1,9)),('docs/research/consensus-20-replay/p10_make_mutant2.py',range(7)),('docs/research/consensus-20-replay/p10_make_mutant3.py',range(2)),('docs/research/repair-22-support/checker/p10_retry_port.py',range(1))]
count=0
for path,indices in scripts:
 f=root/path; edits=table(f,'edits'); refs=table(f,'refuses')
 for i in indices:
  anchor,replacement=edits[i]; assert oldsrc.count(anchor)==newsrc.count(anchor)==1,(path,i)
  for label in refs[i] or []:assert isinstance(label,str)
  count+=1
assert count==18
print('PASS all 18 historical individual mutation anchors remain applicable exactly once')
print('This does not claim a fresh rerun of historical whole-checker mutations on V3.')
