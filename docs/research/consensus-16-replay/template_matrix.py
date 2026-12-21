# Usage: python3 -I -B template_matrix.py <repo root>
import itertools, pathlib, runpy, sys
w = runpy.run_path(str(pathlib.Path(sys.argv[1]) / "docs/plans/workflow.py"))
g = w["simulate"].__globals__; sim = g["simulate"]; N = g["N"]
NEG = ("FAIL", "INCONCLUSIVE")
PROD = {"raw": "RAW_ASM", "teacher": "A1.5desc", "verified": "VA_DESC"}
def attempt(**kw):
    try:
        sim(**kw); return True, ""
    except ValueError as e:
        return False, str(e)
bad = n = 0
# 1: the first stage. Oracle (conversion A4.4): an arm closes as infeasible only when an unmet component its
# profile needs is terminally unfulfillable (its producer has a terminal failing record), no needed component is
# merely waiting (delayed, technical, approval pending), and every other prerequisite holds
for prof, r, t, v, ra in itertools.product(("kl", "verified_ce", "kl_raw", "kl_verified"),
                                           *[("PASS", "FAIL", "BLOCKED", "TECH")] * 3, ("PASS", "BLOCKED")):
    f = {k: s for k, s in (("RAW_ASM", r), ("A1.5desc", t), ("VA_DESC", v), ("RA_race", ra)) if s != "PASS"}
    var = {"A4.4arm0": prof}
    base = sim(forced=dict(f), variants=dict(var))
    need = g["OBJECTIVES"][prof]
    comp = {c: ("met" if base.get("TDATA.race." + c) == "PASS" else
                "dead" if base.get(PROD[c]) in NEG else "wait") for c in need}
    others = [d["on"] for d in N["A4.4arm0"]["deps"] if not d["on"].startswith("TDATA.race.")]
    want = ("dead" in comp.values() and "wait" not in comp.values()
            and all(base.get(x) == "PASS" for x in others))
    got, msg = attempt(forced=dict(f, **{"A4.4arm0": "UNAVAILABLE"}), variants=dict(var))
    n += 1
    if got != want:
        bad += 1; print("MISMATCH arm0", prof, f, comp, "oracle", want, "checker", got, msg[:160])
# 2: the continuation. Oracle: without a certified checkpoint it closes only once its applicable predecessor
# (the named one, or every registered one when none is named) is terminally failing and its other ordinary
# prerequisites hold; the cut's own closure is optional and legal only by its own rule
for a0, ar, named, cut in itertools.product(*[("PASS", "FAIL", "BLOCKED", "TECH")] * 2,
                                            (None, "A4.4arm0", "A4.4armRaw"), (False, True)):
    f = {k: s for k, s in (("A4.4arm0", a0), ("A4.4armRaw", ar)) if s != "PASS"}
    pr = {"A4.4armN": named} if named else None
    base = sim(forced=dict(f), predecessors=pr)
    preds = (named,) if named else ("A4.4arm0", "A4.4armRaw")
    cut_ok = all(base.get(x) in NEG for x in ("A4.4arm0", "A4.4armRaw"))
    ordinary = ("A1.2layout", "RA_race", "PLAN_CLOSED")
    want = (all(base.get(p) in NEG for p in preds) and all(base.get(x) == "PASS" for x in ordinary)
            and (not cut or cut_ok))
    ff = dict(f, **{"A4.4armN": "UNAVAILABLE"})
    if cut:
        ff["A4.4cut"] = "UNAVAILABLE"
    got, msg = attempt(forced=ff, predecessors=pr)
    n += 1
    if got != want:
        bad += 1; print("MISMATCH armN", f, named, "cut", cut, "oracle", want, "checker", got, msg[:160])
print("template matrix: %d cases, %d mismatches" % (n, bad))
