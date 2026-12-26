"""Exact file-by-file reconciliation, not a substitute for reading.
Prior read coverage applies only to byte-identical members of the pinned archive.
Classifications of changed files are authored observations in the repair report and
agent manifests, not inferred from hash equality alone. Generated evidence is
separate from source reading. Run before packaging; output excludes itself.
"""
import csv,hashlib,sys
from pathlib import Path
root=Path(__file__).resolve().parents[3]; out=Path(__file__).with_name('coverage.tsv')
prior={r['path']:r for r in csv.DictReader(Path(__file__).with_name('prior-review').joinpath('full_coverage.tsv').open(),delimiter='\t')}
historical='docs/research/repair-19-support/historical/PLAN-911ad9d.md'
science={x['path'] for x in csv.DictReader((root/'docs/research/consensus-19-replay/science-source-manifest.tsv').open(),delimiter='\t')}
support={x['path']:x for x in csv.DictReader(Path(__file__).with_name('support-source-read.tsv').open(),delimiter='\t')}
wiring={'docs/plans/'+n for n in ('shared-rules.md','conversion-track.md','map-track.md','inventory.md')}|{'docs/'+n for n in ('damage-table.md','trials.md','ranked-work.md','ruler-spec.md','repair-candidates.md')}
reg={'docs/plans/reviewed-'+x+'.tsv' for x in ('dependencies','operands','scopes','source-claims')}
generated={'docs/plans/'+x for x in ('contract.py','contract.sha256','crosswalk.md','workflow.json','workflow_check.txt','research-amendments.json','research-citation-register.json')}
root_changed={'README.md','PLAN.md','docs/ideas.md','docs/plans/closure-ledger.md','docs/research-queue.md','docs/research/consensus-18-replay/archive_moved_blocks.py','scripts/toy/exp_gain.py','scripts/toy/exp_twosided.py','docs/plans/research_citations.py','docs/research/second-reviewer-repair-19.md'}
seen=set(); counts={}; records=[]
for p in sorted(root.rglob('*')):
 if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc' or p==out:continue
 rel=p.relative_to(root).as_posix(); seen.add(rel); data=p.read_bytes(); sha=hashlib.sha256(data).hexdigest(); old=prior.get(rel); status=''; evidence=''
 if old and old['sha256']==sha:
  status='prior exact content'; evidence='5a4a999 prior-review/full_coverage.tsv; verified bytes unchanged, not a fresh reread'
 elif rel in generated:
  status='generated verification'; evidence='exact generation/census + independent declarations and source anchors; see report'
 elif rel in reg:
  status='semantic exact-row read';evidence='source-register-coverage.md and exact row annotations, wiring_source_claims.log'
 elif rel in wiring:
  status='complete source and final delta review'; evidence='wiring_notes.md, source-register-coverage.md and latest inventory X4 row/typed-port review'
 elif rel=='docs/plans/workflow.py' or rel=='docs/plans/catalogue.py':
  status='complete source coverage plus final delta';evidence='peer-readme.md, architecture and science exact-hash replays; no separate fresh full frozen reread'
 elif rel in science or rel==historical:
  status='complete source and final delta review';evidence='science-source-manifest.tsv and historical PLAN whole 1466 lines peer-read record'
 elif rel in root_changed:
  status='previous full read plus current complete source/delta';evidence='base full_coverage.tsv and root reviewed all edits or new authored source'
 elif rel.startswith('docs/research/repair-19-support/prior-review/') or rel=='docs/research/integration-review-5a4a999-second-reviewer.md':
  status='prior reviewer authored/read';evidence='exact prior review and witnesses, preserved separately'
 elif rel in support and support[rel]['sha256']==sha:
  status='fresh complete support source read';evidence='support-source-read.tsv, independently reread exact file hash'
 elif rel=='docs/research/repair-19-support/coverage_manifest.py':
  status='complete source and final delta review';evidence='peer full earlier source plus root exact final read-manifest delta'
 elif rel.endswith(('.log','.tsv','.json','.sha256','.exit','.jsonl','.patch')) or rel in {'docs/research/repair-19-support/baseline-label-diff.txt','docs/research/repair-19-support/final-headers-frozen-sha.txt','docs/research/repair-19-support/pre-header-source-sha.txt','docs/research/repair-19-support/final-header-label-diff.txt'}:
  status='generated evidence';evidence='produced by cited test or census; output not classified as newly reread narrative source'
 elif rel.endswith(('.py','.md')):
  status='new authored or replay source';evidence='assigned author and peer source/targeted review; see per-lane evidence, not independent full reread claim'
 else:
  status='review status unestablished';evidence='not counted as read by hashing alone'
 counts[status]=counts.get(status,0)+1
 try:lines=len(data.decode('utf-8').splitlines())
 except UnicodeDecodeError:lines='binary'
 records.append(dict(path=rel,bytes=len(data),lines=lines,sha256=sha,prior_sha256=old['sha256'] if old else '',coverage=status,evidence=evidence))
missing=sorted(set(prior)-seen); assert not missing,missing
with out.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]),delimiter='\t');w.writeheader();w.writerows(records)
print('All original archive paths retained:',len(prior));print('Coverage classifications:',counts);print('Inventory rows:',len(records),'excludes coverage.tsv itself')
