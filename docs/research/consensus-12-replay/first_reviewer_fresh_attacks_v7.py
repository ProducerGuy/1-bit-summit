"""First reviewer's ported and fresh attacks on the revised checker. No model jobs.
Usage: python3 -I -B first_reviewer_fresh_attacks_v7.py <repo root>"""
import copy, importlib.util, pathlib, sys, io, contextlib
root = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("wf", root / "docs/plans/workflow.py")
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
bad_count = [0]


def expect(name, ok, detail=""):
    print(("OK   " if ok else "MISS ") + name + ("" if ok else "  " + str(detail)[:300]))
    bad_count[0] += not ok


def dep(G, k, x, need):
    for d in G[k]["deps"]:
        if d["on"] == x:
            d["need"] = need
            return
    raise KeyError((k, x))


def drop(G, k, x):
    G[k]["deps"] = [d for d in G[k]["deps"] if d["on"] != x]


def add(G, k, x, need="pass"):
    G[k]["deps"].append({"on": x, "need": need})


def rejected(name, fn, regen=True, want=None):
    G, D, C = copy.deepcopy(m.N), copy.deepcopy(m.DECL), copy.deepcopy(m.CT)
    try:
        fn(G, D, C)
        if regen:
            C.update(m.derive(G, D, C))
        b = m.full_check(G, D, C, None)
    except Exception as e:
        expect(name + " (threw)", False, repr(e))
        return
    hit = bool(b) and not any(x.startswith("EXCEPTION") for x in b) and (want is None or any(want in x for x in b))
    expect(name, hit, b[:3])


def cat_rejected(name, fn, want):
    saved = copy.deepcopy(m.CAT)
    try:
        fn(m.CAT)
        b = m.catalogue_rules(m.N, m.DECL, m.CT)
    finally:
        m.CAT.clear()
        m.CAT.update(saved)
    expect(name, any(want in x for x in b), b[:3])


def refused(name, **kw):
    try:
        m.simulate(**kw)
        expect(name, False, "accepted")
    except ValueError as e:
        expect(name, True)


def ran(k, s):
    return s.get(k) not in (None, m.UNAVAILABLE)


# ---- the second reviewer's Y attacks, ported to the renamed initializers
rejected("Y01 scope erased A4.5train", lambda G, D, C: D["A4.5train"].update(lin="none"))
rejected("Y02 scope erased A5.lfm2.conv", lambda G, D, C: D["A5.lfm2.conv"].update(fam="shared"))
rejected("Y03 input scope erased REC_SEL.prism", lambda G, D, C: D["REC_SEL.prism"].update(lin="none"))
rejected("Y04 component made mandatory", lambda G, D, C: dep(G, "A4.5train", "TDATA.conf.raw", m.P))
rejected("Y05 mandatory component made conditional", lambda G, D, C: dep(G, "A4.4armRaw", "TDATA.race.raw", m.C))
rejected("Y06 D6 removed from INIT.conf", lambda G, D, C: drop(G, "INIT.conf", "D6"))
rejected("Y07 RACE_DESIGN removed from INIT.race.arm0", lambda G, D, C: drop(G, "INIT.race.arm0", "RACE_DESIGN"))
rejected("Y08 L_rec removed from INIT.early", lambda G, D, C: drop(G, "INIT.early", "L_rec"))
for n, fn in [("Y09", lambda G, D, C: G["B1"].update(what=None)), ("Y10", lambda G, D, C: G["B1"].update(kind=[])),
              ("Y11", lambda G, D, C: G["B1"]["deps"][0].update(need=[])),
              ("Y12", lambda G, D, C: C.update(NODES=None)), ("Y13", lambda G, D, C: C["DEPS"].update(B1=[5])),
              ("Y15", lambda G, D, C: C.update(__evil__=[])), ("Y17", lambda G, D, C: G["B1"].update(what=42))]:
    rejected(n + " malformed declaration, named schema error", fn, regen=False, want="schema")
expect("Y14 empty contract is a named schema error", any("schema" in x for x in m.full_check(m.N, m.DECL, {}, None)))
rejected("Y16 orphan output kind", lambda G, D, C: D["B1"]["out"].add("UNREGISTERED_ARTIFACT"), want="no registered class")
rejected("Y18 shared scope on RELEASED_FILE.boole", lambda G, D, C: D["RELEASED_FILE.boole"].update(fam="shared"))
rejected("Y19 ONGEN.conf waits for B8.all", lambda G, D, C: add(G, "ONGEN.conf", "B8.all"), want="plain route")

