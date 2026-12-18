import sys,io,contextlib,importlib.util,copy
spec=importlib.util.spec_from_file_location("wf",sys.argv[1]); m=importlib.util.module_from_spec(spec); sys.argv=["x","--no-run"]
try:
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
except SystemExit: pass
P,D,C_=m.P,m.D,m.C
def add(G,a,b,need=None): G[a]["deps"].append({"on":b,"need":need or P})
def drop(G,a,b): G[a]["deps"]=[d for d in G[a]["deps"] if d["on"]!=b]
A=[
 ("conf reads race onpol port", lambda G,DL,C: add(G,"A4.5train","TDATA.race.onpol",C_)),
 ("new verified component port", lambda G,DL,C: (G.__setitem__("TDATA.conf.verified",copy.deepcopy(G["TDATA.conf.raw"])), DL.__setitem__("TDATA.conf.verified",copy.deepcopy(DL["TDATA.conf.raw"])), add(G,"A4.5train","TDATA.conf.verified",C_))),
 ("raw arm gains teacher port", lambda G,DL,C: add(G,"A4.4armRaw","TDATA.race.teacher",C_)),
 ("onpol batch skips the screen", lambda G,DL,C: G["TDATA.conf.onpol"]["producers"].append("ONGEN.conf")),
 ("init from another context", lambda G,DL,C: G["CKPT.conf"]["producers"].append("INIT.race")),
 ("lfm2 ckpt fed by lfm3 student", lambda G,DL,C: G["CKPT.lfm2"]["producers"].append("A5.lfm3.conv")),
 ("replay and fresh share a port", lambda G,DL,C: add(G,"A6.replay.T4","TDATA.repfresh.T4.raw",C_)),
 ("P6 back into analytic gen", lambda G,DL,C: DL["A4.startgen"]["ops"].add("train")),
 ("P6 loses its data", lambda G,DL,C: G["A4.startP6"].__setitem__("deps",[d for d in G["A4.startP6"]["deps"] if not m.is_component(d["on"])])),
 ("H_ONLY claim reads R", lambda G,DL,C: add(G,"HONLY_CLAIM.qwen","R_SCORE.qwen")),
 ("B6 back to needing the tool", lambda G,DL,C: add(G,"B6","LABEL_TOOL")),
 ("family disc needs the tool", lambda G,DL,C: add(G,"B13.lfm2.disc","LABEL_TOOL")),
 ("discmodel done-read by roletest", lambda G,DL,C: (add(G,"B13.lfm2.roletest","B13.lfm2.discmodel",D), C["EDGE_POLICY"].__setitem__(("B13.lfm2.roletest","B13.lfm2.discmodel"),{"reason":"VALID_RECORD","statuses":["FAIL","INCONCLUSIVE","PASS"]}))),
 ("policy duplicates", lambda G,DL,C: C["EDGE_POLICY"][("T2","T2score.cov")].__setitem__("statuses",["PASS","PASS","FAIL","INCONCLUSIVE"])),
 ("non-input with producers", lambda G,DL,C: G["A4.4"].__setitem__("producers",["A4.2"])),
 ("ops as list", lambda G,DL,C: DL["A4.4"].__setitem__("ops",["fwd"])),
 ("gate dropped from RA_race", lambda G,DL,C: drop(G,"RA_race","GATE_READY")),
 ("D1 dropped from RA_map", lambda G,DL,C: drop(G,"RA_map","D1")),
 ("evaluator reads replica via CKPT", lambda G,DL,C: add(G,"A4.5score","CKPT.repfresh.T4")),
 ("dev reads INIT.rep", lambda G,DL,C: add(G,"A4.4","INIT.repfresh.T4")),
 ("INIT.conf without RECIPE_SEL", lambda G,DL,C: drop(G,"INIT.conf","RECIPE_SEL")),
 ("INIT.rep role dev", lambda G,DL,C: DL["INIT.repfresh.T4"].__setitem__("role","dev")),
 ("release port of TDATA.repfresh changed", lambda G,DL,C: C["DECLASSIFY"]["TDATA.repfresh.T4.raw"].__setitem__("port","admission")),
 ("receipt fields extended in DECLASSIFY", lambda G,DL,C: C["DECLASSIFY"]["RECEIPT.lfm2"].__setitem__("fields",["request_id","slot","status"])),
 ("optional reason on non-optional", lambda G,DL,C: C["EDGE_POLICY"][("T2","T2score.cov")].update(reason="OPTIONAL_RESULT",statuses=["FAIL","INCONCLUSIVE","PASS","UNAVAILABLE"])),
 ("graph record extra field", lambda G,DL,C: G["A4.4"].__setitem__("note","x")),
 ("dep extra key", lambda G,DL,C: G["A4.4"]["deps"][0].__setitem__("why","x")),
 ("KIND_OWNER reassigned", lambda G,DL,C: C["KIND_OWNER"].__setitem__("anchor_form",["ANCHOR_F","PRED_F"])),
]
miss=0
for name,fn in A:
    G,DL,C=copy.deepcopy(m.N),copy.deepcopy(m.DECL),copy.deepcopy(m.CT)
    try: fn(G,DL,C)
    except Exception as e: print("APPLY-ERR",name,repr(e)); continue
    a=m.full_check(G,DL,C,None)
    C3=dict(C); C3.update(m.derive(G,DL,C)); b=m.full_check(G,DL,C3,None)
    named=lambda r: any(not x.startswith("EXCEPTION") for x in r)
    ok=named(a) and (named(b) or name in ("policy duplicates","receipt fields extended in DECLASSIFY","release port of TDATA.repfresh changed","optional reason on non-optional","KIND_OWNER reassigned"))
    miss+= not ok
    print("REJECTED" if ok else "ACCEPTED","|",name,"|",a[:1],"|",b[:1])
print("accepted:",miss)
