"""N22-01: explicitly stopped primary requests dispatch no later family jobs in that schedule.
Static/synthetic only; no model loads or writes. Usage: python3 -I -B SCRIPT REPO
"""
import importlib.util,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
spec=importlib.util.spec_from_file_location("wf",root/"docs/plans/workflow.py")
wf=importlib.util.module_from_spec(spec);sys.modules["wf"]=wf;spec.loader.exec_module(wf)
bad=0
for f in wf.FAMS:
    other=next(x for x in wf.FAMS if x!=f)
    prefix="A5."+f
    C,G,S=(prefix+t for t in (".conv",".gen",".score"))
    d,r="DISP."+f,"RECEIPT."+f
    work=({prefix+t for t in (".conv",".score",".gen",".desc")} |
          {x+f for x in ("RAW_ASM.","VA_DESC.","INIT.","CKPT.","ONGEN.","ONDESC.")} |
          {"TDATA."+f+"."+c for c in wf.COMPONENTS_V})
    pending=wf.simulate(forced={C:wf.BLOCKED,G:wf.BLOCKED})
    live=wf.simulate(prior=pending)
    for reason in ("owner_stop","cancellation","registered_operational"):
        initial=wf.simulate(terminal_first={d:reason})
        later=wf.simulate(prior=pending,terminal_first={d:reason})
        def closed(x):
            ordered=tuple(x)
            after=tuple(k for k in ordered[ordered.index(d)+1:] if k in work) if d in ordered else ()
            return (x.get(d)==wf.OPERATIONAL and x.get(r)=="PASS" and S not in x and not after
                    and x.get(prefix+".floor")=="PASS" and x.get("B13."+f+".struct")=="PASS"
                    and (x.get("A5."+other+".score") or x.inherited.get("A5."+other+".score"))=="PASS"),after
        a,b=closed(initial),closed(later)
        missing=all(k not in later for k in (C,G,prefix+".desc"))
        control=all(live.get(k)=="PASS" for k in (C,G,S))
        kept=all(later.inherited.get(k)==pending.get(k)=="PASS" for k in ("INIT."+f,"TDATA."+f+".raw"))
        ok=a[0] and b[0] and missing and control and kept
        bad+=not ok
        print("OK" if ok else "BAD",f,reason,"initial_after_stop",a[1],"later_after_stop",b[1],
              "missing",missing,"control",control,"retained",kept)
    # Forced conditions do not manufacture an attempt; a fact about an undispatched job is refused.
    forced=wf.simulate(prior=pending,terminal_first={d:"owner_stop"},forced={C:wf.TECH})
    try:
        wf.simulate(prior=pending,terminal_first={d:"owner_stop"},forced={C:wf.TECH},primary_faults={C:"crash"})
        fault_refusal=False
    except wf.PlanningRefusal as e:
        fault_refusal=e.code=="BAD_RETRY"
    unopened=wf.simulate(terminal_first={d:"owner_stop"},forced={"REQ."+f:wf.BLOCKED})
    ok=C not in forced and fault_refusal and d not in unopened and unopened.get(C)==unopened.get(G)=="PASS"
    bad+=not ok
    print("OK" if ok else "BAD",f,"force_attempt_requires_dispatch",C not in forced,fault_refusal,d not in unopened,
          unopened.get(C),unopened.get(G))
# Distinct confirmation contexts: current-cohort closure vs A4.7 and next-version controls.
work={"A4.5train","A4.5score","INIT.conf","CKPT.conf","ONGEN.conf","ONDESC.conf",
      "TDATA.conf.raw","TDATA.conf.onpol","TDATA.conf.teacher","TDATA.conf.verified"}
for reason in ("owner_stop","cancellation","registered_operational"):
    for forced in ({},{"A4.5train":wf.BLOCKED}):
        s=wf.simulate(terminal_first={"DISP.a45":reason},forced=forced)
        order=tuple(s)
        after=work & set(order[order.index("DISP.a45")+1:])
        later=wf.simulate(prior=s)
        independent=all(s.get(k)=="PASS" for k in ("A1.5desc","A4.7","A4.4","RAW_ASM"))
        fresh=all(later.get(k)=="PASS" for k in ("A4.5train","A4.5score","ONGEN.conf"))
        ok=s.get("DISP.a45")==wf.OPERATIONAL and s.get("RECEIPT.a45")=="PASS" and not after and "A4.5score" not in s and independent and fresh
        bad+=not ok
        print("OK" if ok else "BAD","a45",reason,"blocked_train",bool(forced),"after",sorted(after),"independent",independent,"fresh",fresh)
# Immutable history: move an actually issued earlier job after disposition, without changing any other records.
from types import MappingProxyType
for disp,job in (("DISP.lfm2","A5.lfm2.gen"),("DISP.lfm3","A5.lfm3.gen"),("DISP.a45","A4.5train")):
    s=wf.simulate(terminal_first={disp:"owner_stop"})
    hist=s.history;rec=dict(hist[-1]);statuses=dict(rec["statuses"])
    v=statuses.pop(job);statuses[job]=v;rec["statuses"]=MappingProxyType(statuses);s.history=(MappingProxyType(rec),)
    try:
        wf.simulate(prior=s); got=("accepted","")
    except wf.PlanningRefusal as e:
        got=(e.code,e.detail)
    finally:
        s.history=hist
    control=wf.simulate(prior=s)
    ok=got==("PRIOR_MALFORMED","the prior fixture is malformed: its history dispatches request work after operational disposition at v1")
    bad+=not ok
    print("OK" if ok else "BAD","history_order",disp,got,"control_accepted",bool(control))
# Forged first attempt in a later version after immutable primary closure.
# An earlier checker incorrectly issued the conversion in the stop version itself; use an explicitly blocked
# initial conversion in this case so the mutation is a first attempt rather than a duplicate, on every tree.
s=wf.simulate(prior=wf.simulate(terminal_first={"DISP.lfm2":"owner_stop"},forced={"A5.lfm2.conv":wf.BLOCKED}))
hist=s.history;rec=dict(hist[-1]);job="A5.lfm2.conv"
rec["statuses"]=MappingProxyType(dict(rec["statuses"],**{job:"PASS"}))
rec["primary_attempts"]=MappingProxyType(dict(rec["primary_attempts"],**{job:(False,None)}))
s.history=hist[:-1]+(MappingProxyType(rec),)
try:
    wf.simulate(prior=s);got=("accepted","")
except wf.PlanningRefusal as e:
    got=(e.code,e.detail)
finally:
    s.history=hist
control=wf.simulate(prior=s)
ok=got==("PRIOR_MALFORMED","the prior fixture is malformed: its history dispatches primary request work after an earlier disposition at v2")
bad+=not ok
print("OK" if ok else "BAD","history_prior_primary_closure",got,"control_accepted",bool(control))
print("CASES BAD:",bad)
sys.exit(bool(bad))
