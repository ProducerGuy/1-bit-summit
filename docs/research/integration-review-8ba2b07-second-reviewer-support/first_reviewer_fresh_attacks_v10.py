"""First reviewer's ported and fresh attacks on the revised checker (consensus 15). No model jobs.
Usage: python3 -I -B first_reviewer_fresh_attacks_v10.py <repo root>"""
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


def dep_on(G, k, x, y):
    for d in G[k]["deps"]:
        if d["on"] == x:
            d["on"] = y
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

# ---- the second reviewer's S scenarios, in the fixture forms of this round
for k, obj, ctx, sel in [("A4.5train", "raw", "conf", {"A4.5train": "A4.4armRaw"}),
                         ("A4.5train", "kl", "conf", {}), ("A3.confirm.prism", "kl", "recconf.prism", {}),
                         ("A5.lfm2.conv", "kl", "lfm2", {}), ("A6.fresh.T4", "kl", "repfresh.T4", {})]:
    s = m.simulate(forced={"INIT." + ctx: "FAIL"}, selected=sel)
    expect("S01 a failed initializer blocks %s under %s" % (k, obj), not ran(k, s))
s = m.simulate(forced={"A1.5desc": "FAIL"}, selected={"A3.confirm.prism": "A3.3early"})
expect("S02 pure early on-policy runs with no static teacher targets", ran("A3.3early", s) and ran("INIT.early", s))
refused("S03 the transfers diverge from each other", variants={"A5.lfm2.conv": "kl", "A5.lfm3.conv": "raw"})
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
try:
    s = m.simulate(forced={"RAW_ASM": "FAIL"}, selected={"A4.5train": "A4.4armRaw"})
except ValueError:
    s = None
expect("S12 a raw-only confirmation is refused or blocked without raw text", s is None or not ran("A4.5train", s))

# ---- the second reviewer's E attacks on eb08246
refused("E04 the fixed KL pilot run as raw", variants={"A4.4pilot": "raw"})
refused("E05 a confirmation running a recipe its selected candidate never ran",
        variants={"A4.4arm0": "kl", "A4.4armN": "kl", "A4.5train": "verified_ce"})
refused("E06 a receipt forced to a task outcome", forced={"RECEIPT.lfm2": "TECH"})
refused("E07 an exhaustion event beside the default valid score", forced={"DISP.a45": "OPERATIONAL"})
for name, kw in [("E10", dict(forced={"x": ["PASS"]})), ("E11", dict(forced={1: "PASS"})),
                 ("E12", dict(decisions={123: "PASS"})), ("E13", dict(terminal_first={"DISP.a45": ["owner_stop"]}))]:
    refused(name + " a fixture of the wrong type is a named error", **kw)
try:
    m.instance_ops(m.N, m.DECL, "A4.4armRaw", "kl")
    expect("E08 the raw arm has no KL instance", False, "accepted")
except ValueError:
    expect("E08 the raw arm has no KL instance", True)
s = m.simulate(forced={k: "FAIL" for k in m.N if m.MAP_TRACK.match(k) and k not in m.PLAIN_MAP_PREREQS
                       and m.N[k]["kind"] in ("task", "predicate")})
expect("E36 every map-track task failed: the plain branch still confirms and transfers",
       ran("A4.5score", s) and ran("A5.lfm2.score", s) and ran("A4.startgen", s))

# ---- fresh attacks
rejected("F01 a training task loses its direct initializer", lambda G, D, C: drop(G, "A4.6", "INIT.race.a46"),
         want="without a direct verified initializer")
rejected("E30 confirmation starts from a race initializer",
         lambda G, D, C: dep_on(G, "A4.5train", "INIT.conf", "INIT.race.arm0"), want="must start from exactly")
rejected("E31 an arm starts from another arm's initializer",
         lambda G, D, C: dep_on(G, "A4.4arm0", "INIT.race.arm0", "INIT.race.armRaw"), want="must start from exactly")
