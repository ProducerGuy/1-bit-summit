"""FR-332 (P6): a primary request whose failed attempt no permit can serve is exhausted; one a permit serves stays live.

Usage: python3 -I -B docs/research/consensus-21-replay/fr332_exhaustion.py REPO
Imports REPO/docs/plans/workflow.py (no suite run) and, for three retry policies of LFM2's request, records what the
simulator issues after LFM2's primary score fails with the verified fault 'crash': in the same version with an
exhaustion event, and in a later version as a retry or an exhaustion. Expected: with zero permits, with permits only
for the fault 'oom', and with a permit only for another job, the retry is refused (BAD_RETRY) and the exhaustion
issues the operational disposition and its receipt and releases LFM3's score; with a permit for (score, 'crash')
the request stays live (no disposition) and the retry runs. On the snapshot b118aa0 the two middle policies issue
nothing: neither retry nor exhaustion. Static and synthetic; no model is run.
"""
import importlib.util, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("wf", root / "docs" / "plans" / "workflow.py")
wf = importlib.util.module_from_spec(spec); sys.modules["wf"] = wf; spec.loader.exec_module(wf)
S, T, OP = "A5.lfm2.score", wf.TECH, wf.OPERATIONAL

def attempt(**kw):
    try:
        s = wf.simulate(**kw)
        return (s.get("DISP.lfm2"), s.get("RECEIPT.lfm2"), s.get("A5.lfm3.score"), s.get(S))
    except wf.PlanningRefusal as e:
        return e.code

closed = (OP, "PASS", "PASS")
bad = 0
for name, policy, live in (("zero permits", (0, ()), False), ("permits only for fault 'oom'", (2, ((S, "oom"),)), False),
                           ("a permit only for another job", (1, (("A5.lfm2.conv", "crash"),)), False),
                           ("a permit for (score, 'crash')", (1, ((S, "crash"),)), True)):
    pol, faults = {"lfm2": policy}, {S: "crash"}
    same = attempt(forced={S: T, "DISP.lfm2": OP}, primary_retry_policies=pol, primary_faults=faults)
    v1 = wf.simulate(forced={S: T}, primary_retry_policies=pol, primary_faults=faults)
    retry = attempt(prior=v1, primary_retries={S: "registered_remaining_attempt"})
    later = attempt(prior=v1, forced={"DISP.lfm2": OP})
    if live:
        ok = same[:3] == (None, None, None) and later[:3] == (None, None, None) and retry[3] == "PASS"
    else:
        ok = same[:3] == closed and later[:3] == closed and retry == "BAD_RETRY"
    bad += not ok
    print("%s %s: same-version exhaustion %s; later retry %s; later exhaustion %s" % ("OK " if ok else "BAD", name, same, retry, later))
print("CASES BAD: %d" % bad)
sys.exit(1 if bad else 0)
