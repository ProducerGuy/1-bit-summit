# Usage: python3 -I -B history_matrix.py <repo root>. On a build without a separate FIRST_QUAL record it reads the
# freeze record in its place, so the same invariants also run against 8ba2b07.
import itertools, pathlib, runpy, sys
w = runpy.run_path(str(pathlib.Path(sys.argv[1]) / "docs/plans/workflow.py"))
g = w["simulate"].__globals__; sim = g["simulate"]
# Invariants (conversion A4.5, A5; shared-rules Recipe identity): the first qualified recipe is one immutable record;
# F2 is issued once, from that record, in the first version where both pins hold; every transfer reproduces it;
# a later candidate, a failed later attempt or a delayed pin never changes it
bad = n = 0
DIMS = (("PASS", "FAIL", "BLOCKED"), ("PASS", "BLOCKED"), ("PASS", "BLOCKED"), ("kl", "raw"))
for v1, v2 in itertools.product(itertools.product(*DIMS), repeat=2):
    later = []
    prior = None
    try:
        for i, (conf, pin2, pin3, a7) in enumerate((v1, v2)):
            f = {k: s for k, s in (("A4.5train", conf), ("A5.lfm2.pin", pin2), ("A5.lfm3.pin", pin3)) if s != "PASS"}
            kw = dict(forced=f, variants={"A4.7": a7})
            if prior is not None:
                kw.update(prior=prior)
                if prior.get("A4.7") == "PASS" and prior.get("A4.7sel") == "PASS":
                    kw["selected"] = {"A4.5train": "A4.7"}
                    later.append(i)
            prior = sim(**kw)
    except ValueError as e:
        n += 1; bad += 1; print("REFUSED legal history", v1, v2, e); continue
    n += 1
    h = prior.history
    fq = [r.get("FIRST_QUAL", r["F2"]) for r in h if r.get("FIRST_QUAL", r["F2"]) is not None]
    f2 = [r["F2"] for r in h if r["F2"] is not None]
    errs = []
    if len(fq) > 1: errs.append("FIRST_QUAL issued twice %s" % fq)
    if len(f2) > 1: errs.append("F2 issued twice %s" % f2)
    if f2 and (not fq or f2[0] != fq[0]): errs.append("F2 %s differs from FIRST_QUAL %s" % (f2, fq))
    if f2 and [i for i, r in enumerate(h) if r["F2"]][0] < [i for i, r in enumerate(h) if r.get("FIRST_QUAL", r["F2"])][0]:
        errs.append("F2 before FIRST_QUAL")
    for c in ("A5.lfm2.conv", "A5.lfm3.conv"):
        if c in prior.recipes and (not f2 or prior.recipes[c] != f2[0]):
            errs.append("%s ran %s, not F2 %s" % (c, prior.recipes[c], f2))
    # the first qualification is the first version whose own confirmation passed
    firsts = [i for i, (conf, *_r) in enumerate((v1, v2)) if conf == "PASS"]
    if bool(fq) != bool(firsts): errs.append("FIRST_QUAL presence %s against passed confirmations %s" % (fq, firsts))
    if fq and firsts:
        want = (v2[3],) if firsts[0] == 1 and later else ("kl",)
        if fq[0] != want: errs.append("FIRST_QUAL %s, expected %s" % (fq[0], want))
    pins = [i for i, v in enumerate((v1, v2)) if v[1] == "PASS" and v[2] == "PASS"]
    if bool(f2) != bool(firsts and any(i >= firsts[0] for i in range(2)
                                       if (v1, v2)[i][1] == "PASS" and (v1, v2)[i][2] == "PASS")):
        errs.append("F2 presence %s with confirmations %s and pins %s" % (f2, firsts, pins))
    if errs:
        bad += 1; print("MISMATCH", v1, v2, errs)
print("history matrix: %d histories, %d mismatches" % (n, bad))
