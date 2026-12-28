"""N22-03 independent synthetic chronology witness; accepts a repository path.
No model job or execution authorization; both request families and positive controls.
"""
import importlib.util
import sys
from pathlib import Path
from types import MappingProxyType
root = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("wf", root / "docs/plans/workflow.py")
w = importlib.util.module_from_spec(spec)
sys.modules["wf"] = w
spec.loader.exec_module(w)

def outcome(**kw):
    try:
        return "accepted", w.simulate(**kw)
    except Exception as e:
        return getattr(e, "code", type(e).__name__), str(e)

bad = 0
total = 0

def check(label, ok, info):
    global bad, total
    total += 1
    bad += not ok
    print("PASS" if ok else "FAIL", label, info)

for f in w.FAMS:
    req = "REQ." + f
    d = "DISP." + f
    for job in ("A5." + f + ".gen", "A5." + f + ".parent", "INIT." + f):
        p = {f: (1, ((job, "crash"),))}
        s = w.simulate(forced={job: w.TECH}, primary_retry_policies=p, primary_faults={job: "crash"})
        order = tuple(s.history[-1]["statuses"])
        result, info = outcome(prior=s, primary_retries={job: "registered_remaining_attempt"})
        check("same-version earlier " + job, s.get(job) == w.TECH and s.get(req) == "PASS"
              and order.index(job) < order.index(req) and result == "BAD_RETRY"
              and "before its technical attempt" in info,
              ("attempt", order.index(job), "request", order.index(req), "retry", result))
        # Already completed or failed independent preparation is never erased or rerun by the later request.
        v = w.simulate(prior=s, terminal_first={d: "owner_stop"})
        check("preserved first attempt and independent stop " + job,
              v.inherited.get(job) == w.TECH and job not in v and v.get(d) == w.OPERATIONAL
              and s.history[0]["primary_attempts"][job] == (False, "crash"),
              (v.inherited.get(job), v.get(d)))
    for job in ("A5." + f + ".conv", "A5." + f + ".score"):
        p = {f: (1, ((job, "crash"),))}
        s = w.simulate(forced={job: w.TECH}, primary_retry_policies=p, primary_faults={job: "crash"})
        order = tuple(s.history[-1]["statuses"])
        result, info = outcome(prior=s, primary_retries={job: "registered_remaining_attempt"})
        check("same-version later " + job, order.index(req) < order.index(job)
              and result == "accepted" and info.get(job) == "PASS",
              ("request", order.index(req), "attempt", order.index(job), "retry", result))
        if job.endswith(".conv") and result == "accepted":
            t = info
            saved = t.history
            record = dict(saved[0])
            ordered = dict(record["statuses"])
            value = ordered.pop(req)
            ordered[req] = value
            record["statuses"] = MappingProxyType(ordered)
            t.history = (MappingProxyType(record),) + saved[1:]
            try:
                forged, detail = outcome(prior=t)
            finally:
                t.history = saved
            check("forged same-version request chronology " + f,
                  forged == "PRIOR_MALFORMED" and "before its request issued" in detail,
                  forged)
            check("unaltered retry history " + f, outcome(prior=t)[0] == "accepted",
                  "continues")
    # Explicitly blocked request: no change to unrelated, authorized preparation nor the existing
    # earlier-version rejection. A later policy cannot legitimize that earlier attempt.
    job = "A5." + f + ".gen"
    p = {f: (1, ((job, "crash"),))}
    s = w.simulate(forced={job: w.TECH, req: w.BLOCKED}, primary_faults={job: "crash"})
    t = w.simulate(prior=s, primary_retry_policies=p)
    check("cross-version pre-issue " + f, s.get(job) == w.TECH and req not in s
          and t.get(req) == "PASS" and outcome(prior=t, primary_retries={job: "registered_remaining_attempt"})[0] == "BAD_RETRY",
          "earlier-version guard retained")
print("CASES:", total, "BAD:", bad)
sys.exit(bool(bad))
