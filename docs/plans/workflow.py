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
  pass     the predecessor is PASS (a decision was approved; a rejected decision is no permission)
  cond     a conditional decision: PASS, or NOT_APPLICABLE on its recorded condition
  done     a valid terminal outcome: PASS, FAIL or INCONCLUSIVE, with its result
  receipt  a valid terminal outcome as a result-blind completion receipt: the consumer learns
           that the predecessor finished, never its verdict or any score
  Any other edge type is an error. An edge to a run authorization is always "pass".

An "input" node is a typed artifact join: a certificate naming one exact artifact or evidence
ID emitted by one of its listed producers. It depends on none of them, so a failed producer
never blocks another that succeeded. In this simulator an input is ready from topology alone;
in production it is never PASS without an actual producer's certificate, checked for producer
type, scope, family, lineage and version (shared-rules.md, section 2C, item 9).

Every node declares its operations (OPS). Requirements are checked from what a node does,
not from where it sits in the graph: a node that uses the Qwen teacher must rest on the frozen
effective teacher, a node that uses the KL screen on X1's floor, and so on (REQUIRES).
Required prerequisites use guaranteed ancestry: what a node rests on whichever producer
supplies each of its inputs. Prohibited information routes use possible ancestry: every route
through every alternative producer, except result-blind receipts. The checks are themselves
tested: deliberately broken copies of the graph must each be rejected (MUTATIONS).

