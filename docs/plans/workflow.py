"""The execution graph of both tracks, its static checks and its failure scenarios.

Run with: python3 workflow.py
It writes workflow.json beside itself and prints the check results. Standard library only.

Execution state and scientific claims are kept apart. A task node finishes in one of the
states below; a trophy node is a separate predicate over named evidence and never passes
because a task did.

  PASS, FAIL, INCONCLUSIVE   terminal and valid: the task ran and wrote its output manifest
  INVALID_TECHNICAL          the attempt broke (crash, corrupt file); it is never "done"
  NOT_APPLICABLE             only for a conditional decision whose condition is absent (D8)
  BLOCKED_OWNER, BLOCKED_DEPENDENCY, NOT_RUN   not finished

A dependency is "pass" (the predecessor passed, or a decision was approved) or "done"
(the predecessor reached PASS, FAIL or INCONCLUSIVE, or NOT_APPLICABLE). A technical retry
is a new attempt of the same task under the frozen retry rule; a scientific FAIL stays on
record and opens a repair ticket. This file simulates the graph; the production gate binds
each state to exact input hashes, versions and authorizations (shared-rules.md, section 2C).
"""
import json
from pathlib import Path

P, D = "pass", "done"
DONE = {"PASS", "FAIL", "INCONCLUSIVE", "NOT_APPLICABLE"}
N = {}


