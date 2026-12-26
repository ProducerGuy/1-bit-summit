"""Consensus 19 adaptation of consensus 18 section 4E (FR-186 to FR-197): planted cases for the repaired scripts. Every script runs from a
temporary copy of the repository's scripts folder, so nothing in the repository is written.
1. Rule removal: each rule of a repaired verifier is removed in turn from a copy; the verifier must then fail
   (cage_projection_check.py, flip_price_check.py: exit status not 0 and no "all checks pass"; cage_inverse_check.py:
   the derived rule no longer makes 2,000 of 2,000 exact round trips on both sides of the unit L1 ball). Each
   unchanged verifier passes first. Every rule of cage_projection_check.py's certificate (18 removals: each check,
   each clause of the shape and finiteness check, the tolerances and the all-saturated branch) must make the
   verifier print a failed check and exit 1, with no traceback.
2. Synthetic inputs against the repaired code: smol_freesigns.py flips exactly the nominal count and only favoured
   signs (FR-191); smol_exp.py and real_whole.py count flips element-weighted with zeros as positive (FR-193);
   smol_c85b.py counts signs the same way (FR-155); the training records hold every argument the training path
   reads (FR-194); every results JSON file parses strictly (FR-196); paired_evidence.py refuses impossible input
   by name, also under python3 -O (FR-197); plateau_check.py evaluates at U and 1.05 U (FR-190).
Exits 1 if any case fails.
Usage: python3 -I -B scripts_planted_cases.py REPO"""
import glob
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import types

import numpy as np

root = pathlib.Path(sys.argv[1])
bad = 0


def report(ok, name, detail=""):
    global bad
    bad += not ok
    print(("PASS " if ok else "FAIL ") + name + ((" (" + detail + ")") if detail and not ok else ""), flush=True)


def run(rel, edit=None, opt=False, args=()):
    """Run scripts/REL from a temporary copy of the scripts folder, with one text edit (old, new) applied."""
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp) / "scripts"
        shutil.copytree(root / "scripts", d, ignore=shutil.ignore_patterns("__pycache__"))
        p = d / rel
        if edit is not None:
            src = p.read_text()
            assert src.count(edit[0]) == 1, (rel, edit[0])
            p.write_text(src.replace(edit[0], edit[1], 1))
        cmd = [sys.executable, "-I", "-B"] + (["-O"] if opt else []) + [str(p)] + [str(a) for a in args]
        return subprocess.run(cmd, capture_output=True, text=True, cwd=tmp)