rejected("E01 a start generator waits for the map", lambda G, D, C: add(G, "A4.startgen", "B8.all"), want="plain route")
rejected("E02 the further campaign waits for the map", lambda G, D, C: add(G, "A4.7", "B8.all"), want="plain route")
rejected("F02 a raw-only arm declares a teacher operation", lambda G, D, C: D["A4.4armRaw"]["ops"].add("teacherQ"),
         want="teacher operation no permitted objective needs")
rejected("G01 the reference pilot offered raw text", lambda G, D, C: add(G, "A4.4pilot", "TDATA.static.raw", "cond"),
         want="A4.4pilot names component ports")
rejected("G02 the neutral specification waits for the KL pilot", lambda G, D, C: add(G, "A4.4spec", "A4.4pilot"))
rejected("G03 the RTN ladder waits for the covariance floor", lambda G, D, C: add(G, "A4.1Lf.rtn", "A4.1cov"))
rejected("G04 a race teacher port no longer waits for the pilot",
         lambda G, D, C: drop(G, "TDATA.race.teacher", "A4.4pilot"))
rejected("G05 a map-guided arm offered verified answers", lambda G, D, C: add(G, "A4.6", "TDATA.race.verified", "cond"),
         want="A4.6 names component ports")
rejected("G06 a plain floor waits for a map role", lambda G, D, C: add(G, "A4.1cov", "B8.role"), want="plain route")
rejected("G07 confirmation's initializer conditional", lambda G, D, C: dep(G, "A4.5train", "INIT.conf", m.C),
         want="must start from exactly")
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
refused("G08 a recovery confirmation selecting a formula candidate", selected={"A3.confirm.prism": "A4.4arm0"})
refused("G09 Boole's confirmation run on-policy", variants={"A3.confirm.boole": "onpol"})
refused("G10 a map-guided arm run verified-only", variants={"A4.6": "verified_ce"})
refused("G11 a staged confirmation whose first stage was not KL",
        variants={"A4.4arm0": "verified_ce", "A4.4armN": "onpol", "A4.5train": ("kl", "onpol")},
        selected={"A4.5train": "A4.4armN"})
refused("G12 a family replica diverging from its transfer", variants={"A6.fresh.T5a": "raw"})
refused("G13 a selection value of the wrong type", selected={"A4.5train": 3})
refused("G14 a prior version given as a free value", prior=["kl"])
refused("G15 a confirmation of its own successor", selected={"A4.5train": "A4.7"})
s = m.simulate(variants={"A4.4arm0": "kl", "A4.4armN": "onpol"}, selected={"A4.5train": "A4.4armN"})
expect("G16 a staged KL-then-on-policy recipe is confirmed whole from its later stage",
       ran("A4.5score", s) and s.recipes["A4.5train"] == ("kl", "onpol"))
v1 = m.simulate(variants={"A4.4arm0": "kl", "A4.7": "verified_ce"})
s = m.simulate(selected={"A4.5train": "A4.7"}, prior=v1)
expect("G17 a later version and the F2-frozen version are distinct keys",
       ran("A5.lfm2.conv", s) and s.recipes["A5.lfm2.conv"] == ("kl",) and s.recipes["A6.fresh.T4"] == ("verified_ce",))
s = m.simulate(forced={"REQ.lfm2": "BLOCKED"})
expect("G18 a blocked request leaves its scorer and the next receipt waiting",
       not ran("A5.lfm2.score", s) and not ran("A5.lfm3.score", s))
rejected("F09 a training task's objective port moved to a mandatory edge",
         lambda G, D, C: dep(G, "A5.lfm2.conv", "TDATA.lfm2.verified", m.P))
rejected("F10 an initializer loses the receipt it waits for", lambda G, D, C: drop(G, "INIT.a47", "RECEIPT.a45"))
cat_rejected("F11 a model task's start artifact is not its initializer",
             lambda c: c["TASK_ASSETS"].__setitem__("A3.1", (("A2.1cfg.prism",), True, "development evidence")),
             "must start from exactly its declared direct initializer")
