"""Enumerate the reviewed rows, compared with eb08246, and retain their literal declarations.
Review decisions are explicit below, not inferred from the checker passing."""
import ast,csv,runpy,sys
from pathlib import Path
root,old,dest=map(Path,sys.argv[1:4])
p=root/'docs/plans/catalogue.py'; wpath=root/'docs/plans/workflow.py'
cat=runpy.run_path(str(p)); before=runpy.run_path(str(old/'docs/plans/catalogue.py'))
w=runpy.run_path(str(wpath))
def lines(path,t):
 for n in ast.parse(path.read_text()).body:
  if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id==t for x in n.targets) and isinstance(n.value,ast.Dict):
   return {k.value:k.lineno for k in n.value.keys if isinstance(k,ast.Constant)}
 return {}
rows=[]
def emit(t,k,v,ln,status,reason,src):
 rows.append([t,k,ln,status,src,reason,repr(v)])
def record(t,k,v,default,source):
 status,reason=judgements.get((t,k),('accept',default))
 emit(t,k,v,lines(p,t).get(k,'removed'),status,reason,source)
judgements={}
def flag(t,ks,reason,status='change'):
 for k in ks:judgements[t,k]=(status,reason)
flag('TASK_ASSETS',['A1.4','A2.3','A2.3.boole','A2.3pre','A2.3pre.boole','B4d','B4d.boole','A4.1Lf.cov','A4.1Lf.rtn'],'INV: exact comparison subject set missing; see review')
flag('COMPOSITES',['SELECTED_SET'],'INV: actual plain compared set, not optional map candidates')
flag('COMPOSITES',['CLAIM_CAND.qwen'],'INV: exactly one cohort and its parent, not all three alternative lineages')
flag('COMPOSITES',['T6_REG'],'clarify family and exact entry selection; registry is not one model','clarify')
flag('COMPOSITES',['X5','X5.lfm2','X5.lfm3','X5.relboole','X5.relprism'],'clarify child-only archive identity vs separate parent-path dependency','clarify')
flag('STARTS',['INIT.race.armN','INIT.late','INIT.conf','INIT.recconf.prism','INIT.recconf.boole','INIT.repfresh.T4','INIT.repfresh.T8','INIT.repreplay.T4','INIT.repreplay.T8'],'P1-08: prerequisite names valid; bind exact selected full recipe/checkpoint or award','accept prerequisites; amend fixture semantics')
flag('INTERFACES',['TDATA.race.raw'],'P1-08: conditional raw component is correct for KL+raw, but late raw stage must be registered as well')
flag('SIGNATURES',['A3.confirm.boole'],'P1-08: removing unused on-policy valid, but must support the required label-only recovery recipe')
flag('SIGNATURES',['B1'],'exact source inventory is legitimate; byte inventory is a manifest not a memory-loaded file','accept')
for t in ('STARTS','COMPOSITES'):
 for k,v in cat[t].items():
  if t=='STARTS':
   if k.startswith('INIT.rep'): src='conversion A6; shared 2C initializer/recipe identity'
   elif 'lfm' in k or '350' in k: src='conversion A5 617-633'
   elif 'A3' in k or 'recconf' in k or k in ('INIT.early','INIT.late'):src='conversion A3 388-436'
   elif 'A1' in k:src='conversion A1.5, A1.7'
   elif 'A4.1' in k:src='conversion A4.1 445-455'
   elif 'A4.3' in k:src='conversion A4.3 478-495'
   else:src='conversion A4.4-A4.7 498-611; shared 2C 66-67'
   reason='Exact direct source and applicable lock match the declared initializer; no claim of actual bytes.'
  else:
   if k.startswith(('CHILD','PARENT','B13','X5')):src='map B10, B11, B13; inventory 1A 51'
   elif k.startswith('CLAIM'):src='shared section 3 rule 11; conversion A3/A4/A5'
   elif k=='SELECTED_SET':src='conversion A4.4 551,561'
   elif k=='T6_REG':src='conversion T6 registry and A5'
   else:src='conversion A2.4, F0 and A5 locks; inventory 1A 51'
   reason='Declared component identity matches subject category; exact manifests remain gate obligation.'
  record(t,k,v,reason,src)
