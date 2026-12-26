"""Consensus 18, FR-096 and FR-333: the smallest seed count that reaches 80% and 90% power with the repository's
seed_power (`scripts/tools/paired_evidence.py`: the exact one-sided noncentral-t calculation at alpha 0.025), for a
seed spread of 0.2, 0.5 and 1.0 points and the allowance DELTA (default 0.5824; 0.58 in FR-333's table).
Usage: python3 -I -B seed_counts.py REPO [DELTA]"""
import os
import sys
src = open(os.path.join(sys.argv[1], "scripts", "tools", "paired_evidence.py")).read().split("\ndef main")[0]
ns = {}
exec(src, ns)
sp = ns["seed_power"]
DELTA = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5824
for target in (0.8, 0.9):
    out = []
    for sd in (0.2, 0.5, 1.0):
        s = 2
        while sp(sd, DELTA, s) < target:
            s += 1
        out.append((sd, s))
    print("allowance %s, power %.0f%%:" % (DELTA, target * 100), out)
