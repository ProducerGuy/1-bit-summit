"""Generated histories of one to three versions against the simulator. Usage:
python3 -I -B fuzz_histories_v11.py <repo root> <seed> <count>

Each version varies the first confirmation's outcome, both target pins, the race arms and the cut, the later
candidate's profile and selection, a named continuation predecessor, and the T4 and T8 awards (current or an
earlier version, issued or not). Some histories also tamper with an issued schedule or change the semantic policy
between versions. Every refusal must be a named ValueError. Invariants on every accepted history: FIRST_QUAL and
F2 each issued at most once, F2 never before FIRST_QUAL and always its exact recipe; both transfers run the F2
recipe; the first qualification is the first version whose confirmation passed, with that version's confirmed
recipe; earlier history records unchanged; no inherited certificate reported as the current attempt's; T3 only
with its pilot and both first-stage arms passed; each replication reproduces its award's recipe."""
import contextlib, importlib.util, io, random, re, sys, traceback
spec = importlib.util.spec_from_file_location("wf", sys.argv[1] + "/docs/plans/workflow.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
rnd = random.Random(int(sys.argv[2]))
BL = m.BLOCKED
CONF = ("PASS", "PASS", "FAIL", BL, "TECH")
PIN = ("PASS", "PASS", "PASS", BL, "FAIL")
ARM = ("PASS", "PASS", "FAIL", BL)
stats = {"histories": 0, "accepted": 0, "refused": 0, "crashes": 0, "broken": 0,
         "tamper refused": 0, "policy refused": 0, "with F2 delayed past FIRST_QUAL": 0, "with a later candidate": 0}
REASONS = {}


def version(prior, n):
    f = {}
    for node, pool in (("A4.5train", CONF), ("A5.lfm2.pin", PIN), ("A5.lfm3.pin", PIN), ("A4.4arm0", ARM),
                       ("A4.4armRaw", ARM)):
        x = rnd.choice(pool)
        if x != "PASS":
            f[node] = x
    if f.get("A4.4arm0") in ("FAIL",) and f.get("A4.4armRaw") in ("FAIL",) and rnd.random() < .5:
        f["A4.4cut"] = "UNAVAILABLE"
    kw = {"forced": f, "variants": {"A4.7": rnd.choice(m.TEMPLATE_PROFILES["A4.7"])}}
    if rnd.random() < .3:
        kw["predecessors"] = {"A4.4armN": rnd.choice(m.CONTINUES["A4.4armN"])}
    if prior is not None:
        kw["prior"] = prior
        if rnd.random() < .6:
            kw["selected"] = {"A4.5train": "A4.7"}
        aw = {}
        for t in ("T4", "T8"):
            if rnd.random() < .4:
                aw[t] = rnd.choice(["current"] + ["v%d" % i for i in range(1, n)])
        if aw:
            kw["awards"] = aw
    return kw


def check(s, kws):
    errs = []
    h = s.history
    fq = [(i, r["FIRST_QUAL"]) for i, r in enumerate(h) if r["FIRST_QUAL"] is not None]
    f2 = [(i, r["F2"]) for i, r in enumerate(h) if r["F2"] is not None]
    if len(fq) > 1 or len(f2) > 1:
        errs.append("FIRST_QUAL %s or F2 %s issued twice" % (fq, f2))
    if f2 and (not fq or f2[0][0] < fq[0][0] or f2[0][1] != fq[0][1]):
        errs.append("F2 %s is not FIRST_QUAL %s" % (f2, fq))
    for c in ("A5.lfm2.conv", "A5.lfm3.conv"):
        if c in s.recipes and (not f2 or s.recipes[c] != f2[0][1]):
            errs.append("%s ran %s, F2 %s" % (c, s.recipes[c], f2))
    passed = [i for i, r in enumerate(h) if r["statuses"].get("A4.5train") == "PASS"]
    if bool(fq) != bool(passed) or (fq and fq[0][0] != passed[0]):
        errs.append("FIRST_QUAL %s, first passed confirmation in version %s" % (fq, passed[:1]))
    if set(s.inherited) & set(s):
        errs.append("an inherited certificate reported as current")
    if s.get("T3") == "PASS" and any(s.get(a) != "PASS" for a in ("A4.4pilot", "A4.4arm0", "A4.4armRaw")):
        errs.append("T3 without its pilot and both first-stage arms")
    for t in ("T4", "T8"):
        for kind in ("replay", "fresh"):
            c = "A6.%s.%s" % (kind, t)
            if c in s.recipes:
                ver = s.bindings["keys"].get(c, (None, None))[1]
                rec = (h[-1] if ver == "current" else h[int(ver[1:]) - 1])["awards"].get(t) if ver else None
                if s.recipes[c] != rec:
                    errs.append("%s ran %s, its award %s is %s" % (c, s.recipes[c], ver, rec))
    return errs


for i in range(int(sys.argv[3])):
    stats["histories"] += 1
    n = rnd.randint(1, 3)
    prior, kws = None, []
    mode = rnd.choice(["plain"] * 8 + ["tamper", "policy"])
    try:
        for v in range(1, n + 1):
            if prior is not None and mode == "tamper" and v == n:   # always a real change to an issued value
                node = rnd.choice(["A4.5train", "F2", "QUAL", "A4.4arm0"])
                prior[node] = "FAIL" if prior.get(node) == "PASS" else "PASS"
            old = None
            if prior is not None and mode == "policy" and v == n:
                old = m.TEMPLATE_PROFILES["A4.7"]
                m.TEMPLATE_PROFILES["A4.7"] = tuple(reversed(old))
            kw = version(prior, v)
            kws.append(kw)
            try:
                prior = m.simulate(**kw)
            finally:
                if old is not None:
                    m.TEMPLATE_PROFILES["A4.7"] = old
    except ValueError as e:
        stats["refused"] += 1
        msg = str(e)
        if "altered after it was issued" in msg:
            stats["tamper refused"] += 1
        if "semantic policy" in msg:
            stats["policy refused"] += 1
        key = re.sub(r"[A-Z][A-Za-z0-9_.]+", "X", msg)[:110]
        REASONS[key] = REASONS.get(key, 0) + 1
        continue
    except Exception as e:
        stats["crashes"] += 1
        print("CRASH", type(e).__name__, e, kws)
        traceback.print_exc(limit=3)
        continue
    stats["accepted"] += 1
    if mode in ("tamper", "policy") and n > 1:
        stats["broken"] += 1
        print("ACCEPTED a %s history" % mode, kws[-1])
    h = prior.history
    errs = ["history length %d for %d versions" % (len(h), n)] if len(h) != n else []
    errs += check(prior, kws)
    fqv = [j for j, r in enumerate(h) if r["FIRST_QUAL"]]
    f2v = [j for j, r in enumerate(h) if r["F2"]]
    if fqv and f2v and f2v[0] > fqv[0]:
        stats["with F2 delayed past FIRST_QUAL"] += 1
    if any(k.get("selected") for k in kws):
        stats["with a later candidate"] += 1
    if errs:
        stats["broken"] += 1
        print("BROKEN", errs, kws)
for r, k in sorted(REASONS.items(), key=lambda x: -x[1]):
    print(k, r)
print(", ".join("%s %d" % kv for kv in stats.items()))
