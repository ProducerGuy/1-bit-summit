"""Enumerate the full catalogue/crosswalk, compare each row with the graph,
report schema holes and path references. Structural, not a semantic proof."""
import ast, collections, importlib.util, pathlib, re, sys
root=pathlib.Path(sys.argv[1]).resolve(); p=root/'docs/plans/workflow.py'
s=importlib.util.spec_from_file_location('wf',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
cat=m.CAT; cpath=p.with_name('catalogue.py'); xwp=p.with_name('crosswalk.md')
print('catalogue size',[(k,len(cat[k])) for k in ('SIGNATURES','INTERFACES','RELEASES')])
print('checker comparison',m.catalogue_rules(m.N,m.DECL,m.CT))
print('node roles',collections.Counter(d['role'] for d in m.DECL.values()))
print('node families, lineages',collections.Counter((d['fam'],d['lin']) for d in m.DECL.values()))
# Detect duplicate literal keys prior to dict execution.
for a in ast.parse(cpath.read_text()).body:
 if isinstance(a,ast.Assign) and isinstance(a.value,ast.Dict):
  keys=[ast.literal_eval(x) for x in a.value.keys]
  print('duplicate keys',a.targets[0].id,[k for k,v in collections.Counter(keys).items() if v>1])
lines=xwp.read_text().splitlines()
def rowcells(l): return [c.strip() for c in l.strip().strip('|').split('|')]
row1={}; row2={}; section=0; issues=[]
for n,l in enumerate(lines,1):
 if l.startswith('## 1.'): section=1
 if l.startswith('## 2.'): section=2
 if not l.startswith('|'): continue
 c=rowcells(l)
 if c[0] in ('Port','Task','---'): continue
 target=row1 if section==1 else row2
 if c[0] in target: issues.append(('duplicate',n,c[0]))
 target[c[0]]=(n,c)
print('crosswalk interface rows',len(row1),'missing/extra',sorted(set(row1)^set(cat['INTERFACES'])))
md={k for k,d in m.DECL.items() if d['ops'] & m.MODEL_OPS}
print('outside-port rows',len(row2),'missing/extra model task',sorted(set(row2)^md))
for k,(n,c) in row1.items():
 if k not in cat['INTERFACES']: continue
 _,prods,reads=cat['INTERFACES'][k]
 if c[2].split(', ')!=list(prods): issues.append(('producer order/content',n,k))
 actual=dict()
 for q in c[3].split('; '):
  if q=='none': continue
  k2=q.split(' (')[0]
  match=re.search(r' \(([^()]*)\)$',q)
  actual[k2]=set(match[1].split(', ')) if match else set()
 for r in reads:
  if actual.get(r)!=m.DECL[r]['ops']: issues.append(('reader operations',n,k,r,actual.get(r),m.DECL[r]['ops']))
 src=', '.join(sorted({m.DECL[x]['role'] for x in prods}))
 dst=', '.join(sorted({m.DECL[x]['role'] for x in reads})) if reads else 'none'
 if c[4]!=src+' to '+dst: issues.append(('roles',n,k,c[4],src+' to '+dst))
 d=m.DECL[k]
 scope=', '.join([d['fam']]+([d['lin']] if d['lin']!='none' else []))
 if c[5]!=scope: issues.append(('scope',n,k,c[5],scope))
for k,(n,c) in row2.items():
 if k not in m.DECL: continue
 d=m.DECL[k]
 exp=(d['role'],', '.join(sorted(d['ops'])),', '.join(sorted(d['ra'])),d['floor'] or 'none')
 if tuple(c[1:5])!=exp: issues.append(('outside fields',n,k,c[1:5],exp))
print('crosswalk field issues',issues)
# Reproduce check's exact parser on malicious copies without touching original.
def xwcheck(lines):
 txt='\n'.join(lines)
 sec=txt.split('## 1. Typed interfaces')[1].split('\n## ')[0]
 rows={}
 for line in sec.splitlines():
  cells=rowcells(line)
  if len(cells)==7 and cells[0] not in ('Port','---'):
   rows[cells[0]]=(sorted(cells[2].split(', ')),sorted(x.split(' (')[0] for x in cells[3].split('; ')) if cells[3]!='none' else [])
 return rows=={k:(sorted(p),sorted(r)) for k,(_,p,r) in cat['INTERFACES'].items()}
for name,change in [
 ('C01 wrong asset class, scope and role',lambda ls: [x.replace('Training data port: admitted raw text of one training context','Score artifacts: sealed scores').replace('dev to dev | qwen, formula','evaluator to dev | lfm3, boole') if x.startswith('| TDATA.conf.raw |') else x for x in ls]),
 ('C02 wrong requiredness and reader ops',lambda ls:[x.replace('required when the reader\'s registered objective uses this component','optional always').replace('pack, readTD, teacherQ, trainF','score') if x.startswith('| TDATA.conf.raw |') else x for x in ls]),
 ('C03 delete all per-task requirements',lambda ls:ls[:next(i for i,x in enumerate(ls) if x.startswith('## 2.'))]),
 ('C04 duplicate contradictory row',lambda ls:ls[:row1['TDATA.conf.raw'][0]-1]+[ls[row1['TDATA.conf.raw'][0]-1].replace('Training data port','Score artifacts')]+ls[row1['TDATA.conf.raw'][0]-1:])]:
 print(name,'ACCEPTED' if xwcheck(change(lines)) else 'REJECTED')
for x in sorted((root/'docs/specs').glob('*.md')):
 matches=[]
 for n,l in enumerate(x.read_text().splitlines(),1):
  for ref in re.findall(r'`((?:\.\.?/)[^`]+?\.md)`',l):
   if not (x.parent/ref).exists(): matches.append((n,ref))
 print('S06 path scan',x.name,matches)
