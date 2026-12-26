import ast,runpy,traceback,sys
path=sys.argv[1];x=runpy.run_path(path);ns=x["simulate"].__globals__
a=ast.parse(open(path).read());main=next(t for t in a.body if isinstance(t,ast.If))
names={'st','sv','route','ran','nran','scenarios'}
for d in main.body:
 if isinstance(d,ast.FunctionDef) and d.name in names:exec(compile(ast.Module(body=[d],type_ignores=[]),path,'exec'),ns)
ns.update(S=[],live=[],control={},NO_TEACHER={'A1.5desc':'FAIL','A4.4pilot':'UNAVAILABLE','A4.4armN':'UNAVAILABLE','A4.startP6':'UNAVAILABLE'},HONLY={p:v[1] for p,v in ns['EXCLUSIVE'].items()},PRIOR_DEFAULT=ns['simulate']())
failed=False
try:ns['scenarios']()
except Exception:
 traceback.print_exc(limit=6)
 failed=True
print("scenarios executed",len(ns['S']))
for k,ok in ns['S']:
 if not ok:
  failed=True
  print("FAIL",k)

if len(ns["S"]) != 123:
 print("FAIL scenario count",len(ns["S"]),"expected 123")
 failed=True
raise SystemExit(failed)
