"""Run the last queued policy-only full CLI cases in two otherwise idle slots.
These are intact built-in suites, not direct simulations; the final judge still requires a healthy baseline.
Usage: parallel_extra_dynamic.py <whole-suite runner.py> <frozen repository root>
"""
import ast,sys,pathlib,concurrent.futures,json
f=sys.argv[1];sys.argv=[f,sys.argv[2]];ns={}
for n in ast.parse(pathlib.Path(f).read_text()).body:
    if isinstance(n,ast.Assign) and any(isinstance(t,ast.Tuple) and any(isinstance(x,ast.Name) and x.id=='summary' for x in t.elts) for t in n.targets):break
    exec(compile(ast.Module([n],[]),f,'exec'),ns)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as p, open(pathlib.Path(sys.argv[1])/'parallel-extra-dynamic-raw.jsonl','w') as h:
    jobs=[p.submit(ns['run'],(k,ns['mutants'][k]),regen=True) for k in ('P17a','P16d')]
    for job in concurrent.futures.as_completed(jobs):
        val=job.result();print(json.dumps(val),file=h,flush=True);print(val[0],val[1],val[2],flush=True)