def node(i, what, deps=(), trophy=None, kind="task"):
    N[i] = {"what": what, "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps], "trophy": trophy}


def claim(i, what, deps):
    node(i, what, deps, trophy=i, kind="trophy")


# Decisions (shared-rules.md, section 8) and approvals.
for d in ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10", "D11", "D12", "D13", "D14", "D15"]:
    node(d, "decision " + d, kind="decision")
node("AUDIT_AUTH", "Track B's audit context may read the parent's pinned ruler generations", kind="decision")
node("EVALUATOR", "isolated evaluator built, boundary tested with planted forbidden records", [("D13", P), ("A1.3build", P)])
# Run authorizations: one per campaign, covering its frozen specification and branching rules (D2).
for c, what in [("RA_pilot", "small-decoder pilots and memory measurements"),
                ("RA_recovery", "recovery campaign from released files"),
                ("RA_race", "parent-derived race and ladder retraining"),
                ("RA_map", "dictionary training, labelling and interventions")]:
    node(c, "run authorization: " + what, [("D1", P), ("D2", P)], kind="authorization")

# Track B structure, which hands X0 and X1 to Track A.
node("B1", "byte inventory, hand-off X0")
claim("MAP-M0", "byte inventory complete", [("B1", P)])
node("B2", "map corpus D", [("B1", P)])
node("B3", "exact rebuild, parity, then the floor; hand-off X1", [("B1", P), ("B2", P), ("D1", P)])
claim("MAP-M1", "exact rebuild and floor", [("B3", P)])

# Track A foundations.
node("A1.1", "receive and check the parent", [("B1", P), ("B3", P), ("D8", D)])
node("A1.2", "codec: T1a lossless import, T1b strict fixtures")
node("A1.2c", "a strict file in an unmodified upstream runtime", [("A1.2", P)])
claim("T1", "T1a, T1b and T1c", [("A1.2", P), ("A1.2c", P)])
node("A2.1cfg", "S2 coordinate and configuration check", [("B1", P), ("A1.2", P)])
node("A2.3pre", "runtime preflight on text that is not the ruler", [("A2.1cfg", P), ("A1.1", P)])
node("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures", [("D4", P)])
node("F0", "lock F0", [("A1.1", P), ("A1.2", P), ("A2.1cfg", P), ("A2.3pre", P), ("A1.3build", P),
                       ("D3", P), ("D4", P), ("D5", P), ("D15", P)])
node("A1.3score", "score parent, released file and Boole", [("F0", P), ("EVALUATOR", P)])
node("RULER_INTEGRITY", "repeatability, stored form, fixtures, every item scored", [("A1.3score", D)])
claim("T0", "integrity, with the historical comparisons as D9 rules", [("RULER_INTEGRITY", P), ("D9", P)])
node("A1.5", "training text and teacher targets", [("A1.1", P), ("D1", P)])
node("F1p", "lock F1, pilot part: pilot protocols frozen before any data-dependent pilot", [("D2", P), ("D3", P)])
node("A1.4", "reserve V: V_pilot, V_select, V_audit; pilot on fixed files", [("F1p", P), ("A1.1", P)])
node("A1.7", "training memory and throughput", [("RA_pilot", P)])
node("A2.1", "S2 forensics", [("A2.1cfg", P)])
node("A2.2", "S3 grouping check", [("A1.2", P)])
node("A2.3", "S4 damage map with the first view X3a", [("A2.3pre", P), ("B3", P)])
node("A2.4", "S5 and the block swap; loss limit frozen before the projected file is evaluated",
     [("A1.1", P), ("A1.2", P), ("F1p", P), ("A1.4", P)])

# Recovery board: T-only training at readiness under its own pre-data lock; selection on V
# needs the reserve and the selection lock; counted scores need integrity and the evaluator.
node("L_rec", "recovery pre-data lock: inputs, splits and outcomes frozen", [("A1.2", P), ("A1.5", P), ("RA_recovery", P)])
node("A3.1", "scales and gains from the released file, trained on T", [("L_rec", P)])
node("F1s", "lock F1, selection part", [("A1.4", P), ("F1p", P)])
node("A3.2", "signs and scales from the file of A3.1 chosen on V", [("A3.1", D), ("A1.4", P), ("F1s", P)])
node("A3.3", "on-policy stage, early and late", [("L_rec", P)])
node("A3.4", "Boole projected, second start", [("A2.4", D), ("A3.1", D), ("A1.4", P), ("F1s", P)])
node("A3.score", "recovery stage scored; one instance per stage submitted",
     [("A3.1", D), ("RULER_INTEGRITY", P), ("EVALUATOR", P), ("D6", P)])
claim("R-rungs", "R75 to R95, each its own predicate on the recovery lineage", [("A3.score", D)])

# Formula board.
node("A4.1", "two strict floors of the parent", [("F0", P), ("A1.2", P), ("B3", P), ("A1.5", P)])
node("T2score", "both floors scored", [("A4.1", P), ("RULER_INTEGRITY", P), ("EVALUATOR", P)])
claim("T2", "both floors scored", [("T2score", D)])
node("A4.1Lf", "forward-only bottleneck ladder and repair tickets", [("A4.1", P), ("A1.4", P)])
node("A4.3", "small-decoder pilots", [("RA_pilot", P), ("F1p", P)])
node("A4.4base", "common optimizer fixture and baseline specification", [("A4.3", D), ("A1.7", P), ("RA_race", P)])
node("A4.1Lr", "retraining ladder with constraints relaxed", [("A4.1Lf", D), ("A4.4base", P)])
node("A4.2", "compensating start P1 from the packed floors", [("A4.1", P), ("A4.3", D)])
node("A4.4", "the race: starts crossed with optimizers and objectives", [("A4.4base", P), ("A4.2", D), ("A4.1Lf", D),
                                                                       ("F1s", P), ("A1.5", P)])
claim("T3", "the race run under its preregistered design, winner chosen by the rule", [("A4.4", D)])
node("A4.5", "fresh confirmation runs of the frozen winner on the ruler",
     [("A4.4", P), ("RULER_INTEGRITY", P), ("EVALUATOR", P), ("D6", P)])
claim("T4", "non-inferior to the released file", [("A4.5", D)])
claim("F-rungs", "F75 to F95, each its own predicate", [("A4.5", D)])
claim("T6", "positive lower bound against a frozen comparator", [("A4.5", D)])
node("QUAL", "a preregistered qualifying Qwen recipe: retention lower bound at least 70% with guardrails",
     [("A4.5", D), ("D3", P), ("D14", P)])
node("A4.6", "map-guided race", [("B8.first", P), ("F1s", P), ("A4.4base", P)])
node("A4.7", "toward 99%", [("A4.5", D)])
claim("T8", "99% by the direct contrast", [("A4.7", D)])
node("F2", "lock F2 on the first qualifying Qwen recipe", [("QUAL", P), ("D3", P)])
node("A5.lfm2", "frozen transfer to LFM2-1.2B", [("F2", P), ("EVALUATOR", P)])
claim("T5a", "transfer test on LFM2", [("A5.lfm2", D)])
node("A5.lfm3", "frozen transfer to LFM3-1.7B", [("F2", P), ("A5.lfm2", D)])
claim("T5b", "transfer test on LFM3", [("A5.lfm3", D)])
node("A6", "replication runs", [("T4", P), ("D7", P)])
claim("T7", "exact replay and independent replication", [("A6", D)])

# Track B mapping.
node("B4p", "first measurement on the parent", [("B3", P), ("RA_map", P)])
claim("MAP-FIRST", "all 56 sites measured, coverage reported as D10 rules", [("B4p", D), ("D10", P)])
node("B4d", "first view of damage on released files (X3a)", [("B4p", D), ("A1.2", P), ("A2.3pre", P)])
node("B5native", "exact native ledger", [("B3", P), ("B2", P)])
claim("MAP-M2", "exact native ledger", [("B5native", P)])
node("B5overlay", "semantic overlay on the native ledger", [("B5native", P), ("B4p", D), ("RA_map", P)])
node("B6", "labels", [("B5overlay", P)])
node("B7", "wiring built", [("B5native", P), ("B6", D)])
claim("MAP-WIRING", "every connection recorded with coverage", [("B7", D), ("D12", P)])
node("B8.first", "first validated roles (first-site campaign)", [("B6", D), ("B7", D), ("D12", P)])
node("B8.all", "every site closed", [("B8.first", P)])
claim("MAP-L-sites", "MAP-L{n}-{site}, each its own predicate", [("B8.first", D)])
node("B9", "joint closure and widening", [("B8.all", P), ("D12", P)])
node("B10parent", "every benchmark path of the parent, in the audit context",
     [("A1.3score", D), ("AUDIT_AUTH", P), ("B8.first", P)])
claim("MAP-M4", "every benchmark path of the parent traced and tested", [("B10parent", D)])
node("B10model", "benchmark paths of each frozen 1-bit model (X5)", [("A4.5", D), ("B10parent", D)])
node("B11", "full damage gauge (X3b), one instance per file", [("B4d", D), ("B8.first", P)])
claim("MAP-GAUGE", "three-view audit of both released files", [("B11", D)])
claim("MAP-1BIT", "MAP-1BIT-{file}, one predicate per content hash", [("B11", D), ("D11", P)])
node("B12", "map weights for the race (X4)", [("B8.first", P)])
node("B13freeze", "map procedure and architecture adapters frozen, first version", [("B3", P), ("B4p", D)])
for fam in ("lfm2", "lfm3"):
    node("B13." + fam + ".struct", fam + ": pin, inventory, rebuild, native ledger", [("B13freeze", P)])
    node("B13." + fam + ".close", fam + ": causal closure and widening", [("B13." + fam + ".struct", P), ("D12", P)])
    claim("MAP-" + fam.upper(), fam + ": the same finish", [("B13." + fam + ".close", D)])
claim("MAP-CLOSED", "the finish: all six levels", [("MAP-M4", P), ("B9", P), ("MAP-WIRING", P), ("MAP-M2", P)])


def ancestors(i, seen=None):
    seen = set() if seen is None else seen
    for d in N[i]["deps"]:
        if d["on"] not in seen:
            seen.add(d["on"])
            ancestors(d["on"], seen)
    return seen


def topo():
    pending = {k: {d["on"] for d in v["deps"]} for k, v in N.items()}
    order = []
    while pending:
        ready_now = sorted(k for k, v in pending.items() if not v)
        assert ready_now, "cycle: " + str(pending)
        order += ready_now
        for k in ready_now:
            del pending[k]
        for v in pending.values():
            v.difference_update(ready_now)
    return order


def ready(state, i):
    """state maps node to a status; a node absent from it has not run."""
    if state.get(i) not in (None, "INVALID_TECHNICAL"):
        return False
    for d in N[i]["deps"]:
        s = state.get(d["on"])
        if d["need"] == P and s not in ("PASS", "NOT_APPLICABLE"):
            return False
        if d["need"] == D and s not in DONE:
            return False
    return True


def passed_before(i, extra=None):
    st = {a: "PASS" for a in ancestors(i)}
    st.update(extra or {})
    return st


for k, v in N.items():
    for d in v["deps"]:
        assert d["on"] in N, (k, d)
topo()
Path(__file__).with_name("workflow.json").write_text(json.dumps(N, indent=1) + "\n")
tasks = sum(v["kind"] == "task" for v in N.values())
claims = sum(v["kind"] == "trophy" for v in N.values())
print(f"Graph: {len(N)} nodes ({tasks} tasks, {claims} trophy predicates), "
      f"{sum(len(v['deps']) for v in N.values())} dependencies, no cycle.")

# Static checks: what must be absent, and what must be present.
absent = [("F2", "B8.first"), ("F2", "B12"), ("F2", "B13freeze"), ("F2", "T4"), ("F2", "F-rungs"), ("F2", "T6"),
          ("T2", "T0"), ("A4.5", "T0"), ("F0", "D9"), ("F0", "D6"), ("A4.5", "D12"),
          ("A4.1", "A1.2c"), ("A4.5", "A1.2c"), ("MAP-CLOSED", "A4.5"), ("B10parent", "A4.5"),
          ("B13freeze", "B9"), ("B13freeze", "B8.first"), ("B12", "B8.all"), ("B5native", "B4p"),
          ("A3.1", "A1.3score"), ("A3.1", "A2.3"), ("A3.1", "F0"), ("A4.2", "T2score"), ("A4.4", "B12"),
          ("MAP-M4", "B9"), ("MAP-LFM3", "MAP-LFM2"), ("A4.3", "F0")]
present = [("T0", "D9"), ("MAP-FIRST", "D10"), ("MAP-WIRING", "D12"), ("MAP-LFM2", "D12"), ("MAP-1BIT", "D11"),
           ("B4p", "RA_map"), ("B5overlay", "RA_map"), ("A3.1", "L_rec"), ("A3.2", "F1s"), ("A3.2", "A1.4"),
           ("A3.4", "A1.4"), ("A4.3", "F1p"), ("A4.1Lr", "A4.4base"), ("B4d", "A2.3pre"), ("A6", "T4"),
           ("MAP-CLOSED", "MAP-M4"), ("A1.7", "D1"), ("A4.6", "RA_race"), ("EVALUATOR", "A1.3build")]
for a, b in absent:
    assert b not in ancestors(a), ("must not depend", a, b)
for a, b in present:
    assert b in ancestors(a), ("must depend", a, b)
print(f"Static: {len(absent)} forbidden dependencies absent, {len(present)} required dependencies present.")

# Failure scenarios.
S = []
S.append(("Historical band fails, integrity passes: T2 still scored",
          ready(passed_before("T2score", {"T0": "FAIL"}), "T2score")))
S.append(("Stock runtime cannot load the strict file: floors and confirmation go on",
          ready(passed_before("A4.1", {"A1.2c": "FAIL"}), "A4.1")
          and ready(passed_before("A4.5", {"A1.2c": "FAIL"}), "A4.5")))
S.append(("No compatible published dictionary: native ledger and overlay still run",
          ready(passed_before("B5native"), "B5native") and ready(passed_before("B5overlay", {"B4p": "FAIL"}), "B5overlay")))
S.append(("No X4 ever arrives: the plain race, confirmation and F2 still run",
          ready(passed_before("A4.4"), "A4.4") and ready(passed_before("A4.5"), "A4.5") and ready(passed_before("F2"), "F2")))
S.append(("T4 fails but the recipe qualifies: F2 runs, replication does not",
          ready(passed_before("F2", {"T4": "FAIL"}), "F2") and not ready(passed_before("A6", {"T4": "FAIL"}), "A6")))
S.append(("LFM2 transfer fails: LFM3 is still scored on the same freeze",
          ready(passed_before("A5.lfm3", {"A5.lfm2": "FAIL"}), "A5.lfm3")))
S.append(("One site fails to close: X4, parent paths and the LFM procedure go on",
          ready(passed_before("B12", {"B8.all": "FAIL"}), "B12")
          and ready(passed_before("B10parent", {"B8.all": "FAIL"}), "B10parent")
          and ready(passed_before("B13freeze"), "B13freeze")))
S.append(("Conversion never qualifies: the parent's paths and MAP-M4 are not blocked",
          ready(passed_before("B10parent", {"A4.5": "FAIL", "QUAL": "FAIL"}), "B10parent")
          and "A4.5" not in ancestors("MAP-M4")))
S.append(("Recovery training starts before any ruler score, F0 or S4",
          ready(passed_before("A3.1"), "A3.1") and not ({"A1.3score", "F0", "A2.3"} & ancestors("A3.1"))))
S.append(("Evaluator not approved: no counted score runs, foundation work does",
          not ready(passed_before("A1.3score", {"EVALUATOR": "BLOCKED_OWNER"}), "A1.3score")
          and ready({}, "B1") and ready({}, "A1.2")))
S.append(("A broken predecessor is never done: INVALID_TECHNICAL blocks its consumers and allows a retry",
          not ready(passed_before("A3.2", {"A3.1": "INVALID_TECHNICAL"}), "A3.2")
          and ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1")))
S.append(("A finished task is not re-run: a scientific FAIL stays on record",
          not ready({**passed_before("A3.1"), "A3.1": "FAIL"}, "A3.1")))
S.append(("D8 not applicable when the head equals the embedding: A1.1 proceeds",
          ready(passed_before("A1.1", {"D8": "NOT_APPLICABLE"}), "A1.1")))
S.append(("Trophy predicates are separate: a passed task awards nothing by itself",
          all(N[t]["kind"] == "trophy" for t in ("T4", "T6", "F-rungs", "MAP-M4", "MAP-GAUGE", "MAP-1BIT"))
          and N["A4.5"]["trophy"] is None))
for name, ok in S:
    print(("PASS " if ok else "FAIL ") + name)
assert all(ok for _, ok in S)

day0 = sorted(k for k in N if N[k]["kind"] == "task" and ready({}, k))
print("Ready before any decision:", ", ".join(day0))
ruled = {k: "PASS" for k in N if N[k]["kind"] == "decision"}
print("Ready once decisions are ruled, before any run authorization or evaluator:",
      ", ".join(sorted(k for k in N if N[k]["kind"] == "task" and ready(ruled, k))))
print("A leaked ruler result is not a graph state: the affected lineage is labelled exposed and needs a"
      " fresh H panel for independent confirmation (shared-rules.md, section 3, rules 7 and 9).")
print("All checks passed. Static and synthetic only; no model was run.")
