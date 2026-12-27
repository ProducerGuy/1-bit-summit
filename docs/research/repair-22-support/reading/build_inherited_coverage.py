from pathlib import Path
import csv, hashlib, collections, sys
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path('recovery/1-bit-summit-repair21'); new=Path(sys.argv[2]) if len(sys.argv)>2 else Path('integration/repo'); v2=Path(sys.argv[3]) if len(sys.argv)>3 else Path('final-replay-v2/repair22-frozen'); support=new/'docs/research/repair-22-support'; rd=support/'reading'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
counts=lambda p:len(p.read_bytes().splitlines())
records=[]
def add(path,tree,role,kind,detail):
 p=tree/path
 if p.is_file():records.append((path,sha(p),role,kind,detail,counts(p)))
# Explicit record of literal reads done in this repair, not inferred from machine reads.
root_baseline=['README.md','docs/reviewer-prompt.md','docs/directive-ledger.md','docs/plans/closure-ledger.md','docs/plans/shared-rules.md','docs/plans/inventory.md','docs/plans/reviewed-source-claims.tsv','docs/plans/research_citations.py','docs/research/second-reviewer-repair-21.md','docs/research/consensus-20.md','docs/research/repair-21-support/wiring_rulings.md','docs/research/repair-21-support/README.md','docs/research/consensus-20-replay/run_earlier_replay.py','docs/research/consensus-18-replay/whole_suite_mutants_v13.py','docs/research/repair-19-support/whole_suite_mutants_repair19.py','docs/research/repair-21-support/package.py','docs/research/repair-21-support/checker/verify_generated.py','docs/research/consensus-20-replay/p10_mutant_runner.py','docs/research/consensus-20-replay/p10_make_mutant.py','docs/research/consensus-20-replay/p10_make_mutant2.py','docs/research/consensus-20-replay/p10_make_mutant3.py']
for p in root_baseline:add(p,base,'second reviewer','FULL_FRESH','literal full original source')
for p in ['docs/plans/conversion-track.md','docs/plans/shared-rules.md','docs/research/second-reviewer-repair-21.md','docs/research/repair-21-support/wiring_rulings.md','docs/research/repair-21-support/checker/fresh_schedule.py','docs/research/repair-21-support/checker/interaction_prior.py']:
 add(p,base,'supporting reviewer (conversion)','FULL_FRESH','conversion-review.txt original read statement')
for p in ['docs/plans/inventory.md','docs/plans/reviewed-source-claims.tsv']:
 add(p,new,'second reviewer','FULL_FRESH','literal full final source')
for p in ['docs/directive-ledger.md','docs/plans/closure-ledger.md']:
 add(p,new,'second reviewer','FULL_CONTENT_PLUS_DELTA','full original literal read; modified current rows read; unchanged rows reconciled; not a final fresh reread')
for p in ['docs/plans/reviewed-dependencies.tsv','docs/plans/reviewed-operands.tsv']:
 add(p,new,'second reviewer','CHANGED_ROWS_ONLY','all actual modified/added/deleted rows read literally; not full table')
