"""Reproducible identity/delta coverage ledger; hashes do not prove semantic reading."""
import csv, hashlib, collections, zipfile, pathlib, sys
archive, prior, package, output = map(pathlib.Path, sys.argv[1:])
old = {r['path']:r for r in csv.DictReader(prior.open(), delimiter='\t')}
sha=lambda b:hashlib.sha256(b).hexdigest()
known=collections.defaultdict(list)
for p in package.rglob('*'):
 if p.is_file(): known[sha(p.read_bytes())].append(str(p.relative_to(package)))
counts=collections.Counter()
with zipfile.ZipFile(archive) as z, output.open('w') as f:
 assert z.testzip() is None
 w=csv.writer(f,delimiter='\t')
 w.writerow(['path','sha256','bytes','lines','coverage_class','carry_forward_source'])
 for i in z.infolist():
  if i.is_dir():continue
  p=i.filename.split('/',1)[1]; b=z.read(i); h=sha(b)
  if p in old:
   c='unchanged_from_prior_full_read' if h==old[p]['sha256'] else 'changed_existing_delta_review'
   src=p+' @8ba2b07'
  elif h in known:
   c='new_byte_identical_prior_review_package';src=';'.join(known[h])
  elif p=='docs/research/integration-review-8ba2b07-second-reviewer.md':
   c='new_prior_review_title_delta';src='Review_8ba2b07_Full.md'
  elif p.endswith('/coverage/research_b_notes.md'):
   c='new_prior_review_punctuation_delta';src='support/coverage/research_b_notes.md'
  else: c='new_content';src=''
  counts[c]+=1
  w.writerow([p,h,len(b),len(b.splitlines()),c,src])
 print('archive SHA256',sha(archive.read_bytes()))
 print('archive commit comment',z.comment.decode())
 print('regular entries',sum(counts.values()))
 for k,v in sorted(counts.items()):print(k,v)
