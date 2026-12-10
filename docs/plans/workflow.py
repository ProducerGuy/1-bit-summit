"""The execution graph of both tracks, its static checks and its failure scenarios.

Run with: python3 workflow.py
It writes workflow.json beside itself and prints the check results. Standard library only.

A dependency is either "pass" (the step must have passed) or "done" (the step must have
finished, passed or failed). Owner decisions count as passed once approved.
"""
import json
from pathlib import Path

P, D = "pass", "done"
N = {}


def node(i, what, deps=(), trophies=()):
    N[i] = {"what": what, "deps": [{"on": a, "need": b} for a, b in deps], "trophies": list(trophies)}


# Owner decisions and approvals (shared-rules.md, section 8).
for d in ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10", "D11", "D12", "D13"]:
    node(d, "owner decision " + d)
node("AUDIT_AUTH", "owner authorizes Track B's audit context to read the parent's ruler generations")
node("EVALUATOR", "isolated evaluator built, its hash approved under D13", [("D13", P)])

# Track B structure first, since Track A reads X0 and X1 from it.
node("B1", "byte inventory, hand-off X0", [], ["MAP-M0"])
node("B2", "map corpus D", [("B1", P)])
node("B3", "exact rebuild and floor, hand-off X1", [("B1", P), ("B2", P), ("D1", P)], ["MAP-M1"])

# Track A foundations.
node("A1.1", "receive and check the parent", [("B1", P), ("B3", P), ("D8", D)])
node("A1.2", "codec: T1a lossless import, T1b strict fixtures", [], [])
node("A1.2c", "T1c: a strict file in an unmodified upstream runtime", [("A1.2", P)], ["T1"])
node("A2.1cfg", "S2 coordinate and configuration check", [("B1", P), ("A1.2", P)])
node("A2.3pre", "runtime preflight on text that is not the ruler", [("A2.1cfg", P), ("A1.1", P)])
node("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures", [("D4", P)])
node("F0", "lock F0", [("A1.1", P), ("A1.2", P), ("A2.1cfg", P), ("A2.3pre", P), ("A1.3build", P),
                       ("D3", P), ("D4", P), ("D5", P), ("D9", P)])
node("A1.3score", "score parent, released file and Boole; integrity and history reported apart",
     [("F0", P), ("EVALUATOR", P)])
node("RULER_INTEGRITY", "repeatability, stored form, fixtures, every item scored", [("A1.3score", D)])
node("T0", "integrity plus the historical comparisons as D9 rules", [("RULER_INTEGRITY", P)], ["T0"])
node("A1.5", "training text and teacher targets", [("A1.1", P), ("D1", P)])
node("F1p", "lock F1, pilot part", [("F0", P), ("D2", P)])
node("A1.4", "reserve V, pilot on fixed files, screen, selector regret on V_audit", [("F1p", P)])
node("A1.7", "training memory and throughput", [("D1", P), ("D2", P)])
node("A2.1", "S2 forensics", [("A2.1cfg", P)])
node("A2.2", "S3 grouping check", [("A1.2", P)])
node("A2.3", "S4 damage map with the first view X3a", [("A2.3pre", P), ("B3", P)])
node("A2.4", "S5 and the block swap", [("A1.1", P), ("A1.2", P)])

# Recovery board: training starts at readiness; counted scoring needs ruler integrity.
node("A3.1", "scales and gains from the released file", [("A1.2", P), ("A1.5", P), ("D2", P)])
node("A3.2", "signs and scales", [("A3.1", D)])
node("A3.3", "on-policy stage, early and late", [("A1.5", P), ("D2", P)])
node("A3.4", "Boole projected, second start", [("A2.4", D), ("A3.1", D)])
node("A3.score", "recovery rungs scored", [("A3.1", D), ("RULER_INTEGRITY", P), ("EVALUATOR", P), ("D6", P)],
     ["R75", "R80", "R85", "R90", "R95"])

