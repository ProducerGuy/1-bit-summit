"""The second reviewer's 2b435e9 cases (his expected_cases.tsv), translated to this round's fixtures: an earlier
version is an issued Schedule, an earlier award is named by its version (v1, v2, ...).
Usage: python3 -I -B reviewer_cases_v10.py <repo root>"""
import sys, runpy, copy
from pathlib import Path
w = runpy.run_path(str(Path(sys.argv[1]).resolve() / "docs/plans/workflow.py"))
sim, Schedule, CAT, N, DECL, CT = w["simulate"], w["Schedule"], w["CAT"], w["N"], w["DECL"], w["CT"]
bad = [0]
def case(name, want, fn):
    try:
        got, info = ("ACCEPT", fn())
    except ValueError as e:
        got, info = "REFUSE", str(e)[:150]
    except Exception as e:
        got, info = "CRASH", "%s %s" % (type(e).__name__, e)
    ok = got == want
    bad[0] += not ok
    print(("ok  " if ok else "BAD ") + name, got, info)
def st(s, ks=("A4.4arm0", "A4.4armRaw", "A4.4armN", "A4.4cut", "A4.5train", "F2")):
    return {k: s.get(k) for k in ks}
case("C1 explicit raw then raw, unnamed predecessor", "ACCEPT", lambda: sim(
    forced={"A4.4arm0": "FAIL"}, variants={"A4.4armN": "raw", "A4.5train": ("raw", "raw")},
    selected={"A4.5train": "A4.4armN"}).bindings["predecessors"])
case("C1 control, named raw predecessor", "ACCEPT", lambda: st(sim(
    forced={"A4.4arm0": "FAIL"}, variants={"A4.4armN": "raw", "A4.5train": ("raw", "raw")},
    selected={"A4.5train": "A4.4armN"}, predecessors={"A4.4armN": "A4.4armRaw"})))
case("C1 J23: explicit kl then onpol with the failed KL stage named", "REFUSE", lambda: sim(
    forced={"A4.4arm0": "FAIL"}, variants={"A4.4armN": "onpol", "A4.5train": ("kl", "onpol")},
    selected={"A4.5train": "A4.4armN"}, predecessors={"A4.4armN": "A4.4arm0"}))
case("C1 both predecessors passed, unnamed: the first registered binds", "ACCEPT", lambda: sim(
    variants={"A4.4armN": "raw", "A4.5train": ("kl", "raw")}, selected={"A4.5train": "A4.4armN"}).bindings["predecessors"])
case("C2 a later candidate before any qualification", "ACCEPT", lambda: st(sim(
    prior=sim(variants={"A4.7": "raw"}, forced={"QUAL": "FAIL"}), selected={"A4.5train": "A4.7"})))
c2b = sim(variants={"A4.7": "raw"}, terminal_first={"DISP.a45": "owner_stop"})
case("C2b a later candidate after the first request's owner stop", "ACCEPT", lambda: (
    sim(prior=c2b, selected={"A4.5train": "A4.7"}).history[1]["F2"]))
def chain3():
    v2 = sim(prior=c2b, selected={"A4.5train": "A4.7"})
    v3 = sim(prior=v2, forced={"A4.5train": "FAIL"})
    assert v3.history[1]["F2"] == ("raw",) and v3.history[2]["F2"] is None and v3.recipes["A5.lfm2.conv"] == ("raw",)
    return [h["F2"] for h in v3.history]
case("C2b three versions: stopped, qualified, failed; the freeze stays the second's", "ACCEPT", chain3)
def c3():
    v = sim(prior=sim(), selected={"A4.5train": "A4.7"}, awards={"T4": "v1", "T8": "v1"},
            forced={"A4.5train": "BLOCKED"})
    assert sorted(v.inherited) == ["F2", "FIRST_QUAL", "RECIPE_SEL", "REPL_TARGET.T4", "REPL_TARGET.T8"]
    assert all(v.history[0]["statuses"].get(k) == "PASS" for k in ("F2", "FIRST_QUAL", "QUAL", "T4", "T8", "A4.7sel"))
    assert not v.history[1]["awards"] and v.get("A4.5train") is None
    return v.inherited
case("C3 a blocked later attempt keeps inherited certificates, grants nothing", "ACCEPT", c3)
case("C4 failed alternative start, teacher only delayed", "REFUSE", lambda: sim(
    forced={"A4.2": "FAIL", "TDATA.race.teacher": "BLOCKED", "A4.4arm0": "UNAVAILABLE"}))
