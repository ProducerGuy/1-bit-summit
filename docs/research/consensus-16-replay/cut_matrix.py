# Usage: python3 -I -B cut_matrix.py <repo root>
import itertools, pathlib, runpy, sys
w = runpy.run_path(str(pathlib.Path(sys.argv[1]) / "docs/plans/workflow.py"))
g = w["simulate"].__globals__; sim = g["simulate"]
# oracle from conversion A4.4 text: every first-stage member terminal failing (FAIL/INCONCLUSIVE), no checkpoint,
# every ordinary prerequisite of the cut held; TECH, BLOCKED (delay) and PASS are not absence
ARM = ("PASS", "FAIL", "INCONCLUSIVE", "BLOCKED", "TECH")
ORD = ("PASS", "FAIL", "BLOCKED")
bad = n = 0
for a0, ar, v, b3, ra in itertools.product(ARM, ARM, ORD, ORD, ("PASS", "BLOCKED")):
    f = {k: s for k, s in (("A4.4arm0", a0), ("A4.4armRaw", ar), ("V_READY", v), ("B3", b3), ("RA_race", ra))
         if s != "PASS"}
    base = sim(forced=dict(f))
    want = (all(base.get(x) in ("FAIL", "INCONCLUSIVE") for x in ("A4.4arm0", "A4.4armRaw"))
            and all(base.get(d["on"]) == "PASS" for d in g["N"]["A4.4cut"]["deps"] if d["on"] != "ARM_CKPT"))
    try:
        sim(forced=dict(f, **{"A4.4cut": "UNAVAILABLE"})); got = True
    except ValueError as e:
        got = False; msg = str(e)
    n += 1
    if got != want:
        bad += 1
        print("MISMATCH", f, "oracle", want, "checker", got, "" if got else msg[:200],
              {x: base.get(x) for x in ("A4.4arm0", "A4.4armRaw", "F1s", "V_READY", "B3", "RA_race")})
print("cut matrix: %d cases, %d mismatches" % (n, bad))