A technical retry is a new attempt only while the registered retry budget allows it; a missing
budget means no retry; a scientific FAIL stays on record and opens a repair ticket.
"""
import copy
import json
from pathlib import Path

P, C, D, RC = "pass", "cond", "done", "receipt"
EDGE_TYPES = {P, C, D, RC}
TERMINAL = {"PASS", "FAIL", "INCONCLUSIVE"}
FAMS = ("lfm2", "lfm3")

# Operations. Model operations need a run authorization; "pack" may be static.
MODEL_OPS = {"fwd", "train", "trainF", "gen", "genF", "embed", "score", "score_rep", "scoreH", "auditQ",
             "audit_f", "audit_gen_f", "kl", "selV", "pilotV", "calT", "readT", "readD", "dict", "interv",
             "teacherQ"} | {o + "_" + f for o in ("teacher", "readT", "score") for f in FAMS}
STATIC_OPS = {"pack"}
DEV_OPS = {"train", "calT", "selV", "gen", "pilotV"}
RESULT_OPS = {"score", "score_rep", "scoreH", "auditQ", "audit_f", "audit_gen_f"} | {"score_" + f for f in FAMS}
REQUIRES = {
    "teacherQ": ["A1.1"],                       # decision D8; conversion A1.1, A1.5 item 3
    "kl": ["B3"],                               # shared section 5, X1; conversion A1.4 item 3
    "selV": ["V_READY", "F1s"],                 # conversion A1.4; lock F1's selection part
    "pilotV": ["ADMIT_VPILOT"],                 # shared section 3, rule 5
    "readD": ["ADMIT_D"],                       # shared section 3, rule 5
    "readT": ["ADMIT_T"],                       # shared section 3, rule 5
    "calT": ["CALIB_T"],                        # conversion A4.1: the admitted calibration split
    "score": ["RULER_INTEGRITY_CORE"],          # conversion A1.3, core scoring
    "scoreH": ["H_ALLOC"],                      # shared section 3, rule 11
    "auditQ": ["AUDIT_AUTH"],                   # map B10
    "audit_f": ["AUDIT_AUTH_LFM"],              # map B13, item 7
    "audit_gen_f": ["AUDIT_AUTH_LFM"],
}
for f in FAMS:
    REQUIRES["teacher_" + f] = ["A5." + f + ".pin"]
    REQUIRES["readT_" + f] = ["ADMIT_T." + f]
    REQUIRES["score_" + f] = ["FAM_LOCK." + f]
REQUIRE_EXCEPT = {("score", "A1.3parent")}      # the parent's own scoring establishes core integrity
VERSION_CHAINS = {("RECIPE_SEL", "A4.7")}       # A4.7's candidate is a new recipe version through A4.5

N = {}
OPS = {}


def node(i, what, deps=(), kind="task", ops=(), producers=None):
    assert i not in N, ("duplicate", i)
    N[i] = {"what": what, "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps]}
    if producers:
        N[i]["producers"] = list(producers)
    OPS[i] = set(ops)


def run(i, what, deps, ops):
    node(i, what, deps, ops=ops)


def inp(i, what, deps, producers):
    node(i, what, deps, kind="input", producers=producers)


def claim(i, what, deps):
    node(i, what, deps, kind="trophy")


def pred(i, what, deps):
    node(i, what, deps, kind="predicate")


# ---------------------------------------------------------------- decisions, approvals, authorizations
for d in ["D%d" % k for k in range(1, 16)]:
    node(d, "decision " + d, kind="decision")
node("AUDIT_AUTH", "Track B's audit context may read the Qwen parent's and each scored file's archived generations",
     kind="decision")
node("AUDIT_AUTH_LFM", "audit context may receive each LFM parent's sealed generations; approved with B13's campaign",
     kind="decision")
node("EVALUATOR", "isolated evaluator installed, boundary tested with planted forbidden records", [("D13", P), ("A1.3build", P)])
RA = ["RA_ref", "RA_data", "RA_pilot", "RA_diag", "RA_recovery", "RA_race", "RA_eval", "RA_map", "RA_transfer", "RA_repl"]
for c in RA:
    node(c, "run authorization template " + c, [("D1", P), ("D2", P)], kind="authorization")

# ---------------------------------------------------------------- bytes, protected items, screening
node("B1", "byte inventory, hand-off X0 (static)")
claim("MAP-M0", "byte inventory complete", [("B1", P)])
node("RULER_ITEMS", "ruler item manifest: pinned revisions, splits, item IDs and counts (static, steward)", [("D4", P)])
node("EXCLUSION_LOCK", "steward pins the protected reference, detectors and controls (static)", [("RULER_ITEMS", P)])
node("H_ALLOC", "H steward allocates an independently authored panel per claim and family (static)",
     [("EXCLUSION_LOCK", P)])
node("SCREEN.static", "file-only screening subjob under the exclusion lock (static)", [("EXCLUSION_LOCK", P)])
run("SCREEN", "model-assisted screening subjob, steward enclave", [("EXCLUSION_LOCK", P), ("RA_data", P)], {"embed"})
run("B2.screen", "model-assisted screen of D's strata", [("B1", P), ("EXCLUSION_LOCK", P), ("RA_data", P)], {"embed"})
inp("ADMIT_D", "admitted-corpus certificate for D", [("EXCLUSION_LOCK", P), ("B1", P)], ["B2.screen", "SCREEN.static"])
node("B2", "map corpus D: admitted, split and hashed (static)", [("B1", P), ("ADMIT_D", P)])

# ---------------------------------------------------------------- parent, parity, floor
run("B3.parity", "exact rebuild, parity on fixtures for every candidate graph D8 needs; no D", [("B1", P), ("RA_ref", P)],
    {"fwd"})
run("A1.1", "effective parent certificate: parity evidence and D8's disposition", [("B1", P), ("B3.parity", P),
    ("D8", C), ("RA_ref", P)], {"fwd"})
run("B3", "the floor on D's development split, bound to the effective parent; X1 complete",
    [("B3.parity", P), ("A1.1", P), ("B2", P), ("RA_ref", P)], {"fwd", "readD", "teacherQ"})
claim("MAP-M1", "exact rebuild and floor", [("B3", P)])

# ---------------------------------------------------------------- codec and imports
node("A1.2build", "generic strict codec and synthetic fixtures (static)")
for rel in ("prism", "boole", "tern"):
    node("A1.2import." + rel, "verified import of the staged " + rel + " file, independent decoder (static)",
         [("A1.2build", P)])
node("A1.2layout", "T1b on X0's actual layouts (static)", [("A1.2build", P), ("B1", P)])
node("RTN", "strict round-to-nearest file of the effective parent (static)", [("A1.2layout", P), ("A1.1", P)],
     ops={"pack"})
run("A1.2c", "a concrete strict file in an unmodified upstream runtime", [("A1.2layout", P), ("RTN", P), ("RA_ref", P)],
    {"fwd"})
claim("T1", "T1a, T1b and T1c", [("A1.2import.prism", P), ("A1.2layout", P), ("A1.2c", P)])
node("A2.1cfg", "S2 coordinate and configuration check of PrismML's file (static)", [("B1", P), ("A1.2import.prism", P)])
run("A2.3pre", "PrismML runtime preflight on admitted non-R fixtures", [("A2.1cfg", P), ("A1.1", P), ("RA_ref", P)],
    {"fwd", "teacherQ"})
run("A2.3pre.boole", "Boole runtime preflight on admitted non-R fixtures",
    [("A1.2import.boole", P), ("A1.1", P), ("RA_ref", P)], {"fwd", "teacherQ"})

# ---------------------------------------------------------------- ruler
node("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures (synthetic only)", [("D4", P)])
node("F0", "lock F0, core: effective parent, strict codec, ruler, margins, anchor generators (static)",
     [("A1.1", P), ("A1.2layout", P), ("A1.3build", P), ("RULER_ITEMS", P), ("D3", P), ("D4", P), ("D5", P), ("D15", P)])
node("F0rel.prism", "lock F0rel for PrismML's file (static)",
     [("F0", P), ("A1.2import.prism", P), ("A2.1cfg", P), ("A2.3pre", P)])
node("F0rel.boole", "lock F0rel for Boole's file (static)", [("F0", P), ("A1.2import.boole", P), ("A2.3pre.boole", P)])
run("A1.3parent", "score the pinned parent twice under the repeatability contract",
    [("F0", P), ("EVALUATOR", P), ("RA_eval", P)], {"score"})
pred("RULER_INTEGRITY_CORE", "ten-task coverage, scorer fixtures, parity and stored-form checks on the parent",
     [("A1.3parent", D)])
for rel in ("prism", "boole"):
    run("A1.3rel." + rel, "score the released " + rel + " file under the core ruler",
        [("F0rel." + rel, P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("RA_eval", P)], {"score"})
run("A1.3tern", "C55 variance diagnostic: score the ternary release, restricted, chooses nothing",
    [("A1.2import.tern", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("RA_eval", P)], {"score"})
pred("RULER_INTEGRITY", "the core plus both comparators' scored evidence",
     [("RULER_INTEGRITY_CORE", P), ("A1.3rel.prism", D), ("A1.3rel.boole", D)])
claim("T0", "integrity with all named baselines; historical comparisons as D9 rules", [("RULER_INTEGRITY", P), ("D9", P)])

# ---------------------------------------------------------------- data T, V
node("F1p", "lock F1, pilot part (static)", [("D2", P), ("D3", P)])
inp("ADMIT_PROMPTS", "admitted prompt manifest for one source or generator family", [("EXCLUSION_LOCK", P)],
    ["SCREEN", "SCREEN.static"])
inp("CALIB_T", "admitted raw calibration split of T", [("EXCLUSION_LOCK", P)], ["SCREEN", "SCREEN.static"])
run("A1.5gen", "teacher generation from admitted prompts", [("A1.1", P), ("ADMIT_PROMPTS", P), ("RA_data", P)],
    {"gen", "teacherQ"})
run("A1.5desc", "screen of each generated batch", [("A1.5gen", D), ("EXCLUSION_LOCK", P), ("RA_data", P)], {"embed"})
inp("ADMIT_T", "admitted T for a split and purpose: raw text or a screened generated batch with its cache",
    [("EXCLUSION_LOCK", P)], ["A1.5desc", "SCREEN", "SCREEN.static"])
run("A1.5", "training text ready: loss and gradient verification on admitted targets",
    [("ADMIT_T", P), ("A1.1", P), ("F1p", P), ("RA_pilot", P)], {"train", "readT", "teacherQ"})
node("A1.4write", "V_pilot and the candidate reserve sources written independently (static)")
inp("ADMIT_VPILOT", "admitted V_pilot", [("EXCLUSION_LOCK", P), ("A1.4write", P)], ["SCREEN", "SCREEN.static"])
inp("PILOT_PAIR", "a fixed pilot pair bound to the effective parent", [("A1.1", P)], ["RTN", "A1.2import.prism"])
run("A1.4", "reserve pilot: discordance and screen behaviour on V_pilot",
    [("F1p", P), ("A1.1", P), ("B3", P), ("ADMIT_VPILOT", P), ("PILOT_PAIR", P), ("ADMIT_D", P), ("RA_pilot", P)],
    {"fwd", "kl", "pilotV", "readD", "teacherQ"})
node("A1.4draw", "V_select and V_audit design frozen from the pilot, panels drawn (static)", [("A1.4", P)])
inp("ADMIT_VFINAL", "admitted V_select and V_audit hashes", [("EXCLUSION_LOCK", P), ("A1.4draw", P)],
    ["SCREEN", "SCREEN.static"])
node("V_READY", "V_select and V_audit admitted and allocated (static)", [("A1.4draw", P), ("ADMIT_VFINAL", P)])
node("F1s", "lock F1, selection part (static)", [("V_READY", P), ("F1p", P)])
run("A1.7", "training memory and throughput on the effective parent", [("F1p", P), ("A1.1", P), ("RA_pilot", P)],
    {"train", "teacherQ"})

# ---------------------------------------------------------------- diagnostics
node("A2.1", "S2 forensics on PrismML's file (static)", [("A2.1cfg", P)])
node("A2.2", "S3 grouping check (static)", [("A1.2build", P), ("B1", P)])
run("A2.3", "S4 on PrismML's file", [("A2.3pre", P), ("B3", P), ("RA_diag", P)], {"fwd", "kl", "readD", "teacherQ"})
run("A2.3.boole", "S4 on Boole's file", [("A2.3pre.boole", P), ("B3", P), ("RA_diag", P)],
    {"fwd", "kl", "readD", "teacherQ"})
node("A2.4fp.boole", "S5 fingerprint of Boole against the parent (static)", [("A1.2import.boole", P), ("B1", P)])
pred("A2.4core", "S5 required core: both fingerprints in common coordinates", [("A2.1", P), ("A2.4fp.boole", P)])
node("A2.4fp.opt", "S5 optional tiers, each its own adapter (static)", [("B1", P)])
run("A2.4", "Boole tied projection and its loss on V_pilot", [("A1.1", P), ("A1.2import.boole", P), ("F1p", P),
    ("A1.4", P), ("RA_diag", P)], {"fwd", "pilotV", "teacherQ", "pack"})
pred("A2.4adm", "Boole projection admitted (PASS) or NOT_ADMITTED with reason (FAIL)", [("A2.4", D)])
run("A2.4swap", "bidirectional block swaps with matched controls", [("A1.1", P), ("A1.2import.prism", P), ("B3", P),
    ("RA_diag", P)], {"fwd", "readD", "teacherQ"})

# ---------------------------------------------------------------- recovery board
node("L_rec", "recovery pre-data lock (static)", [("A1.2layout", P), ("A1.5", P), ("RA_recovery", P)])
run("A3.1", "scales and gains from PrismML's file, trained on T", [("L_rec", P), ("A1.2import.prism", P),
    ("RA_recovery", P)], {"train", "readT", "teacherQ", "pack"})
run("A3.2", "signs and scales from the A3.1 checkpoint chosen on V",
    [("A3.1", D), ("F1s", P), ("V_READY", P), ("RA_recovery", P)], {"train", "readT", "teacherQ", "selV", "pack"})
run("A3.3early", "on-policy stage from the registered recovery initializer",
    [("L_rec", P), ("A1.2import.prism", P), ("RA_recovery", P)], {"train", "gen", "readT", "teacherQ", "pack"})
run("A3.3late", "on-policy stage from A3.2's named checkpoint", [("A3.2", D), ("F1s", P), ("V_READY", P),
    ("RA_recovery", P)], {"train", "gen", "readT", "teacherQ", "selV", "pack"})
run("A3.4", "A3.1 and A3.2 from the admitted Boole projection", [("A2.4adm", P), ("L_rec", P), ("F1s", P),
    ("V_READY", P), ("RA_recovery", P)], {"train", "readT", "teacherQ", "selV", "pack"})
inp("REC_CAND", "a packed recovery candidate with its training record", [("L_rec", P)],
    ["A3.1", "A3.2", "A3.3early", "A3.3late", "A3.4"])
run("A3.sel", "per-lineage recovery selection on V_select", [("REC_CAND", P), ("F1s", P), ("V_READY", P),
    ("RA_recovery", P)], {"fwd", "selV", "teacherQ"})
inp("REC_SEL", "the selected recovery recipe and checkpoint policy", [("F1s", P)], ["A3.sel"])
run("A3.confirm", "fresh confirmation cohort from the original admitted release or projection",
    [("REC_SEL", P), ("L_rec", P), ("RA_recovery", P)], {"trainF", "readT", "teacherQ", "pack"})
run("A3.score", "sealed scores of the confirmation cohort", [("A3.confirm", P), ("RULER_INTEGRITY_CORE", P),
    ("EVALUATOR", P), ("RA_eval", P), ("D6", P)], {"score"})
run("A3.anchor.boole", "score of the admitted Boole projection, the Boole lineage's anchor",
    [("A2.4adm", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("RA_eval", P)], {"score"})
inp("ANCHOR_SCORE", "the lineage's fixed scored anchor", [("D15", P)], ["A1.3rel.prism", "A3.anchor.boole"])
claim("R-rungs", "R75 to R95 per lineage and version: cohort, anchor and predecessor joined",
      [("A3.score", D), ("ANCHOR_SCORE", P), ("D6", P), ("D15", P)])

# ---------------------------------------------------------------- formula board
run("A4.1", "two canonical unfolded strict floors of the parent", [("F0", P), ("A1.2layout", P), ("B3", P),
    ("CALIB_T", P), ("RA_diag", P)], {"fwd", "calT", "teacherQ", "pack"})
run("T2score", "both canonical floors scored", [("A4.1", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P),
    ("RA_eval", P)], {"score"})
claim("T2", "both floors scored", [("T2score", P)])
run("A4.1Lf", "forward-only bottleneck ladder and repair tickets", [("A4.1", P), ("A1.4", P), ("RA_diag", P)],
    {"fwd", "kl", "pilotV", "readD", "teacherQ"})
run("A4.3", "small-decoder pilots on pinned proxy data", [("RA_pilot", P), ("F1p", P), ("A1.2build", P)], {"train"})
node("A4.4spec", "common baseline specification and optimizer fixture (static)", [("A4.3", D), ("A1.7", P)])
run("A4.4pilot", "common baseline piloted on Qwen development data", [("A4.4spec", P), ("A1.5", P), ("F1p", P),
    ("RA_race", P)], {"train", "readT", "teacherQ", "pack"})
run("A4.1Lr", "retraining ladder with constraints relaxed, strict controls", [("A4.1Lf", D), ("A4.4pilot", P),
    ("RA_race", P)], {"train", "readT", "teacherQ", "pack"})
run("A4.2", "compensating start P1 from the packed floors", [("A4.1", P), ("A4.3", D), ("RA_race", P)],
    {"fwd", "calT", "teacherQ", "pack"})
inp("START_CAND", "an immutable legal start candidate", [("F0", P)], ["RTN", "A4.1", "A4.2"])
run("A4.4arm", "one race arm from one start, one instance per arm", [("START_CAND", P), ("A4.4pilot", P), ("A1.5", P),
    ("RA_race", P)], {"train", "readT", "teacherQ", "pack"})
run("A4.4", "race selection on V_select and the T3 join", [("A4.4arm", D), ("A4.2", D), ("A4.1Lf", D), ("F1s", P),
    ("V_READY", P), ("A1.5", P), ("RA_race", P)], {"fwd", "selV", "teacherQ"})
claim("T3", "the complete design run, winner replayed from V_select records", [("A4.4", P)])
run("A4.startsel", "registered starts compared on V_select", [("A4.1", P), ("A4.2", D), ("F1s", P), ("V_READY", P),
    ("RA_race", P)], {"fwd", "selV", "teacherQ"})
inp("START_SEL", "a V-selected legal start certificate", [("F1s", P)], ["A4.startsel"])
run("A4.6", "map-guided race", [("X4_READY", P), ("START_SEL", P), ("A1.5", P), ("F1s", P), ("V_READY", P),
    ("A4.4pilot", P), ("RA_race", P)], {"train", "readT", "teacherQ", "selV", "pack"})
run("A4.7", "toward 99%: further candidates, each confirmed through A4.5", [("A4.5", RC), ("A1.5", P), ("F1s", P),
    ("V_READY", P), ("RA_race", P)], {"train", "readT", "teacherQ", "selV", "pack"})
inp("RECIPE_SEL", "a selected recipe certificate", [("F1s", P)], ["A4.4", "A4.6", "A4.7"])
run("A4.5", "fresh confirmation cohort of a frozen recipe version", [("RECIPE_SEL", P), ("A1.5", P),
    ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("D6", P), ("RA_race", P), ("RA_eval", P)],
    {"trainF", "readT", "teacherQ", "pack", "score"})
claim("T4", "non-inferior to the released file, with its measured comparator", [("A4.5", D), ("A1.3rel.prism", P)])
claim("F-rungs", "F75 to F95 per version: cohort, the scored canonical floor and predecessor joined",
      [("A4.5", D), ("T2score", P), ("D6", P), ("D15", P)])
node("T6_REG", "dated comparator registry and eligibility rule (static)", [("D3", P)])
run("T6_CMP", "registered Qwen comparators scored", [("T6_REG", P), ("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P),
    ("RA_eval", P)], {"score"})
claim("T6", "Qwen: positive lower bound against its registered comparator", [("A4.5", D), ("T6_CMP", P)])
pred("QUAL", "a preregistered qualifying Qwen recipe", [("A4.5", D), ("D3", P), ("D14", P)])
claim("T8", "99% by the direct contrast, on any A4.5 confirmation", [("A4.5", D)])

# ---------------------------------------------------------------- transfer
run("A5.check350", "LFM2-350M engineering check: format, finite loss, operators, cache",
    [("A1.2build", P), ("RA_transfer", P)], {"fwd", "train"})
for f in FAMS:
    run("A5." + f + ".pin", f + ": pin, effective parent, native template, parity", [("RA_ref", P)], {"fwd"})
    node("FAM_LOCK." + f, f + ": family scoring protocol lock (static)", [("A5." + f + ".pin", P), ("RULER_ITEMS", P),
         ("A1.3build", P), ("D4", P)])
node("F2", "lock F2: first qualifying Qwen recipe and both target specifications (static)",
     [("QUAL", P), ("D3", P)] + [("A5." + f + ".pin", P) for f in FAMS] + [("FAM_LOCK." + f, P) for f in FAMS])
for f in FAMS:
    run("A5." + f + ".data", f + ": target data generation and descendant screen", [("F2", P), ("EXCLUSION_LOCK", P),
        ("RA_data", P)], {"genF", "teacher_" + f, "embed"})
    inp("ADMIT_T." + f, f + ": admitted target training text and cache", [("EXCLUSION_LOCK", P)], ["A5." + f + ".data"])
    run("A5." + f + ".parent", f + ": parent denominator and repeatability", [("F2", P), ("FAM_LOCK." + f, P),
        ("EVALUATOR", P), ("RA_eval", P)], {"score_" + f})
    run("A5." + f + ".conv", f + ": frozen conversion, packed before scoring", [("F2", P), ("A5.check350", P),
        ("ADMIT_T." + f, P), ("RA_transfer", P)], {"trainF", "teacher_" + f, "readT_" + f, "pack"})
    deps = [("A5." + f + ".conv", P), ("A5." + f + ".parent", D), ("FAM_LOCK." + f, P), ("EVALUATOR", P), ("RA_eval", P)]
    if f == "lfm3":
        deps.append(("A5.lfm2.score", RC))
    run("A5." + f + ".score", f + ": primary transfer scored", deps, {"score_" + f})
    run("T6_CMP." + f, f + ": registered comparators scored", [("T6_REG", P), ("FAM_LOCK." + f, P), ("EVALUATOR", P),
        ("RA_eval", P)], {"score_" + f})
claim("T5a", "transfer test on LFM2", [("A5.lfm2.score", D)])
claim("T5b", "transfer test on LFM3", [("A5.lfm3.score", D)])
claim("T6-LFM2", "LFM2: positive lower bound against its registered comparator", [("A5.lfm2.score", D),
      ("T6_CMP.lfm2", P)])
claim("T6-LFM3", "LFM3: positive lower bound against its registered comparator", [("A5.lfm3.score", D),
      ("T6_CMP.lfm3", P)])
inp("REPL_TARGET", "a claimed, locked result to reproduce", [("D7", P)], ["A4.5", "A5.lfm2.score", "A5.lfm3.score"])
run("A6", "exact replay and fresh replication of one claimed result", [("REPL_TARGET", P), ("D7", P), ("RA_repl", P),
    ("RA_eval", P)], {"trainF", "pack", "score_rep"})
claim("T7", "replication of each claimed result, T7a and T7b", [("A6", D)])

# ---------------------------------------------------------------- hold-out H
inp("CLAIM_CAND", "a frozen candidate whose broad or exposed-lineage claim needs H", [("D3", P)],
    ["A4.5", "A3.confirm", "A5.lfm2.conv", "A5.lfm3.conv"])
run("H_CONFIRM", "isolated H confirmation, fixed receipt to development", [("H_ALLOC", P), ("CLAIM_CAND", P),
    ("EVALUATOR", P), ("RA_eval", P)], {"scoreH"})

# ---------------------------------------------------------------- map, Qwen
run("B4p", "first measurement on the parent", [("B3", P), ("RA_map", P)], {"fwd", "readD", "dict", "teacherQ"})
claim("MAP-FIRST", "all 56 sites measured, coverage reported as D10 rules", [("B4p", P), ("D10", P)])
run("B4d", "first damage view on PrismML's file", [("B4p", D), ("A1.2import.prism", P), ("A2.3pre", P), ("RTN", P),
    ("RA_map", P)], {"fwd", "readD", "teacherQ"})
run("B4d.boole", "first damage view on Boole's file", [("B4p", D), ("A1.2import.boole", P), ("A2.3pre.boole", P),
    ("RTN", P), ("RA_map", P)], {"fwd", "readD", "teacherQ"})
pred("S4.prism", "S4 valid evidence for PrismML's file", [("A2.3", D), ("B4d", D)])
pred("S4.boole", "S4 valid evidence for Boole's file", [("A2.3.boole", D), ("B4d.boole", D)])
run("B5native", "exact native ledger", [("B3", P), ("B2", P), ("RA_map", P)], {"fwd", "readD", "teacherQ"})
claim("MAP-M2", "exact native ledger", [("B5native", P)])
run("B5overlay", "semantic overlay", [("B5native", P), ("B4p", D), ("RA_map", P)], {"fwd", "readD", "dict"})
run("B6", "labels", [("B5overlay", P), ("RA_map", P)], {"fwd", "readD"})
run("B7native", "structural wiring", [("B5native", P), ("RA_map", P)], {"fwd", "readD"})
run("B7sem", "semantic wiring on the overlay version", [("B5overlay", P), ("B6", D), ("RA_map", P)], {"fwd", "readD"})
for lk in ("ROLE", "SITE", "PATH"):
    node("D12_" + lk, "D12_" + lk + "_LOCK (static)", [("D12", P), ("B3", P)])
claim("MAP-WIRING", "native wiring and semantic wiring of validated roles", [("B7native", P), ("B7sem", P), ("D12", P)])
run("B8.first", "first-site discovery campaign", [("B6", D), ("B7sem", D), ("RA_map", P)], {"fwd", "readD", "interv"})
run("B8.site", "one site discovery campaign per site", [("B6", D), ("B7sem", D), ("RA_map", P)],
    {"fwd", "readD", "interv"})
run("B8.roletest", "a preregistered confirmatory role test, after its lock", [("D12_ROLE", P), ("B6", D), ("B7sem", D),
    ("RA_map", P)], {"fwd", "readD", "interv"})
inp("ROLE_RESULT", "a valid role-test result", [("D12_ROLE", P)], ["B8.roletest"])
pred("B8.role", "a role passes every applicable check-4 predicate", [("ROLE_RESULT", P), ("D12_ROLE", P)])
run("B8.confirm", "a site's closure confirmed on a fresh panel", [("B8.site", D), ("B8.role", P), ("D12_SITE", P),
    ("RA_map", P)], {"fwd", "readD", "interv"})
claim("MAP-L-sites", "MAP-L{n}-{site}, each its own predicate", [("B8.confirm", P)])
pred("B8.all", "56 distinct, compatible site closure predicates on one version", [("MAP-L-sites", P)])
run("B9", "joint closure and widening on one map version", [("B8.all", P), ("B5native", P), ("D12_SITE", P),
    ("RA_map", P)], {"fwd", "readD", "interv"})
run("B10parent", "every benchmark path of the parent", [("RULER_INTEGRITY_CORE", P), ("AUDIT_AUTH", P),
    ("B8.role", P), ("D12_PATH", P), ("RA_map", P)], {"auditQ", "fwd", "interv"})
claim("MAP-M4", "every benchmark path of the parent", [("B10parent", P)])
inp("X5", "one evaluated Qwen artifact's archived generations, integrity receipt and audit permission",
    [("EVALUATOR", P)], ["T2score", "A3.score", "A3.anchor.boole", "A4.5", "A1.3rel.prism", "A1.3rel.boole",
                         "A1.3tern", "T6_CMP", "A6"])
inp("PARENT_ATLAS", "a validated parent atlas for the file's own family", [("D12", P)],
    ["B8.role", "B13.lfm2.role", "B13.lfm3.role"])
inp("PARENT_PATHS", "the same family's parent paths for the compared items", [("D12", P)],
    ["B10parent", "B13.lfm2.paths", "B13.lfm3.paths"])
run("B10model", "benchmark paths of one evaluated 1-bit file, side by side with its parent's",
    [("X5", P), ("PARENT_ATLAS", P), ("PARENT_PATHS", P), ("AUDIT_AUTH", P), ("RA_map", P)], {"auditQ", "fwd", "interv"})
for f in FAMS:
    inp("X5." + f, f + ": one evaluated artifact's archived generations, integrity receipt and family audit permission",
        [("EVALUATOR", P)], ["A5." + f + ".score", "T6_CMP." + f])
    run("B10model." + f, f + ": benchmark paths of one evaluated 1-bit file, side by side with the family parent's",
        [("X5." + f, P), ("PARENT_ATLAS", P), ("PARENT_PATHS", P), ("AUDIT_AUTH_LFM", P), ("RA_map", P)],
        {"audit_f", "fwd", "interv"})
inp("X2_FILE", "an exact packed 1-bit file with lineage, family and scope", [("A1.2build", P)], [])
run("B11", "full damage gauge, one instance per X2 file", [("X2_FILE", P), ("PARENT_ATLAS", P), ("A1.2build", P),
    ("RA_map", P)], {"fwd", "readD"})
for rel in ("prism", "boole"):
    run("B11." + rel, "full damage gauge on the frozen released " + rel + " file",
        [("B8.role", P), ("A1.2import." + rel, P), ("RA_map", P)], {"fwd", "readD", "teacherQ"})
claim("MAP-GAUGE", "three-view audit of both released files", [("B11.prism", P), ("B11.boole", P)])
claim("MAP-1BIT", "MAP-1BIT-{file}, one predicate per content hash", [("B11", P), ("D11", P)])
claim("MAP-CHILD", "one Qwen-family file's own six-level map, a later predicate", [("B11", P), ("B10model", P)])
for f in FAMS:
    claim("MAP-CHILD." + f, f + ": one file's own six-level map, a later predicate", [("B11", P), ("B10model." + f, P)])
run("B12", "map weights for the race (X4), one certificate per role", [("B8.role", P), ("RA_map", P)], {"fwd", "readD"})
pred("X4_READY", "a delivered X4 certificate", [("B12", P)])

# ---------------------------------------------------------------- map, LFM families
node("B13freeze", "map method and adapter frozen, first version (static)", [("B3", P), ("B4p", D)])
for f in FAMS:
    b = "B13." + f
    run(b + ".struct", f + ": independent pin, rebuild, native ledger and floor", [("B13freeze", P), ("RA_map", P)],
        {"fwd", "readD"})
    for lk in ("rolelock", "sitelock", "pathlock"):
        node(b + "." + lk, f + ": " + lk + " from the family's own pilot (static)", [("D12", P), (b + ".struct", P)])
    run(b + ".disc", f + ": dictionaries, labels and discovery", [(b + ".struct", P), ("RA_map", P)],
        {"fwd", "readD", "dict"})
    run(b + ".roletest", f + ": preregistered role test", [(b + ".disc", D), (b + ".rolelock", P), ("RA_map", P)],
        {"fwd", "readD", "interv"})
    inp("ROLE_RESULT." + f, f + ": a valid role-test result", [(b + ".rolelock", P)], [b + ".roletest"])
    pred(b + ".role", f + ": family role certificate", [("ROLE_RESULT." + f, P), (b + ".rolelock", P)])
    run(b + ".close", f + ": causal closure and widening", [(b + ".disc", D), (b + ".role", P), (b + ".sitelock", P),
        ("RA_map", P)], {"fwd", "readD", "interv"})
    node(b + ".lock", f + ": LFM_AUDIT_LOCK (static)", [(b + ".struct", P), ("RULER_ITEMS", P), ("A1.3build", P),
         ("D4", P)])
    run(b + ".gen", f + ": sealed parent generations, family integrity verified",
        [(b + ".lock", P), ("EVALUATOR", P), ("AUDIT_AUTH_LFM", P), ("RA_eval", P)], {"audit_gen_f"})
    run(b + ".paths", f + ": benchmark paths of the parent", [(b + ".gen", P), (b + ".pathlock", P), (b + ".role", P),
        ("AUDIT_AUTH_LFM", P), ("RA_map", P)], {"audit_f", "fwd", "interv"})
    claim("MAP-" + f.upper(), f + ": the same six-level finish", [(b + ".close", P), (b + ".paths", P)])
claim("MAP-CLOSED", "the finish: all six levels on one map version",
      [("MAP-M0", P), ("MAP-M1", P), ("MAP-M2", P), ("MAP-WIRING", P), ("B8.all", P), ("B9", P), ("MAP-M4", P)])
N["X2_FILE"]["producers"] = sorted(k for k in N if "pack" in OPS[k])


# ================================================================ ancestry
def anc_plain(G, i, seen=None):
    seen = set() if seen is None else seen
    for d in G[i]["deps"]:
        if d["on"] not in seen:
            seen.add(d["on"])
            anc_plain(G, d["on"], seen)
    return seen


def reaches(G, a, b):
    """a rests on b through dependencies or producers."""
    stack, seen = [a], set()
    while stack:
        x = stack.pop()
        for y in [d["on"] for d in G[x]["deps"]] + G[x].get("producers", []):
            if y == b:
                return True
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return False


def guaranteed(G, i, memo, stack=()):
    """What i rests on whichever producer supplies each input. A registered recursive producer is a
    later version whose chain starts at a base producer, so it is left out of the intersection."""
    if i in memo:
        return memo[i]
    assert i not in stack, ("cycle", stack + (i,))
    g = set()
    for d in G[i]["deps"]:
        g |= {d["on"]} | guaranteed(G, d["on"], memo, stack + (i,))
    prods = G[i].get("producers")
    if prods:
        common = None
        for p in prods:
            if reaches(G, p, i):
                continue
            gp = {p} | guaranteed(G, p, memo, stack + (i,))
            common = gp if common is None else common & gp
        g |= common if common is not None else set()
    memo[i] = g
    return g


def possible_info(G, i):
    """Every node whose information can reach i: through dependencies other than receipts, and
    through every alternative producer of an input."""
    seen, stack = set(), [i]
    while stack:
        x = stack.pop()
        nxt = [d["on"] for d in G[x]["deps"] if d["need"] != RC] + G[x].get("producers", [])
        for y in nxt:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def topo(G):
    pending = {k: {d["on"] for d in v["deps"]} for k, v in G.items()}
    order = []
    while pending:
        ready_now = sorted(k for k, v in pending.items() if not v)
        if not ready_now:
            return None
        order += ready_now
        for k in ready_now:
            del pending[k]
        for v in pending.values():
            v.difference_update(ready_now)
    return order


# ================================================================ the checks
ABSENT = [  # independence: a lawful schedule exists without the second node (guaranteed ancestry)
    ("F2", "B8.first"), ("F2", "B12"), ("F2", "B13freeze"), ("F2", "T4"), ("F2", "F-rungs"), ("F2", "T6"),
    ("T2", "T0"), ("A4.5", "T0"), ("F0", "D9"), ("F0", "D6"), ("A4.5", "D12"), ("A4.1", "A1.2c"), ("A4.5", "A1.2c"),
    ("MAP-CLOSED", "A4.5"), ("B10parent", "A4.5"), ("B13freeze", "B9"), ("B13freeze", "B8.first"), ("B12", "B8.all"),
    ("B5native", "B4p"), ("A3.1", "A1.3parent"), ("A3.1", "A2.3"), ("A3.1", "F0"), ("A4.2", "T2score"),
    ("A4.4", "B12"), ("MAP-M4", "B9"), ("MAP-LFM3", "MAP-LFM2"), ("A4.3", "F0"), ("A3.3early", "A3.2"),
    ("A3.1", "A2.4"), ("A3.2", "A2.4"), ("B8.site", "B8.first"), ("B11", "B4d"), ("B12", "B8.first"),
    ("A4.4", "A4.1Lr"), ("A1.2build", "D1"), ("B1", "D1"), ("A1.3build", "D1"), ("MAP-LFM2", "F2"),
    ("MAP-LFM3", "B13.lfm2.close"), ("A4.4", "X4_READY"), ("A4.1", "T2score"), ("B10model", "A4.5"),
    ("A4.5", "A4.4"), ("A4.5", "X4_READY"), ("T8", "A4.7"), ("A4.3", "A1.2import.prism"), ("A4.1", "A1.2import.prism"),
    ("MAP-GAUGE", "B4d"), ("B13.lfm2.gen", "F0"), ("B13.lfm2.paths", "F2"), ("B8.role", "B8.all"),
    ("A3.score", "A3.1"), ("T2score", "A1.2import.prism"), ("A4.5", "A1.2import.prism"),
    ("B10parent", "A1.2import.prism"), ("B11.boole", "A1.2import.prism"), ("A3.4", "A1.2import.prism"),
    ("T2score", "T0"), ("A4.5", "A1.3rel.prism"), ("B2", "B2.screen"), ("A1.1", "B2"), ("A1.1", "A1.3build"),
    ("A1.1", "EXCLUSION_LOCK"), ("EXCLUSION_LOCK", "A1.3build"), ("B3.parity", "B2"), ("A1.3build", "RULER_ITEMS"),
    ("B4d.boole", "A1.2import.prism"), ("B4d.boole", "A1.3build"), ("B4d.boole", "F0"), ("A4.1", "A1.5"),
    ("A1.4", "F0rel.prism"), ("A2.4", "A1.2import.prism"), ("B11", "B8.role"), ("B13.lfm2.paths", "B8.role"),
    ("A5.lfm2.conv", "B13.lfm2.close"), ("A5.lfm3.conv", "A5.lfm2.score"), ("A4.6", "A4.4"), ("R-rungs", "A1.3rel.boole"),
    ("B10model", "B10parent"), ("B10model.lfm2", "AUDIT_AUTH"), ("B10model.lfm3", "B10parent")]
PRESENT = [  # mandatory prerequisites (guaranteed ancestry)
    ("T0", "D9"), ("MAP-FIRST", "D10"), ("MAP-WIRING", "D12"), ("MAP-LFM2", "D12"), ("MAP-1BIT", "D11"),
    ("A3.1", "L_rec"), ("A3.2", "F1s"), ("A4.3", "F1p"), ("A4.1Lr", "A4.4pilot"), ("B4d", "A2.3pre"),
    ("MAP-CLOSED", "MAP-M4"), ("A1.7", "D1"), ("EVALUATOR", "A1.3build"), ("A1.7", "F1p"), ("A4.6", "B12"),
    ("A4.6", "A1.5"), ("A2.2", "B1"), ("B4d", "RTN"), ("A3.3late", "A3.2"), ("A3.4", "A2.4adm"),
    ("MAP-CLOSED", "B8.all"), ("MAP-CLOSED", "MAP-WIRING"), ("MAP-CLOSED", "MAP-M0"), ("MAP-CLOSED", "MAP-M1"),
    ("B9", "B8.all"), ("A1.2c", "D1"), ("A6", "RA_repl"), ("A5.lfm2.conv", "RA_transfer"),
    ("MAP-LFM2", "AUDIT_AUTH_LFM"), ("A1.2c", "RTN"), ("RTN", "A1.1"), ("A4.3", "A1.2build"), ("A1.7", "A1.1"),
    ("B8.role", "D12_ROLE"), ("B10parent", "D12_PATH"), ("MAP-GAUGE", "B11.prism"), ("MAP-GAUGE", "B11.boole"),
    ("A6", "RA_eval"), ("B13.lfm2.paths", "B13.lfm2.lock"), ("T6-LFM2", "T6_REG"), ("A1.5", "ADMIT_T"),
    ("A1.5gen", "ADMIT_PROMPTS"), ("B2", "ADMIT_D"), ("SCREEN", "EXCLUSION_LOCK"), ("B2.screen", "EXCLUSION_LOCK"),
    ("B11.boole", "A1.2import.boole"), ("T4", "A1.3rel.prism"), ("T0", "A1.3rel.boole"),
    ("T2score", "RULER_INTEGRITY_CORE"), ("A3.score", "REC_SEL"), ("A4.5", "RECIPE_SEL"), ("B11", "X2_FILE"),
    ("A1.5", "A1.1"), ("A3.1", "A1.1"), ("A3.3early", "A1.1"), ("A1.1", "B3.parity"), ("EXCLUSION_LOCK", "RULER_ITEMS"),
    ("F0", "RULER_ITEMS"), ("MAP-M1", "B3"), ("A1.4", "B3"), ("D12_ROLE", "B3"), ("A4.6", "START_SEL"),
    ("B10model", "EVALUATOR"), ("B13.lfm2.lock", "RULER_ITEMS"), ("B4d.boole", "A1.2import.boole"),
    ("B3", "A1.1"), ("A1.4", "PILOT_PAIR"), ("F1s", "V_READY"), ("V_READY", "ADMIT_VFINAL"), ("A4.1", "CALIB_T"),
    ("B10parent", "RULER_INTEGRITY_CORE"), ("B4d.boole", "A2.3pre.boole"), ("R-rungs", "ANCHOR_SCORE"),
    ("R-rungs", "A3.score"), ("A3.score", "A3.confirm"), ("F-rungs", "T2score"), ("T6", "T6_CMP"),
    ("A5.lfm2.conv", "A5.check350"), ("A5.lfm2.score", "A5.lfm2.parent"), ("A5.lfm3.score", "FAM_LOCK.lfm3"),
    ("F2", "FAM_LOCK.lfm2"), ("B11", "PARENT_ATLAS"), ("B13.lfm2.paths", "B13.lfm2.role"), ("B8.confirm", "B8.role"),
    ("H_CONFIRM", "H_ALLOC"), ("B10model", "PARENT_PATHS"), ("A2.4core", "A2.4fp.boole"), ("A4.4", "A4.4arm"),
    ("A5.lfm2.conv", "ADMIT_T.lfm2"), ("B10model.lfm2", "AUDIT_AUTH_LFM"), ("B10model", "AUDIT_AUTH")]


def check(G, O, absent=ABSENT, present=PRESENT):
    """All static checks on a graph G with operations O. Returns a list of failures."""
    bad = []
    for k, v in G.items():
        for d in v["deps"]:
            if d["on"] not in G:
                bad.append("unknown dependency %s -> %s" % (k, d["on"]))
            elif d["need"] not in EDGE_TYPES:
                bad.append("unknown edge type %s -> %s: %s" % (k, d["on"], d["need"]))
            elif d["need"] == C and G[d["on"]]["kind"] != "decision":
                bad.append("cond edge not on a decision: %s -> %s" % (k, d["on"]))
            elif G[d["on"]]["kind"] == "authorization" and d["need"] != P:
                bad.append("authorization edge not pass: %s -> %s" % (k, d["on"]))
        for p in v.get("producers", []):
            if p not in G:
                bad.append("unknown producer %s of %s" % (p, k))
    if bad:
        return bad
    if topo(G) is None:
        return ["cycle in dependencies"]
    memo = {}
    for a, b in absent:
        if b in guaranteed(G, a, memo):
            bad.append("must not require: %s -> %s" % (a, b))
    for a, b in present:
        if b not in guaranteed(G, a, memo):
            bad.append("must require: %s -> %s" % (a, b))
    ras = {k for k, v in G.items() if v["kind"] == "authorization"}
    for k in G:
        ops = O.get(k, set())
        unknown = ops - MODEL_OPS - STATIC_OPS
        if unknown:
            bad.append("undeclared operations %s: %s" % (k, sorted(unknown)))
        model = bool(ops & MODEL_OPS)
        direct_ra = {d["on"] for d in G[k]["deps"]} & ras
        if model and not direct_ra:
            bad.append("model task without a direct run authorization: " + k)
        if model and not {"D1", "D2"} <= guaranteed(G, k, memo):
            bad.append("model task without D1 and D2: " + k)
        if not model and direct_ra and G[k]["kind"] == "task" and k != "L_rec":
            bad.append("static task carries a run authorization: " + k)
        g = guaranteed(G, k, memo)
        for op in ops:
            for req in REQUIRES.get(op, []):
                if (op, k) not in REQUIRE_EXCEPT and req not in g:
                    bad.append("%s does %s but does not rest on %s" % (k, op, req))
        if ops & DEV_OPS:
            leak = sorted(x for x in possible_info(G, k) if O.get(x, set()) & RESULT_OPS)
            if leak:
                bad.append("development task %s can receive results from %s" % (k, ", ".join(leak)))
    for k, v in G.items():
        prods = v.get("producers", [])
        if v["kind"] == "input":
            if not prods:
                bad.append("input without producers: " + k)
            if {d["on"] for d in v["deps"]} & set(prods):
                bad.append("input depends on its own producer: " + k)
            rec = [p for p in prods if reaches(G, p, k)]
            for p in rec:
                if (k, p) not in VERSION_CHAINS:
                    bad.append("unregistered recursive producer %s of %s" % (p, k))
            if prods and len(rec) == len(prods):
                bad.append("input with no base producer: " + k)
    packers = {k for k in G if "pack" in O.get(k, set())}
    if set(G["X2_FILE"].get("producers", [])) != packers:
        bad.append("X2_FILE producers differ from the packing tasks: missing %s, extra %s" % (
            sorted(packers - set(G["X2_FILE"]["producers"])), sorted(set(G["X2_FILE"]["producers"]) - packers)))
    return bad


# ================================================================ readiness
def edge_ok(need, s):
    if need == P:
        return s == "PASS"
    if need == C:
        return s in ("PASS", "NOT_APPLICABLE")
    if need in (D, RC):
        return s in TERMINAL
    raise ValueError("unknown dependency type: " + str(need))


def ready(state, i, retries_left=None):
    s = state.get(i)
    if s == "INVALID_TECHNICAL":
        if (retries_left or {}).get(i, 0) <= 0:
            return False
    elif s is not None:
        return False
    return all(edge_ok(d["need"], state.get(d["on"])) for d in N[i]["deps"])


def passed_before(i, extra=None):
    """A hypothetical state with every ancestor PASS. It tests local topology, not real readiness."""
    st = {a: "PASS" for a in anc_plain(N, i)}
    st.update(extra or {})
    return st


# ================================================================ run
problems = check(N, OPS)
for p_ in problems:
    print("FAIL " + p_)
assert not problems, "static checks failed"
Path(__file__).with_name("workflow.json").write_text(json.dumps(
    {k: dict(v, ops=sorted(OPS[k])) for k, v in N.items()}, indent=1) + "\n")
kinds = {}
for v in N.values():
    kinds[v["kind"]] = kinds.get(v["kind"], 0) + 1
model_tasks = [k for k in N if OPS[k] & MODEL_OPS]
print(f"Graph: {len(N)} nodes ({kinds['task']} tasks, {kinds['input']} typed inputs, {kinds['trophy']} trophy predicates, "
      f"{kinds['predicate']} other predicates, {kinds['authorization']} run authorizations), "
      f"{sum(len(v['deps']) for v in N.values())} dependencies, no cycle.")
print(f"Static: {len(ABSENT)} independence checks and {len(PRESENT)} required dependencies (through typed inputs); "
      f"{len(model_tasks)} model tasks with declared operations, each with a direct run authorization, D1 and D2; "
      f"every operation's requirements met; no development task can receive a result; X2_FILE takes every "
      f"packing task.")

MUTATIONS = []


def mutation(name, expect):
    def wrap(fn):
        MUTATIONS.append((name, expect, fn))
        return fn
    return wrap


@mutation("a screen depends on a counted parent score (second reviewer)", "can receive results from A1.3parent")
def _m1(G, O):
    G["SCREEN.static"]["deps"].append({"on": "A1.3parent", "need": D})


@mutation("A4.7 waits for the T4 verdict instead of a receipt (second reviewer)", "development task A4.7 can receive results")
def _m2(G, O):
    G["A4.7"]["deps"].append({"on": "T4", "need": P})


@mutation("a transfer's run authorization accepts a terminal FAIL (second reviewer)", "authorization edge not pass: A5.lfm3.conv")
def _m3(G, O):
    for d in G["A5.lfm3.conv"]["deps"]:
        if d["on"] == "RA_transfer":
            d["need"] = D


@mutation("X2_FILE omits A4.2 (second reviewer)", "missing ['A4.2']")
def _m4(G, O):
    G["X2_FILE"]["producers"].remove("A4.2")


@mutation("A4.7 reads A4.5 as a done edge with its verdict", "development task A4.7 can receive results")
def _m5(G, O):
    for d in G["A4.7"]["deps"]:
        if d["on"] == "A4.5":
            d["need"] = D


@mutation("a new KL-screen task with no floor", "X.kl does kl but does not rest on B3")
def _m6(G, O):
    G["X.kl"] = {"what": "new screen", "kind": "task", "deps": [{"on": "RA_diag", "need": P}]}
    O["X.kl"] = {"fwd", "kl"}


@mutation("training text loses the frozen teacher", "must require: A1.5 -> A1.1")
def _m7(G, O):
    G["A1.5"]["deps"] = [d for d in G["A1.5"]["deps"] if d["on"] != "A1.1"]
    G["A1.5gen"]["deps"] = [d for d in G["A1.5gen"]["deps"] if d["on"] != "A1.1"]


@mutation("an unregistered recursive producer", "unregistered recursive producer A4.6 of START_SEL")
def _m8(G, O):
    G["START_SEL"]["producers"].append("A4.6")


@mutation("a selection task without the selection lock", "A3.sel does selV but does not rest on V_READY")
def _m9(G, O):
    G["A3.sel"]["deps"] = [d for d in G["A3.sel"]["deps"] if d["on"] not in ("F1s", "V_READY")]


@mutation("a development task can see H", "development task A4.4 can receive results")
def _m10(G, O):
    G["A4.4"]["deps"].append({"on": "H_CONFIRM", "need": D})


@mutation("an unknown edge type", "unknown edge type A4.4")
def _m11(G, O):
    G["A4.4"]["deps"][0]["need"] = "maybe"


for name, expect, fn in MUTATIONS:
    G2, O2 = copy.deepcopy(N), copy.deepcopy(OPS)
    fn(G2, O2)
    hit = [c for c in check(G2, O2) if expect in c]
    print(("PASS " if hit else "FAIL ") + "rejects: " + name + ("" if not hit else " (" + hit[0] + ")"))
    assert hit, name

R = []
R.append(("A pass edge rejects NOT_APPLICABLE", not ready(passed_before("A1.2c", {"A1.2layout": "NOT_APPLICABLE"}), "A1.2c")))
R.append(("A rejected decision is no permission: D8 FAIL blocks A1.1", not ready(passed_before("A1.1", {"D8": "FAIL"}), "A1.1")))
R.append(("A done edge rejects NOT_APPLICABLE and bare absence",
          not ready(passed_before("A3.2", {"A3.1": "NOT_APPLICABLE"}), "A3.2")
          and not ready({k: v for k, v in passed_before("A3.2").items() if k != "A3.1"}, "A3.2")))
R.append(("A missing run authorization blocks a model task",
          not ready(passed_before("A1.2c", {"RA_ref": "BLOCKED_OWNER"}), "A1.2c")
          and not ready(passed_before("A1.5gen", {"RA_data": "BLOCKED_OWNER"}), "A1.5gen")))
R.append(("A retry is refused once the retry budget is spent, or when none is registered",
          ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1", {"A3.1": 1})
          and not ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1", {"A3.1": 0})
          and not ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1")))
try:
    edge_ok("maybe", "PASS")
    unknown_rejected = False
except ValueError:
    unknown_rejected = True
R.append(("An unknown edge type is an error, never a pass", unknown_rejected))
R.append(("An unselected recovery candidate is never confirmed or scored",
          not ready(passed_before("A3.confirm", {"REC_SEL": "BLOCKED_DEPENDENCY"}), "A3.confirm")))
R.append(("A role certificate needs an actual role-test result, and the confirmatory test its lock",
          not ready(passed_before("B8.role", {"ROLE_RESULT": "BLOCKED_DEPENDENCY"}), "B8.role")
          and not ready(passed_before("B8.roletest", {"D12_ROLE": "BLOCKED_OWNER"}), "B8.roletest")))
R.append(("The LFM sealed generations wait for the family's audit lock",
          not ready(passed_before("B13.lfm2.gen", {"B13.lfm2.lock": "BLOCKED_DEPENDENCY"}), "B13.lfm2.gen")))
R.append(("A receipt edge accepts a FAIL and passes no verdict", ready(passed_before("A4.7", {"A4.5": "FAIL"}), "A4.7")))
for name, ok in R:
    print(("PASS " if ok else "FAIL ") + name)
assert all(ok for _, ok in R)

S = []
S.append(("Historical band fails, integrity passes: T2 still scored", ready(passed_before("T2score", {"T0": "FAIL"}), "T2score")))
S.append(("Stock runtime cannot load the strict file: floors and confirmation go on",
          ready(passed_before("A4.1", {"A1.2c": "FAIL"}), "A4.1") and ready(passed_before("A4.5", {"A1.2c": "FAIL"}), "A4.5")))
S.append(("No compatible published dictionary: native ledger and overlay still run",
          ready(passed_before("B5native"), "B5native") and ready(passed_before("B5overlay", {"B4p": "FAIL"}), "B5overlay")))
S.append(("No X4 ever arrives: the plain race, confirmation and F2 still run",
          ready(passed_before("A4.4"), "A4.4") and ready(passed_before("A4.5"), "A4.5") and ready(passed_before("F2"), "F2")))
S.append(("T4 fails but the recipe qualifies: F2 runs", ready(passed_before("F2", {"T4": "FAIL"}), "F2")))
S.append(("LFM2 transfer fails: LFM3 is still scored on the same freeze",
          ready(passed_before("A5.lfm3.score", {"A5.lfm2.score": "FAIL"}), "A5.lfm3.score")))
S.append(("One site fails to close: X4, parent paths, other sites and the LFM procedure go on",
          ready(passed_before("B12", {"B8.all": "FAIL"}), "B12") and ready(passed_before("B10parent", {"B8.all": "FAIL"}), "B10parent")
          and ready(passed_before("B8.site", {"B8.first": "FAIL"}), "B8.site") and ready(passed_before("B13freeze"), "B13freeze")))
S.append(("Conversion never qualifies: the parent's paths, MAP-M4 and the LFM maps are not blocked",
          ready(passed_before("B10parent", {"A4.5": "FAIL", "QUAL": "FAIL"}), "B10parent")
          and "A4.5" not in anc_plain(N, "MAP-M4") and "F2" not in anc_plain(N, "MAP-LFM3")))
S.append(("Recovery training starts before any ruler score, F0 or S4",
          ready(passed_before("A3.1"), "A3.1") and not ({"A1.3parent", "F0", "A2.3"} & anc_plain(N, "A3.1"))))
S.append(("Evaluator not approved: no counted score runs, foundation work does",
          not ready(passed_before("A1.3parent", {"EVALUATOR": "BLOCKED_OWNER"}), "A1.3parent")
          and ready({}, "B1") and ready({}, "A1.2build")))
S.append(("A broken predecessor is never done: INVALID_TECHNICAL blocks its consumers and allows a budgeted retry",
          not ready(passed_before("A3.2", {"A3.1": "INVALID_TECHNICAL"}), "A3.2")
          and ready(passed_before("A3.1", {"A3.1": "INVALID_TECHNICAL"}), "A3.1", {"A3.1": 1})))
S.append(("A finished task is not re-run: a scientific FAIL stays on record", not ready({**passed_before("A3.1"), "A3.1": "FAIL"}, "A3.1")))
S.append(("D8 not applicable when the head equals the embedding: A1.1 proceeds",
          ready(passed_before("A1.1", {"D8": "NOT_APPLICABLE"}), "A1.1")))
S.append(("Trophy predicates are separate: a passed task awards nothing by itself",
          all(N[t]["kind"] == "trophy" for t in ("T4", "T6", "F-rungs", "R-rungs", "MAP-M4", "MAP-GAUGE", "MAP-1BIT"))))
S.append(("Boole projection not admitted: recovery from PrismML's file goes on, the Boole branch waits",
          not ready(passed_before("A3.4", {"A2.4adm": "FAIL"}), "A3.4") and ready(passed_before("A3.2", {"A2.4adm": "FAIL"}), "A3.2")))
S.append(("A new 1-bit file is audited without waiting on the released files' first view",
          ready(passed_before("B11", {"B4d": "BLOCKED_DEPENDENCY"}), "B11")))
S.append(("An unrelated file's audit passes: MAP-GAUGE stays open until both released audits pass",
          not ready(passed_before("MAP-GAUGE", {"B11": "PASS", "B11.boole": "FAIL"}), "MAP-GAUGE")))
S.append(("The map-guided race qualifies a recipe when the plain race has no winner",
          ready(passed_before("A4.5", {"A4.4": "FAIL", "RECIPE_SEL": "PASS"}), "A4.5")))
S.append(("A first confirmation at 99% earns T8 with no further campaign",
          ready(passed_before("T8", {"A4.5": "PASS"}), "T8") and "A4.7" not in anc_plain(N, "T8")))
PF = {"A1.2import.prism": "FAIL"}
S.append(("PrismML's import fails, Boole's passes: floors, their scores, confirmation, parent paths, Boole's first view,"
          " audit and projection go on; PrismML recovery, T1, T4 and T0 stay open",
          all(ready(passed_before(k, PF), k) for k in ("A4.1", "T2score", "A4.5", "B10parent", "B11.boole", "B4d.boole", "A2.4"))
          and not ready(passed_before("A3.1", PF), "A3.1") and not ready(passed_before("T1", PF), "T1")
          and not ready(passed_before("F0rel.prism", PF), "F0rel.prism")
          and not ready(passed_before("T4", {"A1.3rel.prism": "BLOCKED_DEPENDENCY"}), "T4")
          and not ready(passed_before("T0", {"RULER_INTEGRITY": "BLOCKED_DEPENDENCY"}), "T0")))
S.append(("The parent's core integrity fails: every counted Qwen score is blocked",
          all(not ready(passed_before(k, {"RULER_INTEGRITY_CORE": "FAIL"}), k)
              for k in ("T2score", "A4.5", "A1.3rel.prism", "A3.score", "B10parent"))))
S.append(("One source is rejected, another admitted: teacher generation goes on; with none admitted it waits",
          ready(passed_before("A1.5gen", {"SCREEN": "FAIL", "ADMIT_PROMPTS": "PASS"}), "A1.5gen")
          and not ready(passed_before("A1.5gen", {"ADMIT_PROMPTS": "BLOCKED_DEPENDENCY"}), "A1.5gen")))
S.append(("A static-only admission path completes D without a model screen",
          ready(passed_before("B2", {"ADMIT_D": "PASS"}), "B2") and "B2.screen" not in anc_plain(N, "B2")))
S.append(("An unpinned reference set blocks every screen; an unscreened batch never enters T",
          not ready(passed_before("SCREEN", {"EXCLUSION_LOCK": "BLOCKED_OWNER"}), "SCREEN")
          and not ready(passed_before("A1.5", {"ADMIT_T": "BLOCKED_DEPENDENCY"}), "A1.5")))
S.append(("LFM2's map stays open: LFM3's map goes on",
          ready(passed_before("B13.lfm3.close", {"B13.lfm2.close": "FAIL"}), "B13.lfm3.close")))
S.append(("An LFM file is audited against its own family atlas, with no Qwen role certificate",
          "B8.role" not in guaranteed(N, "B11", {}) and ready(passed_before("B11", {"B8.role": "BLOCKED_DEPENDENCY"}), "B11")))
S.append(("A recovery rung needs its lineage's scored anchor; the cohort can be scored without it",
          not ready(passed_before("R-rungs", {"ANCHOR_SCORE": "BLOCKED_DEPENDENCY"}), "R-rungs")
          and ready(passed_before("A3.score", {"ANCHOR_SCORE": "BLOCKED_DEPENDENCY"}), "A3.score")))
S.append(("A formula rung needs the scored canonical floor; confirmation does not",
          not ready(passed_before("F-rungs", {"T2score": "FAIL"}), "F-rungs") and ready(passed_before("A4.5", {"T2score": "FAIL"}), "A4.5")))
S.append(("The reserve pilot runs without a released file, and selection waits for admitted V_select",
          ready(passed_before("A1.4", {"A1.2import.prism": "FAIL"}), "A1.4")
          and not ready(passed_before("V_READY", {"ADMIT_VFINAL": "BLOCKED_DEPENDENCY"}), "V_READY")))
S.append(("A failed LFM2-350M engineering check stops both primary conversions, and no score",
          not ready(passed_before("A5.lfm2.conv", {"A5.check350": "FAIL"}), "A5.lfm2.conv")
          and ready(passed_before("A5.lfm2.parent", {"A5.check350": "FAIL"}), "A5.lfm2.parent")))
S.append(("A failed start comparison leaves plain race arms running", ready(passed_before("A4.4arm", {"A4.startsel": "FAIL"}), "A4.4arm")))
for name, ok in S:
    print(("PASS " if ok else "FAIL ") + name)
assert all(ok for _, ok in S)

day0 = sorted(k for k in N if N[k]["kind"] == "task" and ready({}, k))
print("Ready before any decision:", ", ".join(day0))
ruled = {k: "PASS" for k in N if N[k]["kind"] == "decision"}
print("Ready once decisions are ruled, before any run authorization or evaluator:",
      ", ".join(sorted(k for k in N if N[k]["kind"] == "task" and ready(ruled, k))))
print("All checks passed. Static and synthetic only; no model was run.")
