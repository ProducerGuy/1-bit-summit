"""Create the complete local repair snapshot, preserving all original files and checking every archive byte."""
import hashlib, pathlib, sys, zipfile
root, old, dst=map(pathlib.Path,sys.argv[1:4])
def digest(x):return hashlib.sha256(x).hexdigest()
def files(r):
 return {p.relative_to(r).as_posix():p for p in r.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.suffix!='.pyc'}
before,after=files(old),files(root)
assert not set(before)-set(after),set(before)-set(after)
manifest=root/'docs/research/repair-21-support/snapshot-changes.tsv'
with manifest.open('w') as f:
 f.write('path\tstatus\tbefore_sha256\tafter_sha256\n')
 for rel in sorted(set(after)|set(before)):
  if rel==manifest.relative_to(root).as_posix():continue
  a=before[rel].read_bytes() if rel in before else None
  b=after[rel].read_bytes() if rel in after else None
  if a!=b:f.write(rel+'\t'+('ADDED' if a is None else 'MODIFIED')+'\t'+(digest(a) if a is not None else '')+'\t'+digest(b)+'\n')
after=files(root)
dst.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for rel,p in sorted(after.items()):
  z.write(p,root.name+'/'+rel)
 z.comment=b'Repair 21 snapshot based on 4b5c2110a6027326f8081c4342367113971dab6a; independent review pending'
with zipfile.ZipFile(dst) as z:
 assert z.testzip() is None
 assert len(z.infolist())==len(after)
 for rel,p in after.items():assert z.read(root.name+'/'+rel)==p.read_bytes(),rel
print('Archive verified:',dst.name)
print('All original files retained:',len(before),'of',len(before))
print('ZIP file count:',len(after),'bytes:',dst.stat().st_size)
print('SHA-256:',digest(dst.read_bytes()))
