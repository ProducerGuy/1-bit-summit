#!/usr/bin/env python3
"""Independent static and arithmetic checks; no models or network."""
import json, math, pathlib, collections
p=pathlib.Path(__file__).resolve().parent
d=json.loads((p/'proposed_dependencies.json').read_text())
assert all(x in d for v in d.values() for x in v)
def topo(g):
    pending={k:set(v) for k,v in g.items()}
    order=[]
    while pending:
        ready=sorted(k for k,v in pending.items() if not v)
        if not ready: raise ValueError("cycle: "+str(pending))
        order+=ready
        for k in ready: del pending[k]
        for v in pending.values(): v.difference_update(ready)
    return order
def ancestors(k):
    a=set(d[k])
    for x in d[k]: a.update(ancestors(x))
    return a
order=topo(d)
print("Proposed graph:",len(d),"nodes,",sum(map(len,d.values())),"edges, acyclic")
assert "X4" not in ancestors("F2_plain")
assert "MAP_CLOSED" not in ancestors("LFM2_primary")
assert "B13_map_procedure_freeze" not in ancestors("F2_plain")
assert "X4" in ancestors("map_race")
assert "plain_race" not in ancestors("map_race")
assert "B8_all_sites" not in ancestors("B11_full_gauge")
assert "plain_Qwen_freeze" not in ancestors("B10_parent")
assert "B9_widening_joint" in ancestors("MAP_CLOSED")
assert "B10_parent" in ancestors("MAP_CLOSED")
assert "T0_sealed" in ancestors("T2")
print("Plain transfer independent of semantic mapping; map race requires X4; closure requires B9 and B10.")
# Test a tempting but invalid F0/F1 monolithic implementation.
bad={"A1.6":["A1.4"],"A1.4":["T2"],"T2":["F0"],"F0":["A1.6"]}
try: topo(bad)
except ValueError: print("Optional T2-based pilot + monolithic preregistration produces a cycle (conditional).")
else: raise AssertionError
# Exact conditional tests, not observations of any real run.
p0=.003
for q,m in [(1,1),(.5,1),(.5,10000)]:
    n=math.ceil(math.log(.05/m)/math.log1p(-p0*q))
    assert m*(1-p0*q)**n<=.05
    print(f"Widening bound p={p0}, q={q}, m={m}: n={n}")
# Upper confidence bound of floor is not a lower bound or equivalence margin.
floor_ci=(.010,.020); candidate_ci=(.018,.019)
assert candidate_ci[1] <= floor_ci[1] and candidate_ci[0]>floor_ci[0]
print("Illustration: candidate CI",candidate_ci,"fits floor upper",floor_ci[1],"but does not prove candidate <= true floor.")
# A nonzero vector may have no influence on an output.
h=(2.,3.); explained=(2.,0.); e=tuple(x-y for x,y in zip(h,explained))
assert e==(0.,3.) and h[0]==explained[0]
print("Output-null residual energy:",sum(x*x for x in e)/sum(x*x for x in h),"with identical output.")
# Per-family run design and power calculations.
z90=1.2815515655446004; z95=1.6448536269514722; z975=1.959963984540054
for delta in [.02,.01,.005]:
    n=math.ceil((z90+z975)**2*.1/delta**2)
    print(f"Paired simple-item reserve (d=.1, delta={delta}, two-sided alpha=.05, power=.9): {n}")
for z in (z95,z975):
    print(f"T4 maximum SE at 90% power, z={z:.4f}: {1.4/(z+z90):.6f} raw points")
print("T8 maximum SE at 90% power, parent=58.24:",.01*58.24/(z95+z90))
print("Ten tasks: five retention points at parent 58.24 = ",.05*58.24,"raw mean points.")
# Dependency implications on unconditional probabilities in section 2 tables.
for track,parent,child,p_parent,p_child in [('A','T0','T2',72,90),('B','MAP-FIRST','MAP-M2',56,90),('B','MAP-M1','MAP-M2',82,90)]:
    assert p_child>p_parent
    print(f"Odds warning {track}: P({child})={p_child}% > P({parent})={p_parent}% despite stated prerequisite, if both unconditional.")
print("Zero signs: scale=+0, different 16-byte sign patterns decode to identical zeros but are byte-distinct.")
print("All static checks passed. No model run.")