# 1. rule removal
CAGE = {
    "overflow not caught": ("    except OverflowError:", "    except ZeroDivisionError:"),
    "type rule of the old version": ("if not isinstance(x, numbers.Real) or isinstance(x, (bool, np.bool_)):",
                                     "if not isinstance(x, (float, int)):"),
    "certificate not called": ("    certify(w, y, c, r2)\n    return w", "    return w"),
    "largest k instead of smallest": ("            if vals[0] <= 1.0:", "            if vals[0] <= 1.0 and k == m - 1:"),
}
# every rule of the certificate: each removal must make the run print a failed check and exit 1, with no traceback
CERT = {
    "shape and finiteness check removed": ("if w.shape != y.shape or not np.all(np.isfinite(w)):", "if False:"),
    "shape clause removed": ("if w.shape != y.shape or not np.all(np.isfinite(w)):", "if not np.all(np.isfinite(w)):"),
    "finiteness clause removed": ("if w.shape != y.shape or not np.all(np.isfinite(w)):", "if w.shape != y.shape:"),
    "zero radius check removed": ("        if np.any(w != 0):", "        if False:"),
    "cap check removed": ("if np.any(np.abs(w) > c):", "if False:"),
    "radius check removed": ("if abs(math.fsum((u * u).tolist()) - rho) > tol * rho:", "if False:"),
    "radius tolerance made absolute": ("if abs(math.fsum((u * u).tolist()) - rho) > tol * rho:",
                                       "if abs(math.fsum((u * u).tolist()) - rho) > 1e-12 * max(1.0, rho):"),
    "sign check removed": ("if np.any(np.signbit(w[nz_both]) != np.signbit(y[nz_both])):", "if False:"),
    "short support saturation removed": ("if np.any(np.abs(w[nz]) != c):", "if False:"),
    "tie rule sign removed": ("if np.any(w[~nz] < 0):", "if False:"),
    "fill order removed": (
        "        if np.any(w[~nz][full + 1:] != 0):\n            raise RuntimeError(\"certificate: zero coordinates must be filled in index order\")\n        # A coordinate with no prescribed remainder must be exactly zero in raw units.\n        allowed = max(0.0, rho - m)\n        for i, value in enumerate(w[~nz]):\n            want = math.sqrt(min(1.0, max(0.0, allowed - i)))\n            if want == 0.0 and value != 0:\n                raise RuntimeError(\"certificate: no prescribed remainder for a zero coordinate\")\n            if want > 0.0 and abs(abs(value) / c - want) > tol * want + SUB / c + SUB:\n                raise RuntimeError(\"certificate: prescribed fill magnitude not met\")",
        "        pass"),
    "zero coordinates check removed": ("if np.any(w[~nz] != 0):", "if False:"),
    "all-saturated support branch removed": ("    if not free.any():\n", "    if False:\n"),
    "all-saturated support refused again": (
        "        # to exactly 1).\n        return\n",
        "        # to exactly 1).\n        raise RuntimeError(\"certificate: no unsaturated coordinate although the "
        "support exceeds the radius\")\n"),
    "subnormal precision term removed": ("    res = SUB / c + SUB", "    res = 0.0"),
    "proportionality removed": ("if np.max(np.abs(au[free] - t * h)) > tol * au[free].max() + (nf + 1) * res:",
                                "if False:"),
    "saturated below the top removed": ("        if a[sat].min() < top:", "        if False:"),
    "water level removed": ("        if level < threshold:", "        if False:"),
}
FLIP = {"null direction absolute (old rule)": ("    return _terms(np.zeros_like(ss), ss, H)[2] == 0",
                                              "    return d <= 1e-15"),
        "negative zero accepted": ("scale < 0 or np.signbit(scale) or", "scale < 0 or")}
for rel, muts in (("cage_projection_check.py", CAGE), ("flip_price_check.py", FLIP)):
    r = run(rel)
    report(r.returncode == 0 and "all checks pass" in r.stdout, "%s unchanged passes" % rel, r.stdout[-200:])
    for name, edit in muts.items():
        r = run(rel, edit)
        report(r.returncode != 0 and "all checks pass" not in r.stdout, "%s with %s fails" % (rel, name),
               "exit %d, %s" % (r.returncode, r.stdout.strip().splitlines()[-1:] if r.stdout.strip() else r.stderr[-120:]))
for name, edit in CERT.items():
    r = run("cage_projection_check.py", edit)
    last = (r.stdout.strip().splitlines() or [""])[-1]
    report(r.returncode == 1 and last.endswith(" checks FAIL") and "Traceback" not in r.stderr,
           "cage_projection_check.py with the certificate's %s prints a failed check and exits 1" % name,
           "exit %d, %r" % (r.returncode, last))
DERIVED = "derived: smallest k, rest divided by eps, zero inside the ball: 2000 of 2000 round trips exact outside " \
          "the unit L1 ball, 2000 of 2000 inside it"
r = run("cage_inverse_check.py")
report(DERIVED in r.stdout, "cage_inverse_check.py unchanged: the derived rule is exact on both sides", r.stdout[-300:])
for name, edit in (("no zero map inside the ball", ('"smallest", True, True)):', '"smallest", True, False)):')),
                   ("the zero point's subgradient ball removed", ("    if not np.any(w):", "    if False:"))):
    r = run("cage_inverse_check.py", edit)
    report(r.returncode == 0 and DERIVED not in r.stdout, "cage_inverse_check.py with %s fails its derived line" % name)