cat_rejected("G19 a pin's subject replaced by a fixture",
             lambda c: c["TASK_ASSETS"].__setitem__("A5.lfm2.pin", (("FIXTURE",), False, "development evidence")),
             "names no model subject")
cat_rejected("G20 a composite resolving to an unrelated later file",
             lambda c: c["COMPOSITES"].__setitem__("F0", (("all", ("A4.5train",)),)), "does not precede it")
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
NO_TEACHER = {"A1.5desc": "FAIL", "A4.4pilot": m.UNAVAILABLE, "A4.4armN": m.UNAVAILABLE}
s = m.simulate(forced=NO_TEACHER, variants={"A4.4arm0": "verified_ce"})
expect("F24 a verified-only recipe runs without teacher targets, the KL pilot recorded infeasible",
       ran("A4.5train", s) and s.get("A4.4pilot") == m.UNAVAILABLE)
s = m.simulate(forced={"VA_DESC": "FAIL"})
expect("F23 a teacher-only recipe runs without verified answers", ran("A4.5train", s))
s = m.simulate(forced={"VA_DESC": "FAIL"}, variants={"A4.4arm0": "kl_verified", "A4.5train": ("kl_verified",)})
expect("F25 a recipe needing verified answers waits without them", not ran("A4.5train", s))
s = m.simulate(forced={"A1.5desc": "FAIL"})
expect("F27 without teacher targets and without the pilot's infeasibility record the design is never complete",
       not ran("RACE_COMPLETE", s))
xw = (root / "docs/plans/crosswalk.md").read_text()
expect("F26 the shipped crosswalk equals the canonical rendering", xw == m.render_crosswalk(m.CAT))
# ---- fresh attacks of consensus 15 on the ordered recipes, selectors, versions, evidence and subjects
def outcome(**kw):
    try:
        return m.simulate(**kw)
    except ValueError:
        return None
s = outcome(forced={"A4.4": "FAIL"}, variants={"A4.4arm0": "verified_ce", "A4.5train": ("verified_ce",)})
expect("H01 an existential selection never joins one route's recipe to another route's selector",
       s is None or not ran("A4.5train", s))
refused("H02 a predecessor named on a template that continues nothing", predecessors={"A4.4arm0": "A4.4armRaw"})
s = outcome(forced={"A4.4arm0": "FAIL", "A4.4armRaw": "FAIL"})
expect("H03 both first-stage arms fail: the later stage never runs and nothing recurses without end",
       s is not None and not ran("A4.4armN", s))
v1 = m.simulate(variants={"A4.4arm0": "verified_ce"})
s = m.simulate(variants={"A4.4arm0": "kl"}, prior=v1, awards={"T4": "v1"})
expect("H04 a prior T4 award keeps its own recipe while T8 follows the current award",
       s.recipes["A6.replay.T4"] == ("verified_ce",) and s.recipes["A6.replay.T8"] == ("kl",))
refused("H05 a later candidate confirmed although its selector failed in the earlier schedule",
        selected={"A4.5train": "A4.7"}, prior=m.simulate(forced={"A4.7sel": "FAIL"}))
refused("H06 a recipe tuple on a template that is not a recipe consumer", variants={"A4.7": ("kl", "onpol")})
refused("H07 Boole's confirmation given an on-policy stage it has no port for", variants={"A3.confirm.boole": ("onpol",)})
refused("H08 the first-stage arm closed infeasible with its verified answers admitted",
        forced={"A4.4arm0": m.UNAVAILABLE}, variants={"A4.4arm0": "verified_ce"})
refused("H09 a replica given the earlier award without an awards fixture",
        variants={"A6.replay.T8": ("verified_ce",)}, prior=v1)
s = outcome(forced={"A3.2": "FAIL"}, selected={"A3.confirm.prism": "A3.3late"})
expect("H10 a late recovery stage selected with its predecessor failed is refused or waits",
       s is None or not ran("A3.confirm.prism", s))