for p,role,kind,detail in [
 ('docs/plans/workflow.py','second reviewer and three supporting reviewers','FULL_CONTENT_PLUS_DELTA','v2 lines 1–2250 grounding, 2251–4500 mapping, 4501–6700 conversion, 6701–8889 second reviewer, then final lines 672,1137,6931,7780–7781,8241 reread; exact delta proof; not whole final byte-identical reread'),
 ('docs/plans/catalogue.py','supporting reviewer (mapping)','FULL_FRESH','1–3681 literal in order; exact final digest'),
 ('docs/plans/conversion-track.md','supporting reviewer (conversion), supporting reviewer (grounding), second reviewer','FULL_CONTENT_PLUS_DELTA','v2 1–694 full literal; final changed line 394 plus context freshly read and reviewed; exact delta; not full final reread'),
 ('docs/plans/map-track.md','supporting reviewer (mapping)','FULL_CONTENT_PLUS_DELTA','1–522; last changed lines 379,495 read literally; earlier full read same unchanged bytes'),
 ('docs/plans/shared-rules.md','supporting reviewer (mapping)','FULL_CONTENT_PLUS_DELTA','1–336; line 82 last amendment read literally; earlier full read same unchanged bytes'),
 ('docs/plans/contract.py','supporting reviewer (mapping) and second reviewer','FULL_FRESH','v2 full literal 1–8741, exact unchanged digest through final; also separately regenerated and byte-verified'),
 ('docs/plans/crosswalk.md','second reviewer','GENERATED_VERIFIED','regenerated and compared every byte; no full literal read of this generated artifact'),
 ('docs/plans/workflow.json','second reviewer','GENERATED_VERIFIED','regenerated and compared every byte; no full literal read of this generated artifact'),
 ('docs/plans/research-citation-register.json','second reviewer and supporting reviewer (grounding)','GENERATED_VALIDATED','fresh census and reviewed affected dispositions; 2653 pairs, 148 errata and 26 binding identities validated; not all register rows read literally'),
 ('docs/plans/research-amendments.json','supporting reviewer (grounding)','GENERATED_VALIDATED','fresh citation/erratum validation; not all JSON lines read literally'),
 ('docs/plans/contract.sha256','second reviewer','FULL_FRESH','all seven final lines read literally and verified'),
 ('docs/plans/reviewed-dependencies.tsv','supporting reviewers (conversion and grounding)','FULL_FRESH_PARTITIONED','v2 1–1186 conversion and 1187–2662 grounding exact content unchanged in final'),
 ('docs/plans/reviewed-operands.tsv','supporting reviewer (mapping)','FULL_FRESH','v2 1–683 literal full read, exact unchanged final content'),
 ('docs/plans/reviewed-scopes.tsv','supporting reviewer (mapping) and second reviewer','FULL_CONTENT_PLUS_DELTA','v2 1–694 full literal; final single changed purpose row 532 reread; exact delta proof'),
 ('docs/specs/s2-fingerprint.md','supporting reviewer (grounding) and second reviewer','FULL_CONTENT_PLUS_DELTA','v2 1–148 entire file, final changed lines 110–111 and context reread; exact delta proof'),
 ('PLAN.md','supporting reviewer (conversion)','FULL_FRESH','v2 exact unchanged 1–1437 literal full read including bibliography; external references not freshly fetched')]:add(p,new,role,kind,detail)
for r in csv.DictReader((rd/'grounding-read-record.tsv').open(),delimiter='\t'):
 if r['reading_kind']=='fresh literal full read':
  records.append((r['path'],r['sha256'],'supporting reviewer (grounding)','FULL_FRESH',r['snapshot']+' '+r['line_start']+'–'+r['line_end'],int(r['line_end'])))
for r in csv.DictReader((rd/'mapping-read-record.tsv').open(),delimiter='\t'):
 if r['path'].startswith('docs/') and r['coverage']=='FULL_FRESH':
  p=base/r['path']
  if p.exists():records.append((r['path'],r['sha256'],'supporting reviewer (mapping)','FULL_FRESH',r['revision']+' '+r['lines'],counts(p)))
# Earlier literal v2 reads where an exact, separately reviewed delta followed.
for p,role,kind,detail in [('docs/plans/workflow.py','second reviewer and three supporting reviewers','FULL_FRESH_PARTITIONED','1–8889 combined complete v2 literal'),('docs/plans/conversion-track.md','supporting reviewer (conversion)','FULL_FRESH','1–694 literal v2'),('docs/plans/reviewed-scopes.tsv','supporting reviewer (mapping)','FULL_FRESH','1–694 literal v2'),('docs/specs/s2-fingerprint.md','supporting reviewer (grounding)','FULL_FRESH','1–148 literal v2')]:add(p,v2,role,kind,detail)
# Source names, exact hashes and line claims explicitly supplied in conversion-final-core-read.txt.
for l in (rd/'conversion-final-core-read.txt').read_text().splitlines():
 if l.startswith('| ') and '.py | 1–' in l:
  _,name,line,digest,_=[x.strip() for x in l.split('|')]; path='scripts/'+name; f=new/path
  assert sha(f)==digest,(path,digest);records.append((path,digest,'supporting reviewer (conversion)','FULL_FRESH','complete literal source '+line+'; source unchanged from Repair21, not executed',counts(f)))
