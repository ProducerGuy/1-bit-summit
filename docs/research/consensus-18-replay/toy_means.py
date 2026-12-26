"""Consensus 18, FR-101: PLAN's three toy tables (exp_nullspace, exp_gain, exp_twosided) as means of seeds 0, 1 and 2.
Each toy runs from a temporary copy of scripts/toy at each seed; the means are printed in the PLAN tables' columns,
and exp_twosided's saturation also from a copy that prints it to four decimals (the cells 77.9, 89.0 and 94.7).
Usage: python3 -I -B toy_means.py REPO"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

import numpy as np

root = pathlib.Path(sys.argv[1])
FINE = ("{sat:10.1%}", "{sat:10.4%}")


def num(x):
    return float(x.rstrip("%"))


with tempfile.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp) / "toy"
    shutil.copytree(root / "scripts" / "toy", d, ignore=shutil.ignore_patterns("__pycache__"))
    src = (d / "exp_twosided.py").read_text()
    assert src.count(FINE[0]) == 1
    (d / "exp_twosided_fine.py").write_text(src.replace(*FINE))
    out = {}
    for name in ("exp_nullspace", "exp_gain", "exp_twosided", "exp_twosided_fine"):
        for s in range(3):
            r = subprocess.run([sys.executable, "-I", "-B", str(d / (name + ".py")), str(s)], capture_output=True,
                               text=True, cwd=tmp, check=True)
            out[name, s] = [l.split() for l in r.stdout.split("\n")[1:] if l.strip()]
print("exp_nullspace: d/k, at +-scale %, naive err, equiv-then-snap err; per-seed saturation; (d-k+G)/d")
R = [out["exp_nullspace", s] for s in range(3)]
for i in range(len(R[0])):
    v = np.array([[num(R[s][i][j]) for j in (0, 1, 2, 4)] for s in range(3)])
    dk = v[0, 0]
    k = round(512 / dk)
    pred = (512 - k + 4) / 512 * 100
    m = v.mean(0)
    print("  %5.2f  %.1f%%  %.2f  %.2f   seeds sat %s  pred %.2f%%  max dev %.2f  snap>naive in every seed: %s"
          % (m[0], m[1], m[2], m[3], v[:, 1].tolist(), pred, abs(v[:, 1] - pred).max(), bool((v[:, 3] > v[:, 2]).all())))
print("exp_gain: path, rule, block gain, rel err")
R = [out["exp_gain", s] for s in range(3)]
for i in range(len(R[0])):
    v = np.array([[num(R[s][i][4]), num(R[s][i][2])] for s in range(3)])
    print("  %s %s  kept %.2f  err %.2f" % (R[0][i][0], R[0][i][1], *v.mean(0)))
print("exp_twosided: in, out, at +-scale %, predicted %, naive, snap")
R = [out["exp_twosided", s] for s in range(3)]
for i in range(len(R[0])):
    v = np.array([[num(R[s][i][j]) for j in (0, 1, 3, 4, 5, 6)] for s in range(3)])
    m = v.mean(0)
    print("  %.0f %.0f  %.2f%%  %.1f%%  %.2f  %.2f   seeds sat %s" % (m[0], m[1], m[2], m[3], m[4], m[5], v[:, 2].tolist()))
print("exp_twosided saturation to four decimals: in, out, seeds, mean")
R = [out["exp_twosided_fine", s] for s in range(3)]
for i in range(len(R[0])):
    sat = [num(R[s][i][3]) for s in range(3)]
    print("  %s %s  %s  %.3f" % (R[0][i][0], R[0][i][1], sat, sum(sat) / 3))