# ---- the second reviewer's S scenarios, in the new fixture forms
for k, obj, ctx in [("A4.5train", "raw", "conf"), ("A4.5train", "kl", "conf"), ("A3.confirm.prism", "kl", "recconf.prism"),
                    ("A5.lfm2.conv", "raw", "lfm2"), ("A6.fresh.T4", "raw", "repfresh.T4")]:
    s = m.simulate(forced={"INIT." + ctx: "FAIL"}, variants={k: obj} if k != "A6.fresh.T4" else {"A4.5train": obj})
    expect("S01 a failed initializer blocks %s under %s" % (k, obj), not ran(k, s))
s = m.simulate(forced={"A1.5desc": "FAIL"}, variants={"A3.3early": "onpol"})
expect("S02 pure early on-policy runs with no static teacher targets", ran("A3.3early", s) and ran("INIT.early", s))
refused("S03 the recipe's objective diverges across confirmation and transfers",
        variants={"A4.5train": "raw", "A5.lfm2.conv": "kl", "A5.lfm3.conv": "onpol"})
s = m.simulate(forced={"RA_eval": "BLOCKED", "DISP.a45": "OPERATIONAL"})
expect("S04 pending approval is never exhaustion", "DISP.a45" not in s and not ran("A4.7", s))
s = m.simulate(forced={"A4.5train": "BLOCKED", "DISP.a45": "OPERATIONAL"})
expect("S05 pending training is never exhaustion", "DISP.a45" not in s)
s = m.simulate(forced={"A5.lfm2.score": "TECH"}, terminal_first={"DISP.lfm3": "owner_stop"})
expect("S06 a terminal-first stop of LFM3 closes it without a score, independent of LFM2's wait",
       s.get("DISP.lfm3") == "OPERATIONAL" and not ran("A5.lfm3.score", s))
refused("S07 forced status conflicting with terminal-first", forced={"DISP.a45": "BLOCKED"},
        terminal_first={"DISP.a45": "owner_stop"})
s = m.simulate()
expect("S08 one registration never awards both kinds", not (ran("BROAD_CLAIM.qwen", s) and ran("HONLY_CLAIM.qwen", s)))
refused("S09 NOT_APPLICABLE on an unconditional decision", decisions={"D1": "NOT_APPLICABLE"})
refused("S10 a free component list as a variant", variants={"A4.4arm0": ["raw", "raw"]})
refused("S11 a typed input forced FAIL", forced={"TDATA.conf.raw": "FAIL"})
s = m.simulate(forced={"RAW_ASM": "FAIL"}, variants={"A4.5train": "raw"})
expect("S12 a raw-only confirmation is blocked without raw text", not ran("A4.5train", s))

# ---- fresh attacks
rejected("F01 a training task loses its direct initializer", lambda G, D, C: drop(G, "A4.6", "INIT.race.a46"),
         want="without a direct verified initializer")
rejected("F02 a raw-only arm declares a teacher operation", lambda G, D, C: D["A4.4armRaw"]["ops"].add("teacherQ"),
         want="teacher operation no permitted objective needs")
rejected("F03 a teacher-capable trainer drops its teacher operation",
         lambda G, D, C: D["A4.5train"]["ops"].discard("teacherQ"), want="without a teacher operation")
rejected("F04 the confirmation's verified-answer port removed", lambda G, D, C: drop(G, "A4.5train", "TDATA.conf.verified"))
rejected("F05 the verified-answer screen waits for the map", lambda G, D, C: add(G, "VA_DESC", "B8.all"), want="plain route")
rejected("F06 a family initializer waits for the map closure", lambda G, D, C: add(G, "INIT.lfm2", "MAP-CLOSED"),
         want="plain route")
rejected("F07 the teacher port of the confirmation waits for X4", lambda G, D, C: add(G, "A1.5desc", "X4_READY"),
         want="plain route")
rejected("F08 a second producer of one H registration kind", lambda G, D, C: G["H_REG_R.qwen"]["producers"].append(
    "H_CONFIRM.qwen"))