# Explicit retained historical full-read statements by supporting reviewers.
for rel,role in [('mapping-final-core-read.txt','supporting reviewer (mapping)'),('conversion-final-core-read.txt','supporting reviewer (conversion)')]:
 for l in (rd/rel).read_text().splitlines():
  if l.startswith('| ') and '.md | 1–' in l:
   _,name,line,digest,_=[x.strip() for x in l.split('|')]; path='docs/research/'+name; f=new/path
   assert sha(f)==digest,(path,digest);records.append((path,digest,role,'FULL_FRESH','complete literal source '+line+'; retained historical record',counts(f)))
if (new/'docs/plans/workflow_check.txt').read_text().rstrip().endswith('Static and synthetic only; no model was run.'):
 add('docs/plans/workflow_check.txt',new,'second reviewer','GENERATED_VALIDATED','exact complete frozen checker run; machine output, not literal full reread')
with (rd/'explicit-read-record.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['path','sha256','role','coverage','evidence','line_count']);w.writerows(records)
prior={r['path']:r for r in csv.DictReader((base/'docs/research/repair-21-support/coverage.tsv').open(),delimiter='\t')}
prior_delta={r['path']:r for r in csv.DictReader((base/'docs/research/repair-21-support/snapshot-changes.tsv').open(),delimiter='\t')}
by=collections.defaultdict(list)
for r in records:by[(r[0],r[1])].append(r)
# Enumerate exact original files, not claims to have read them.
old={str(p.relative_to(base)):p for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
assert len(old)==1228
out=[]
for path,p in sorted(old.items()):
 q=new/path; assert q.is_file(),path
 a,b=sha(p),sha(q); changed=a!=b
 matches=by[(path,b)]; direct=[x for x in matches if x[3] in ('FULL_FRESH','FULL_FRESH_PARTITIONED')]
 mixed=[x for x in matches if x[3]=='FULL_CONTENT_PLUS_DELTA']; generated=[x for x in matches if x[3].startswith('GENERATED_')]; partial=[x for x in matches if x[3]=='CHANGED_ROWS_ONLY']
 if direct:kind='FRESH_FULL_EXACT';evidence='; '.join(x[2]+': '+x[4] for x in direct)
 elif mixed:kind='FULL_CONTENT_PLUS_DELTA';evidence='; '.join(x[2]+': '+x[4] for x in mixed)
 elif generated:kind='GENERATED_VALIDATED_NOT_FULL_READ';evidence='; '.join(x[4] for x in generated)
 elif partial:kind='CHANGED_ROWS_ONLY';evidence='; '.join(x[4] for x in partial)
 else:kind='NOT_FRESH_REREAD_IN_REPAIR22';evidence='No fresh full-read record for this exact path and content; retained, not treated as read'
 earlier=prior.get(path,{}); delta=prior_delta.get(path,{})
 previous=('Repair21 coverage.tsv: '+earlier['coverage']+'; '+earlier['evidence']) if earlier.get('sha256')==a else ('Repair21 snapshot-changes.tsv: '+delta.get('status','')+' (inventory/identity only)') if delta.get('after_sha256')==a else 'No exact matching entry in the two prior manifests; no reading claim'
 out.append((path,p.stat().st_size,q.stat().st_size,counts(q),a,b,'MODIFIED' if changed else 'UNCHANGED',kind,evidence,previous))
with (rd/'inherited-file-coverage.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['path','original_bytes','final_bytes','final_line_count','original_sha256','final_sha256','retention','repair22_reading_status','repair22_evidence','prior_record_exact_original_content']);w.writerows(out)
print('Original retained:',len(out)); print('Change counts:',collections.Counter(r[6] for r in out));print('Read counts:',collections.Counter(r[7] for r in out))