s = outcome(forced={"A3.4": "FAIL"}, selected={"A3.confirm.boole": "A3.4b"})
expect("H11 Boole's second stage selected with its first stage failed is refused or waits",
       s is None or not ran("A3.confirm.boole", s))
s = outcome(forced={"A3.sel.prism": "BLOCKED"}, selected={"A3.confirm.prism": "A3.1"})
expect("H12 a recovery candidate selected while its lineage selector is blocked is refused or waits",
       s is None or not ran("A3.confirm.prism", s))
plain_fail = {"A4.4arm0": "FAIL", "A4.4armRaw": "FAIL"}
s = outcome(forced=plain_fail)
expect("H13 every plain first-stage arm failed: the map-guided route still confirms, by its own selector",
       s is not None and ran("A4.5train", s) and ran("A4.6sel", s))
v2 = m.simulate(selected={"A4.5train": "A4.7"}, prior=m.simulate(variants={"A4.7": "raw"}))
v3 = m.simulate(selected={"A4.5train": "A4.7"}, prior=v2)
expect("H14 a chain of versions never re-freezes F2 at an intermediate version",
       v3.recipes["A5.lfm3.conv"] == v2.recipes["A5.lfm3.conv"] == ("kl",))
cat_rejected("H15 a composite group with an unknown membership", lambda c: c["COMPOSITES"].__setitem__(
    "F0", (("some", ("A1.1",)),)), "schema: catalogue COMPOSITES row F0")
cat_rejected("H16 a conjunctive composite rewritten as alternatives", lambda c: c["COMPOSITES"].__setitem__(
    "X5", (("one_of", ("A1.1", "X2_FILE")),)), "the composite subject X5 binds")
cat_rejected("H17 the screen's embedding identity named by a non-screening task", lambda c: c["TASK_ASSETS"].__setitem__(
    "A1.4", (("A1.1", "PILOT_PAIR", "screen embedding model"), False, "development evidence")), "A1.4 names screen embedding model outside")
cat_rejected("H18 a typed composite deleted", lambda c: c["COMPOSITES"].pop("SELECTED_SET"), "SELECTED_SET is not registered")
rejected("H19 T3 no longer rests on the raw arm", lambda G, D, C: drop(G, "T3", "A4.4armRaw"), want="T3")
rejected("H20 the race closes without the pilot's record", lambda G, D, C: drop(G, "RACE_COMPLETE", "A4.4pilot"),
         want="RACE_COMPLETE must read a valid record of A4.4pilot")
saved = set(m.MAP_GUIDED)
try:
    m.MAP_GUIDED.discard("A4.6")
    got = m.full_check(m.N, m.DECL, m.CT, None)
finally:
    m.MAP_GUIDED.clear(); m.MAP_GUIDED.update(saved)
expect("H21 a map-guided arm dropped from the reviewed list becomes a plain route and is refused",
       any("plain route A4.6 waits" in x for x in got), got[:2])
def new_task(G, D, C):
    G["NEW_PLAIN"] = copy.deepcopy(G["A4.3"]); D["NEW_PLAIN"] = copy.deepcopy(D["A4.3"])
    add(G, "NEW_PLAIN", "B8.all")
rejected("H22 a new unreviewed task waiting on the full map is a plain route", new_task, want="plain route NEW_PLAIN")
s = outcome(forced={"TDATA.race.onpol": "BLOCKED"}, variants={"A4.4armN": "onpol"})
expect("H23 the KL stage completes while the later on-policy batch is blocked",
       s is not None and ran("A4.4arm0", s) and not ran("A4.4armN", s))
