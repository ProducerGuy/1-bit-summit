"""Read every archive member. Structural/provenance audit, NOT a claim of semantic full-read."""
import ast, collections, csv, difflib, hashlib, json, pathlib, re, sys, zipfile
zpath,root,previous,out=map(pathlib.Path,sys.argv[1:]); out.mkdir(exist_ok=True)
files=[]; issues=[]; texts={}; h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None
 names=z.namelist(); assert len(names)==len(set(names)); prefix=names[0].split('/')[0]+'/'
 print('commit',z.comment.decode(),'archive sha256',h(zpath.read_bytes()))
 for zi in z.infolist():
  if zi.is_dir():continue
  path=zi.filename.removeprefix(prefix); b=z.read(zi); t=b.decode('utf-8'); texts[path]=t
  assert (root/path).read_bytes()==b,path
  typ=pathlib.Path(path).suffix; checks=['UTF8','CRC','extracted byte equality']
  old=previous/path; prev='new' if not old.exists() else 'unchanged' if old.read_bytes()==b else 'changed'
  try:
   if typ=='.py': ast.parse(t,filename=path); checks.append('AST parses')
   elif typ=='.json': json.loads(t); checks.append('JSON parses')
   elif typ in ('.csv','.tsv'):
    rows=list(csv.reader(t.splitlines(),delimiter='\t' if typ=='.tsv' else ',')); checks.append('parsed %s delimited records'%len(rows))
  except (SyntaxError,ValueError,csv.Error) as e: issues.append((path,'parse',str(e)))
  files.append((path,len(b),len(t.splitlines()),h(b),prev,'; '.join(checks)))
print('files',len(files),'bytes',sum(f[1] for f in files),'lines',sum(f[2] for f in files),'revision classes',dict(collections.Counter(f[4] for f in files)))
print('suffix counts',dict(collections.Counter(pathlib.Path(f[0]).suffix for f in files)))
# Resolve all exact relative path references expressed in backticks in present planning-authority files; all historical ones are separately logged, not treated as current instructions.
refrows=[]
for p,t in texts.items():
 if not p.endswith('.md'):continue
 for n,line in enumerate(t.splitlines(),1):
  for s in re.findall(r'`((?:\.\.?/)+[^`\n]+)`',line):
   if ' ' in s or '{' in s:continue
   s=s.split('#')[0].rstrip('.,'); match=(root/pathlib.Path(p).parent/s).exists(); refrows.append((p,n,s,match))
# Current plan source and count references.
plan=texts['PLAN.md']; S={int(x) for x in re.findall(r'^- S(\d+)\.',plan,re.M)}; C={int(x) for x in re.findall(r'^\| C(\d+) \|',plan,re.M)}
print('S definition count',len(S),'range',min(S),max(S),'missing',sorted(set(range(1,max(S)+1))-S))
print('C definition count',len(C),'range',min(C),max(C),'missing',sorted(set(range(1,max(C)+1))-C))
authority=[p for p in texts if p.startswith('docs/plans/') and p.endswith('.md') and 'crosswalk' not in p]+[p for p in texts if p.startswith('docs/specs/') and p.endswith('.md')]+['docs/ruler-spec.md','docs/trials.md','docs/ranked-work.md','docs/ideas.md']
for p in authority:
 for n,line in enumerate(texts[p].splitlines(),1):
  for prefix,ids in [('S',S),('C',C)]:
   for val in re.findall(r'\b'+prefix+r'(\d+)\b',line):
    if int(val) not in ids: issues.append((p,n,'unresolved %s%s (needs contextual verification)'%(prefix,val)))
for p,n,s,exists in refrows:
 if p in authority and not exists: issues.append((p,n,'unresolved path '+s))
for p in ['docs/plans/contract.py','docs/plans/catalogue.py','docs/plans/workflow.py']:
 tree=ast.parse(texts[p]); print('code',p,'AST nodes',sum(1 for _ in ast.walk(tree)),'functions',sum(isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) for x in ast.walk(tree)))
for name,header,rows in [('file_integrity.tsv',['path','bytes','lines','sha256','vs_2b435e9','mechanical_checks'],files),('relative_refs.tsv',['path','line','reference','exists'],refrows),('structural_issues.tsv',['path','line_or_type','issue'],issues)]:
 with (out/name).open('w') as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(rows)
print('relative refs',len(refrows),'unresolved current authority',sum(p in authority and not ok for p,n,s,ok in refrows));print('issues',issues)
