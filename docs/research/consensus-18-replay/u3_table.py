"""Consensus 18, FR-098: PLAN's U3 table checked against the committed logs. Runs scripts/real/smol_u3.py on
results/smollm2 (the fixed list of logs it names, distinct records by init, KL and accuracy, each untrained start
once), requires its output to equal the committed results/smollm2/u3.txt byte for byte, and requires each of the
four rows of PLAN's U3 table (section 2M, "Metric ranking among trained checkpoints") to give the same checkpoint
count and the same rank correlations, to two decimals, as the matching line of that output. Writes nothing.
Exits 1 if any check fails.
Usage: python3 -I -B u3_table.py REPO"""
import os
import re
import subprocess
import sys

root = sys.argv[1]
res = os.path.join(root, "results", "smollm2")
run = subprocess.run([sys.executable, "-I", "-B", os.path.join(root, "scripts", "real", "smol_u3.py"), res],
                     capture_output=True)
out = run.stdout
fails = 0
same = run.returncode == 0 and out == open(os.path.join(res, "u3.txt"), "rb").read()
print(("PASS" if same else "FAIL"), "smol_u3.py exits 0 and its output equals results/smollm2/u3.txt byte for byte")
fails += not same
got = {}
for line in out.decode().splitlines():
    m = re.match(r"(.+?): (\d+) checkpoints, .*KL ([+-]\d\.\d\d), agreement ([+-]\d\.\d\d), perplexity ([+-]\d\.\d\d)$",
                 line)
    if m:
        got[m.group(1)] = (int(m.group(2)),) + tuple(float(x) for x in m.group(3, 4, 5))
plan = open(os.path.join(root, "PLAN.md")).read()
table = plan[plan.index("**Metric ranking among trained checkpoints (U3"):]
for name, key in (("All trained", "all"), ("From the compensating start", "compensating start"),
                  ("From plain rounding", "rounding start"), ("Accuracy of 16% and above", "accuracy at least 16%")):
    m = re.search(r"^\| %s \| (\d+) \| (-?\d\.\d\d) \| (-?\d\.\d\d) \| (-?\d\.\d\d) \|$" % re.escape(name), table, re.M)
    row = (int(m.group(1)),) + tuple(float(x) for x in m.group(2, 3, 4)) if m else None
    ok = row is not None and row == got.get(key)
    print(("PASS" if ok else "FAIL"), "PLAN row %r: %s; smol_u3.py %r: %s" % (name, row, key, got.get(key)))
    fails += not ok
print("FAILS", fails)
sys.exit(1 if fails else 0)