# 2. synthetic inputs against the repaired code
src = (root / "scripts/real/smol_freesigns.py").read_text()
rng = np.random.default_rng(0)
st = types.SimpleNamespace(BODY=["a", "b"])
shapes = {"a": (200, 128), "b": (300, 96)}
U = {k: np.where(rng.random(sh) < 0.7, 0.0, rng.random(sh)).astype(np.float32) for k, sh in shapes.items()}
gn = {k: np.where(rng.random(sh) < 0.9, rng.random(sh), -1.0).astype(np.float32) for k, sh in shapes.items()}
s0 = {k: np.where(rng.random(sh) < 0.5, 1.0, -1.0).astype(np.float32) for k, sh in shapes.items()}
ns = dict(np=np, st=st, U=U)
exec(src[src.index("def apply("):src.index("\ngn = gains(s0, 0)")], ns)
for by in ("smallest", "gain"):
    for kk in (8000, 16000):
        sg = ns["apply"](s0, gn, kk, by)
        ch = sum(int((sg[k] != s0[k]).sum()) for k in st.BODY)
        onlyfav = all(np.all(gn[k][sg[k] != s0[k]] > 0) for k in st.BODY)
        report(ch == kk and onlyfav, "FR-191 smol_freesigns apply(%s, %d) flips exactly %d favoured signs" % (by, kk, kk),
               "flipped %d, only favoured %s" % (ch, onlyfav))
rng = np.random.default_rng(0)
W = {"big": rng.standard_normal((2304, 768)), "small": rng.standard_normal((768, 768))}
for k in W:
    W[k][rng.random(W[k].shape) < 0.05] = 0.0
Wd = {k: np.where(rng.random(v.shape) < (0.3 if k == "big" else 0.1), -1.0, 1.0) * np.where(v >= 0, 1.0, -1.0) * 0.01
      for k, v in W.items()}
body, teacher = list(W), W
direct = sum(int(np.count_nonzero((Wd[k] > 0) != (W[k] >= 0))) for k in body) / sum(W[k].size for k in body)
for rel, pat in (("real/smol_exp.py", r"    fl_ = (.*?)   #"), ("real/real_whole.py", r"    flips = (.*?)   #")):
    val = eval(re.search(pat, (root / "scripts" / rel).read_text()).group(1))
    report(val == direct, "FR-193 %s counts flips element-weighted, zeros as positive" % rel, "%r against %r" % (val, direct))
c85 = (root / "scripts/real/smol_c85b.py").read_text()
report("np.mean((Q >= 0) != (E >= 0))" in c85 and "np.sign(Q) != np.sign(E)" not in c85,
       "FR-155 smol_c85b.py counts sign changes with zeros as positive")
