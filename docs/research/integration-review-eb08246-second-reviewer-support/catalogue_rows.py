"""Entry register, not an independent proof of semantic correctness.
Usage: catalogue_rows.py current_repo previous_repo outdir
Inspects every row and writes exact old/current values plus the immutable graph parity result.
"""
import pathlib,sys,runpy,csv,ast
root,prev,out=map(pathlib.Path,sys.argv[1:])
p=root/'docs/plans/catalogue.py'; q=prev/'docs/plans/catalogue.py'
c=runpy.run_path(str(p)); old=runpy.run_path(str(q))
def rows(path):
 tree=ast.parse(path.read_text())
 return {a.targets[0].id:{ast.literal_eval(k):k.lineno for k in a.value.keys} for a in tree.body if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and isinstance(a.value,ast.Dict)}
line=rows(p)
start_issues={'INIT.A4.1Lr':'INV/F3: only covariance floor; conversion A4.1 items 1-4', 'INIT.A4.3':'INV/F3: pilot lock does not itself name admitted proxy model; conversion A4.3; inventory row 72', 'INIT.A5.check350':'INV/F3: F2 binds main targets, not the engineering model; conversion A5 item 3; inventory row 71', 'INIT.A4.4pilot':'P1-08/F1: common baseline must use KL; conversion A4.4', 'INIT.a47':'N11-01/F2: optional start route, explicit plain scope; conversion A4.7'}
asset_issues={'A4.1Lf':'INV/F3 both canonical floors', 'A4.1Lr':'INV/F3 both canonical floors', 'A4.3':'INV/F3 proxy initializer', 'A5.check350':'INV/F3 engineering initializer', 'A1.1':'INV/F3 missing B1 exact checkpoint', 'B3.parity':'INV/F3 missing B1 exact checkpoint', 'A5.lfm2.pin':'INV/F3 missing source checkpoint', 'A5.lfm3.pin':'INV/F3 missing source checkpoint', 'B2.screen':'INV/F3 candidate corpus, not B1 as screen subject', 'A4.5train':'P1-08/F1 exact directly bound initializer not merely ancestor', 'A4.4arm0':'P1-08/F1 exact directly bound initializer', 'A4.4pilot':'P1-08/F1 fixed KL baseline'}
for k in c['TASK_ASSETS']:
 if k=='B6model' or k.endswith('.discmodel'): asset_issues[k]='INV/F3 missing LABEL_TOOL model subject'
 if k in ('B11.qwen','B11.relboole','B11.relprism','B11.lfm2','B11.lfm3'): asset_issues[k]='INV/F3 require composite exact parent/child identity and parity in manifest; existing subject record is indirect'
def reference(k):
 if k.startswith('INIT.'):
  if k.startswith(('INIT.rep',)): return 'conversion A6; shared 2C item 9 (initializers)'
  if k.startswith(('INIT.lfm','INIT.A5')): return 'conversion A5; shared 2C item 9 (initializers)'
  if k.startswith(('INIT.rec','INIT.A3','INIT.early','INIT.late')): return 'conversion A3; shared 2C item 9 (initializers)'
  return 'conversion A1/A4; shared 2C item 9 (initializers)'
 if k.startswith(('TDATA.','CKPT.','ONGEN.','ONDESC.','VA_')):return 'shared 2C item 9 (training data, versions); conversion A1.5/A3-A6'
 if k.startswith(('H_','HONLY','R_SCORE','CLAIM_CAND')):return 'shared section 3 rule 11; conversion H'
 if k.startswith(('B','MAP','CHILD','PARENT_','X2','X3','X4','X5','ROLE','SITES','ATLAS')): return 'map B1-B13; shared 2C item 9; shared section 5'
 if k.startswith(('A','REC_','REPL','ARM','STAGE','START','RACE','RUNG','F','T','QUAL')):return 'matching conversion step or trophy; shared 2C item 9'
 return 'shared rules / inventory admission; source-specific check not certified'
def val(t,k,v):
 if t=='STARTS':return start_issues.get(k,'No additional issue found in grouped start-template comparison; not per-instance identity proof.')
 if t=='TASK_ASSETS':return asset_issues.get(k,'Training-state, retention, subject-reference checked structurally; no independent exhaustive subject-semantic certification.')
 if t=='OUTPUT_CLASSES':
  if k.startswith('released_binary_'):return 'INV/F3 remove unsupported strict-format classification from generic released comparator kind'
  if k.startswith(('replica_file_','replica_archive_')):return 'INV/F3 input-only class label for generated outputs; align inventory 1A row 47 or correct classes'
  return 'Class membership and row coverage checked; grouped subtype inspection, no exhaustive independent semantic certification.'
 if t=='SIGNATURES':
  if k in asset_issues: return asset_issues[k]
  if k in ('A2.3','A2.3.boole','A4.1Lf'):return 'P1-04 intervention and floor signatures confirmed; other subject obligations separate'
  if k.startswith('HONLY_CLAIM.'):return 'N10-01 corrected endpoint predicate'
 if t=='INTERFACES' and k.startswith(('CKPT.','TDATA.','RECIPE_SEL','START_CAND')):return 'P1-08/F1 or N11-01/F2: typed declarations equal graph, instance route/selection defect remains'
 return 'Graph/catalogue equality checked by baseline; semantic review grouped, not independently certified row-by-row.'
def prev_proj(t,v):
 if t=='SIGNATURES':return (v[0],v[1],v[4],v[5],v[6])
 if t=='INTERFACES':return (v[0],v[1],tuple(r[0] for r in v[2]))
 return v
out.mkdir(exist_ok=True,parents=True)
for t in ('STARTS','OUTPUT_CLASSES','TASK_ASSETS','SIGNATURES','INTERFACES','RELEASES'):
 with (out/(t.lower()+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['key','catalogue_line','current_value','previous_value','change_on_old_fields','source_group','finding_or_review_limit'])
  for k,v in c[t].items():
   o=old.get(t,{}).get(k)
   d='new' if o is None else ('expanded or unchanged' if prev_proj(t,v)==o else 'changed')
   w.writerow([k,line[t][k],repr(v),repr(o),d,'inventory 1A; '+reference(k),val(t,k,v)])
  for k in sorted(set(old.get(t,{}))-set(c[t])):
   w.writerow([k,'','REMOVED',repr(old[t][k]),'removed',reference(k),'replaced by per-arm initializers' if k=='INIT.race' else 'review required'])
 print(t,len(c[t]),'entries; old',len(old.get(t,{})))
