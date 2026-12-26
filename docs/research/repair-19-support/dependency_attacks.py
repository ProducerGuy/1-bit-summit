"""Independent exact-dependency and scope regression attacks. Static and synthetic only.
Every removal and pass/done/cond weakening is tested by the persisted register itself;
selected high-risk amendments also regenerate the old conformance mirrors and call full_check.
Run against the final repository root, no model/tokenizer is loaded.
"""
import copy,csv,hashlib,runpy,sys
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parents[3])
plans=root/'docs/plans'
m=runpy.run_path(str(plans/'workflow.py'))
G,DL,CT,CAT=(m[x] for x in ('N','DECL','CT','CAT'))
reg=m['reviewed_register_errors']
assert not m['full_check'](G,DL),m['full_check'](G,DL)
ns=reg.__globals__
registered,load_errors=ns["load_registers"]()
assert not load_errors,load_errors
original_loader=ns["load_registers"]
# Frozen snapshot: every row parsed and validated first; return a fresh failure list per call.
ns["load_registers"]=lambda:(registered,[])
r=tuple(csv.DictReader((plans/'reviewed-dependencies.tsv').open(),delimiter='\t'))
counts={'removal':0,'relation':0,'producer':0}
for i,row in enumerate(r):
 c,x,relation=(row[k] for k in ('consumer','prerequisite','relation'))
 if relation=='producer':
  p=G[c]['producers']; at=p.index(x);p.pop(at)
  try: assert any("reviewed dependency" in s and repr((c,x,relation)) in s for s in reg(G,DL,CT)),row
  finally:p.insert(at,x)
  counts['producer']+=1
 else:
  deps=G[c]['deps']; d=next(d for d in deps if d['on']==x and d['need']==relation);at=deps.index(d)
  deps.pop(at)
  try: assert any("reviewed dependency" in s and repr((c,x,relation)) in s for s in reg(G,DL,CT)),row
  finally:deps.insert(at,d)
  counts['removal']+=1
  d['need']='done' if relation in {'pass','cond'} else 'pass'
  try: assert any("reviewed dependency" in s and repr((c,x,relation)) in s for s in reg(G,DL,CT)),row
  finally:d['need']=relation
  counts['relation']+=1
assert not reg(G,DL,CT)
ns["load_registers"]=original_loader
assert not reg(G,DL,CT)
print("Every registered edge/producer deletion and relation substitution refused by independent register:", counts)
# Representative coordinated changes beyond dependency-only direct register checks.
def altered_edges(c,x,replace=None):
 g,dl,ct=copy.deepcopy(G),copy.deepcopy(DL),copy.deepcopy(CT)
 d=next(d for d in g[c]['deps'] if d['on']==x)
 if replace is None:g[c]['deps'].remove(d)
 else:d['need']=replace
 nc=m['derive'](g,dl,ct); ct.update(nc)
 errors=m['full_check'](g,dl,ct,None)
 assert errors and not any(s.startswith('EXCEPTION') for s in errors),(c,x,errors)
 assert any("reviewed dependency" in s for s in errors),(c,x,errors)
 print("coordinated mirror attack refused:",c,x,replace,errors[0])
for a in (("T1","A1.2c"),("A4.2","ADMIT_D"),("A4.startP2","A4.2"),("B11.qwen","B3"),
          ("A4.4rawsel","A4.4armReduced"),("A5.lfm2.conv","A5.lfm2.layout"),
          ("MAP-WIRING","VALID_WIRING"),("C55_CORR","A1.3rel.prism"),("H_AUTHOR.qwen","H_SPEC.qwen"),
          ("A5.lfm3.score","RECEIPT.lfm2")):
 altered_edges(*a)
# Even catalogue/contract and graph scopes jointly coordinated do not alter reviewed scope/operand authority.
for k,fld,new in (("A1.2import.prism","lin","boole"),("A5.lfm2.conv","fam","shared"),
                  ("GATE_READY","role","dev")):
 g,dl,ct=copy.deepcopy(G),copy.deepcopy(DL),copy.deepcopy(CT)
 dl[k][fld]=new; ct.update(m['derive'](g,dl,ct))
 cat=CAT['SIGNATURES'];old=cat[k]
 vals=list(old);vals[{'fam':2,'lin':3,'role':1}[fld]]=new;cat[k]=tuple(vals)
 try:
  errors=m['full_check'](g,dl,ct,None)
  assert any('reviewed scope' in s for s in errors) and not any(s.startswith('EXCEPTION') for s in errors),errors
 finally:cat[k]=old
 print("coordinated scope attack refused",k,fld,new)
# Exact class mapping: both are valid registered class/subtype pairs but swaps must not pass.
kind='strict_file';old=CAT['OUTPUT_CLASSES'][kind]
CAT['OUTPUT_CLASSES'][kind]=CAT['OUTPUT_CLASSES']['released_archive_prism']
try:
 errors=m['full_check'](G,DL,CT,None)
 assert any('reviewed artifact kind: strict_file' in x for x in errors),errors
finally:CAT['OUTPUT_CLASSES'][kind]=old
print("Existing-valid-subtype swap refused by independent inventory declaration")
# B11 floor omission, leaving graph's pass edge untouched.
for k in ("B11.qwen","B11.relboole","B11.relprism"):
 old=CAT['TASK_ASSETS'][k]
 CAT['TASK_ASSETS'][k]=(tuple(x for x in old[0] if x!='B3'),old[1],old[2])
 try:
  errors=m['full_check'](G,DL,CT,None)
  assert any("B3" in x and "operand" in x for x in errors),errors
 finally:CAT['TASK_ASSETS'][k]=old
 print("Missing exact parent numerical floor refused",k)
print("No model jobs.")