# Formula board.
node("A4.1", "two strict floors of the parent", [("F0", P), ("A1.2", P), ("B3", P), ("A1.5", P)])
node("T2", "both floors scored", [("A4.1", P), ("RULER_INTEGRITY", P), ("EVALUATOR", P)], ["T2"])
node("A4.1L", "bottleneck ladder and repair tickets", [("A4.1", P), ("A1.4", P)])
node("A4.3", "small-decoder pilots", [("D1", P), ("D2", P)])
node("A4.2", "compensating start P1", [("A4.1", P), ("A4.3", D)])
node("A4.4base", "common optimizer fixture and baseline specification", [("A4.3", D), ("A1.7", P), ("D2", P)])
node("F1s", "lock F1, selection part", [("A1.4", P), ("A4.3", D), ("F1p", P)])
node("A4.4", "the race: starts crossed with optimizers and objectives", [("A4.4base", P), ("A4.2", D), ("A4.1L", D),
                                                                       ("F1s", P), ("A1.5", P)], ["T3"])
node("A4.5", "confirm T4 and climb the rungs", [("A4.4", P), ("RULER_INTEGRITY", P), ("EVALUATOR", P), ("D6", P)],
     ["T4", "F75", "F80", "F85", "F90", "F95", "T6"])
node("A4.6", "map-guided race", [("B8.first", P), ("F1s", P), ("A4.4base", P)])
node("A4.7", "toward 99%", [("A4.5", D)], ["T8"])
node("F2", "lock F2 on a qualifying Qwen recipe", [("A4.5", P), ("D3", P)])
node("A5.lfm2", "frozen transfer to LFM2-1.2B", [("F2", P), ("EVALUATOR", P)], ["T5a"])
node("A5.lfm3", "frozen transfer to LFM3-1.7B", [("F2", P), ("A5.lfm2", D)], ["T5b"])
node("A6", "replication", [("A4.5", P), ("D7", P)], ["T7"])

# Track B mapping.
node("B4p", "first measurement on the parent", [("B3", P)], ["MAP-FIRST"])
node("B4d", "first view of damage on released files (X3a)", [("B4p", D), ("A1.2", P)])
node("B5native", "exact native ledger", [("B3", P), ("B2", P)], ["MAP-M2"])
node("B5overlay", "semantic overlay on the native ledger", [("B5native", P), ("B4p", D)])
node("B6", "labels", [("B5overlay", P)])
node("B7", "wiring", [("B5native", P), ("B6", D)], ["MAP-WIRING"])
node("B8.first", "first validated subset of roles (first-site campaign)", [("B6", D), ("B7", D), ("D12", P)])
node("B8.all", "every site closed", [("B8.first", P)], ["MAP-L{n}-{site}"])
node("B9", "joint closure and widening", [("B8.all", P), ("D12", P)])
node("B10parent", "every benchmark path of the parent", [("A1.3score", D), ("AUDIT_AUTH", P), ("B8.first", P)])
node("B10model", "benchmark paths of each frozen 1-bit model (X5)", [("A4.5", D), ("B10parent", D)])
node("B11", "full damage gauge (X3b)", [("B4d", D), ("B8.first", P), ("D11", P)], ["MAP-GAUGE", "MAP-1BIT-{file}"])
node("B12", "map weights for the race (X4)", [("B8.first", P)])
node("B13freeze", "map procedure frozen for LFM, first version", [("B3", P), ("B4p", D)])
node("B13", "LFM parents mapped", [("B13freeze", P)], ["MAP-LFM2", "MAP-LFM3"])
node("MAP-CLOSED", "the finish: all six levels", [("B9", P), ("B10parent", P), ("B7", P), ("B5native", P)],
     ["MAP-M4", "MAP-CLOSED"])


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
        ready = sorted(k for k, v in pending.items() if not v)
        assert ready, "cycle: " + str(pending)
        order += ready
        for k in ready:
            del pending[k]
        for v in pending.values():
            v.difference_update(ready)
    return order


def ready(state, i):
    """state maps node to PASS or COMPLETED_FAIL; missing means not run."""
    if i in state:
        return False
    for d in N[i]["deps"]:
        s = state.get(d["on"])
        if d["need"] == P and s != "PASS":
            return False
        if d["need"] == D and s not in ("PASS", "COMPLETED_FAIL"):
            return False
    return True


def everything_passed_before(i, extra=None):
    st = {a: "PASS" for a in ancestors(i)}
    st.update(extra or {})
    return st


for k, v in N.items():
    for d in v["deps"]:
        assert d["on"] in N, (k, d)
order = topo()
Path(__file__).with_name("workflow.json").write_text(json.dumps(N, indent=1) + "\n")
print(f"Graph: {len(N)} nodes, {sum(len(v['deps']) for v in N.values())} dependencies, no cycle.")

