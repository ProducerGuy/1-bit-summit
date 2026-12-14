"""Static and synthetic audit. No model files or model execution.
Usage: python3 check_review.py /path/to/1-bit-summit-5d9cb08.zip [old_zip]
"""
import sys, zipfile, json, hashlib, math, tempfile, subprocess
from pathlib import Path
from statistics import NormalDist
p=Path(sys.argv[1])
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    root=z.namelist()[0]
    assert z.comment.decode()=="5d9cb085b9bce29f8107fe877edba282b432c120"
    files={n[len(root):]:z.read(n) for n in z.namelist() if not n.endswith("/")}
print("ZIP sha256:",hashlib.sha256(p.read_bytes()).hexdigest())
if len(sys.argv)>2:
    with zipfile.ZipFile(sys.argv[2]) as z:
        assert z.testzip() is None
        root=z.namelist()[0]; old={n[len(root):]:z.read(n) for n in z.namelist() if not n.endswith("/")}
    print("Changed/added:",len([k for k in files if old.get(k)!=files[k]]))
    for k in files:
        if old.get(k)!=files[k]: print("  ",k)
    print("Deleted:",sorted(set(old)-set(files)))
with tempfile.TemporaryDirectory() as td:
    path=Path(td)/"workflow.py";path.write_bytes(files["docs/plans/workflow.py"])
    proc=subprocess.run([sys.executable,"-S",str(path)],capture_output=True,text=True,check=True)
    print(proc.stdout)
    assert path.with_name("workflow.json").read_bytes()==files["docs/plans/workflow.json"]
    print("Regenerated graph byte-identical.")
g=json.loads(files["docs/plans/workflow.json"])
def ancestors(n):
    a=set()
    for d in g[n]["deps"]:
        a.add(d["on"]);a.update(ancestors(d["on"]))
    return a
def ready(n,state):
    if state.get(n) not in (None,"INVALID_TECHNICAL"): return False
    for d in g[n]["deps"]:
        s=state.get(d["on"])
        if d["need"]=="pass" and s not in ("PASS","NOT_APPLICABLE"):return False
        if d["need"]=="done" and s not in ("PASS","FAIL","INCONCLUSIVE","NOT_APPLICABLE"):return False
    return True
def st(n):return {x:"PASS" for x in ancestors(n)}
ra={"RA_pilot","RA_recovery","RA_race","RA_map"}
print("Model-execution paths without ANY authorization ancestor:")
for n in ["B3","A1.2c","A2.3pre","A1.3score","A1.5","A1.4","A2.3","A2.4","A4.1","A4.1Lf","B5native"]:
    a=ancestors(n)
    assert not a&ra and ready(n,st(n))
    print(n,"D1" in a,sorted(a&ra))
for n,b in [("A4.6","B12"),("A4.6","A1.5"),("A4.4","A4.1Lr"),("A2.2","B1"),("B4d","A4.1"),("A3.3","A3.2"),("A3.score","A3.2"),("B10model","EVALUATOR"),("MAP-GAUGE","B8.all")]:
    print("ancestor",n,b,b in ancestors(n))
# The A3.3 dependency is branch-specific (early stage must not wait; late stage must).
assert ready("A1.2c",{"A1.2":"PASS"})
assert ready("A4.6",st("A4.6"))
assert "B12" not in ancestors("A4.6") and "A1.5" not in ancestors("A4.6")
assert "A4.1Lr" not in ancestors("A4.4")
assert ready("A1.1",dict(st("A1.1"),D8="FAIL"))
assert ready("A1.2",{"A1.2":"INVALID_TECHNICAL"})
# This shows pass permits NOT_APPLICABLE regardless of node type.
assert ready("A1.2c",{"A1.2":"NOT_APPLICABLE"})
print("Counterexamples reproduced: A1.2c before D1/RA; generic NOT_APPLICABLE passes; D8 FAIL permits A1.1; map race before X4 delivery or T.")
N=NormalDist()
z=N.inv_cdf(.95)
print("90% single delta/SE",z+N.inv_cdf(.9))
print("90% union bound 56 delta/SE",z+N.inv_cdf(1-.1/56))
for m in [1,10,20,10000]:
    print("widening multiplicity",m,"n",math.ceil(math.log(.05/m)/math.log1p(-.001*.8)))
for target in [.8,.9]:
    c=(N.inv_cdf(.975)+N.inv_cdf(target))**2
    print("reserve two-sided power",target,"coefficient",c,"N at .1/.02^2",math.ceil(c*.1/.02**2))
# Tied-head projection formula and FP16-neighbor issue, simple arithmetic.
u,v,hi,ho=1.,3.,2.,6.
s=(hi*u+ho*v)/(hi+ho)
loss=hi*(s-u)**2+ho*(s-v)**2
assert loss==hi*ho/(hi+ho)*(u-v)**2
print("re-tie synthetic optimum",s,loss)
# Mean of magnitudes is not generally a covariance optimum.
# One group, two nonzero coordinates, the rest zero with negligible covariance.
# diagonal H=(1,9), w=(1,3), signs=(+,+): s*=2.8 vs ordinary mean 2.
print("covariance illustrative", (1*1+9*3)/10, "weighted error at mean",1*(2-1)**2+9*(2-3)**2,
      "weighted error at optimum",1*(2.8-1)**2+9*(2.8-3)**2)
