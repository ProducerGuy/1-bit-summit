"""The execution graph of both tracks, its static checks and its failure scenarios.

Run with: python3 workflow.py
It writes workflow.json beside itself and prints the check results. Standard library only.

This file is a simulator of the graph. It is not the production gate, which binds every
state to exact input hashes, versions, scopes and authorizations and must pass its own
negative tests before any model job (shared-rules.md, sections 2C and 2E).

Execution state and scientific claims are kept apart. A task node finishes in one of the
states below; a trophy node is a separate predicate over named evidence and never passes
because a task did. Templates (a site, a file, a rung, a recipe version) stand for many
instances keyed by lineage and version; one instance never certifies another.

  PASS, FAIL, INCONCLUSIVE   terminal and valid: the task ran and wrote its output manifest
  INVALID_TECHNICAL          the attempt broke (crash, corrupt file); it is never "done"
  NOT_APPLICABLE             only for a conditional decision whose condition is absent (D8)
  BLOCKED_OWNER, BLOCKED_DEPENDENCY, NOT_RUN   not finished

Edges:
  pass   the predecessor is PASS (a decision was approved; a rejected decision is no permission)
  cond   a conditional decision: PASS, or NOT_APPLICABLE on its recorded condition
  done   a valid terminal outcome: PASS, FAIL or INCONCLUSIVE, never NOT_APPLICABLE or a bare status
  Any other edge type is an error.

An "input" node is a typed artifact join: a certificate naming one exact artifact or
evidence ID emitted by one of its listed producers (a selected recipe, a selected recovery
file, a role-test result, a file hash). It does not depend on any one producer, so a failed
producer never blocks another that succeeded; the production gate binds the consumer to the
exact certificate, never to a status. In this simulator an input is ready from topology alone;
in production it is never PASS without an actual producer's certificate (shared-rules.md,
section 2C, item 9).

A technical retry is a new attempt only while the registered retry budget allows it; a
missing budget means no retry; a
scientific FAIL stays on record and opens a repair ticket. A static task needs no run
authorization. Every model-executing task has a direct, scoped run authorization, and every
authorization checks D1 and D2 (shared-rules.md, section 2C, item 9).
"""
import json
from pathlib import Path

P, C, D = "pass", "cond", "done"
TERMINAL = {"PASS", "FAIL", "INCONCLUSIVE"}
N = {}


def node(i, what, deps=(), trophy=None, kind="task", runs_model=False, producers=None):
    N[i] = {"what": what, "kind": kind, "runs_model": runs_model,
            "deps": [{"on": a, "need": b} for a, b in deps], "trophy": trophy}
    if producers:
        N[i]["producers"] = list(producers)


def inp(i, what, deps, producers):
    node(i, what, deps, kind="input", producers=producers)


def run(i, what, deps):
    node(i, what, deps, runs_model=True)


def claim(i, what, deps):
    node(i, what, deps, trophy=i, kind="trophy")


def pred(i, what, deps):
    node(i, what, deps, kind="predicate")


# Decisions (shared-rules.md, section 9) and approvals.
for d in ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10", "D11", "D12", "D13", "D14", "D15"]:
    node(d, "decision " + d, kind="decision")
node("AUDIT_AUTH", "Track B's audit context may read the Qwen parent's pinned ruler generations", kind="decision")
node("AUDIT_AUTH_LFM", "audit context may receive each LFM parent's sealed generations; approved with B13's campaign",
     kind="decision")
node("EVALUATOR", "isolated evaluator installed, boundary tested with planted forbidden records",
     [("D13", P), ("A1.3build", P)])
# Run authorizations: campaign templates (D2). The gate instantiates each, scoped to one
# frozen specification, model and operation, after that specification exists.
for c, what in [("RA_ref", "reference parity and runtime preflight (forward only)"),
                ("RA_data", "teacher generation, model-assisted screening and data generation (per operation)"),
                ("RA_pilot", "small-decoder pilots, reserve pilot and memory measurements"),
                ("RA_diag", "diagnostics on released files, floor calibration and the forward ladder"),
                ("RA_recovery", "recovery campaign from released files"),
                ("RA_race", "parent-derived starts, race and retraining ladder"),
                ("RA_eval", "counted scoring submissions to the evaluator"),
                ("RA_map", "native ledger, dictionary training, labelling and interventions"),
                ("RA_transfer", "frozen transfer to the LFM targets"),
                ("RA_repl", "exact replay and fresh replication")]:
    node(c, "run authorization: " + what, [("D1", P), ("D2", P)], kind="authorization")

# Track B structure, which hands X0 and X1 to Track A.
node("B1", "byte inventory, hand-off X0 (static)")
claim("MAP-M0", "byte inventory complete", [("B1", P)])
node("RULER_ITEMS", "ruler item manifest: pinned revisions, splits, item IDs and counts (static, steward)", [("D4", P)])
node("EXCLUSION_LOCK", "steward pins the ten-task reference, protected fields, detectors and controls (static)",
     [("RULER_ITEMS", P)])
node("SCREEN.static", "file-only screening subjob under the exclusion lock (static)", [("EXCLUSION_LOCK", P)])
run("SCREEN", "model-assisted screening subjob (embeddings, restatements), steward enclave",
    [("EXCLUSION_LOCK", P), ("RA_data", P)])
run("B2.screen", "model-assisted screen of D's strata (a generated stratum is its own authorized subjob)",
    [("B1", P), ("EXCLUSION_LOCK", P), ("RA_data", P)])
inp("ADMIT_D", "admitted-corpus certificate for D", [("EXCLUSION_LOCK", P), ("B1", P)],
    producers=["B2.screen", "SCREEN.static"])
