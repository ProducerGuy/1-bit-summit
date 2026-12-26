"""No model imports or evaluation. Exact geometry and archived random-count statement."""
import ast, math, pathlib, sys
from types import SimpleNamespace
import numpy as np
from scipy.optimize import linprog
root=pathlib.Path(sys.argv[1])
# d=4,k=1,G=2. exact equal output w1=1; t1>=1,t2>=0.
d,k,G=4,1,2
A=[]
for i in range(d):
 for sg in (-1,1):
  row=np.zeros(d+G); row[i]=sg; row[d+i//2]=-1; A.append(row)
res=linprog([0]*d+[1]*G,A_ub=A,b_ub=np.zeros(2*d),A_eq=[[1,0,0,0,0,0]],b_eq=[1],bounds=[(None,None)]*d+[(0,None)]*G,method='highs')
assert res.success
print("vertex example",res.x.tolist(),"claimed minimum saturated",d-k+G,"maximum possible",d)
assert d-k+G>d
# full exact nullspace, two used input axes, one 4-weight group.
# Need the same classification hyperplane; angle determines agreement for isotropic continuous inputs.
ang=abs(math.atan2(2,1)-math.pi/4)
print("rank-two nullspace: best binary direction", (1,1), "angle",ang,"Gaussian agreement",1-ang/math.pi)
assert ang>0
# Evaluate only the original final control expression, not model code.
source=root/'scripts/real/smol_freesigns.py'
tree=ast.parse(source.read_text())
assign=next(i for i in tree.body if isinstance(i,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ctl' for t in i.targets))
ns={'np':np,'st':SimpleNamespace(BODY=['matrix']), 'cand':{'matrix':np.ones(10,dtype=bool)}, 's0':{'matrix':np.ones(10)},'rng':np.random.default_rng(0),'kk':3,'nc':10}
exec(compile(ast.Module(body=[assign],type_ignores=[]),str(source),'exec'),ns)
flips=int((ns['ctl']['matrix']!=ns['s0']['matrix']).sum())
print("random matched control source line",assign.lineno,"target",3,"actual",flips)
# choose another seed if first seed exactly matches
for seed in range(10):
 ns['rng']=np.random.default_rng(seed)
 exec(compile(ast.Module(body=[assign],type_ignores=[]),str(source),'exec'),ns)
 flips=int((ns['ctl']['matrix']!=ns['s0']['matrix']).sum())
 if flips!=3:
  print('counterexample seed',seed,'target',3,'actual',flips);break
else: raise AssertionError("counterexample missing")
# fixed signs, two legal 128-wide groups, compare two logits using same input
print("fixed signs margin",2-1,1-2)