with tempfile.TemporaryDirectory() as tmp:   # FR-194: every argument the training path reads is in the record
    for script, keys in (("smol_train.py", ["init", "lr", "steps", "tag", "seed", "lr_s", "model", "text",
                                            "teacher_cache", "start_file", "signs_file"]),
                         ("smol_train_tied.py", ["init", "model", "text", "teacher_cache", "q_file", "body_file",
                                                 "gain_file", "lr", "steps", "tag", "seed", "lr_s", "lr_g", "eps",
                                                 "freezeq", "train_gain"])):
        s = (root / "scripts/real" / script).read_text()
        main = s[s.index("if __name__ == '__main__':"):]
        block = main[main.index("recipe = dict("):]
        record = block[:block.index("log.append(r)")]
        missing = [k for k in keys if not re.search(r"\b" + k + r"=", record)]
        report(not missing, "FR-194 %s records every training argument" % script, "missing %s" % missing)
    g = types.ModuleType("gguf")
    g.GGUFReader = object
    q = types.ModuleType("gguf.quants")
    q.dequantize = None
    sys.modules["gguf"], sys.modules["gguf.quants"] = g, q
    shutil.copytree(root / "scripts/real", pathlib.Path(tmp) / "real", ignore=shutil.ignore_patterns("__pycache__"))
    sys.path.insert(0, str(pathlib.Path(tmp) / "real"))
    import smol_train
    rec = dict(kl=1.0, a=float("nan"), b=float("inf"), c=np.float32("nan"), d=dict(e=float("-inf")), f=[1.0, float("nan")])
    out = smol_train.dumps(rec)
    try:
        json.loads(out, parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
        strict = True
    except ValueError:
        strict = False
    report(strict, "FR-194 the training record is strict JSON (NaN and infinity written as null)", out)
    sys.path.pop(0)
files = sorted(glob.glob(str(root / "results" / "**" / "*.json"), recursive=True))
nonstrict = []
for f in files:
    try:
        json.loads(pathlib.Path(f).read_text(), parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
    except ValueError:
        nonstrict.append(os.path.relpath(f, root))
report(bool(files) and not nonstrict, "FR-196 every results JSON file parses strictly (%d files)" % len(files),
       str(nonstrict))
HEAD = "seed,benchmark,cluster,n,reference_sum,student_sum\n"
CASES = {"a student sum above n": "0,A,c1,10,8,12\n0,A,c2,10,8,7\n1,A,c1,10,8,7\n1,A,c2,10,8,7\n",
         "a zero reference": "0,A,c1,10,0,7\n0,A,c2,10,0,7\n1,A,c1,10,0,7\n1,A,c2,10,0,7\n",
         "an empty file": "",
         "a missing cell": "0,A,c1,10,8,7\n0,A,c2,10,8,7\n1,A,c1,10,8,7\n",
         "a duplicate row": "0,A,c1,10,8,7\n0,A,c1,10,8,7\n1,A,c1,10,8,7\n1,A,c1,10,8,7\n",
         "a fractional n": "0,A,c1,10.5,8,7\n0,A,c2,10,8,7\n1,A,c1,10.5,8,7\n1,A,c2,10,8,7\n",
         "a negative sum": "0,A,c1,10,8,-1\n0,A,c2,10,8,7\n1,A,c1,10,8,7\n1,A,c2,10,8,7\n",
         "a NaN sum": "0,A,c1,10,8,nan\n0,A,c2,10,8,7\n1,A,c1,10,8,7\n1,A,c2,10,8,7\n",
         "a reference that differs between seeds": "0,A,c1,10,8,7\n0,A,c2,10,8,7\n1,A,c1,10,9,7\n1,A,c2,10,8,7\n"}
with tempfile.TemporaryDirectory() as tmp:
    for name, rows in CASES.items():
        p = pathlib.Path(tmp) / "case.csv"
        p.write_text(HEAD + rows if rows else "")
        for opt in (False, True):
            r = run("tools/paired_evidence.py", opt=opt, args=(p,))
            report(r.returncode == 1 and "refused:" in r.stdout + r.stderr and "Traceback" not in r.stderr,
                   "FR-197 paired_evidence.py refuses %s by name%s" % (name, " under -O" if opt else ""),
                   "exit %d %s" % (r.returncode, (r.stdout + r.stderr)[-160:]))
    p = pathlib.Path(tmp) / "valid.csv"
    p.write_text(HEAD + "0,A,c1,10,8,7\n0,A,c2,10,8,6\n1,A,c1,10,8,7\n1,A,c2,10,8,8\n")
    r = run("tools/paired_evidence.py", args=(p,))
    try:
        json.loads(r.stdout, parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
        ok = r.returncode == 0
    except ValueError:
        ok = False
    report(ok, "FR-197 paired_evidence.py accepts a valid file and prints strict JSON", r.stdout[-200:] + r.stderr[-200:])
r = run("plateau_check.py")
report(r.returncode == 0 and "1.0054" in r.stdout, "FR-190 plateau_check.py evaluates at U and 1.05 U (1.0054)",
       r.stdout[-200:] + r.stderr[-200:])
print("FAILS", bad)
sys.exit(1 if bad else 0)