node("B2", "map corpus D: admitted, split and hashed", [("B1", P), ("ADMIT_D", P)])
run("B3.parity", "exact rebuild, operator-by-operator parity on fixtures; X1's parity part", [("B1", P), ("RA_ref", P)])
run("B3", "the floor on D's development split; X1 complete", [("B3.parity", P), ("B2", P), ("RA_ref", P)])
claim("MAP-M1", "exact rebuild and floor", [("B3", P)])

# Track A foundations.
run("A1.1", "receive and check the parent; effective teacher frozen on parity fixtures",
    [("B1", P), ("B3.parity", P), ("D8", C), ("RA_ref", P)])
node("A1.2build", "generic strict codec and synthetic fixtures, T1b's generic part (static)")
node("A1.2import.prism", "T1a: lossless import of PrismML's staged file, independent decoder (static)", [("A1.2build", P)])
node("A1.2import.boole", "verified import of Boole's staged packagings, independent decoder (static)", [("A1.2build", P)])
node("A1.2layout", "T1b on the actual Qwen layouts from X0 (static)", [("A1.2build", P), ("B1", P)])
node("RTN", "strict round-to-nearest file of the parent's effective teacher (static)",
     [("A1.2layout", P), ("A1.1", P)])
run("A1.2c", "a concrete strict file in an unmodified upstream runtime", [("A1.2layout", P), ("RTN", P), ("RA_ref", P)])
claim("T1", "T1a, T1b and T1c", [("A1.2import.prism", P), ("A1.2layout", P), ("A1.2c", P)])
node("A2.1cfg", "S2 coordinate and configuration check (weights only)", [("B1", P), ("A1.2import.prism", P)])
run("A2.3pre", "runtime preflight on text that is not the ruler", [("A2.1cfg", P), ("A1.1", P), ("RA_ref", P)])
node("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures (synthetic only)", [("D4", P)])
node("F0", "lock F0, core: parent, strict codec, ruler, margins, anchor generators", [("A1.1", P), ("A1.2layout", P),
     ("A1.3build", P), ("RULER_ITEMS", P), ("D3", P), ("D4", P), ("D5", P), ("D15", P)])
node("F0rel.prism", "lock F0rel for PrismML's file: import, configuration check, preflight",
     [("F0", P), ("A1.2import.prism", P), ("A2.1cfg", P), ("A2.3pre", P)])
node("F0rel.boole", "lock F0rel for Boole's file: verified import", [("F0", P), ("A1.2import.boole", P)])
run("A1.3parent", "score the pinned parent twice under the repeatability contract",
    [("F0", P), ("EVALUATOR", P), ("RA_eval", P)])
pred("RULER_INTEGRITY_CORE", "ten-task coverage, scorer fixtures, parity and stored-form checks on the parent",
     [("A1.3parent", D)])