for t in ('STARTS','OUTPUT_CLASSES','TASK_ASSETS','SIGNATURES','INTERFACES','RELEASES'):
 for k in sorted(set(cat[t])|set(before[t])):
  v=cat[t].get(k)
  if v==before[t].get(k) or t=='STARTS' and v is not None:continue
  if v is None:
   reason='Removal of superseded per-floor aggregate or nonexistent Boole on-policy context.'
  elif t=='OUTPUT_CLASSES':
   reason='Closed inventory vocabulary pair matches artifact purpose; no automatic claim of format eligibility.'
  elif t=='TASK_ASSETS':
   reason='Named subject or initializer, temporary-state flag and evidence role match source.'
  else:
   reason='Change reflects split floors/pins, objective-specific readers, removal of fictitious Boole on-policy, or narrower release recipients; exact counterexamples separately flagged.'
  source={'OUTPUT_CLASSES':'inventory 1A 26-51 and 1B','TASK_ASSETS':'inventory 1A; map B1/B3/B6/B11/B13; conversion A1/A4/A5','SIGNATURES':'shared 2C 64-69; conversion A1.7/A3.4/A4.1/A4.3/A5','INTERFACES':'shared 2C 65-69; conversion A3/A4.1/A4.4; inventory 1A','RELEASES':'shared 2C 69; section 3 rule 5; corresponding interface','STARTS':'conversion A4.1 448,455'}[t]
  record(t,k,v,reason,source)
# Unchanged incorrect exact-subject declarations found independently.
for k in ['A1.4','A2.3','A2.3.boole','A2.3pre','A2.3pre.boole','B4d','B4d.boole']:
 record('TASK_ASSETS',k,cat['TASK_ASSETS'][k],'','conversion A1.4 254; A2.3 354-363; map B4; S4 2A')
for k,v in w['TEMPLATE_PROFILES'].items():
 if k in ('A3.1','A3.4','A3.confirm.prism','A3.confirm.boole','A4.4armN','A4.5train','A4.7') or k.startswith(('A5.lfm','A6.')):
  status='change'
  reason='P1-08: omitted label-only or full staged recipe / version-specific execution. Existing single-stage component profiles remain valid where applicable.'
 else:
  status='accept'
  reason='Valid named objective profile for this template.'
 src='conversion A3 388-436' if k.startswith('A3') else 'conversion A4.1, A4.4-A4.7 445-611' if k.startswith('A4') else 'conversion A5/A6; shared 2C 65-67'
 emit('TEMPLATE_PROFILES',k,v,lines(wpath,'TEMPLATE_PROFILES').get(k,'1116-1118'),status,reason,src)
for k,v in w['SELECTION_POOLS'].items():
 emit('SELECTION_POOLS',k,v,lines(wpath,'SELECTION_POOLS')[k],'change','P1-08: bind candidate to successful exact selector and version; pool membership alone not a selection','conversion A3 388; A4.5 575-577; A4.7 611')
for k,v in w['RECIPE_KEYS'].items():
 reason='P1-08: bind to a successful exact award or frozen instance ID, not a free objective value or the single current A4.5train'
 emit('RECIPE_KEYS',k,v,lines(wpath,'RECIPE_KEYS')[k],'change',reason,'shared 2C 66; conversion A5 617, A6')
# Inventory 1B: list every pair and kinds using it; closed vocabulary is necessary not sufficient.
inv=root/'docs/plans/inventory.md'; section=False
for i,l in enumerate(inv.read_text().splitlines(),1):
 if l.startswith('### 1B'):section=True
 elif section and l.startswith('#'):break
 if section and l.startswith('|') and not l.startswith('| Class') and not l.startswith('|---'):
  a,b=[x.strip() for x in l.split('|')[1:3]]
  kinds=sorted(k for k,v in cat['OUTPUT_CLASSES'].items() if tuple(v)==(a,b))
  emit('inventory 1B',a+' / '+b,kinds,i,'accept vocabulary','Distinct declared purpose; exact subtype pair used. Composite identity limitations separate.','inventory 1A; corresponding OUTPUT_CLASSES/consumer rows')
with dest.open('w',newline='') as f:
 wr=csv.writer(f,delimiter='\t');wr.writerow(['table','entry','line','ruling','source','reason','declaration']);wr.writerows(rows)
print('Entries:',len(rows))
from collections import Counter
print(Counter(r[0] for r in rows))
