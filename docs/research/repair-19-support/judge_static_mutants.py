"""Judge the early exact static part of the final full-process suite after a healthy baseline."""
import ast,sys,pathlib,json
f=sys.argv[1];repo=pathlib.Path(sys.argv[2]);sys.argv=[f,str(repo)];ns={}
for n in ast.parse(pathlib.Path(f).read_text()).body:
    if isinstance(n,ast.Assign) and any(isinstance(t,ast.Tuple) and any(isinstance(x,ast.Name) and x.id=='summary' for x in t.elts) for t in n.targets):break
    exec(compile(ast.Module([n],[]),f,'exec'),ns)
summary=(repo/'baseline-check.log').read_text().splitlines()[-1];assert summary.startswith('791 checks, 791 passed') and not (repo/'baseline-error.log').read_text()
assert 'baseline: the unmutated suite passes' in (repo.parent/(repo.name+'-replay.log')).read_text()
rows={v[0]:v for n in ('parallel-mutants-raw.jsonl','parallel-remaining-static-raw.jsonl') for l in (repo/n).read_text().splitlines() for v in [json.loads(l)]}
dynamic={'H27','H28','H29','H31','P16a','M4','P17a','P16d'}
expected=(set(ns['mutants'])|set(ns['schema_cases']))-dynamic
assert set(rows)>=expected
bad=[]
for k in sorted(expected):
    _,rc,s,fails,changed,tb,refusal=rows[k];n=s.split()[0]
    good=rc==1 and ' checks, ' in s and not s.startswith(n+' checks, '+n+' passed') and bool(fails) and not changed and not tb and not any('EXCEPTION' in x or 'Traceback' in x for x in fails) and refusal in {'SCHEMA','CYCLE','DECLARATION'}
    if k in ns['schema_cases']:
        good &= refusal=='SCHEMA' and any('FAIL Static' in x for x in fails) and (k not in ns['row_named'] or any(ns['row_named'][k] in x for x in fails))
    print('OK' if good else 'BAD',k,refusal,rc,s,repr(fails));bad.extend([] if good else [k])
print(len(expected),'exact static CLI cases judged;',len(bad),'bad:',bad)
sys.exit(bool(bad))