case("C5 control", "REFUSE", lambda: sim(forced={"RAW_ASM": "FAIL", "A4.4arm0": "UNAVAILABLE"}))
case("C6 cut while the raw first stage is pending", "REFUSE", lambda: sim(
    forced={"A4.4arm0": "FAIL", "A4.4armRaw": "BLOCKED", "A4.4cut": "UNAVAILABLE"}))
case("C6b cut while a passed first stage's checkpoint is delayed", "REFUSE", lambda: sim(
    forced={"A4.4arm0": "FAIL", "ARM_CKPT": "BLOCKED", "A4.4cut": "UNAVAILABLE"}))
case("cut, both first stages failed validly", "ACCEPT", lambda: st(sim(
    forced={"A4.4arm0": "FAIL", "A4.4armRaw": "FAIL", "A4.4cut": "UNAVAILABLE"})))
case("cut, both first stages closed by evidenced records", "ACCEPT", lambda: st(sim(forced={
    "A1.5desc": "FAIL", "A4.4pilot": "UNAVAILABLE", "A4.4arm0": "UNAVAILABLE", "RAW_ASM": "FAIL",
    "A4.4armRaw": "UNAVAILABLE", "A4.4cut": "UNAVAILABLE"})))
fab = Schedule({"F2": "PASS"}); fab.recipes = {"F2": ("raw",)}
case("C7 a hand-made earlier schedule", "REFUSE", lambda: sim(prior=fab))
mal = Schedule({"F2": "PASS"}); mal.recipes = {}
case("C8 a malformed hand-made earlier schedule", "REFUSE", lambda: sim(prior=mal))
alt = sim(); alt["F2"] = "FAIL"
case("an issued earlier schedule altered afterwards", "REFUSE", lambda: sim(prior=alt))
case("C9 a bare technical failure as terminal evidence", "REFUSE", lambda: sim(
    forced={"A1.5desc": "TECH", "A4.4pilot": "UNAVAILABLE"}))
case("a pending approval behind a failed alternative", "REFUSE", lambda: sim(
    forced={"RA_race": "BLOCKED", "A4.2": "FAIL", "A4.4arm0": "UNAVAILABLE"}))
case("positive raw unavailability", "ACCEPT", lambda: st(sim(forced={"RAW_ASM": "FAIL", "A4.4armRaw": "UNAVAILABLE"})))
case("positive verified-only control without teacher targets", "ACCEPT", lambda: sim(
    forced={"A1.5desc": "FAIL", "A4.4pilot": "UNAVAILABLE", "A4.4armN": "UNAVAILABLE"},
    variants={"A4.4arm0": "verified_ce"}, selected={"A4.5train": "A4.4arm0"}).recipes["A4.5train"])
def amend(fn):
    saved = copy.deepcopy(CAT)
    try:
        fn(CAT)
        return w["catalogue_rules"](N, DECL, CT)
    finally:
        CAT.clear(); CAT.update(saved)
def cat(name, fn):
    got = amend(fn)
    print(("ok  " if got else "BAD ") + name, "REJECTED" if got else "ACCEPTED", got[:1])
    bad[0] += not got
cat("I1 child structure loses its child", lambda c: c["COMPOSITES"].__setitem__("CHILD.lfm2.struct", (("all", ("A5.lfm2.pin",)),)))
cat("I2 LFM2 H screen loses its panel", lambda c: c["TASK_ASSETS"].__setitem__("H_SCREEN.lfm2", (("screen embedding model",), False, "steward record")))
cat("I3 LFM2 claim nests the LFM3 parent", lambda c: c["COMPOSITES"].__setitem__("CLAIM_CAND.lfm2", (("all", ("A5.lfm2.conv", "LFM3-1.7B parent checkpoint")),)))
cat("I4 released child structure loses its child", lambda c: c["COMPOSITES"].__setitem__("CHILD.relboole.struct", (("all", ("A1.1",)),)))
for mode in (["all"], {"all": 1}, None, 3, "some"):
    cat("I5 membership given as %r" % (mode,), lambda c, mode=mode: c["COMPOSITES"].__setitem__("CLAIM_CAND.qwen", ((mode, ("A1.1",)),)))
print("%d bad" % bad[0])
