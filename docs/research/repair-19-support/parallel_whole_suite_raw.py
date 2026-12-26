"""Runs all replay mutants in independent copied plans, with no judgment until baseline status is externally verified."""
import ast,sys,concurrent.futures,pathlib,json,hashlib
f=sys.argv[1];repo=sys.argv[2];extra=sys.argv[3:]
sys.argv=[f,repo,*extra]
src=open(f).read()
ns={}
mod=ast.parse(src)
for n in mod.body:
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Tuple) and any(isinstance(x,ast.Name) and x.id=='summary' for x in t.elts) for t in n.targets):
  break
 exec(compile(ast.Module([n],[]),f,'exec'),ns)
run=ns['run'];cases={**ns['mutants'],**ns['schema_cases']}
pick=[(k,case,k in ns['mutants'] and k not in ns['as_written']) for k,case in cases.items()]
out=pathlib.Path(repo)/'parallel-mutants-raw.jsonl'
workers=6
if len(sys.argv)>2 and sys.argv[2]=="--remaining-static":
    seen={json.loads(x)[0] for x in out.read_text().splitlines()}
    dynamic={"H27","H28","H29","H31","P16a","M4","P17a","P16d"}
    pick=[x for x in pick if x[0] not in seen|dynamic]
    out=pathlib.Path(repo)/'parallel-remaining-static-raw.jsonl'
    workers=2
with out.open('w') as h, concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
 futs={pool.submit(run,(k,c),r):k for k,c,r in pick}
 for f in concurrent.futures.as_completed(futs):
  try: raw=f.result()
  except Exception as e:raw=(futs[f],"HARNESS_EXCEPTION",repr(e))
  print(json.dumps(raw),file=h,flush=True)
print(len(pick),'executed; no judgement before baseline verification')