for rel in ("prism", "boole"):
    run("A1.3rel." + rel, "score the released " + rel + " file under the core ruler",
        [("F0rel." + rel, P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("RA_eval", P)])
pred("RULER_INTEGRITY", "the core plus both comparators' scored evidence", [("RULER_INTEGRITY_CORE", P),
     ("A1.3rel.prism", D), ("A1.3rel.boole", D)])
claim("T0", "integrity with all named baselines, the historical comparisons as D9 rules",
      [("RULER_INTEGRITY", P), ("D9", P)])
inp("ADMIT_PROMPTS", "admitted prompt manifest for one source or generator family",
    [("EXCLUSION_LOCK", P)], producers=["SCREEN", "SCREEN.static"])
run("A1.5gen", "teacher generation from admitted prompts", [("A1.1", P), ("ADMIT_PROMPTS", P), ("RA_data", P)])
run("A1.5desc", "screen of each generated batch", [("A1.5gen", D), ("EXCLUSION_LOCK", P), ("RA_data", P)])
inp("ADMIT_T", "admitted T for a split and role, with its target cache", [("EXCLUSION_LOCK", P)],
    producers=["A1.5desc"])
run("A1.5", "training text ready: admitted T, target cache, loss and gradient verification",
    [("ADMIT_T", P), ("A1.1", P), ("RA_pilot", P)])
node("F1p", "lock F1, pilot part: pilot protocols frozen before any data-dependent pilot", [("D2", P), ("D3", P)])
node("A1.4write", "reserve V written independently in the ten formats (static)")
inp("ADMIT_V", "admitted-corpus certificate for V", [("EXCLUSION_LOCK", P), ("A1.4write", P)],
    producers=["SCREEN", "SCREEN.static"])
run("A1.4", "reserve V sized and split; pilot on fixed files",
    [("F1p", P), ("A1.1", P), ("B3", P), ("ADMIT_V", P), ("RA_pilot", P)])
run("A1.7", "training memory and throughput on the effective parent", [("F1p", P), ("A1.1", P), ("RA_pilot", P)])
node("A2.1", "S2 forensics (weights only)", [("A2.1cfg", P)])
node("A2.2", "S3 grouping check (weights only)", [("A1.2build", P), ("B1", P)])
run("A2.3", "S4 damage map with the first view X3a", [("A2.3pre", P), ("B3", P), ("RA_diag", P)])
run("A2.4", "S5 required core, block swap and Boole projection; loss limit frozen first",
    [("A1.1", P), ("A1.2import.boole", P), ("F1p", P), ("A1.4", P), ("RA_diag", P)])
pred("A2.4adm", "Boole projection admitted (PASS) or NOT_ADMITTED with reason (FAIL)", [("A2.4", D)])

# Recovery board: T-only training at readiness under its own pre-data lock; selection on V
# needs the reserve and the selection lock; counted scores need integrity and the evaluator.
node("L_rec", "recovery pre-data lock: inputs, splits and outcomes frozen",
     [("A1.2layout", P), ("A1.5", P), ("RA_recovery", P)])
run("A3.1", "scales and gains from the released file, trained on T",
    [("L_rec", P), ("A1.2import.prism", P), ("RA_recovery", P)])
node("F1s", "lock F1, selection part", [("A1.4", P), ("F1p", P)])
run("A3.2", "signs and scales from the content hash chosen on V",
    [("A3.1", D), ("A1.4", P), ("F1s", P), ("RA_recovery", P)])
run("A3.3early", "on-policy stage from the registered recovery initializer",
    [("L_rec", P), ("A1.2import.prism", P), ("RA_recovery", P)])
run("A3.3late", "on-policy stage from A3.2's named checkpoint", [("A3.2", D), ("F1s", P), ("RA_recovery", P)])
run("A3.4", "A3.1 and A3.2 from the admitted Boole projection, its own lineage",
    [("A2.4adm", P), ("L_rec", P), ("A1.4", P), ("F1s", P), ("RA_recovery", P)])
inp("REC_SEL", "a selected, frozen, codec-valid recovery artifact with its selection certificate",
    [("L_rec", P), ("F1s", P)], producers=["A3.1", "A3.2", "A3.3early", "A3.3late", "A3.4"])
run("A3.score", "one sealed score per selected recovery artifact",
    [("REC_SEL", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("RA_eval", P), ("D6", P)])
claim("R-rungs", "R75 to R95, each its own predicate per lineage and version", [("A3.score", D)])

# Formula board.
run("A4.1", "two canonical unfolded strict floors of the parent",
    [("F0", P), ("A1.2layout", P), ("B3", P), ("A1.5", P), ("RA_diag", P)])
run("T2score", "both canonical floors scored", [("A4.1", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("RA_eval", P)])
claim("T2", "both floors scored", [("T2score", P)])
run("A4.1Lf", "forward-only bottleneck ladder and repair tickets", [("A4.1", P), ("A1.4", P), ("RA_diag", P)])
run("A4.3", "small-decoder pilots", [("RA_pilot", P), ("F1p", P), ("A1.2build", P)])
node("A4.4spec", "common baseline specification and optimizer fixture (static)", [("A4.3", D), ("A1.7", P)])
run("A4.4pilot", "common baseline piloted on Qwen development data",
    [("A4.4spec", P), ("A1.5", P), ("F1p", P), ("RA_race", P)])
run("A4.1Lr", "retraining ladder with constraints relaxed", [("A4.1Lf", D), ("A4.4pilot", P), ("RA_race", P)])
run("A4.2", "compensating start P1 from the packed floors", [("A4.1", P), ("A4.3", D), ("RA_race", P)])
run("A4.4", "the race: starts crossed with optimizers and objectives",
    [("A4.4pilot", P), ("A4.2", D), ("A4.1Lf", D), ("F1s", P), ("A1.5", P), ("RA_race", P)])
claim("T3", "the complete design run, winner replayed from V_select records", [("A4.4", P)])
inp("RECIPE_SEL", "a selected recipe certificate: plain race, map-guided race, A4.7 candidate or later version",
    [("F1s", P)], producers=["A4.4", "A4.6", "A4.7"])
run("A4.5", "fresh confirmation runs of a frozen recipe version, one instance per version",
    [("RECIPE_SEL", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("D6", P), ("RA_race", P), ("RA_eval", P)])
claim("T4", "non-inferior to the released file, with its measured comparator", [("A4.5", D), ("A1.3rel.prism", P)])
claim("F-rungs", "F75 to F95, each its own predicate per version", [("A4.5", D)])
node("T6_REG", "dated public comparator registry, eligibility and best-file rule frozen (static)", [("D3", P)])
claim("T6", "Qwen: positive lower bound against its registered comparator", [("A4.5", D), ("T6_REG", P)])
pred("QUAL", "a preregistered qualifying Qwen recipe: retention lower bound at least 70% with guardrails",
     [("A4.5", D), ("D3", P), ("D14", P)])
inp("START_SEL", "a V-selected legal strict start: a canonical floor or P1", [("F1s", P)], producers=["A4.1", "A4.2"])
run("A4.6", "map-guided race",
    [("X4_READY", P), ("START_SEL", P), ("A1.5", P), ("F1s", P), ("A4.4pilot", P), ("RA_race", P)])
run("A4.7", "toward 99%: further candidates, each confirmed through A4.5", [("A4.5", D), ("RA_race", P)])
claim("T8", "99% by the direct contrast, on any A4.5 confirmation", [("A4.5", D)])
node("F2", "lock F2 on the first qualifying Qwen recipe", [("QUAL", P), ("D3", P)])
run("A5.lfm2", "frozen transfer to LFM2-1.2B", [("F2", P), ("EVALUATOR", P), ("RA_transfer", P), ("RA_eval", P)])
claim("T5a", "transfer test on LFM2", [("A5.lfm2", D)])
claim("T6-LFM2", "LFM2: positive lower bound against its registered comparator", [("A5.lfm2", D), ("T6_REG", P)])
run("A5.lfm3", "frozen transfer to LFM3-1.7B",
    [("F2", P), ("A5.lfm2", D), ("EVALUATOR", P), ("RA_transfer", P), ("RA_eval", P)])
claim("T5b", "transfer test on LFM3", [("A5.lfm3", D)])
claim("T6-LFM3", "LFM3: positive lower bound against its registered comparator", [("A5.lfm3", D), ("T6_REG", P)])
run("A6", "exact replay and fresh replication runs", [("T4", P), ("D7", P), ("RA_repl", P), ("RA_eval", P)])
claim("T7", "exact replay and independent replication", [("A6", D)])

# Track B mapping.
run("B4p", "first measurement on the parent", [("B3", P), ("RA_map", P)])
claim("MAP-FIRST", "all 56 sites measured, coverage reported as D10 rules", [("B4p", P), ("D10", P)])
run("B4d", "first view of damage on PrismML's released file (X3a)",
    [("B4p", D), ("A1.2import.prism", P), ("A2.3pre", P), ("RTN", P), ("RA_map", P)])
run("B4d.boole", "first view of damage on Boole's released file",
    [("B4p", D), ("A1.2import.boole", P), ("F0rel.boole", P), ("RTN", P), ("RA_map", P)])
run("B5native", "exact native ledger, sites and other operations", [("B3", P), ("B2", P), ("RA_map", P)])
claim("MAP-M2", "exact native ledger", [("B5native", P)])
run("B5overlay", "semantic overlay on the native ledger", [("B5native", P), ("B4p", D), ("RA_map", P)])
run("B6", "labels", [("B5overlay", P), ("RA_map", P)])
run("B7native", "structural wiring from the native ledger", [("B5native", P), ("RA_map", P)])
run("B7sem", "semantic wiring on the overlay version", [("B5overlay", P), ("B6", D), ("RA_map", P)])
claim("MAP-WIRING", "structural and semantic wiring complete for the scoped version",
      [("B7native", P), ("B7sem", P), ("D12", P)])
node("D12_ROLE", "D12_ROLE_LOCK: role-test manifest approved by both reviewers", [("D12", P), ("B3", P)])
node("D12_SITE", "D12_SITE_LOCK: site acceptance manifest", [("D12", P), ("B3", P)])
node("D12_PATH", "D12_PATH_LOCK: path acceptance manifest", [("D12", P), ("B3", P)])
run("B8.first", "first-site campaign (tractable and hard site)", [("B6", D), ("B7sem", D), ("RA_map", P)])
run("B8.site", "one site campaign, one instance per site, independently schedulable",
    [("B6", D), ("B7sem", D), ("RA_map", P)])
inp("ROLE_RESULT", "a valid intervention attempt's role-test evidence, with model, site, atlas, role and panel hashes",
    [("D12_ROLE", P)], producers=["B8.first", "B8.site"])
pred("B8.role", "a role passes every applicable check-4 predicate on its independent panel",
     [("ROLE_RESULT", P), ("D12_ROLE", P)])
run("B8.confirm", "a site's closure confirmed on a fresh panel", [("B8.site", D), ("D12_SITE", P), ("RA_map", P)])
claim("MAP-L-sites", "MAP-L{n}-{site}, each its own predicate", [("B8.confirm", P)])
pred("B8.all", "56 distinct, compatible site closure predicates passed", [("MAP-L-sites", P)])
run("B9", "joint closure and widening on one map version",
    [("B8.all", P), ("B5native", P), ("D12_SITE", P), ("RA_map", P)])
run("B10parent", "every benchmark path of the parent, in the audit context",
    [("A1.3parent", D), ("AUDIT_AUTH", P), ("B8.role", P), ("D12_PATH", P), ("RA_map", P)])
claim("MAP-M4", "every benchmark path of the parent traced and tested", [("B10parent", P)])
inp("X5", "for one frozen, scored file of any lineage: its archived generations and audit permission",
    [("EVALUATOR", P), ("AUDIT_AUTH", P)], producers=["T2score", "A3.score", "A4.5", "A5.lfm2", "A5.lfm3", "A6"])
run("B10model", "benchmark paths of each frozen 1-bit model",
    [("X5", P), ("B10parent", D), ("D12_PATH", P), ("RA_map", P)])
inp("X2_FILE", "an exact 1-bit file hash with parent identity, inventory version, graph, hook and scope",
    [("A1.2build", P)], producers=["RTN", "A4.1", "A4.2", "A4.4pilot", "A4.4", "A4.6", "A4.7", "A3.1", "A3.2",
                                    "A3.3early", "A3.3late", "A3.4", "A4.5", "A5.lfm2", "A5.lfm3"])
run("B11", "full damage gauge (X3b), one instance per X2 file",
    [("X2_FILE", P), ("B8.role", P), ("A1.2build", P), ("RA_map", P)])
for rel in ("prism", "boole"):
    run("B11." + rel, "full damage gauge on the frozen released " + rel + " file",
        [("B8.role", P), ("A1.2import." + rel, P), ("RA_map", P)])
claim("MAP-GAUGE", "three-view audit of both released files", [("B11.prism", P), ("B11.boole", P)])
claim("MAP-1BIT", "MAP-1BIT-{file}, one predicate per content hash", [("B11", P), ("D11", P)])
run("B12", "map weights for the race (X4), one certificate per role", [("B8.role", P), ("RA_map", P)])
pred("X4_READY", "a delivered X4 certificate: role, version, lineage, data ancestry", [("B12", P)])
node("B13freeze", "map procedure and architecture adapters frozen, first version", [("B3", P), ("B4p", D)])
for fam in ("lfm2", "lfm3"):
    run("B13." + fam + ".struct", fam + ": pin, inventory, rebuild, native ledger", [("B13freeze", P), ("RA_map", P)])
    run("B13." + fam + ".close", fam + ": causal closure and widening",
        [("B13." + fam + ".struct", P), ("D12", P), ("RA_map", P)])
    node("B13." + fam + ".lock", fam + ": LFM_AUDIT_LOCK, the family's frozen audit protocol (static)",
         [("B13." + fam + ".struct", P), ("A1.3build", P), ("RULER_ITEMS", P), ("D4", P)])
    run("B13." + fam + ".gen", fam + ": sealed parent generations, family integrity verified",
        [("B13." + fam + ".lock", P), ("EVALUATOR", P), ("AUDIT_AUTH_LFM", P), ("RA_eval", P)])
    run("B13." + fam + ".paths", fam + ": benchmark paths of the parent",
        [("B13." + fam + ".gen", P), ("D12_PATH", P), ("RA_map", P)])
    claim("MAP-" + fam.upper(), fam + ": the same six-level finish",
          [("B13." + fam + ".close", P), ("B13." + fam + ".paths", P)])
claim("MAP-CLOSED", "the finish: all six levels on one map version",
      [("MAP-M0", P), ("MAP-M1", P), ("MAP-M2", P), ("MAP-WIRING", P), ("B8.all", P), ("B9", P), ("MAP-M4", P)])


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


def edge_ok(need, s):
    if need == P:
        return s == "PASS"
    if need == C:
        return s in ("PASS", "NOT_APPLICABLE")
    if need == D:
        return s in TERMINAL
    raise ValueError("unknown dependency type: " + str(need))


def ready(state, i, retries_left=None):
    """state maps node to a status; a node absent from it has not run.
    retries_left maps a node to its remaining registered technical retry budget; absent means none."""
    s = state.get(i)
    if s == "INVALID_TECHNICAL":
        if (retries_left or {}).get(i, 0) <= 0:
            return False
    elif s is not None:
        return False
    return all(edge_ok(d["need"], state.get(d["on"])) for d in N[i]["deps"])


_G = {}


def _reaches(a, b, seen=None):
    """Whether a rests on b through dependencies or producers: a is then a recursive producer of b."""
    seen = set() if seen is None else seen
    nxt = [d["on"] for d in N[a]["deps"]] + N[a].get("producers", [])
    for x in nxt:
        if x == b:
            return True
        if x not in seen:
            seen.add(x)
            if _reaches(x, b, seen):
                return True
    return False


def guaranteed(i, stack=()):
    """What a node is guaranteed to rest on: its direct dependencies and their guarantees, and, for a
    typed input, what every one of its alternative producers rests on (the intersection), since the
    certificate can only come from a producer that passed. Static checks use this, so a typed input
    never hides a missing prerequisite.
    A producer already on the stack is a later instance of the same template (A4.7's candidate is a
    new recipe version confirmed by a new A4.5 instance). Its chain starts from a producer that is not
    recursive, so it rests on at least what those base producers share, and it is left out of the
    intersection. An input whose producers are all recursive has no base case and is an error."""
    if i in _G:
        return _G[i]
    assert i not in stack, ("cycle", stack + (i,))
    g = set()
    for d in N[i]["deps"]:
        g |= {d["on"]} | guaranteed(d["on"], stack + (i,))
    prods = N[i].get("producers")
    if prods:
        common = None
        for p in prods:
            if _reaches(p, i):
                continue
            gp = {p} | guaranteed(p, stack + (i,))
            common = gp if common is None else common & gp
        assert common is not None, ("input with no base producer", i)
        g |= common
    _G[i] = g
    return g


def passed_before(i, extra=None):
    """A hypothetical state with every ancestor PASS (D8 marked NOT_APPLICABLE is also legal).
    It tests local topology, not real executable readiness."""
    st = {a: "PASS" for a in ancestors(i)}
    st.update(extra or {})
    return st


for k, v in N.items():
    for d in v["deps"]:
        assert d["on"] in N, (k, d)
        assert d["need"] != C or N[d["on"]]["kind"] == "decision", ("cond edge only on a decision", k, d)
topo()
Path(__file__).with_name("workflow.json").write_text(json.dumps(N, indent=1) + "\n")
kinds = {}
for v in N.values():
    kinds[v["kind"]] = kinds.get(v["kind"], 0) + 1
print(f"Graph: {len(N)} nodes ({kinds['task']} tasks, {kinds['trophy']} trophy predicates, "
      f"{kinds['predicate']} other predicates, {kinds['authorization']} run authorizations), "
      f"{sum(len(v['deps']) for v in N.values())} dependencies, no cycle.")

# Static checks: what must be absent, and what must be present.
absent = [("F2", "B8.first"), ("F2", "B12"), ("F2", "B13freeze"), ("F2", "T4"), ("F2", "F-rungs"), ("F2", "T6"),
          ("T2", "T0"), ("A4.5", "T0"), ("F0", "D9"), ("F0", "D6"), ("A4.5", "D12"),
          ("A4.1", "A1.2c"), ("A4.5", "A1.2c"), ("MAP-CLOSED", "A4.5"), ("B10parent", "A4.5"),
          ("B13freeze", "B9"), ("B13freeze", "B8.first"), ("B12", "B8.all"), ("B5native", "B4p"),
          ("A3.1", "A1.3parent"), ("A3.1", "A2.3"), ("A3.1", "F0"), ("A4.2", "T2score"), ("A4.4", "B12"),
          ("MAP-M4", "B9"), ("MAP-LFM3", "MAP-LFM2"), ("A4.3", "F0"),
          ("A3.3early", "A3.2"), ("A3.1", "A2.4"), ("A3.2", "A2.4"), ("B8.site", "B8.first"),
          ("B11", "B4d"), ("B12", "B8.first"), ("A4.4", "A4.1Lr"), ("A1.2build", "D1"), ("B1", "D1"),
          ("A1.3build", "D1"), ("MAP-LFM2", "F2"), ("MAP-LFM3", "B13.lfm2.close"), ("A4.4", "X4_READY"),
          ("A4.1", "T2score"), ("B10model", "A4.5"), ("A4.5", "A4.4"), ("A4.5", "X4_READY"), ("T8", "A4.7"),
          ("A4.3", "A1.2import.prism"), ("A4.1", "A1.2import.prism"), ("T2score", "A1.2import.prism"),
          ("A4.5", "A1.2import.prism"), ("B10parent", "A1.2import.prism"), ("B11.boole", "A1.2import.prism"),
          ("A3.4", "A1.2import.prism"), ("T2score", "T0"), ("A4.5", "A1.3rel.prism"), ("B2", "B2.screen"), ("MAP-GAUGE", "B4d"), ("B13.lfm2.gen", "F0"),
          ("B13.lfm2.paths", "F2"), ("B8.role", "B8.all"), ("A3.score", "A3.1")]
present = [("T0", "D9"), ("MAP-FIRST", "D10"), ("MAP-WIRING", "D12"), ("MAP-LFM2", "D12"), ("MAP-1BIT", "D11"),
           ("B4p", "RA_map"), ("B5overlay", "RA_map"), ("A3.1", "L_rec"), ("A3.2", "F1s"), ("A3.2", "A1.4"),
           ("A3.4", "A1.4"), ("A4.3", "F1p"), ("A4.1Lr", "A4.4pilot"), ("B4d", "A2.3pre"), ("A6", "T4"),
           ("MAP-CLOSED", "MAP-M4"), ("A1.7", "D1"), ("A4.6", "RA_race"), ("EVALUATOR", "A1.3build"),
           ("A1.7", "F1p"), ("A4.6", "B12"), ("A4.6", "A1.5"), ("A2.2", "B1"), ("B4d", "RTN"),
           ("A3.3late", "A3.2"), ("A3.4", "A2.4adm"), ("MAP-CLOSED", "B8.all"), ("MAP-CLOSED", "MAP-WIRING"),
           ("MAP-CLOSED", "MAP-M0"), ("MAP-CLOSED", "MAP-M1"), ("B9", "B8.all"), ("A1.2c", "D1"),
           ("A6", "RA_repl"), ("A5.lfm2", "RA_transfer"), ("MAP-LFM2", "AUDIT_AUTH_LFM"),
           ("A1.2c", "RTN"), ("RTN", "A1.1"), ("A4.3", "A1.2build"), ("A1.7", "A1.1"), ("B8.role", "D12_ROLE"),
           ("B10parent", "D12_PATH"), ("MAP-GAUGE", "B11.prism"), ("MAP-GAUGE", "B11.boole"), ("A6", "RA_eval"),
           ("B13.lfm2.paths", "B13.lfm2.lock"), ("T6-LFM2", "T6_REG"), ("A1.5", "ADMIT_T"), ("A1.5gen", "ADMIT_PROMPTS"), ("B2", "ADMIT_D"), ("A1.4", "ADMIT_V"),
           ("SCREEN", "EXCLUSION_LOCK"), ("B2.screen", "EXCLUSION_LOCK"), ("B11.boole", "A1.2import.boole"),
           ("T4", "A1.3rel.prism"), ("T0", "A1.3rel.boole"), ("T2score", "RULER_INTEGRITY_CORE"),
           ("A3.score", "REC_SEL"), ("A4.5", "RECIPE_SEL"), ("B11", "X2_FILE")]
absent += [("A1.1", "B2"), ("A1.1", "A1.3build"), ("A1.1", "EXCLUSION_LOCK"), ("EXCLUSION_LOCK", "A1.3build"),
           ("B3.parity", "B2"), ("A1.3build", "RULER_ITEMS"), ("B4d.boole", "A1.2import.prism")]
present += [("A1.5", "A1.1"), ("A3.1", "A1.1"), ("A3.3early", "A1.1"), ("A1.1", "B3.parity"),
            ("EXCLUSION_LOCK", "RULER_ITEMS"), ("F0", "RULER_ITEMS"), ("MAP-M1", "B3"), ("A1.4", "B3"), ("D12_ROLE", "B3"), ("A4.6", "START_SEL"), ("B10model", "EVALUATOR"),
            ("B13.lfm2.lock", "RULER_ITEMS"), ("B4d.boole", "A1.2import.boole")]
for a, b in absent:
    assert b not in guaranteed(a), ("must not depend", a, b)
for a, b in present:
    assert b in guaranteed(a), ("must depend", a, b)
print(f"Static: {len(absent)} forbidden dependencies absent, {len(present)} required dependencies present"
      " (through typed inputs).")

# Every model-executing task has a direct run authorization and D1 among its ancestors;
# no static task has one.
RA = {k for k, v in N.items() if v["kind"] == "authorization"}
model_tasks = sorted(k for k, v in N.items() if v["runs_model"])
for k in model_tasks:
    assert {d["on"] for d in N[k]["deps"]} & RA, ("no direct run authorization", k)
    assert "D1" in ancestors(k), ("D1 missing", k)
for k in ("B1", "A1.2build", "A1.2import.prism", "A1.2import.boole", "A1.2layout", "EXCLUSION_LOCK",
          "SCREEN.static", "A1.4write", "A1.3build", "A2.1cfg", "A2.1", "A2.2", "RTN",
          "A4.4spec", "T6_REG", "B13.lfm2.lock"):
    assert not N[k]["runs_model"] and not ({d["on"] for d in N[k]["deps"]} & RA), ("static task authorized", k)
print(f"Authorization: all {len(model_tasks)} model-executing tasks have a direct run authorization and D1.")
for k, v in N.items():
    if v["kind"] == "input":
        assert v.get("producers") and all(p in N for p in v["producers"]), ("input without producers", k)
        assert not ({d["on"] for d in v["deps"]} & set(v["producers"])), ("input depends on a producer", k)
for k in ("RTN", "A4.1", "A4.6", "A3.1"):
    assert k in N["X2_FILE"]["producers"], ("X2 producer missing", k)
for k in ("A3.score", "T2score"):
    assert k not in N["X2_FILE"]["producers"], ("a scoring task does not create a file", k)
print("Inputs: every typed artifact join names its producers and depends on none of them;"
      " X2_FILE takes every packing task, never a scoring task.")

# Properties over every task, through typed inputs. Each states its source.
def auth_of(k):
    return {d["on"] for d in N[k]["deps"]} & RA


TEACHER_USERS = sorted(k for k in model_tasks if auth_of(k) & {"RA_recovery", "RA_race", "RA_diag"}) + \
    ["A1.4", "A1.5", "A1.5gen", "A1.7"]
PROPS = [
    ("Every task that trains, calibrates, diagnoses or generates against the Qwen teacher rests on the "
     "frozen effective teacher A1.1 (decision D8; conversion A1.1, A1.5 item 3)",
     [k for k in TEACHER_USERS if "A1.1" not in guaranteed(k)]),
    ("Every counted Qwen-lineage score rests on the parent's core ruler integrity (conversion A1.3, core scoring); "
     "the parent's own scoring and each LFM family's sealed audit are the defined exceptions",
     [k for k in model_tasks if "RA_eval" in auth_of(k) and k != "A1.3parent" and not k.startswith("B13.")
      and "RULER_INTEGRITY_CORE" not in guaranteed(k)]),
    ("Every training or calibration task on Qwen rests on admitted T (shared section 3, rule 5)",
     [k for k in model_tasks if (auth_of(k) & {"RA_recovery", "RA_race"} or k in ("A4.1", "A1.5"))
      and "ADMIT_T" not in guaranteed(k)]),
    ("Every task that reads D rests on admitted D (shared section 3, rule 5)",
     [k for k in model_tasks if (auth_of(k) & {"RA_map"} or k == "B3") and "ADMIT_D" not in guaranteed(k)]),
    ("Every task that uses the KL screen rests on X1's floor (shared section 5, X1; conversion A1.4 item 3)",
     [k for k in N if ("A1.4" in guaranteed(k) or k == "A1.4") and "B3" not in guaranteed(k)]),
    ("Every task that selects on V rests on admitted V (shared section 3, rule 5)",
     [k for k in N if "F1s" in guaranteed(k) and "ADMIT_V" not in guaranteed(k)]),
    ("No development task (recovery training, race, diagnosis, data, pilot) rests on a counted score, except "
     "A4.7, which starts after a confirmation finishes and receives no score (phase A3; shared section 3, rule 9)",
     [k for k in model_tasks if auth_of(k) & {"RA_recovery", "RA_race", "RA_diag", "RA_data", "RA_pilot"}
      and "RA_eval" not in auth_of(k) and k != "A4.7"
      and any("RA_eval" in auth_of(x) for x in guaranteed(k) if N[x]["runs_model"])]),
    ("Every model task rests on D1 and both run-approval decisions (shared section 2C, item 9; D2)",
     [k for k in model_tasks if not {"D1", "D2"} <= guaranteed(k)]),
]
for name, bad in PROPS:
    print(("PASS " if not bad else "FAIL ") + name + ("" if not bad else ": " + ", ".join(sorted(bad))))
assert all(not bad for _, bad in PROPS)

# Readiness rules against prohibited transitions.
R = []
R.append(("A pass edge rejects NOT_APPLICABLE",
          not ready(passed_before("A1.2c", {"A1.2layout": "NOT_APPLICABLE"}), "A1.2c")))
R.append(("A rejected decision is no permission: D8 FAIL blocks A1.1",
          not ready(passed_before("A1.1", {"D8": "FAIL"}), "A1.1")))
R.append(("A done edge rejects NOT_APPLICABLE and bare absence",
          not ready(passed_before("A3.2", {"A3.1": "NOT_APPLICABLE"}), "A3.2")
          and not ready({k: v for k, v in passed_before("A3.2").items() if k != "A3.1"}, "A3.2")))
R.append(("A missing run authorization blocks a model task",
          not ready(passed_before("A1.2c", {"RA_ref": "BLOCKED_OWNER"}), "A1.2c")
          and not ready(passed_before("A1.5gen", {"RA_data": "BLOCKED_OWNER"}), "A1.5gen")))
R.append(("A retry is refused once the retry budget is spent, or when no budget is registered",
          ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1", {"A3.1": 1})
          and not ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1", {"A3.1": 0})
          and not ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1")))
try:
    edge_ok("maybe", "PASS")
    unknown_rejected = False
except ValueError:
    unknown_rejected = True
R.append(("An unknown edge type is an error, never a pass", unknown_rejected))
R.append(("An unselected recovery artifact cannot be scored",
          not ready(passed_before("A3.score", {"REC_SEL": "BLOCKED_DEPENDENCY"}), "A3.score")))
R.append(("A role certificate needs an actual role-test result and the role lock",
          not ready(passed_before("B8.role", {"ROLE_RESULT": "BLOCKED_DEPENDENCY"}), "B8.role")
          and not ready(passed_before("B8.role", {"D12_ROLE": "BLOCKED_OWNER"}), "B8.role")))
R.append(("The LFM sealed generations wait for the family's audit lock",
          not ready(passed_before("B13.lfm2.gen", {"B13.lfm2.lock": "BLOCKED_DEPENDENCY"}), "B13.lfm2.gen")))
R.append(("The map race waits for a delivered X4 and approved T",
          not ready(passed_before("A4.6", {"X4_READY": "BLOCKED_DEPENDENCY"}), "A4.6")
          and not ready(passed_before("A4.6", {"A1.5": "BLOCKED_DEPENDENCY"}), "A4.6")))
for name, ok in R:
    print(("PASS " if ok else "FAIL ") + name)
assert all(ok for _, ok in R)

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
S.append(("One site fails to close: X4, parent paths, other sites and the LFM procedure go on",
          ready(passed_before("B12", {"B8.all": "FAIL"}), "B12")
          and ready(passed_before("B10parent", {"B8.all": "FAIL"}), "B10parent")
          and ready(passed_before("B8.site", {"B8.first": "FAIL"}), "B8.site")
          and ready(passed_before("B13freeze"), "B13freeze")))
S.append(("Conversion never qualifies: the parent's paths, MAP-M4 and the LFM maps are not blocked",
          ready(passed_before("B10parent", {"A4.5": "FAIL", "QUAL": "FAIL"}), "B10parent")
          and "A4.5" not in ancestors("MAP-M4") and "F2" not in ancestors("MAP-LFM3")))
S.append(("Recovery training starts before any ruler score, F0 or S4",
          ready(passed_before("A3.1"), "A3.1") and not ({"A1.3parent", "F0", "A2.3"} & ancestors("A3.1"))))
S.append(("Evaluator not approved: no counted score runs, foundation work does",
          not ready(passed_before("A1.3parent", {"EVALUATOR": "BLOCKED_OWNER"}), "A1.3parent")
          and ready({}, "B1") and ready({}, "A1.2build")))
S.append(("A broken predecessor is never done: INVALID_TECHNICAL blocks its consumers and allows a budgeted retry",
          not ready(passed_before("A3.2", {"A3.1": "INVALID_TECHNICAL"}), "A3.2")
          and ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1", {"A3.1": 1})))
S.append(("A finished task is not re-run: a scientific FAIL stays on record",
          not ready({**passed_before("A3.1"), "A3.1": "FAIL"}, "A3.1")))
S.append(("D8 not applicable when the head equals the embedding: A1.1 proceeds",
          ready(passed_before("A1.1", {"D8": "NOT_APPLICABLE"}), "A1.1")))
S.append(("Trophy predicates are separate: a passed task awards nothing by itself",
          all(N[t]["kind"] == "trophy" for t in ("T4", "T6", "F-rungs", "MAP-M4", "MAP-GAUGE", "MAP-1BIT"))
          and N["A4.5"]["trophy"] is None))
S.append(("Boole projection not admitted: recovery from PrismML's file goes on, the Boole branch waits",
          not ready(passed_before("A3.4", {"A2.4adm": "FAIL"}), "A3.4")
          and ready(passed_before("A3.2", {"A2.4adm": "FAIL"}), "A3.2")))
S.append(("A new 1-bit file is audited without waiting on the released files' first view",
          ready(passed_before("B11", {"B4d": "BLOCKED_DEPENDENCY"}), "B11")))
S.append(("An unrelated file's audit passes: MAP-GAUGE stays open until both released audits pass",
          not ready(passed_before("MAP-GAUGE", {"B11": "PASS", "B11.boole": "FAIL"}), "MAP-GAUGE")
          and not ready(passed_before("MAP-GAUGE", {"B11.prism": "FAIL"}), "MAP-GAUGE")))
S.append(("The map-guided race qualifies a recipe when the plain race has no winner",
          ready(passed_before("A4.5", {"A4.4": "FAIL", "RECIPE_SEL": "PASS"}), "A4.5")))
S.append(("A first confirmation at 99% earns T8 with no further training campaign",
          ready(passed_before("T8", {"A4.5": "PASS"}), "T8") and "A4.7" not in ancestors("T8")))
PF = {"A1.2import.prism": "FAIL"}
S.append(("PrismML's import fails, Boole's passes: parent floors, their scores, confirmation, parent paths,"
          " Boole's audit and projection go on; PrismML recovery, T1, T4 and T0 stay open",
          ready(passed_before("A4.1", PF), "A4.1") and ready(passed_before("T2score", PF), "T2score")
          and ready(passed_before("A4.5", PF), "A4.5") and ready(passed_before("B10parent", PF), "B10parent")
          and ready(passed_before("B11.boole", PF), "B11.boole") and ready(passed_before("A2.4", PF), "A2.4")
          and not ready(passed_before("A3.1", PF), "A3.1") and not ready(passed_before("T1", PF), "T1")
          and not ready(passed_before("F0rel.prism", PF), "F0rel.prism")
          and not ready(passed_before("T4", {"A1.3rel.prism": "BLOCKED_DEPENDENCY"}), "T4")
          and not ready(passed_before("T0", {"RULER_INTEGRITY": "BLOCKED_DEPENDENCY"}), "T0")))
S.append(("The parent's core integrity fails: every counted Qwen score is blocked, imports or not",
          not ready(passed_before("T2score", {"RULER_INTEGRITY_CORE": "FAIL"}), "T2score")
          and not ready(passed_before("A4.5", {"RULER_INTEGRITY_CORE": "FAIL"}), "A4.5")
          and not ready(passed_before("A1.3rel.prism", {"RULER_INTEGRITY_CORE": "FAIL"}), "A1.3rel.prism")
          and not ready(passed_before("A3.score", {"RULER_INTEGRITY_CORE": "FAIL"}), "A3.score")))
S.append(("A candidate without a verified certificate is not scored, whatever the core integrity",
          not ready(passed_before("A4.5", {"RECIPE_SEL": "BLOCKED_DEPENDENCY"}), "A4.5")))
S.append(("One source is rejected, another admitted: teacher generation goes on from the admitted one;"
          " with no admitted source it waits",
          ready(passed_before("A1.5gen", {"SCREEN": "FAIL", "ADMIT_PROMPTS": "PASS"}), "A1.5gen")
          and not ready(passed_before("A1.5gen", {"ADMIT_PROMPTS": "BLOCKED_DEPENDENCY"}), "A1.5gen")))
S.append(("A static-only admission path completes D without a model screen",
          ready(passed_before("B2", {"ADMIT_D": "PASS"}), "B2") and "B2.screen" not in ancestors("B2")))
S.append(("An unpinned reference set blocks every screen; an unscreened generated batch never enters T",
          not ready(passed_before("SCREEN", {"EXCLUSION_LOCK": "BLOCKED_OWNER"}), "SCREEN")
          and not ready(passed_before("B2.screen", {"EXCLUSION_LOCK": "BLOCKED_OWNER"}), "B2.screen")
          and not ready(passed_before("A1.5", {"ADMIT_T": "BLOCKED_DEPENDENCY"}), "A1.5")))
S.append(("LFM2's map stays open: LFM3's map goes on",
          ready(passed_before("B13.lfm3.close", {"B13.lfm2.close": "FAIL"}), "B13.lfm3.close")))
S.append(("The early on-policy stage needs no A3.2 checkpoint; the late stage does",
          ready(passed_before("A3.3early"), "A3.3early")
          and not ready(passed_before("A3.3late", {"A3.2": "INVALID_TECHNICAL"}), "A3.3late")))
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
