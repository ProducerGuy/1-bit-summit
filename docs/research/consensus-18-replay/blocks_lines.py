"""Consensus 18, FR-028 (S-32): the simulator's reading of each decision's Blocks line in shared-rules.md section 9.
Each decision D1 to D15 is rejected alone (every other decision PASS, the default schedule); the script prints the
trophies left unreached and those still reached, and the decision's direct consumers that are left unreached, for
comparison with the Blocks line.
Usage: python3 -I -B blocks_lines.py REPO"""
import importlib.util
import os
import sys

spec = importlib.util.spec_from_file_location("workflow", os.path.join(sys.argv[1], "docs/plans/workflow.py"))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
b = W.simulate()
b0 = {k for k in W.N if b.get(k) is None}
T = sorted(k for k in W.N if W.N[k]["kind"] == "trophy")
print("trophies", len(T), T)
for i in range(1, 16):
    d = "D%d" % i
    s = W.simulate(decisions={d: "FAIL"})
    u = {k for k in W.N if s.get(k) is None} - b0
    print("==", d, "unreached trophies", len(sorted(t for t in T if t in u)), "reached",
          sorted(t for t in T if t not in u))
    print("   direct consumers unreached", sorted(k for k in W.N if any(x["on"] == d for x in W.N[k]["deps"]) and k in u))