# Static independence checks.
assert "B13freeze" not in ancestors("F2") and "B12" not in ancestors("F2") and "B8.first" not in ancestors("F2")
assert "T0" not in ancestors("T2") and "T0" not in ancestors("A4.5")
assert "A1.2c" not in ancestors("A4.1") and "A1.2c" not in ancestors("A4.5")
assert "A4.5" not in ancestors("B10parent") and "A4.5" not in ancestors("MAP-CLOSED")
assert "B9" not in ancestors("B13freeze") and "B8.all" not in ancestors("B12")
assert "B4p" not in ancestors("B5native")
assert "A2.3" not in ancestors("A3.1") and "RULER_INTEGRITY" not in ancestors("A3.1")
assert "B12" not in ancestors("A4.4") and "B12" not in ancestors("A4.5")
assert "B10parent" in ancestors("MAP-CLOSED") and "B9" in ancestors("MAP-CLOSED")
print("Static: F2 waits for no map step; T2 and T4 need ruler integrity, not T0; T1c blocks nothing;"
      " the map's finish waits for no conversion result; LFM procedure and X4 wait for no full closure;"
      " the native ledger waits for no dictionary; recovery training waits for no ruler score.")

# Failure scenarios: outcomes given, readiness asserted.
S = []
st = everything_passed_before("T2", {"T0": "COMPLETED_FAIL"})
S.append(("Historical band fails, integrity passes", ready(st, "T2")))
st = everything_passed_before("A4.1", {"A1.2c": "COMPLETED_FAIL"})
S.append(("Stock runtime cannot load the strict file", ready(st, "A4.1")))
st = everything_passed_before("B5overlay", {"B4p": "COMPLETED_FAIL"})
S.append(("No compatible published dictionary: native ledger and overlay still run",
          ready(everything_passed_before("B5native"), "B5native") and ready(st, "B5overlay")))
st = everything_passed_before("F2")
S.append(("No X4 ever arrives: the plain race, T4 and F2 still run",
          ready(everything_passed_before("A4.4"), "A4.4") and ready(everything_passed_before("A4.5"), "A4.5")
          and ready(st, "F2") and "B12" not in st))
st = everything_passed_before("A5.lfm3", {"A5.lfm2": "COMPLETED_FAIL"})
S.append(("LFM2 transfer fails: LFM3 is still scored on the same freeze", ready(st, "A5.lfm3")))
st = everything_passed_before("B12", {"B8.all": "COMPLETED_FAIL"})
S.append(("One site fails to close: X4, parent paths and the LFM procedure go on",
          ready(st, "B12") and ready(everything_passed_before("B10parent", {"B8.all": "COMPLETED_FAIL"}), "B10parent")
          and ready(everything_passed_before("B13freeze"), "B13freeze")))
st = everything_passed_before("B10parent", {"A4.5": "COMPLETED_FAIL"})
S.append(("Conversion never qualifies: the parent's paths and the map's finish are not blocked",
          ready(st, "B10parent") and "A4.5" not in ancestors("MAP-CLOSED")))
st = everything_passed_before("A3.1")
S.append(("Recovery training starts before any ruler score or S4", ready(st, "A3.1") and "A1.3score" not in st))
st = everything_passed_before("A1.3score", {"EVALUATOR": "COMPLETED_FAIL"})
S.append(("Evaluator not approved: no counted score runs, foundation work does",
          (not ready(st, "A1.3score")) and ready({}, "B1") and ready({}, "A1.2")))
for name, ok in S:
    print(("PASS " if ok else "FAIL ") + name)
assert all(ok for _, ok in S)

# Ready on day one, with no owner decision yet.
day1 = sorted(k for k in N if ready({}, k) and not k.startswith("D") and k not in ("AUDIT_AUTH",))
print("Ready before any owner decision:", ", ".join(day1))
ruled = {k: "PASS" for k in N if k.startswith("D") or k == "AUDIT_AUTH"}
print("Ready now that every decision is ruled (evaluator not yet built):",
      ", ".join(sorted(k for k in N if ready(ruled, k))))
print("A leaked ruler result is not a graph state: the affected lineage needs a fresh H panel for"
      " independent confirmation (shared-rules.md, section 3, rule 7).")
print("All checks passed. Static and synthetic only; no model was run.")
