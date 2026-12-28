"""N22-03 / FR-332 interaction. Synthetic schedule only; no model execution or authorization."""
import importlib.util, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("wf", root / "docs/plans/workflow.py")
w = importlib.util.module_from_spec(spec); sys.modules["wf"] = w; spec.loader.exec_module(w)
bad = 0
def check(label, ok, out):
    global bad
    bad += not ok
    print("PASS" if ok else "FAIL", label, out)
def outcome(**kw):
    try:
        return "accepted", w.simulate(**kw)
    except Exception as e:
        return getattr(e, "code", type(e).__name__), str(e)
for f in w.FAMS:
    req, disp, rc, score = ("REQ." + f, "DISP." + f, "RECEIPT." + f, "A5." + f + ".score")
    for job in ("A5."+f+".gen", "A5."+f+".parent", "INIT."+f):
        for fault in ("crash", None):
            p = {f:(1,((job,"crash"),))}
            ff = {job:fault} if fault else {}
            s = w.simulate(forced={job:w.TECH, disp:w.OPERATIONAL}, primary_retry_policies=p, primary_faults=ff)
            order = tuple(s.history[-1]["statuses"])
            j = order.index(job); r = order.index(req)
            ret, unused = outcome(prior=s, primary_retries={job:"registered_remaining_attempt"})
            prep, sc, d, receipt = (s.get(job),s.get(score),s.get(disp),s.get(rc))
            check("pre-REQ prep, no fabricating score exhaustion "+job+"/"+str(fault),
                  prep == w.TECH and j < r and sc is None and d is None and receipt is None and ret == "BAD_RETRY",
                  (j,r,prep,sc,d,receipt,ret))
            t = w.simulate(prior=s, forced={disp:w.OPERATIONAL})
            check("inherited prep, no fabricating score exhaustion "+job+"/"+str(fault),
                  t.inherited.get(job)==w.TECH and t.get(score) is None and t.get(disp) is None and t.get(rc) is None,
                  (t.inherited.get(job), t.get(score), t.get(disp), t.get(rc)))
            v = w.simulate(prior=t, terminal_first={disp:"registered_operational"})
            check("independent terminal certificate "+job+"/"+str(fault),
                  v.inherited.get(job)==w.TECH and v.get(score) is None and v.get(disp)==w.OPERATIONAL
                  and v.get(rc)=="PASS" and (f!="lfm2" or v.get("A5.lfm3.score")=="PASS") and outcome(prior=v)[0]=="accepted",
                  (v.inherited.get(job), v.get(score), v.get(disp), v.get(rc), v.get("A5.lfm3.score")))
    for fault in ("crash", None):
        p = {f:(1,((score,"crash"),))}
        ff = {score:fault} if fault else {}
        s = w.simulate(forced={score:w.TECH, disp:w.OPERATIONAL}, primary_retry_policies=p, primary_faults=ff)
        order = tuple(s.history[-1]["statuses"])
        t = w.simulate(prior=s, forced={disp:w.OPERATIONAL})
        check("actual post-request score exhaustion stays live "+score+"/"+str(fault),
              order.index(req) < order.index(score) and s.get(score)==w.TECH and s.get(disp) is None and t.get(disp) is None,
              (order.index(req),order.index(score),s.get(disp),t.get(disp)))
print("BAD:", bad)
sys.exit(bool(bad))
