"""Judge independent full-process mutants only after the unchanged exact baseline completes.
Usage: judge_parallel_replay.py <whole-suite runner.py> <frozen repo root> [combined raw JSONL]
The runner's case catalogue and named row expectations are the authority. Raw counterexample
results alone do not prove rejection; the positive control must have passed first.
"""
import ast,sys,pathlib,json
f=sys.argv[1];repo=pathlib.Path(sys.argv[2]);raw_path=pathlib.Path(sys.argv[3]) if len(sys.argv)>3 else repo/'parallel-mutants-raw.jsonl';sys.argv=[f,str(repo)]
ns={}
for n in ast.parse(pathlib.Path(f).read_text()).body:
    if isinstance(n,ast.Assign) and any(isinstance(t,ast.Tuple) and any(isinstance(x,ast.Name) and x.id=='summary' for x in t.elts) for t in n.targets):break
    exec(compile(ast.Module([n],[]),f,'exec'),ns)
baseline=(repo/'baseline-check.log').read_text().splitlines()
assert len(baseline)>10 and not any(x.startswith('FAIL ') for x in baseline)
summary=next((x for x in baseline if ' checks, ' in x),'')
num=summary.split()[0]
assert summary.startswith(num+' checks, '+num+' passed') and not (repo/'baseline-error.log').read_text()
# The runner independently verified actual CLI exit 0 and unchanged JSON before printing this line.
log=(repo.parent / (repo.name+'-replay.log'))
assert log.exists() and 'baseline: the unmutated suite passes' in log.read_text()
print('BASELINE',summary)
rows=[json.loads(x) for x in raw_path.read_text().splitlines()]
cases=set(ns['mutants'])|set(ns['schema_cases'])
assert len(rows)==len(cases) and {x[0] for x in rows}==cases
suite_only={"H27","H28","H29","H31","P16a","M4","P17a","P16d"}
bad=[]
for raw in sorted(rows,key=lambda x:x[0]):
    k,rc,s,fails,changed,tb,refusal=raw
    success=s.split()[0]
    stage=refusal or ('SUITE' if fails else '')
    ok=(rc==1 and ' checks, ' in s and not s.startswith(success+' checks, '+success+' passed') and not changed and not tb and bool(fails)
        and not any('EXCEPTION' in x or 'Traceback' in x for x in fails))
    if k in ns['schema_cases']:
        ok &= stage=='SCHEMA' and any('FAIL Static' in x for x in fails) and (k not in ns['row_named'] or any(ns['row_named'][k] in x for x in fails))
    else:
        ok &= stage in {'SCHEMA','CYCLE','DECLARATION'} or (k in suite_only and stage=='SUITE')
    if not ok:bad.append(k)
    print('OK' if ok else 'BAD',k,stage,rc,s,repr(fails))
print(f'{len(rows)} executed; {len(bad)} bad: {bad}')
sys.exit(bool(bad))
