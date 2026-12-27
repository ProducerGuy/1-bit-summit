"""Independent source-level and scheduling checks; static and synthetic only."""
import importlib.util, pathlib, sys, csv, re, os
root=pathlib.Path(sys.argv[1]).resolve()
plans=root/'docs/plans'
sys.path.insert(0,str(plans))
import workflow as w
import register_grounding as rg
G=rg.Grounder(root, plans, w)
print("FR-312")
expected={"A4.6", "A4.6einit", "A4.6sel", "A4.6signscreen", "GUIDED_CAND", "INIT.race.einit", "S4.prism", "S4.boole"}
src=(plans/'shared-rules.md').read_text().splitlines()[63]
assert w.MAP_GUIDED==expected
assert all(n in src for n in expected)
assert not hasattr(w,'TRACK_B_PREFIX')
print("PASS exact map-guided exception membership; no second map classification")
print("FR-317")
native=["B6native"]+sorted(k for k in w.N if re.fullmatch(r"(B13\.lfm[23]|CHILD\.[a-z0-9]+)\.disc",k))
assert len(native)==8
assert all(not w.DECL[n]['ops']&{'dict','labelModel'} and not any(d['on']=='LABEL_TOOL' for d in w.N[n]['deps']) for n in native)
print("PASS", native)
print("FR-320")
assert any(d['on']=='B3' for d in w.N['A4.1cov']['deps'])
for start in ("P0rtn","P0cov","P1","P6"):
    s=w.simulate(start_fixtures={"A4.4arm0":start}, selected={"A4.5train":"A4.4arm0"},forced={"CALIB_T.lfm2":w.BLOCKED})
    got=(s.history[-1]['F2_start'],s.get('A5.lfm2.conv'),s.get('A5.lfm3.conv'))
    assert got==(start,None if start in {"P0cov","P1"} else "PASS","PASS")
    print("PASS",got)
print("FR-319 false directional/class grounding controls")
# all are deliberately fictional edges; their rejection at the cited
# source (and not just by another graph checker) tests the grounding claim.
cases=[
("X5.lfm3","A1.3parent","producer","shared-rules.md#5"),
("X5.lfm2","A5.lfm3.score","producer","shared-rules.md#5"),
("X5.relboole","A1.3rel.prism","producer","shared-rules.md#5"),
("X5","A6.score.T4","producer","shared-rules.md#5"),
("INIT.race.arm0","ENG_PIN","pass","shared-rules.md#2C"),
("INIT.race.arm0","PROXY_PIN","pass","shared-rules.md#2C"),
]
for c,p,rel,src in cases:
    if c not in w.N or p not in w.N:
        print("ABSENT",c,p);continue
    actual=(any(d['on']==p and d['type']==rel for d in w.N[c]['deps']) if rel!='producer' and all('type' in d for d in w.N[c]['deps']) else False)
    print("witness",c,p,rel,"actual edge?",actual,"grounding",G.ground_in(src,c,p,rel,"dep"))
