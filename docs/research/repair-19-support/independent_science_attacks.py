"""Separate, synthetic attacks on the repaired reference mathematics."""
import ast
import importlib.util
import math
import sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np

ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[3]

def defs(path, constants):
    # Isolate reference functions without running file-level historical tests.
    tree=ast.parse((ROOT/path).read_text())
    nodes=[]; seen=set()
    for n in tree.body:
        if isinstance(n,(ast.Import,ast.ImportFrom)):
            nodes.append(n)
        elif isinstance(n,ast.FunctionDef) and n.name not in seen:
            seen.add(n.name); nodes.append(n)
        elif isinstance(n,ast.Assign) and all(isinstance(t,ast.Name) and t.id in constants for t in n.targets):
            nodes.append(n)
    ns={"__name__":"synthetic_test"}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),"exec"),ns)
    return ns
def check(test,name):
    if not test: raise AssertionError(name)
    print("PASS",name)
def reject(fn,name):
    try:fn()
    except (ValueError,RuntimeError) as e: print("PASS reject",name,":",e)
    else:raise AssertionError(name)
f=defs("scripts/flip_price_check.py",{"FP16_MAX"})
grid=[F.from_float(float(np.uint16(i).view(np.float16))) for i in range(0x7c00)]
# Exhaustive independent FP16 enumeration, compute rational loss directly
# from residuals rather than the implementation's quadratic coefficients.
for i,(w,s,h) in enumerate([
    ([32768.,32768.],[1,1],[[1e12+np.spacing(1e12),-1e12],[-1e12,1e12+np.spacing(1e12)]]),
    ([1.,1.],[1,1],[[1+np.spacing(1.),-1],[-1,1+np.spacing(1.)]]),
    ([1.00048828125],[1],[[1]]),
    ([-.1,-.2],[1,1],[[2,1],[1,2]]),
    ([70000.,3.],[1,-1],[[1,.5],[.5,2]]),
    ([.00000001,.00000006],[1,1],[[2,1],[1,3]]),
    ([1.,3.],[1,1],[[1,-1],[-1,1]]),
]):
    wq=list(map(F,w)); hq=[list(map(F,r)) for r in h]
    def loss(a):
        e=[x-a*t for x,t in zip(wq,s)]
        return sum(e[j]*e[k]*hq[j][k] for j in range(len(e)) for k in range(len(e)))/2
    best=min(grid,key=lambda a:(loss(a),a))
    a,err,_=f["legal_scale"](w,s,h)
    check(a==float(best) and err==float(loss(best)),f"all 31744 finite scale codes case {i}")
c=defs("scripts/cage_projection_check.py",{"KAPPA","EPS","TINY","SUB"})
sub=float(np.nextafter(0.,1.))
for w,y,cap,rad in [
    ([.25],[-sub],1.,.0625),([-1e-10],[sub],1.,1e-20),
    ([1e150,-sub],[1.,0.],1e150,1e150*1e150),
    ([1e150,sub],[1.,0.],1e150,1e150*1e150),
    ([1e150,0.,sub],[1.,0.,0.],1e150,1e150*1e150),
]:
    reject(lambda:c["certify"](w,y,cap,rad),"cage exact sign/zero "+repr(w))
# Valid competing solution preserves tiny original sign.
for y,cap,rad in [([-sub],1.,.0625),([1.,0.],1e150,1e150*1e150),([1.,0.,0.],1e150,1e150*1e150)]:
    point=c["project"](y,cap,rad)
    c["certify"](point,y,cap,rad);print("PASS cage positive",point)
p=defs("scripts/tools/paired_evidence.py",set())
rows=[{"seed":"1","benchmark":"fake","cluster":"x","n":"10","reference_sum":"9","student_sum":"8"}]
reject(lambda:p["audit"](rows),"one seed")
check(p["audit"](rows,descriptive=True)["mode"]=="descriptive_only","one-seed labelled descriptive mode")
for sd,want in [(0.2,[5,5,5]),(.5,[8,10,12]),(1.,[27,33,40])]:
    check([p["planned_seed_count"](sd,.5824,a) for a in (.05,.025,.0125)]==want,f"seed count SD={sd}")
reject(lambda:p["planned_seed_count"](1.,0.,.05),"cannot power at null")
print("Independent synthetic checks complete; no model opened.")
