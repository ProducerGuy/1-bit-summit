"""Consensus 18, FR-323: what a failed exclusion lock leaves unreached. The simulator runs the default schedule and
the schedule with EXCLUSION_LOCK forced FAIL; the script prints the number of nodes the default schedule reaches and
the failed lock leaves unreached, by kind, and among them the typed inputs and the admission nodes (every node whose
name contains ADMIT).
Usage: python3 -I -B exclusion_lock_reach.py REPO"""
import collections
import importlib.util
import os
import sys

spec = importlib.util.spec_from_file_location("workflow", os.path.join(sys.argv[1], "docs/plans/workflow.py"))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
base = W.simulate()
lock = W.simulate(forced={"EXCLUSION_LOCK": "FAIL"})
lost = [k for k in base if k not in lock]
inputs = [k for k in W.N if W.N[k]["kind"] == "input"]
admit = [k for k in W.N if "ADMIT" in k]
print("nodes %d; reached by the default schedule %d; left unreached by the failed lock %d"
      % (len(W.N), len(base), len(lost)))
print("by kind:", dict(sorted(collections.Counter(W.N[k]["kind"] for k in lost).items())))
print("typed inputs left unreached: %d of %d" % (sum(k in lost for k in inputs), len(inputs)))
print("admission nodes left unreached: %d of %d: %s" % (sum(k in lost for k in admit), len(admit), sorted(admit)))