rejected("F09 a training task's objective port moved to a mandatory edge",
         lambda G, D, C: dep(G, "A5.lfm2.conv", "TDATA.lfm2.verified", m.P))
rejected("F10 an initializer loses the receipt it waits for", lambda G, D, C: drop(G, "INIT.a47", "RECEIPT.a45"))
cat_rejected("F11 a model task's start artifact is not its initializer",
             lambda c: c["TASK_ASSETS"].__setitem__("A3.1", (("A2.1cfg.prism",), True, "development evidence")),
             "does not start from its verified initializer")
cat_rejected("F12 an artifact kind given an unregistered class",
             lambda c: c["OUTPUT_CLASSES"].__setitem__("strict_file", ("Bogus", "x")), "names no closed class")
cat_rejected("F13 a reader listed twice", lambda c: c["INTERFACES"].__setitem__("TDATA.conf.raw", (
    c["INTERFACES"]["TDATA.conf.raw"][0], c["INTERFACES"]["TDATA.conf.raw"][1],
    c["INTERFACES"]["TDATA.conf.raw"][2] * 2)), "lists a reader twice")
cat_rejected("F14 a training task claims no temporary state",
             lambda c: c["TASK_ASSETS"].__setitem__("A4.5train", (("INIT.conf",), False, "development evidence")),
             "omits its temporary training state")
cat_rejected("F15 evidence kept under another role's class",
             lambda c: c["TASK_ASSETS"].__setitem__("A4.5score", (("A4.5train",), False, "development evidence")),
             "not its role's class")
cat_rejected("F16 an unpinned initializer row", lambda c: c["STARTS"].pop("INIT.conf"), "INIT.conf is not catalogued")
cat_rejected("F17 an executes-on artifact that does not precede the task",
             lambda c: c["TASK_ASSETS"].__setitem__("B3", (("A4.5train",), False, "development evidence")),
             "neither precedes it")
refused("F18 a verified objective on a context with no verified port", variants={"A3.confirm.prism": "verified_ce"})
refused("F19 a registration of the other family's kind", registrations={"H_CLAIM.qwen": "H_REG_R.lfm2"})
s = m.simulate(forced={"A5.lfm3.score": "TECH", "DISP.lfm3": "OPERATIONAL", "A5.lfm2.score": "TECH"})
expect("F20 a request still waiting for a preceding receipt is never closed by exhaustion",
       "DISP.lfm3" not in s and not ran("A5.lfm3.score", s))
s = m.simulate(forced={"A4.5score": "TECH", "DISP.a45": "OPERATIONAL"})
expect("F21 an attempted, technically ended score with an exhaustion certificate closes OPERATIONAL",
       s.get("DISP.a45") == "OPERATIONAL" and ran("A4.7", s))
for obj in sorted(m.OBJECTIVES):
    s = m.simulate(forced={"B8.all": "FAIL"}, variants={"A4.5train": obj})
    expect("F22 plain confirmation under %s with the map failed is scored" % obj, ran("A4.5score", s))
def every(obj, **over):
    v = {k: obj for k in m.N if m.DECL[k]["ops"] & m.TRAIN_OPS and obj in m.permitted(m.N, k)}
    v.update({k: o for k, o in over.items()})
    return {k: o for k, o in v.items() if o is not None}


s = m.simulate(forced={"VA_DESC": "FAIL"}, variants=every("kl", **{"A4.4armRaw": "raw"}))
expect("F23 a teacher-only recipe runs without verified answers", ran("A4.5train", s))
s = m.simulate(forced={"A1.5desc": "FAIL", "A4.4arm0": m.UNAVAILABLE},
               variants=every("verified_ce", **{"A4.4armRaw": "raw", "A1.7": "raw", "A4.4pilot": "raw"}))
expect("F24 a verified-only recipe runs without teacher targets", ran("A4.5train", s))
s = m.simulate(forced={"VA_DESC": "FAIL"}, variants={"A4.5train": "kl_verified"})
expect("F25 a recipe needing verified answers waits without them", not ran("A4.5train", s))
xw = (root / "docs/plans/crosswalk.md").read_text()
expect("F26 the shipped crosswalk equals the canonical rendering", xw == m.render_crosswalk(m.CAT))
print("%d misses" % bad_count[0])