refused("H24 an empty predecessor value", predecessors={"A4.4armN": ""})
refused("H25 an award value naming no version", awards={"T4": "older"}, prior=v1)
# ---- fresh attacks of consensus 15 on history, route resolution, terminal evidence and exact bindings
v1 = m.simulate()
alt = m.simulate(); alt.history = v1.history
refused("H34 an issued schedule given another schedule's history", prior=alt)
alt2 = m.simulate(); alt2.recipes["A4.5train"] = ("raw",)
refused("H35 an issued schedule whose recipes were edited", prior=alt2)
refused("H36 an award of a version beyond the history", prior=v1, awards={"T8": "v3"})
refused("H37 an inherited freeze forced to fail", prior=v1, forced={"F2": "FAIL"})
refused("H38 an inherited award handle forced blocked", prior=v1, awards={"T4": "v1"}, forced={"REPL_TARGET.T4": "BLOCKED"})
v2 = m.simulate(prior=v1, selected={"A4.5train": "A4.7"})
v3 = m.simulate(prior=v2, selected={"A4.5train": "A4.7"})
expect("H39 a chain of three versions issues F2 once and keeps each earlier record unchanged",
       [h["F2"] is not None for h in v3.history] == [True, False, False] and v3.history[0] is v1.history[0]
       and v3.history[1] is v2.history[1])
s = outcome(forced={"A4.4arm0": "TECH", "A4.4armRaw": "TECH", "A4.4cut": m.UNAVAILABLE})
expect("H40 the cut never closes on first stages that ended only technically", s is None)
s = outcome(forced={"A4.4arm0": "TECH", "DISP.a45": "OPERATIONAL", "A4.4armRaw": "FAIL", "A4.4cut": m.UNAVAILABLE})
expect("H41 an exhaustion event on another request does not make a first stage terminal", s is None)
s = outcome(forced={"A4.4armRaw": "FAIL", "A4.4arm0": m.UNAVAILABLE, "A1.5desc": "FAIL", "A4.4pilot": m.UNAVAILABLE,
                    "A4.4cut": m.UNAVAILABLE})
expect("H42 the cut closes when one first stage failed validly and the other closed by its evidenced record",
       s is not None and s.get("A4.4cut") == m.UNAVAILABLE)
s = outcome(forced={"RAW_ASM": "BLOCKED", "A4.4armRaw": m.UNAVAILABLE})
expect("H43 the raw arm never closes on raw text that is only pending", s is None)
s = outcome(forced={"A4.4arm0": "FAIL"}, variants={"A4.4armN": "onpol", "A4.5train": ("kl", "onpol")},
            selected={"A4.5train": "A4.4armN"})
expect("H44 an explicit recipe on the failed predecessor's chain is refused against the resolved chain", s is None)
s = outcome(variants={"A4.5train": ("verified_ce",)})
expect("H45 a recipe no candidate is configured to run is refused at once", s is None)
s = outcome(variants={"A4.4arm0": "kl_verified", "A4.5train": ("kl_verified",)}, forced={"VA_DESC": "FAIL"})
expect("H46 a configured recipe whose route never completed waits, never refused",
       s is not None and not ran("A4.5train", s))
s = m.simulate()
expect("H47 the witness records each binding: predecessors, confirmations and keys with their versions",
       s.bindings["confirmations"].get("A4.5train") == ("A4.4arm0", "current")
       and s.bindings["keys"].get("A6.replay.T5a") == ("A5.lfm2.conv", "current")
       and s.bindings["keys"].get("A5.lfm3.conv") == ("F2", "current"))
cat_rejected("H48 a child structure composite turned into alternatives", lambda c: c["COMPOSITES"].__setitem__(
    "CHILD.qwen.struct", (("one_of", ("A1.1", "X2_FILE")),)), "the composite subject CHILD.qwen.struct binds")
cat_rejected("H49 the claim cohort's alternatives bound as one", lambda c: c["COMPOSITES"].__setitem__(
    "CLAIM_CAND.qwen", (("all", ("A1.1", "A4.5train")),)), "the composite subject CLAIM_CAND.qwen binds")
cat_rejected("H50 an LFM2 transfer bound to the T8 award", lambda c: c["RECIPE_BINDINGS"].__setitem__(
    "A5.lfm2.conv", "T8"), "the recipe binding of A5.lfm2.conv is T8")
print("%d misses" % bad_count[0])
