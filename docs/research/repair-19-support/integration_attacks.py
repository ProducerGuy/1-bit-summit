"""Independent integration adversarial controls. Static and synthetic only."""
from pathlib import Path
from copy import deepcopy
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"docs/plans"))
import workflow as w
bad=[]
def case(name,fn):
    try:
        fn()
    except Exception as e:
        bad.append(name)
        print("FAIL",name,type(e).__name__,str(e)[:700],flush=True)
    else: print("PASS",name,flush=True)
def status(s,k):
    return s.get(k,s.inherited.get(k))
def pass_(s,k): assert status(s,k)=="PASS",(k,status(s,k))
def wait(s,k): assert status(s,k)!= "PASS",(k,status(s,k))
def absent_current(s,k): assert k not in s,(k,s.get(k))
def refusal(fn):
    try:fn()
    except ValueError:return
    raise AssertionError("accepted unsafe fixture")
def code_attack():
    for outcome in ("FAIL","TECH","BLOCKED"):
        s=w.simulate(forced={"A1.2layout":outcome})
        for k in ("A1.3parent","B10parent","MAP-M4","MAP-CLOSED"):pass_(s,k)
        for k in ("T1","A4.5train","T4","F2"):wait(s,k)
def d3_attack():
    for d in ("D3","D5","D15"):
        s=w.simulate(decisions={d:"FAIL"})
        for k in ("MAP-M4","MAP-CLOSED"):pass_(s,k)
        wait(s,"F2")
def raw():
    s=w.simulate(forced={"A1.5":"BLOCKED"},selected={"A4.5train":"A4.4armReduced"})
    for k in ("A4.4armReduced","A4.4rawsel","A4.5train","A4.5score"):pass_(s,k)
    for k in ("T3","RACE_COMPLETE","A4.4"):wait(s,k)
    assert s.bindings["confirmations"]["A4.5train"][0]=="A4.4armReduced"
def no_label():
    s=w.simulate(forced={"LABEL_TOOL":"BLOCKED"})
    for k in ("B6","B8.role"):pass_(s,k)
def semantic():
    s=w.simulate(forced={"B7validate":"FAIL"})
    for k in ("VALID_WIRING","MAP-WIRING","MAP-CLOSED"):wait(s,k)
    pass_(s,"MAP-M4");pass_(s,"T4")
def frozen_primary():
    s=w.simulate()
    t=w.simulate(prior=s,selected={"A4.5train":"A4.4armReduced"})
    for f in ("lfm2","lfm3"):
        for k in ("REQ."+f,"A5."+f+".conv","A5."+f+".score","DISP."+f,"RECEIPT."+f):
            absent_current(t,k)
            assert t.inherited[k]==s[k]
    refusal(lambda:w.simulate(prior=s,forced={"A5.lfm2.score":"TECH"}))
    assert not w.binding_records(t)
def family_retries():
    s=w.simulate(forced={"A5.lfm2.score":"TECH"})
    wait(s,"RECEIPT.lfm2");wait(s,"A5.lfm3.score")
    t=w.simulate(prior=s)
    absent_current(t,"A5.lfm2.score")
    wait(t,"A5.lfm3.score")
    u=w.simulate(prior=t,primary_retries={"A5.lfm2.score":"registered_remaining_attempt"})
    for k in ("A5.lfm2.score","RECEIPT.lfm2","A5.lfm3.score","RECEIPT.lfm3"):pass_(u,k)
    absent_current(u,"REQ.lfm2")
    refusal(lambda:w.simulate(prior=u,primary_retries={"A5.lfm2.score":"registered_remaining_attempt"}))
def calibrated():
    s=w.simulate(start_fixtures={"A4.4arm0":"P1"},forced={"CALIB_T.lfm2":"BLOCKED"},selected={"A4.5train":"A4.4arm0"})
    pass_(s,"F2");assert s.history[-1]["F2_start"]=="P1"
    wait(s,"A5.lfm2.conv")
    t=w.simulate(start_fixtures={"A4.4arm0":"P0rtn"},forced={"CALIB_T.lfm2":"BLOCKED"},selected={"A4.5train":"A4.4arm0"})
    pass_(t,"A5.lfm2.conv")
    assert t.history[-1]["F2_start"]=="P0rtn"
def bad_starts():
    for name,src in (("P2","A4.startP2"),("P6","A4.startP6"),("P1","A4.2"),("P0cov","A4.1cov")):
        try:s=w.simulate(forced={src:"FAIL"},start_fixtures={"A4.4arm0":name},selected={"A4.5train":"A4.4arm0"})
        except ValueError:continue
        assert s.get("A4.4arm0")!="PASS" and s.history[-1]["F2_start"]!=name,(name,src,s.get("A4.4arm0"),s.history[-1]["F2_start"])
def four_stages():
    s=w.simulate(predecessors={"A4.4armN":"A4.4arm0"})
    assert len(s.recipes["A4.4armN"])==2
    for n in (3,4):
        s=w.simulate(prior=s,predecessors={"A4.4armN":"A4.4armN"})
        assert len(s.recipes["A4.4armN"])==n
        assert not w.binding_records(s)
    refusal(lambda:w.simulate(prior=s,predecessors={"A4.4armN":"A4.4armN"}))
def typed_inputs():
    # Derive the mirror even after deleting the concrete evidence edge. The
    # independent register is deliberately not regenerated.
    for c,p in (("T1","A1.2c"),("A1.1","B1"),("B10parent","PARENT_ARCHIVE.qwen"),
                ("VALID_WIRING","B7validate"),("A4.startP2","A4.2"),("RACE_COMPLETE","A4.startP6")):
        g=deepcopy(w.N);d=deepcopy(w.DECL);ct=deepcopy(w.CT)
        found=[x for x in g[c]["deps"] if x["on"]==p]
        assert found,(c,p)
        g[c]["deps"]=[x for x in g[c]["deps"] if x["on"]!=p]
        ct.update(w.derive(g,d,ct))
        er=w.full_check(g,d,ct)
        assert er and not any(x.startswith("EXCEPTION") for x in er),(c,p,er)
def parent_floors():
    for n in ("B11.qwen","B11.relprism","B11.relboole"):
        assert "B3" in w.CAT["TASK_ASSETS"][n][0],n
        assert w.OPERAND_ROLES[n]["B3"]=="atlas or floor",(n,w.OPERAND_ROLES[n])
def malformed():
    for change in [
      lambda c:c["DEPS"].update(ghost=[]),
      lambda c:c["INPUTS"].update(ghost={"kind":"ghost","producers":[]}),
      lambda c:c["KIND_OWNER"].update(ghost=["ghost"]),
    ]:
        ct=deepcopy(w.CT);change(ct)
        refusal(lambda:w.simulate(ct=ct))
for name,fn in [
 ("codec failure does not block parent map",code_attack),
 ("conversion decisions do not block parent map",d3_attack),
 ("independent raw-only selection; no full-race award",raw),
 ("native role path independent of model label tool",no_label),
 ("failed semantic validation blocks only wiring trophy",semantic),
 ("immutable primary request and receipt",frozen_primary),
 ("technical retry and receipt order",family_retries),
 ("conditional family calibration",calibrated),
 ("failed actual initializers cannot issue recipe",bad_starts),
 ("four-stage bound",four_stages),
 ("dependency deletion despite regenerated snapshot",typed_inputs),
 ("all Qwen child audits have parent floor operand",parent_floors),
 ("unknown contract rows rejected by public simulate",malformed),
]:case(name,fn)
print(f"{13-len(bad)}/13 integration cases passed")
sys.exit(bool(bad))
