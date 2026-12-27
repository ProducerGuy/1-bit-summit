"""Reconcile exact archive coverage; never equate a hash or test with a fresh read.
Usage: python build_coverage.py ARCHIVE CURRENT PRIOR_PRIOR_FROZEN CHECKER_TSV WIRING_TSV SCIENCE_TSV OUTPUT
The lane manifests describe what reviewers actually read. Prior manifest describes
prior evidence, not a new full read. The archive itself sets the file universe.
"""
import csv,hashlib,sys,zipfile,collections
from pathlib import Path
archive,root,prior,ck,wi,sc,rootread,out,*extra=map(Path,sys.argv[1:])
def sha(b):return hashlib.sha256(b).hexdigest()
def table(p):return list(csv.DictReader(p.open(encoding='utf-8',newline=''),delimiter='\t'))
prior_rows={r['path']:r for r in table(prior/'docs/research/repair-19-support/coverage.tsv')}
fresh={};lane_delta={}
for manifest in (ck,wi,sc,rootread,*extra):
 for r in table(manifest):
  status=r.get('status',r.get('scope',r.get('coverage',r.get('reading',''))))
  if status in ('fresh full read','full source read','full','FULL') or status.startswith(('archived log read in full','full source read (','fresh full read (','fresh full sequential read')):
   fresh[r.get('path',r.get('file'))]=(r['sha256'],'full read',manifest.name)
  elif 'generated exact bytes verified' in status:
   fresh[r.get('path',r.get('file'))]=(r['sha256'],'generated exact verification',manifest.name)
  else: lane_delta[r.get('path',r.get('file'))]=(r['sha256'],status,manifest.name)
# These are generated rows checked exhaustively mechanically, not proof of
# every underlying assertion. Authored reviewed tables are left delta/partial.
generated={'docs/research/consensus-20-replay/ground_register.log'}
exact_row_delta={'docs/plans/reviewed-dependencies.tsv','docs/plans/reviewed-operands.tsv','docs/plans/reviewed-scopes.tsv','docs/plans/research-amendments.json','docs/plans/research-citation-register.json','docs/plans/contract.sha256','docs/research/repair-19-support/coverage.tsv'}
outrows=[]; count=collections.Counter()
with zipfile.ZipFile(archive) as z:
 for item in z.infolist():
  if item.is_dir():continue
  rel=item.filename.split('/',1)[1]; b=z.read(item)
  h=sha(b)
  if (root/rel).read_bytes()!=b:raise SystemExit('frozen archive mismatch '+rel)
  prev=prior/rel; old=prev.read_bytes() if prev.is_file() else None
  last=prior_rows.get(rel)
  if rel in fresh and fresh[rel][0]==h:
   status,evidence=fresh[rel][1:]
  elif rel in generated:
   status,evidence='generated exact verification','independent byte-reproduced grounding log'
  elif old==b and last and last['sha256']==h:
   status,evidence='exact prior coverage carried','earlier Repair19 coverage: '+last['coverage']+'; '+last['evidence']
  elif rel in exact_row_delta:
   status,evidence='row/delta and validation review','reviewed changed rows, complete mechanical validation; not fresh semantic read of every row'
  elif rel in lane_delta and lane_delta[rel][0]==h:
   status,evidence='prior content plus current delta/context','lane manifest: '+lane_delta[rel][1]
  elif old is not None and b.startswith(old):
   status,evidence='prior content plus current delta/context','exact earlier bytes plus reviewed appended archive correction'
  elif rel in ['README.md','docs/directive-ledger.md','docs/damage-table.md','docs/research-queue.md','docs/research/consensus-19-replay/peer-readme.md','docs/research/second-reviewer-repair-19.md']:
   status,evidence='prior content plus current delta/context','root reviewed diff and source; prior manifest'
  else:
   status,evidence='coverage not certified','no exact fresh or carried complete source record'
  count[status]+=1
  outrows.append([rel,len(b),len(b.splitlines()),h,sha(old) if old is not None else '',status,evidence])
with out.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['path','bytes','lines','sha256','prior_sha256','coverage','evidence']);w.writerows(sorted(outrows))
print('Files in exact archive:',len(outrows))
for k,v in sorted(count.items()):print(k,':',v)
for r in outrows:
 if r[-2]=='coverage not certified':print('UNCERTIFIED',r[0])
