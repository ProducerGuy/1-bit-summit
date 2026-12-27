"""Repair 24 code mutants: each edit removes or weakens one refusal branch of the FR-332, P1-08 and N20-03
repairs (or restores the count-only exhaustion rule of the snapshot), and each must fail its own suite case.
Usage: python3 -I -B p10_make_mutant4.py WORKFLOW_PY
applies every edit to the workflow.py copy at WORKFLOW_PY, in place. It refuses a workflow.py that sits in a
repository's layout. p10_mutant_runner.py (this folder's copy of consensus-20-replay/p10_mutant_runner.py, byte for
byte) reads the edits and refuses tables of this file and applies one edit or all of them to a temporary copy of the
checkout, then runs the suite there.
Edits, in order: M01_prior_ckpt_unnamed, M04_map_kind, M10_attempt_after_request, M11_terminal_conflict, M12_capacity, M14_fault_has_tech, M16_hist_disposes_budgeted, M24_retry_policy_family, M25_retry_policy_nonempty, D1_simulator_reverted, D1_validator_reverted."""
import sys
from pathlib import Path
p = sys.argv[1]
t = Path(p).resolve()
if (t.parent / "contract.py").exists() and (t.parent / "catalogue.py").exists() and len(t.parents) > 2 \
        and (t.parents[2] / "PLAN.md").exists():
    sys.exit("refused: %s is the workflow.py of a repository's docs/plans; give a lone scratch copy" % p)
s = open(p).read()
edits = [
 ('prior_checkpoint = (k == "ARM_CKPT" and named_preds.get("A4.4armN") == "A4.4armN"\n                                    and "A4.4armN" in earlier_stages',
  'prior_checkpoint = (k == "ARM_CKPT"\n                                    and "A4.4armN" in earlier_stages'),
 ('if mode == "evidence" and kind not in DL[producer]["out"]:',
  'if False:'),
 ('\n                or attempt_at.get(k, -1) < request_at.get(f, len(history))):\n            raise PlanningRefusal("BAD_RETRY", "primary retry',
  '):\n            raise PlanningRefusal("BAD_RETRY", "primary retry'),
 ('if "DISP." + f in terminal_first:\n            raise PlanningRefusal("TERMINAL_CONFLICT"',
  'if False:\n            raise PlanningRefusal("TERMINAL_CONFLICT"'),
 ('and not waiting and capacity == 0:',
  'and not waiting:'),
 ('        if out.get(k) != TECH:\n            raise PlanningRefusal("BAD_RETRY", "no actual technical attempt',
  '        if False:\n            raise PlanningRefusal("BAD_RETRY", "no actual technical attempt'),
 ('                    return None, "its history disposes a still-authorized retry as exhausted at " + version',
  '                    pass'),
 ('and isinstance(row[0], str) and task_families.get(row[0]) == family',
  'and isinstance(row[0], str)'),
 ('and len(value[1]) == len(set(value[1])) and (not value[0] or bool(value[1])))',
  'and len(value[1]) == len(set(value[1])))'),
 ("                # Only permits that apply to the source's own last attempt count: its fault verified in this\n                # version, or the one issued with an inherited attempt, and never an attempt before the request.\n                capacity = 0\n                if f:\n                    policy = issued_policies[f] if f in issued_policies else primary_retry_policies.get(f, (0, ()))\n                    now = src not in inherited\n                    if retry_permit_applies(src, primary_faults.get(src) if now else issued_faults.get(src),\n                                            len(history) if now else attempt_at.get(src, -1), policy,\n                                            request_at.get(f, len(history))):\n                        capacity = ((remaining[f] if f in issued_policies else policy[0])\n                                    - sum(task_families[x] == f and x in st for x in primary_retries))\n",
  '                capacity = ((remaining[f] if f in issued_policies else primary_retry_policies.get(f, (0, ()))[0])\n                            - sum(task_families[x] == f and x in st for x in primary_retries)) if f else 0\n'),
 ('        for f in FAMS:\n            src = next((d["on"] for d in G.get("DISP." + f, {}).get("deps", ()) if d["need"] == OBS), None)\n            if statuses.get("DISP." + f) == OPERATIONAL and (src in h["primary_attempts"] or any(\n                    row[0] and primary_families[k] == f for k,row in h["primary_attempts"].items())):\n                policy = policies.get(f, (0, ()))\n                if retry_counts[f] < policy[0] and (last_status.get(src) != TECH or retry_permit_applies(\n                        src, attempts.get(src), attempt_at.get(src, -1), policy, issued_at.get(f, i))):\n                    return None, "its history disposes a still-authorized retry as exhausted at " + version\n',
  '        for f in FAMS:\n            if statuses.get("DISP." + f) == OPERATIONAL and any(row[0] and primary_families[k] == f\n                                                                  for k,row in h["primary_attempts"].items()):\n                if retry_counts[f] < policies[f][0]:\n                    return None, "its history disposes a still-authorized retry as exhausted at " + version\n'),
]
# The suite case each edit alone must fail (the label its FAIL line starts with), read by p10_mutant_runner.py.
refuses = [
 ['P1-08: an unnamed later stage with both fresh first arms blocked'],
 ["N20-03: B4p's map evidence kind removed from both its declaration"],
 ['FR-332: a conversion fault recorded before its request was issued'],
 ['FR-332: a primary retry requested in the same version as an owner stop'],
 ['FR-332: a failed score whose permit still applies'],
 ['FR-332: a fault declared on a TECH score that never ran'],
 ['FR-332: an issued history that disposes a failed score as exhausted'],
 ["FR-332: an LFM2 policy naming LFM3's job"],
 ["FR-332: an LFM2 policy naming LFM3's job"],
 ['FR-332: a verified fault with no approved (job, fault) pair', 'FR-332: a failed score that no permit of its request names'],
 ['FR-332: an issued history that disposes a failed score as exhausted'],
]
for a, b in edits:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
open(p, "w").write(s)
print("mutant written with", len(edits), "edits")
