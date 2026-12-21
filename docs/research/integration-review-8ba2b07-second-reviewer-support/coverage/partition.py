from pathlib import Path
import hashlib,json,csv,collections,re
root=Path('1-bit-summit-8ba2b07')
out=Path('exhaustive_8ba2b07')
files=[]
for p in sorted(root.rglob('*')):
 if not p.is_file():continue
 b=p.read_bytes();f=p.relative_to(root).as_posix();files.append({'path':f,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'lines':len(b.decode().splitlines())})
# Root current normative text and latest consensus. Agent 1 current executable and generated graph, focused on exact entries
assign={k:[] for k in ['root','code','research_a','research_b','history_a','history_b','history_c']}
for r in files:
 p=r['path']
 if p.startswith('docs/plans/') and p.split('/')[-1] in {'workflow.py','contract.py','contract.sha256','catalogue.py','workflow.json','crosswalk.md','workflow_check.txt'}: assign['code'].append(r)
 elif not p.startswith('docs/research/') and not p.startswith('results/') and not p.startswith('scripts/'):assign['root'].append(r)
 elif p.startswith('docs/research/batch-') and (m:=re.match(r'docs/research/batch-(\d+)',p)):
  assign['research_a' if int(m[1])<=7 else 'research_b'].append(r)
 elif p.startswith('docs/research/rulings-') or p in ('docs/research/bonsai-2-5-whitepaper-notes.md','docs/research/pipette-quality-rows.md','docs/research/fingerprint-displacement-reading.md'):
  assign['research_a'].append(r)
 elif p.startswith('results/') or p.startswith('scripts/'):
  assign['research_a'].append(r)
 elif p.startswith('docs/research/consensus-15'):
  assign['root'].append(r)
 else:
  # preserve related support files when possible; history groups balanced by size
  pass
used={r['path'] for rows in assign.values() for r in rows}
unassigned=[r for r in files if r['path'] not in used]
# group logically then balance
groups=collections.defaultdict(list)
for r in unassigned:
 k=r['path'].split('/')[2]
 if k.endswith('-support'):k=k[:-8]
 elif k.endswith('.md'):k=k[:-3]
 groups[k].append(r)
for k,rows in sorted(groups.items(),key=lambda item:sum(r['bytes'] for r in item[1]),reverse=True):
 # split large support directories across histories if needed
 if sum(r['bytes'] for r in rows)>900000:
  for r in sorted(rows,key=lambda r:r['bytes'],reverse=True):
   bucket=min(['history_a','history_b','history_c'],key=lambda a:sum(x['bytes'] for x in assign[a]));assign[bucket].append(r)
 else:
  bucket=min(['history_a','history_b','history_c'],key=lambda a:sum(x['bytes'] for x in assign[a]));assign[bucket].extend(rows)
# balance research_a using extra files within research_b where coherent if needed (show distribution)
assert sum(len(x) for x in assign.values())==len(files)
assert len({r['path'] for rows in assign.values() for r in rows})==len(files)
for k,rows in assign.items():
 # put prompts/comparison before research details, core plan before other docs
 if k=='root':
  priority=['docs/research/consensus-15.md','docs/plans/closure-ledger.md','docs/plans/shared-rules.md','docs/plans/conversion-track.md','docs/plans/map-track.md','docs/plans/inventory.md','PLAN.md']
  rows.sort(key=lambda r:(priority.index(r['path']) if r['path'] in priority else 100,r['path']))
 else:rows.sort(key=lambda r:r['path'])
 (out/f'{k}_assignment.json').write_text(json.dumps(rows,indent=2))
 print(k,len(rows),sum(r['bytes'] for r in rows),sum(r['lines'] for r in rows))
