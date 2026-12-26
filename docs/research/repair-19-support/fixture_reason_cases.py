import ast,runpy,sys
p=sys.argv[1];w=runpy.run_path(p);g=w['simulate'].__globals__
main=next(t for t in ast.parse(open(p).read()).body if isinstance(t,ast.If))
started=False
for node in main.body:
 if isinstance(node,ast.FunctionDef) and node.name in {"ed","add","drop"}: exec(compile(ast.Module([node],[]),p,"exec"),g)
g['sim']=g['simulate'];g['built']=lambda fn:fn()
for node in main.body:
 if isinstance(node, ast.Assign) and getattr(node.targets[0],'id',None)=='PRIOR_DEFAULT': started=True
 if started:
  if isinstance(node, ast.Assign) and getattr(node.targets[0],'id',None)=='FIXTURE_REASONS':
   exec(compile(ast.Module([node],[]),p,'exec'),g);break
  exec(compile(ast.Module([node],[]),p,'exec'),g)
passed=0
for tid,fixture,label,want in g['FIXTURES']:
 try:g['simulate'](**fixture);got='accepted';code=None
 except Exception as e:got=str(e);code=getattr(e,'code',None)
 if code!=g['FIXTURE_REASONS'][tid] or want not in got:
  print('FAIL',tid,code,got,'expected',g['FIXTURE_REASONS'][tid],want,flush=True)
 else:passed+=1
print(passed,len(g['FIXTURES']),flush=True)

sys.exit(passed != len(g["FIXTURES"]))
