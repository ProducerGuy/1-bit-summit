"""Exact arithmetic and isolated historical function definitions. No model jobs."""
from fractions import Fraction as F
from pathlib import Path
import ast
import numpy as np
root=Path(__file__).resolve().parent.parent/'1-bit-summit-8ba2b07'
# Evaluate ONLY inv_map definition, not the historical toy training script.
src=(root/'scripts/toy/exp_pressure.py').read_text()
f=next(n for n in ast.parse(src).body if isinstance(n,ast.FunctionDef) and n.name=='inv_map')
env={'np':np,'G':1,'g':128,'EPS':.003}
exec(compile(ast.Module(body=[f],type_ignores=[]),str(root/'scripts/toy/exp_pressure.py'),'exec'),env)
x=np.zeros(128); x[0]=.1
old=env['inv_map'](x)
print('rigid cage vectorized zero-zone x L1',abs(x).sum(),'output first',old[0],'nonzero',np.count_nonzero(old))
assert old[0]<0 and np.count_nonzero(old)==1
# Projection feasibility.
for t in (F(0),F(1),F(1000)):
    y=(F(1),F(0));cap=F(1);radius2=F(2)
    z=tuple(min(cap,t*abs(v)) for v in y)
    print('projection t',t,'candidate',z,'norm²',sum(v*v for v in z))
    assert sum(v*v for v in z)<radius2
assert sum(v*v for v in (F(1),F(1)))==radius2
# Continuous scale refit cost, both 2-D illustrative and full 128 signs.
for n in (2,128):
    w=[F(1),F(2)]+[F(0)]*(n-2)
    s=[F(1)]*n;sp=s[:];sp[1]=-1
    def fit(s,constrained):
        r=sum(a*b for a,b in zip(w,s));d=sum(a*a for a in s)
        scale=r/d
        if constrained: scale=max(F(0),scale)
        loss=sum((a-scale*b)**2 for a,b in zip(w,s))/2
        return scale,loss
    old_s,old_l=fit(s,True);new_s,new_l=fit(sp,True);un_s,un_l=fit(sp,False)
    print('flip n',n,'initial scale/loss',old_s,old_l,'legal',new_s,new_l,
          'unconstrained',un_s,un_l,'legal delta',new_l-old_l,'unconstrained delta',un_l-old_l)
    assert new_l-old_l>un_l-old_l
# Exact printed and derived gradients for repeated heterogeneous magnitudes.
for k in (1,2,25,5000):
    p=2*k;m=F(3,2);a=F(1);d=a**4-m**4;avg_d=(F(1)**4+F(2)**4)/2-m**4
    true=8*(a**3*d-m**3*avg_d)
    printed=8*(a**3*d-m**3*a*d/p)
    print('gradient p',p,'true',true,'printed',printed,'abs error',abs(true-printed),float(abs(true-printed)))
