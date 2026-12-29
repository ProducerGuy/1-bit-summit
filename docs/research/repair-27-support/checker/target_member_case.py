"""Run exactly the built-in N20-02 closed_request_members witness, without the unrelated suite."""
import ast, importlib.util, pathlib, sys
w_path=pathlib.Path(sys.argv[1]).resolve()
spec=importlib.util.spec_from_file_location('wf',w_path); w=importlib.util.module_from_spec(spec);sys.modules['wf']=w;spec.loader.exec_module(w)
node=[n for n in ast.walk(ast.parse(w_path.read_text())) if isinstance(n,ast.FunctionDef) and n.name=='closed_request_members'];assert len(node)==1
# The named case only reads global simulator state and defines no outer closure variables.
exec(compile(ast.Module(body=node,type_ignores=[]),str(w_path),'exec'),w.__dict__)
ok,got=w.closed_request_members()
print('case',len(got),'rows', 'PASS' if ok else 'FAIL')
for row in got:
 if not all(row[2:]): print('FAIL',row)
sys.exit(not ok)
