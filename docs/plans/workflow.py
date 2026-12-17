"""The execution graph of both tracks, its static checks and its failure scenarios.

Run with: python3 workflow.py
It writes workflow.json beside itself and prints the check results. Standard library only.

This file is an executable specification of the plan's contracts, not the production gate. The
gate binds every state to exact instance evidence (hashes, versions, scopes, families, lineages,
authorizations) and must pass its own negative tests before any model job (shared-rules.md,
sections 2C and 2E). Nothing here proves operating-system isolation.

Three relations are kept apart, as the second reviewer's audit of 74d9b2c required:

1. Scheduling. Each dependency has a type:
     pass     the predecessor is PASS: an approval, lock, admission, integrity result, certificate
     cond     a registered conditional decision (CONDITIONAL): PASS, or NOT_APPLICABLE on its condition
     done     a valid terminal scientific outcome (PASS, FAIL or INCONCLUSIVE); allowed only onto a node
              registered in DONE_OK, whose negative outcome is legitimate evidence for the consumer
     receipt  a fixed-schema completion receipt; allowed only onto a registered receipt endpoint
     disp     used only by a receipt endpoint on its source: terminal, or a registered technical
              disposition when a valid outcome cannot be obtained
   Any other type is an error. An edge to a run authorization is always "pass".
2. Capability and evidence. Required prerequisites are checked on capability ancestry: chains of
   pass and cond edges, and for a typed input the intersection over its legal producers. A done
   edge never carries a capability. Each executable node's operations (OPS) name what they must
   rest on (REQUIRES). Typed inputs accept only producers whose registered outputs (PRODUCES) match
   the input's kind (INPUT_KIND), every producer of that kind must be listed, and duplicates are
   rejected. Each model task's direct run authorizations must equal its registered campaign
   (CAMPAIGN). Map operations rest on the node's own family floor (FLOOR; Qwen's is B3, a family's
   or a child's is its own structure certificate). These registries are separate tables, so
   deleting a declaration and its join together is still caught.
3. Information flow. Every node has a role (ROLE). Development and steward nodes may not receive,
   through any dependency or any alternative producer, information from evaluator, auditor, H or
   adjudicator nodes, except through a registered declassifier (DECLASSIFY) that emits a fixed
   schema named by its source clause. The noninterference test flips each restricted outcome and
   checks that no development node's lawful schedule changes except through a declassifier.

Readiness is tested on lawful schedules (simulate), not by marking ancestors PASS: every decision,
authorization and admission is PASS unless a scenario forces otherwise, inputs pass only when a
legal producer passed, and outcomes propagate forward. The checks are tested by deliberately
broken graphs, each of which must be rejected for its named reason (MUTATIONS).

PLAN_CLOSED is the planning-closure predicate: both reviewers report no defect on the same commit
and the owner acknowledges it. Every task rests on it; no readiness printed here authorizes work.
"""
import copy
import json
from pathlib import Path

P, C, D, RC, DISP = "pass", "cond", "done", "receipt", "disp"
EDGE_TYPES = {P, C, D, RC, DISP}
TERMINAL = {"PASS", "FAIL", "INCONCLUSIVE"}
TECH = "TECHNICAL_DISPOSITION"
FAMS = ("lfm2", "lfm3")
CONDITIONAL = {"D8"}                       # shared D8: NOT_APPLICABLE when the stored head equals the embedding

FAM_OPS = {o + "_" + f for o in ("teacher", "readT", "score", "calT", "readD") for f in FAMS}
MODEL_OPS = {"fwd", "train", "trainF", "trainE", "trainP", "gen", "genF", "embed", "score", "scoreH", "audit_gen_f",
             "audit_f", "auditQ", "kl", "selV", "auditV", "pilotV", "calT", "readT", "readD", "dict", "label", "interv",
             "teacherQ"} | FAM_OPS
STATIC_OPS = {"pack"}
REQUIRES = {
    "teacherQ": ["A1.1"],                       # D8; conversion A1.1
    "kl": ["B3"],                               # shared section 5, X1
    "selV": ["V_READY", "F1s"],                 # conversion A1.4; lock F1's selection part
    "auditV": ["V_READY", "F1s"],               # conversion A4.4: V_audit, read once
    "pilotV": ["ADMIT_VPILOT"],                 # shared section 3, rule 5
    "readD": ["ADMIT_D"],                       # shared section 3, rule 5
    "readT": ["ADMIT_T"],                       # shared section 3, rule 5
    "calT": ["CALIB_T"],                        # conversion A4.1
    "train": ["F1p"],                           # every data-dependent training follows lock F1's pilot part
    "trainF": ["F1p"],
    "trainE": ["F2", "ADMIT_ENG"],              # conversion A5 item 3: the frozen implementation's check
    "trainP": ["PROXY_ADMIT"],                  # conversion A4.3: the pinned proxy model and data
    "gen": ["ADMIT_PROMPTS"],                   # shared section 3, rule 5: prompts admitted before generation
    "genF": ["F2"],
    "embed": ["STEWARD_READY", "EXCLUSION_LOCK"],
    "score": ["RULER_INTEGRITY_CORE", "EVALUATOR"],
    "scoreH": ["H_ADMIT", "H_CLAIM", "EVALUATOR"],
    "auditQ": ["AUDIT_AUTH", "AUDITOR_READY"],
    "audit_f": ["AUDIT_AUTH_LFM", "AUDITOR_READY"],
    "audit_gen_f": ["AUDIT_AUTH_LFM", "EVALUATOR"],
    "dict": ["FLOOR"],                          # the node's own family floor (FLOOR registry; Qwen's is B3)
    "label": ["FLOOR"],
    "interv": ["FLOOR"],
}
FLOOR = {}
for f in FAMS:
    REQUIRES["teacher_" + f] = ["A5." + f + ".pin"]
    REQUIRES["readT_" + f] = ["ADMIT_T." + f]
    REQUIRES["score_" + f] = ["FAM_LOCK." + f, "EVALUATOR"]
    REQUIRES["calT_" + f] = ["CALIB_T." + f]
    REQUIRES["readD_" + f] = ["ADMIT_D." + f]
REQUIRE_EXCEPT = {   # (operation, node, requirement): each with its source clause
    ("score", "A1.3parent", "RULER_INTEGRITY_CORE"),   # the parent's own scoring establishes core integrity (A1.3)
}
SC = [("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P)]   # every counted Qwen score

N, OPS, ROLE, CAMPAIGN, PRODUCES = {}, {}, {}, {}, {}


def node(i, what, deps=(), kind="task", ops=(), role="dev", ra=(), produces=(), producers=None):
    assert i not in N, ("duplicate", i)
    N[i] = {"what": what, "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps]}
    if producers is not None:
        N[i]["producers"] = list(producers)
    OPS[i] = set(ops)
    ROLE[i] = role
    if ra:
        CAMPAIGN[i] = set(ra)
    if produces:
        PRODUCES[i] = set(produces)


def run(i, what, deps, ops, ra, role="dev", produces=()):
    node(i, what, list(deps) + [(r, P) for r in ra], ops=ops, role=role, ra=ra, produces=produces)


def static(i, what, deps=(), role="dev", produces=(), ops=()):
    node(i, what, deps, role=role, produces=produces, ops=ops)


def inp(i, what, deps, producers, role="dev"):
    node(i, what, deps, kind="input", producers=producers, role=role)


def claim(i, what, deps, role="adjudicator", produces=()):
    node(i, what, deps, kind="trophy", role=role, produces=produces)


def pred(i, what, deps, role="dev", produces=()):
    node(i, what, deps, kind="predicate", role=role, produces=produces)


def receipt(i, what, source):
    node(i, what, [(source, DISP)], kind="receipt", role="declass")


# ================================================================ decisions, closure, boundaries
node("PLAN_CLOSED", "planning closed: both reviewers report no defect on one commit; the owner acknowledges",
     kind="decision")
for d in ["D%d" % k for k in range(1, 16)]:
    node(d, "decision " + d, kind="decision")
node("AUDIT_AUTH", "the Qwen benchmark-path audit context is approved", kind="decision")
node("AUDIT_AUTH_LFM", "the LFM family audit campaign is approved (D14's only early exception)", kind="decision")
static("STEWARD_READY", "restricted steward environment, its boundary tested with synthetic access tests",
       [("D13", P)], role="steward")
static("EVALUATOR", "isolated evaluator installed, boundary tested with planted forbidden records",
       [("D13", P), ("A1.3build", P)])
static("AUDITOR_READY", "path-audit context installed, boundary tested", [("D13", P)])
RA = ["RA_ref", "RA_data", "RA_pilot", "RA_diag", "RA_recovery", "RA_race", "RA_eval", "RA_map", "RA_transfer",
      "RA_repl"]
for c in RA:
    node(c, "run authorization template " + c, [("D1", P), ("D2", P)], kind="authorization")

# ================================================================ bytes, protected items, screening
static("B1", "byte inventory, hand-off X0")
claim("MAP-M0", "byte inventory complete", [("B1", P)], role="dev")
static("RULER_ITEMS", "protected item manifest, produced in the steward environment; development sees an opaque ID",
       [("D4", P), ("STEWARD_READY", P)], role="steward")
static("EXCLUSION_LOCK", "steward pins the protected reference, detectors and controls", [("RULER_ITEMS", P)],
       role="steward")
static("SCREEN.static", "file-only screening subjob", [("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward",
       produces={"admission"})
run("SCREEN", "model-assisted screening subjob, steward enclave", [("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], {"embed"}, ["RA_data"],
    role="steward", produces={"admission"})
run("B2.screen", "model-assisted screen of D's strata", [("B1", P), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], {"embed"}, ["RA_data"],
    role="steward", produces={"admission"})
for name, what, prods in [
        ("ADMIT_D", "admitted Qwen map corpus D", ["B2.screen", "SCREEN.static"]),
        ("ADMIT_PROMPTS", "admitted prompt manifest", ["SCREEN", "SCREEN.static"]),
        ("CALIB_T", "admitted calibration split of T", ["SCREEN", "SCREEN.static"]),
        ("ADMIT_ENG", "admitted engineering fixture manifest for the LFM2-350M check", ["SCREEN.static"]),
        ("PROXY_ADMIT", "pinned proxy model and admitted proxy data for A4.3", ["SCREEN.static"])]:
    inp(name, what, [("EXCLUSION_LOCK", P)], prods, role="steward")
for f in FAMS:
    inp("ADMIT_D." + f, f + ": admitted family map corpus", [("EXCLUSION_LOCK", P)], ["SCREEN", "SCREEN.static"],
        role="steward")
    inp("ADMIT_PROMPTS." + f, f + ": admitted target prompts", [("EXCLUSION_LOCK", P)], ["SCREEN", "SCREEN.static"],
        role="steward")
    inp("CALIB_T." + f, f + ": admitted calibration split", [("EXCLUSION_LOCK", P)], ["SCREEN", "SCREEN.static"],
        role="steward")
static("B2", "map corpus D split and hashed", [("B1", P), ("ADMIT_D", P)])

# ================================================================ parent, parity, floor
run("B3.parity", "exact rebuild, parity per candidate graph D8 needs; no D", [("B1", P)], {"fwd"}, ["RA_ref"])
run("A1.1", "effective parent certificate", [("B1", P), ("B3.parity", P), ("D8", C)], {"fwd"}, ["RA_ref"])
run("B3", "the floor on D, bound to the effective parent", [("B3.parity", P), ("A1.1", P), ("B2", P)],
    {"fwd", "readD", "teacherQ"}, ["RA_ref"])
claim("MAP-M1", "exact rebuild and floor", [("B3", P)], role="dev")

# ================================================================ codec and imports
static("A1.2build", "generic strict codec and synthetic fixtures")
static("A1.2import.prism", "verified import of PrismML's file, independent decoder", [("A1.2build", P)],
       produces={"legal_fixed_file"})
static("A1.2import.boole", "verified import of Boole's file", [("A1.2build", P)])
static("A1.2import.tern", "verified import of the ternary release (C55 diagnostic)", [("A1.2build", P)])
static("A1.2layout", "T1b on X0's actual layouts", [("A1.2build", P), ("B1", P)])
static("RTN", "strict round-to-nearest file of the effective parent", [("A1.2layout", P), ("A1.1", P)], ops={"pack"},
       produces={"strict_file", "legal_fixed_file", "start_candidate"})
run("A1.2c", "a concrete strict file generates in an unmodified upstream runtime", [("A1.2layout", P), ("RTN", P)],
    {"fwd"}, ["RA_ref"])
claim("T1", "T1a, T1b and T1c", [("A1.2import.prism", P), ("A1.2layout", P), ("A1.2c", P)], role="dev")
for rel in ("prism", "boole"):
    static("A2.1cfg." + rel, rel + ": coordinate and configuration check per package", [("B1", P), ("A1.2import." + rel, P)])
run("A2.3pre", "PrismML runtime preflight on admitted non-R fixtures", [("A2.1cfg.prism", P), ("A1.1", P)],
    {"fwd", "teacherQ"}, ["RA_ref"])
run("A2.3pre.boole", "Boole runtime preflight on admitted non-R fixtures", [("A2.1cfg.boole", P), ("A1.1", P)],
    {"fwd", "teacherQ"}, ["RA_ref"])

# ================================================================ ruler
static("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures (synthetic only)", [("D4", P)])
static("F0", "lock F0, core: effective parent, codec, ruler, margins, anchor generators",
       [("A1.1", P), ("A1.2layout", P), ("A1.3build", P), ("RULER_ITEMS", P), ("D3", P), ("D4", P), ("D5", P),
        ("D15", P)])
for rel in ("prism", "boole"):
    pre = "A2.3pre" if rel == "prism" else "A2.3pre.boole"
    static("F0rel." + rel, "lock F0rel for " + rel, [("F0", P), ("A1.2import." + rel, P), ("A2.1cfg." + rel, P),
                                                     (pre, P)])
run("A1.3parent", "score the pinned parent twice", [("F0", P), ("EVALUATOR", P)], {"score"}, ["RA_eval"], role="evaluator")
pred("RULER_INTEGRITY_CORE", "ten-task coverage, fixtures, parity and stored-form checks on the parent",
     [("A1.3parent", D)], role="evaluator")
run("A1.3rel.prism", "score PrismML's released file", [("F0rel.prism", P)] + SC, {"score"}, ["RA_eval"], role="evaluator",
    produces={"anchor_rec", "pred_rec", "binary_archive", "comparator_score"})
run("A1.3rel.boole", "score Boole's original file, a baseline, never a projected anchor", [("F0rel.boole", P)] + SC,
    {"score"}, ["RA_eval"], role="evaluator", produces={"binary_archive", "comparator_score"})
run("A1.3tern", "C55 diagnostic: score the ternary release; chooses nothing", [("A1.2import.tern", P)] + SC, {"score"},
    ["RA_eval"], role="evaluator")
pred("RULER_INTEGRITY", "the core plus both comparators' evidence",
     [("RULER_INTEGRITY_CORE", P), ("A1.3rel.prism", D), ("A1.3rel.boole", D)], role="evaluator")
claim("T0", "integrity with all named baselines", [("RULER_INTEGRITY", P), ("D9", P)])

# ================================================================ data T, V
static("F1p", "lock F1, pilot part", [("D2", P), ("D3", P)])
run("A1.5gen", "teacher generation from admitted prompts", [("A1.1", P), ("F1p", P), ("ADMIT_PROMPTS", P)], {"gen", "teacherQ"}, ["RA_data"],
    produces={"generated_batch"})
run("A1.5desc", "screen of each generated batch", [("A1.5gen", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], {"embed"}, ["RA_data"], role="steward",
    produces={"admission_t"})
inp("ADMIT_T", "admitted T for a split and purpose, with target certificates", [("EXCLUSION_LOCK", P)],
    ["A1.5desc", "SCREEN", "SCREEN.static"], role="steward")
PRODUCES["SCREEN"].add("admission_t")
PRODUCES["SCREEN.static"].add("admission_t")
run("A1.5", "training text ready: loss and gradient verification", [("ADMIT_T", P), ("A1.1", P), ("F1p", P)],
    {"train", "readT", "teacherQ"}, ["RA_pilot"])
static("A1.4write", "V_pilot and candidate reserve sources written independently")
inp("ADMIT_VPILOT", "admitted V_pilot", [("EXCLUSION_LOCK", P), ("A1.4write", P)], ["SCREEN", "SCREEN.static"],
    role="steward")
inp("PILOT_PAIR", "a fixed legal comparator bound to the effective parent", [("A1.1", P)],
    ["RTN", "A1.2import.prism", "A4.1"])
run("A1.4", "reserve pilot", [("F1p", P), ("A1.1", P), ("B3", P), ("ADMIT_VPILOT", P), ("PILOT_PAIR", P),
                              ("ADMIT_D", P)], {"fwd", "kl", "pilotV", "readD", "teacherQ"}, ["RA_pilot"])
static("A1.4draw", "V_select and V_audit design frozen from the pilot, panels drawn", [("A1.4", P)])
inp("ADMIT_VFINAL", "admitted V_select and V_audit", [("EXCLUSION_LOCK", P), ("A1.4draw", P)],
    ["SCREEN", "SCREEN.static"], role="steward")
static("V_READY", "V_select and V_audit admitted and allocated", [("A1.4draw", P), ("ADMIT_VFINAL", P)])
static("F1s", "lock F1, selection part", [("V_READY", P), ("F1p", P)])
run("A1.7", "training memory and throughput", [("F1p", P), ("A1.1", P), ("ADMIT_T", P)],
    {"train", "readT", "teacherQ"}, ["RA_pilot"])

# ================================================================ diagnostics
static("A2.1", "S2 forensics on PrismML's packages", [("A2.1cfg.prism", P)])
static("A2.2", "S3 grouping check", [("A1.2build", P), ("B1", P)])
run("A2.3", "S4 on PrismML's file", [("A2.3pre", P), ("B3", P), ("ADMIT_D", P)], {"fwd", "kl", "readD", "teacherQ"},
    ["RA_diag"])
run("A2.3.boole", "S4 on Boole's file", [("A2.3pre.boole", P), ("B3", P), ("ADMIT_D", P)],
    {"fwd", "kl", "readD", "teacherQ"}, ["RA_diag"])
static("A2.4fp.boole", "S5 fingerprint of Boole against the parent", [("A2.1cfg.boole", P), ("B1", P)])
pred("A2.4core", "S5 core: both fingerprints in common coordinates", [("A2.1", P), ("A2.4fp.boole", P)])
static("A2.4fp.opt", "S5 optional tiers, each its own adapter", [("B1", P)])
run("A2.4", "Boole tied projection and its loss on V_pilot", [("A1.1", P), ("A2.1cfg.boole", P), ("F1p", P),
    ("A1.4", P), ("ADMIT_VPILOT", P)], {"fwd", "pilotV", "teacherQ", "pack"}, ["RA_diag"],
    produces={"strict_file"})
pred("A2.4adm", "Boole projection admitted, or NOT_ADMITTED with reason", [("A2.4", D)])
run("A2.4swap", "bidirectional block swaps with matched controls", [("A1.1", P), ("A2.1cfg.prism", P), ("B3", P),
    ("ADMIT_D", P)], {"fwd", "readD", "teacherQ"}, ["RA_diag"])

# ================================================================ recovery board
static("L_rec", "recovery pre-data lock", [("A1.2layout", P), ("A1.5", P), ("F1p", P)])
REC = {"strict_file", "rec_candidate"}
run("A3.1", "stage 1 from PrismML's file, trained on T", [("L_rec", P), ("A2.1cfg.prism", P)],
    {"train", "readT", "teacherQ", "pack"}, ["RA_recovery"], produces=REC)
run("A3.3early", "on-policy stage from the registered initializer", [("L_rec", P), ("A2.1cfg.prism", P),
    ("ADMIT_PROMPTS", P)], {"train", "gen", "readT", "teacherQ", "pack"}, ["RA_recovery"], produces=REC)
run("A3.4", "stage 1 from the admitted Boole projection", [("A2.4adm", P), ("L_rec", P)],
    {"train", "readT", "teacherQ", "pack"}, ["RA_recovery"], produces=REC)
inp("REC_CAND", "a packed recovery candidate with its training record", [("L_rec", P)],
    ["A3.1", "A3.3early", "A3.4", "A3.2", "A3.3late", "A3.4b"])
run("A3.ckptsel", "intermediate checkpoint selection on V_select", [("REC_CAND", P), ("F1s", P), ("V_READY", P)],
    {"fwd", "selV", "teacherQ"}, ["RA_recovery"], produces={"rec_checkpoint"})
inp("REC_CKPT", "a V-selected intermediate checkpoint certificate", [("F1s", P)], ["A3.ckptsel"])
run("A3.2", "stage 2 from a selected checkpoint", [("REC_CKPT", P), ("L_rec", P)], {"train", "readT", "teacherQ", "pack"},
    ["RA_recovery"], produces=REC)
run("A3.3late", "on-policy stage from a selected checkpoint", [("REC_CKPT", P), ("L_rec", P), ("ADMIT_PROMPTS", P)],
    {"train", "gen", "readT", "teacherQ", "pack"}, ["RA_recovery"], produces=REC)
run("A3.4b", "Boole lineage stage 2 from a selected checkpoint", [("REC_CKPT", P), ("A2.4adm", P), ("L_rec", P)],
    {"train", "readT", "teacherQ", "pack"}, ["RA_recovery"], produces=REC)
run("A3.sel", "final per-lineage recovery selection on V_select", [("REC_CAND", P), ("F1s", P), ("V_READY", P)],
    {"fwd", "selV", "teacherQ"}, ["RA_recovery"], produces={"rec_selection"})
inp("REC_SEL", "the selected recovery recipe and checkpoint policy", [("F1s", P)], ["A3.sel"])
run("A3.confirm", "fresh confirmation cohort from the original release or projection", [("REC_SEL", P), ("L_rec", P)],
    {"trainF", "readT", "teacherQ", "pack"}, ["RA_recovery"], produces={"strict_file", "claim_candidate"})
run("A3.score", "sealed scores of the confirmation cohort", [("A3.confirm", P), ("D6", P)] + SC, {"score"}, ["RA_eval"],
    role="evaluator", produces={"pred_rec", "binary_archive"})
run("A3.anchor.boole", "score of the admitted Boole projection, the Boole lineage's anchor", [("A2.4adm", P)] + SC,
    {"score"}, ["RA_eval"], role="evaluator", produces={"anchor_rec", "pred_rec", "binary_archive"})
inp("ANCHOR_R", "the recovery lineage's fixed scored anchor", [("D15", P)], ["A1.3rel.prism", "A3.anchor.boole"],
    role="evaluator")
inp("PRED_R", "the recovery lineage's sealed predecessor score (first: the anchor)", [("D15", P)],
    ["A1.3rel.prism", "A3.anchor.boole", "A3.score"], role="evaluator")
claim("R-rungs", "R75 to R95 per lineage and version", [("A3.score", D), ("ANCHOR_R", P), ("PRED_R", P), ("D6", P),
                                                        ("D15", P)])

# ================================================================ formula board
STARTS = {"strict_file", "start_candidate"}
run("A4.1", "two canonical unfolded strict floors", [("F0", P), ("A1.2layout", P), ("B3", P), ("CALIB_T", P)],
    {"fwd", "calT", "teacherQ", "pack"}, ["RA_diag"], produces=STARTS | {"legal_fixed_file"})
run("T2score", "both canonical floors scored", [("A4.1", P)] + SC, {"score"}, ["RA_eval"], role="evaluator",
    produces={"anchor_form", "pred_form", "binary_archive"})
claim("T2", "both floors scored", [("T2score", P)])
run("A4.1Lf", "forward-only bottleneck ladder on D and V_pilot", [("A4.1", P), ("A1.4", P), ("ADMIT_D", P)],
    {"fwd", "kl", "pilotV", "readD", "teacherQ"}, ["RA_diag"])
run("A4.3", "small-decoder pilots on the pinned proxy", [("F1p", P), ("A1.2build", P), ("PROXY_ADMIT", P)], {"trainP"}, ["RA_pilot"])
static("A4.4spec", "common baseline specification and optimizer fixture", [("A4.3", D), ("A1.7", P)])
run("A4.4pilot", "common baseline piloted on Qwen development data", [("A4.4spec", P), ("A1.5", P)],
    {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces={"strict_file"})
run("A4.1Lr", "retraining ladder, strict controls", [("A4.1Lf", D), ("A4.4pilot", P)],
    {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces={"strict_file"})
run("A4.2", "compensating start P1", [("A4.1", P), ("A4.3", D), ("CALIB_T", P)], {"fwd", "calT", "teacherQ", "pack"}, ["RA_race"],
    produces=STARTS)
run("A4.startgen", "registered start generators P2, P4, P5, P6 and alternative sign patterns",
    [("F0", P), ("A1.2layout", P), ("B3", P), ("CALIB_T", P)], {"fwd", "calT", "teacherQ", "pack"}, ["RA_race"], produces=STARTS)
inp("START_CAND", "an immutable legal start candidate", [("F0", P)], ["RTN", "A4.1", "A4.2", "A4.startgen"])
ARM = {"strict_file", "arm_checkpoint"}
run("A4.4arm0", "first fixed training stage of one arm from one start", [("START_CAND", P), ("A4.4pilot", P),
    ("A1.5", P)], {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces=ARM)
inp("ARM_CKPT", "an arm checkpoint with its training record", [("A4.4pilot", P)], ["A4.4arm0", "A4.4armN"])
run("A4.4cut", "a stage cut, extension or next-stage choice on V_select", [("ARM_CKPT", P), ("F1s", P), ("V_READY", P)],
    {"fwd", "selV", "teacherQ"}, ["RA_race"], produces={"stage_cert"})
inp("STAGE_CERT", "a versioned stage certificate", [("F1s", P)], ["A4.4cut"])
run("A4.4armN", "a later fixed training stage from a certified checkpoint", [("STAGE_CERT", P), ("A4.4pilot", P),
    ("A1.5", P)], {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces=ARM)
run("A4.4", "final race selection on V_select", [("ARM_CKPT", P), ("A4.2", D), ("A4.1Lf", D), ("F1s", P),
    ("V_READY", P)], {"fwd", "selV", "teacherQ"}, ["RA_race"], produces={"recipe_selection"})
run("A4.4audit", "V_audit: the selector's regret on its frozen compared set, read once", [("A4.4", P)],
    {"fwd", "auditV", "teacherQ"}, ["RA_race"])
claim("T3", "the complete design run", [("A4.4", P), ("A4.4audit", D)], role="dev")
run("A4.startsel", "registered starts compared on V_select", [("START_CAND", P), ("F1s", P), ("V_READY", P)],
    {"fwd", "selV", "teacherQ"}, ["RA_race"], produces={"start_selection"})
inp("START_SEL", "a V-selected legal start certificate", [("F1s", P)], ["A4.startsel"])
run("A4.6", "map-guided arms from the selected start", [("X4_READY", P), ("START_SEL", P), ("A1.5", P),
    ("A4.4pilot", P)], {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces={"strict_file", "guided_candidate"})
run("A4.6einit", "map-guided E_init arm with its own matched initialization control", [("X4_READY", P), ("A1.5", P),
    ("A4.4pilot", P)], {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces={"strict_file", "guided_candidate"})
inp("GUIDED_CAND", "a map-guided candidate", [("A4.4pilot", P)], ["A4.6", "A4.6einit"])
run("A4.6sel", "map-guided selection on V_select", [("GUIDED_CAND", P), ("F1s", P), ("V_READY", P)],
    {"fwd", "selV", "teacherQ"}, ["RA_race"], produces={"recipe_selection"})
run("A4.7", "toward 99%: further candidates after A4.5's receipt", [("A4.5.done", RC), ("A1.5", P)],
    {"train", "readT", "teacherQ", "pack"}, ["RA_race"], produces={"strict_file"})
run("A4.7sel", "selection among further candidates on fresh V", [("A4.7", D), ("F1s", P), ("V_READY", P)],
    {"fwd", "selV", "teacherQ"}, ["RA_race"], produces={"recipe_selection"})
inp("RECIPE_SEL", "a selected recipe certificate", [("F1s", P)], ["A4.4", "A4.6sel", "A4.7sel"])
run("A4.5train", "fresh confirmation cohort of a frozen recipe version, packed", [("RECIPE_SEL", P), ("A1.5", P),
    ("D6", P)], {"trainF", "readT", "teacherQ", "pack"}, ["RA_race"], produces={"strict_file", "claim_candidate"})
run("A4.5score", "sealed scores of that cohort", [("A4.5train", P), ("D6", P)] + SC, {"score"}, ["RA_eval"],
    role="evaluator", produces={"pred_form", "binary_archive"})
receipt("A4.5.done", "fixed-schema completion receipt of an A4.5 cohort; no verdict, fixed timing", "A4.5score")
inp("ANCHOR_F", "the formula board's canonical covariance-floor anchor score", [("D15", P)], ["T2score"],
    role="evaluator")
inp("PRED_F", "the formula lineage's sealed predecessor score (first: the anchor)", [("D15", P)],
    ["T2score", "A4.5score"], role="evaluator")
claim("T4", "non-inferior to the released file", [("A4.5score", D), ("A1.3rel.prism", P)], produces={"awarded_claim"})
claim("F-rungs", "F75 to F95 per version", [("A4.5score", D), ("ANCHOR_F", P), ("PRED_F", P), ("D6", P), ("D15", P)])
static("T6_REG", "dated comparator registry and eligibility rule", [("D3", P)])
run("T6_CMP", "registered Qwen comparators scored", [("T6_REG", P)] + SC, {"score"}, ["RA_eval"], role="evaluator",
    produces={"comparator_score"})
claim("T6", "Qwen: positive lower bound against its registered comparator", [("A4.5score", D), ("T6_CMP", P)])
pred("QUAL", "a preregistered qualifying Qwen recipe, guardrails against its anchor and the parent",
     [("A4.5score", D), ("ANCHOR_F", P), ("RULER_INTEGRITY_CORE", P), ("D3", P), ("D5", P), ("D14", P)],
     role="adjudicator")
claim("T8", "99% by the direct contrast, with the guardrail against the parent",
      [("A4.5score", D), ("RULER_INTEGRITY_CORE", P), ("D5", P)], produces={"awarded_claim"})

# ================================================================ transfer
for f in FAMS:
    run("A5." + f + ".pin", f + ": the single effective-parent registry entry, parity", [], {"fwd"}, ["RA_ref"],
        produces={"effective_parent_" + f})
    static("FAM_LOCK." + f, f + ": family scoring protocol lock", [("A5." + f + ".pin", P), ("RULER_ITEMS", P),
           ("A1.3build", P), ("D4", P)])
node("F2", "lock F2: the first awarded QUAL certificate and both target specifications; releases only the frozen "
     "recipe identity (D14)", [("QUAL", P), ("D3", P)] + [("A5." + f + ".pin", P) for f in FAMS] +
     [("FAM_LOCK." + f, P) for f in FAMS], role="declass")
run("A5.check350", "the frozen implementation's LFM2-350M engineering check; no quality read", [("F2", P),
    ("ADMIT_ENG", P), ("A1.2build", P)], {"fwd", "trainE"}, ["RA_transfer"])
for f in FAMS:
    a = "A5." + f
    run(a + ".gen", f + ": target data generation from admitted prompts", [("F2", P), ("ADMIT_PROMPTS." + f, P)],
        {"genF", "teacher_" + f}, ["RA_data"], produces={"generated_batch"})
    run(a + ".desc", f + ": descendant screen", [(a + ".gen", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], {"embed"}, ["RA_data"],
        role="steward", produces={"admission_t_" + f})
    inp("ADMIT_T." + f, f + ": admitted target text and cache", [("EXCLUSION_LOCK", P)], [a + ".desc"], role="steward")
    run(a + ".parent", f + ": parent denominator and repeatability", [("F2", P), ("FAM_LOCK." + f, P), ("EVALUATOR", P)],
        {"score_" + f}, ["RA_eval"], role="evaluator")
    pred("FAM_INTEGRITY." + f, f + ": valid parent denominator, repeatability, coverage", [(a + ".parent", D)],
         role="evaluator")
    run(a + ".conv", f + ": frozen conversion, packed before scoring", [("F2", P), ("A5.check350", P),
        ("ADMIT_T." + f, P), ("F1p", P)], {"trainF", "teacher_" + f, "readT_" + f, "pack"}, ["RA_transfer"],
        produces={"strict_file", "claim_candidate"})
    deps = [(a + ".conv", P), ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P)]
    if f == "lfm3":
        deps.append(("A5.lfm2.done", RC))
    run(a + ".score", f + ": primary transfer scored", deps, {"score_" + f}, ["RA_eval"], role="evaluator",
        produces={"binary_archive_" + f})
    receipt(a + ".done", f + ": fixed completion envelope, scientific or registered technical", a + ".score")
    run(a + ".floor", f + ": the target's strict floor, a mandatory attempted diagnostic", [("F2", P),
        ("A5." + f + ".pin", P), ("CALIB_T." + f, P)], {"fwd", "calT_" + f, "teacher_" + f, "pack"}, ["RA_transfer"], produces={"strict_file"})
    run(a + ".floorscore", f + ": floor scored after the primary attempt", [(a + ".floor", P),
        ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), (a + ".done", RC)], {"score_" + f},
        ["RA_eval"], role="evaluator")
    run("T6_CMP." + f, f + ": registered comparators scored after the primary attempt", [("T6_REG", P), ("F2", P),
        ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), (a + ".done", RC)], {"score_" + f},
        ["RA_eval"], role="evaluator")
claim("T5a", "transfer test on LFM2", [("A5.lfm2.score", D), ("FAM_INTEGRITY.lfm2", P)], produces={"awarded_claim"})
claim("T5b", "transfer test on LFM3", [("A5.lfm3.score", D), ("FAM_INTEGRITY.lfm3", P)], produces={"awarded_claim"})
claim("T6-LFM2", "LFM2 against its registered comparator", [("A5.lfm2.score", D), ("T6_CMP.lfm2", P)])
claim("T6-LFM3", "LFM3 against its registered comparator", [("A5.lfm3.score", D), ("T6_CMP.lfm3", P)])

# ================================================================ replication
inp("REPL_TARGET", "an awarded claim certificate; releases its frozen recipe, cohort and margins", [("D7", P)],
    ["T4", "T8", "T5a", "T5b"], role="declass")
run("A6.train", "exact replay or fresh replication of one claimed result, packed", [("REPL_TARGET", P), ("D7", P),
    ("F1p", P)], {"trainF", "pack"}, ["RA_repl"], produces={"strict_file"})
run("A6.score", "Qwen replication scored", [("A6.train", P)] + SC, {"score"}, ["RA_eval"], role="evaluator",
    produces={"binary_archive"})
for f in FAMS:
    run("A6.score." + f, f + ": replication scored", [("A6.train", P), ("FAM_INTEGRITY." + f, P),
        ("FAM_LOCK." + f, P), ("EVALUATOR", P)], {"score_" + f}, ["RA_eval"], role="evaluator",
        produces={"binary_archive_" + f})
claim("T7", "replication of each claimed result, T7a and T7b", [("A6.score", D)])

# ================================================================ hold-out H
static("H_CLAIM", "immutable claim registration: candidate, reference, family, endpoint, power, alpha", [("D3", P)])
static("H_ALLOC", "H steward allocates an independently authored panel for the registered claim",
       [("STEWARD_READY", P), ("EXCLUSION_LOCK", P), ("H_CLAIM", P)], role="H")
static("H_ADMIT", "independent authoring, overlap screen against R, T, V, D and other H, sealed membership",
       [("H_ALLOC", P), ("EXCLUSION_LOCK", P)], role="H")
inp("CLAIM_CAND", "a frozen cohort whose claim needs H", [("D3", P)], ["A4.5train", "A3.confirm", "A5.lfm2.conv",
                                                                        "A5.lfm3.conv"])
run("H_CONFIRM", "isolated H confirmation, result to the adjudicator only", [("H_ADMIT", P), ("H_CLAIM", P),
    ("CLAIM_CAND", P)] + SC, {"scoreH"}, ["RA_eval"], role="H")
claim("BROAD_CLAIM", "a registered broad or exposed-lineage claim, adjudicated on H", [("H_CONFIRM", D), ("H_CLAIM", P)])

# ================================================================ map, Qwen
run("B4p", "first measurement on the parent", [("B3", P), ("ADMIT_D", P)], {"fwd", "readD", "dict", "teacherQ"},
    ["RA_map"])
claim("MAP-FIRST", "all 56 sites measured", [("B4p", P), ("D10", P)], role="dev")
run("B4d", "first damage view on PrismML's file", [("B4p", D), ("A2.3pre", P), ("RTN", P), ("ADMIT_D", P)],
    {"fwd", "readD", "teacherQ"}, ["RA_map"])
run("B4d.boole", "first damage view on Boole's file", [("B4p", D), ("A2.3pre.boole", P), ("RTN", P), ("ADMIT_D", P)],
    {"fwd", "readD", "teacherQ"}, ["RA_map"])
pred("S4.prism", "S4 evidence for PrismML's file", [("A2.3", D), ("B4d", D)])
pred("S4.boole", "S4 evidence for Boole's file", [("A2.3.boole", D), ("B4d.boole", D)])
run("B5native", "exact native ledger", [("B3", P), ("B2", P), ("ADMIT_D", P)], {"fwd", "readD", "teacherQ"}, ["RA_map"])
claim("MAP-M2", "exact native ledger", [("B5native", P)], role="dev")
run("B5overlay", "semantic overlay", [("B5native", P), ("B4p", D)], {"fwd", "readD", "dict"}, ["RA_map"])
run("B6", "labels proposed, role hypotheses", [("B5overlay", P)], {"fwd", "readD", "label"}, ["RA_map"],
    produces={"role_hypothesis"})
run("B7native", "structural wiring", [("B5native", P)], {"fwd", "readD"}, ["RA_map"])
run("B7sem", "provisional semantic wiring for hypothesis construction", [("B5overlay", P), ("B6", D)],
    {"fwd", "readD"}, ["RA_map"])
for lk in ("ROLE", "SITE", "PATH"):
    static("D12_" + lk, "D12_" + lk + "_LOCK", [("D12", P), ("B3", P)])
run("B8.first", "first-site discovery", [("B6", D), ("B7sem", D), ("B3", P), ("ADMIT_D", P)], {"fwd", "readD", "interv"}, ["RA_map"],
    produces={"role_hypothesis"})
run("B8.site", "site discovery, one per site", [("B6", D), ("B7sem", D), ("B3", P), ("ADMIT_D", P)], {"fwd", "readD", "interv"}, ["RA_map"],
    produces={"role_hypothesis", "site_discovery"})
inp("ROLE_HYP", "an immutable registered role hypothesis", [("D12_ROLE", P)], ["B6", "B8.first", "B8.site"])
run("B8.roletest", "a preregistered confirmatory role test", [("ROLE_HYP", P), ("D12_ROLE", P)],
    {"fwd", "readD", "interv"}, ["RA_map"], produces={"role_result"})
inp("ROLE_RESULT", "a valid role-test result", [("D12_ROLE", P)], ["B8.roletest"])
pred("B8.role", "a role certificate", [("ROLE_RESULT", P), ("D12_ROLE", P)])
pred("ROLE_SET", "the exact role set a site's frozen contribution inventory requires", [("B8.role", P)])
pred("ATLAS", "a partial Qwen parent atlas: inventoried parts, coverage, unresolved roles",
     [("B8.role", P), ("B5native", P)], produces={"parent_atlas"})
pred("VALID_WIRING", "validated semantic wiring on validated roles, unresolved coverage named",
     [("B7sem", D), ("B8.role", P), ("B7native", P)])
claim("MAP-WIRING", "native and validated semantic wiring", [("B7native", P), ("VALID_WIRING", P), ("D12", P)],
      role="dev")
run("B8.confirm", "a site's closure on a fresh panel", [("B8.site", D), ("ROLE_SET", P), ("D12_SITE", P)],
    {"fwd", "readD", "interv"}, ["RA_map"])
claim("MAP-L-sites", "MAP-L{n}-{site}, each its own predicate", [("B8.confirm", P)], role="dev")
pred("B8.all", "56 distinct, compatible site closures on one version", [("MAP-L-sites", P)])
run("B9", "joint closure and widening", [("B8.all", P), ("B5native", P), ("D12_SITE", P)], {"fwd", "readD", "interv"},
    ["RA_map"])
run("B10parent", "per-item benchmark paths of the parent", [("RULER_INTEGRITY_CORE", P), ("B8.role", P),
    ("D12_PATH", P), ("AUDIT_AUTH", P), ("AUDITOR_READY", P)], {"auditQ", "fwd", "interv"}, ["RA_map"], role="auditor", produces={"parent_item_paths"})
claim("MAP-M4", "every benchmark path of the parent", [("B10parent", P)])
inp("X5", "one evaluated Qwen 1-bit artifact's archive and audit permission", [("EVALUATOR", P)],
    ["T2score", "A3.score", "A3.anchor.boole", "A4.5score", "A1.3rel.prism", "A1.3rel.boole", "A6.score"],
    role="evaluator")
inp("PARENT_ATLAS", "a partial parent atlas of the file's own family", [("D12", P)],
    ["ATLAS", "B13.lfm2.atlas", "B13.lfm3.atlas"])
inp("PARENT_PATHS", "the same family's per-item parent traces", [("D12", P)],
    ["B10parent", "B13.lfm2.paths", "B13.lfm3.paths"], role="auditor")
inp("X2_FILE", "an exact packed strict file with lineage, family and scope", [("A1.2build", P)], [])
run("B11", "full damage gauge, one per X2 file", [("X2_FILE", P), ("PARENT_ATLAS", P), ("A1.2build", P),
    ("ADMIT_D", P)], {"fwd", "readD", "dict", "interv"}, ["RA_map"])
for rel in ("prism", "boole"):
    run("B11." + rel, "full damage gauge on the released " + rel + " file", [("ATLAS", P), ("A2.1cfg." + rel, P),
        ("ADMIT_D", P)], {"fwd", "readD", "teacherQ", "dict", "interv"}, ["RA_map"])
claim("MAP-GAUGE", "three-view audit of both released files", [("B11.prism", P), ("B11.boole", P)], role="dev")
claim("MAP-1BIT", "MAP-1BIT-{file}, per content hash", [("B11", P), ("D11", P)], role="dev")
# the child's own six-level map: one template per X2 file, instantiated per family, resting on its own floor
CHILD_D = {"qwen": "ADMIT_D", "lfm2": "ADMIT_D.lfm2", "lfm3": "ADMIT_D.lfm3"}
CHILD_READ = {"qwen": "readD", "lfm2": "readD_lfm2", "lfm3": "readD_lfm3"}
for fam in ("qwen",) + FAMS:
    c, rd = "CHILD." + fam, CHILD_READ[fam]
    run(c + ".struct", fam + " child: byte inventory, rebuild, native ledger and its own floor on its exact bytes",
        [("X2_FILE", P), (CHILD_D[fam], P)], {"fwd", rd}, ["RA_map"])
    static(c + ".locks", fam + " child: role, site and path locks from its own pilot", [("D12", P), (c + ".struct", P)])
    run(c + ".disc", fam + " child: dictionaries, labels and discovery", [(c + ".struct", P)], {"fwd", rd, "dict"},
        ["RA_map"])
    run(c + ".roletest", fam + " child: preregistered role test", [(c + ".disc", D), (c + ".locks", P),
        (c + ".struct", P)], {"fwd", rd, "interv"}, ["RA_map"], produces={"child_role_result_" + fam})
    inp("CHILD_ROLE_RESULT." + fam, fam + " child: a valid role-test result", [(c + ".locks", P)], [c + ".roletest"])
    pred(c + ".role", fam + " child: role certificate", [("CHILD_ROLE_RESULT." + fam, P), (c + ".locks", P)])
    pred(c + ".wiring", fam + " child: validated semantic wiring", [(c + ".disc", D), (c + ".role", P)])
    run(c + ".sites", fam + " child: site closures", [(c + ".role", P), (c + ".locks", P), (c + ".struct", P)],
        {"fwd", rd, "interv"}, ["RA_map"])
    run(c + ".joint", fam + " child: joint closure and widening", [(c + ".sites", P), (c + ".struct", P)],
        {"fwd", rd, "interv"}, ["RA_map"])
    for k in (".disc", ".roletest", ".sites", ".joint"):
        FLOOR[c + k] = c + ".struct"
run("B10model", "Qwen-family 1-bit file's per-item paths beside the parent's", [("X5", P), ("PARENT_ATLAS", P),
    ("PARENT_PATHS", P), ("CHILD.qwen.role", P), ("CHILD.qwen.locks", P), ("AUDIT_AUTH", P), ("AUDITOR_READY", P)],
    {"auditQ", "fwd", "interv"}, ["RA_map"], role="auditor")
FLOOR["B10model"] = "CHILD.qwen.struct"
claim("MAP-CHILD", "one Qwen-family file's own six-level map", [("CHILD.qwen.struct", P), ("CHILD.qwen.wiring", P),
      ("CHILD.qwen.sites", P), ("CHILD.qwen.joint", P), ("B10model", P), ("B11", P)])
run("B12", "map weights for the race (X4), one per role", [("B8.role", P), ("ADMIT_D", P)], {"fwd", "readD"}, ["RA_map"])
pred("X4_READY", "a delivered X4 certificate", [("B12", P)])

# ================================================================ map, LFM families
static("B13freeze", "map method and adapter frozen, a version, never a Qwen vocabulary", [("B3", P), ("B4p", D)])
for f in FAMS:
    b = "B13." + f
    run(b + ".struct", f + ": parity on the shared pin, native ledger, family floor", [("B13freeze", P),
        ("A5." + f + ".pin", P), ("ADMIT_D." + f, P)], {"fwd", "readD_" + f}, ["RA_map"])
    for lk in ("rolelock", "sitelock", "pathlock"):
        static(b + "." + lk, f + ": " + lk + " from the family's own pilot", [("D12", P), (b + ".struct", P)])
    run(b + ".disc", f + ": dictionaries, labels and discovery", [(b + ".struct", P)], {"fwd", "readD_" + f, "dict"},
        ["RA_map"])
    run(b + ".roletest", f + ": preregistered role test", [(b + ".disc", D), (b + ".rolelock", P), (b + ".struct", P)],
        {"fwd", "readD_" + f, "interv"}, ["RA_map"], produces={"role_result_" + f})
    inp("ROLE_RESULT." + f, f + ": a valid role-test result", [(b + ".rolelock", P)], [b + ".roletest"])
    pred(b + ".role", f + ": family role certificate", [("ROLE_RESULT." + f, P), (b + ".rolelock", P)])
    pred(b + ".atlas", f + ": partial family atlas", [(b + ".role", P), (b + ".struct", P)], produces={"parent_atlas"})
    run(b + ".close", f + ": causal closure and widening", [(b + ".disc", D), (b + ".role", P), (b + ".sitelock", P),
        (b + ".struct", P)], {"fwd", "readD_" + f, "interv"}, ["RA_map"])
    static(b + ".lock", f + ": LFM_AUDIT_LOCK", [(b + ".struct", P), ("RULER_ITEMS", P), ("A1.3build", P), ("D4", P)])
    run(b + ".gen", f + ": sealed parent generations, family integrity verified", [(b + ".lock", P), ("EVALUATOR", P),
        ("AUDIT_AUTH_LFM", P)],
        {"audit_gen_f"}, ["RA_eval"], role="evaluator")
    run(b + ".paths", f + ": per-item parent paths", [(b + ".gen", P), (b + ".pathlock", P), (b + ".role", P),
        (b + ".struct", P), ("AUDIT_AUTH_LFM", P), ("AUDITOR_READY", P)], {"audit_f", "fwd", "interv"}, ["RA_map"],
        role="auditor", produces={"parent_item_paths"})
    claim("MAP-" + f.upper(), f + ": the same six-level finish", [(b + ".close", P), (b + ".paths", P)])
    for k in (".disc", ".roletest", ".close", ".paths"):
        FLOOR[b + k] = b + ".struct"
    inp("X5." + f, f + ": one evaluated 1-bit artifact's archive and family audit permission", [("EVALUATOR", P)],
        ["A5." + f + ".score", "A6.score." + f], role="evaluator")
    run("B10model." + f, f + ": 1-bit file's per-item paths beside the family parent's", [("X5." + f, P),
        ("PARENT_ATLAS", P), ("PARENT_PATHS", P), ("CHILD." + f + ".role", P), ("CHILD." + f + ".locks", P),
        ("AUDIT_AUTH_LFM", P), ("AUDITOR_READY", P)], {"audit_f", "fwd", "interv"},
        ["RA_map"], role="auditor")
    FLOOR["B10model." + f] = "CHILD." + f + ".struct"
    claim("MAP-CHILD." + f, f + ": one file's own six-level map", [("CHILD." + f + ".struct", P), ("CHILD." + f + ".wiring", P),
          ("CHILD." + f + ".sites", P), ("CHILD." + f + ".joint", P), ("B10model." + f, P), ("B11", P)])
claim("MAP-CLOSED", "the finish: all six levels on one map version",
      [("MAP-M0", P), ("MAP-M1", P), ("MAP-M2", P), ("MAP-WIRING", P), ("B8.all", P), ("B9", P), ("MAP-M4", P)])

# ================================================================ registries kept apart from the graph
for k in ("B10parent", "B13.lfm2.paths", "B13.lfm3.paths"):
    PRODUCES.setdefault(k, set()).add("parent_item_paths")
for k in ("ATLAS", "B13.lfm2.atlas", "B13.lfm3.atlas"):
    PRODUCES.setdefault(k, set()).add("parent_atlas")
INPUT_KIND = {
    "ADMIT_D": "admission", "ADMIT_PROMPTS": "admission", "CALIB_T": "admission", "ADMIT_ENG": "admission",
    "PROXY_ADMIT": "admission", "ADMIT_VPILOT": "admission", "ADMIT_VFINAL": "admission", "ADMIT_T": "admission_t",
    "PILOT_PAIR": "legal_fixed_file", "REC_CAND": "rec_candidate", "REC_CKPT": "rec_checkpoint",
    "REC_SEL": "rec_selection", "ANCHOR_R": "anchor_rec", "PRED_R": "pred_rec", "START_CAND": "start_candidate",
    "ARM_CKPT": "arm_checkpoint", "STAGE_CERT": "stage_cert", "START_SEL": "start_selection",
    "GUIDED_CAND": "guided_candidate", "RECIPE_SEL": "recipe_selection", "ANCHOR_F": "anchor_form",
    "PRED_F": "pred_form", "REPL_TARGET": "awarded_claim", "CLAIM_CAND": "claim_candidate",
    "ROLE_HYP": "role_hypothesis", "ROLE_RESULT": "role_result", "X5": "binary_archive",
    "PARENT_ATLAS": "parent_atlas", "PARENT_PATHS": "parent_item_paths", "X2_FILE": "strict_file",
}
for fam in ("qwen",) + FAMS:
    INPUT_KIND["CHILD_ROLE_RESULT." + fam] = "child_role_result_" + fam
for f in FAMS:
    INPUT_KIND.update({"ADMIT_D." + f: "admission", "ADMIT_PROMPTS." + f: "admission", "CALIB_T." + f: "admission",
                       "ADMIT_T." + f: "admission_t_" + f, "ROLE_RESULT." + f: "role_result_" + f,
                       "X5." + f: "binary_archive_" + f})
# Kinds that are deliberately consumed by more than one input, or only by name: an exact list
SHARED_KINDS = {"admission", "admission_t"}
# Every node whose terminal scientific outcome may be consumed by a done edge, with its reason
DONE_OK = {
    "A1.3parent": "RULER_INTEGRITY_CORE judges the parent's run (A1.3)",
    "A1.3rel.prism": "RULER_INTEGRITY reports comparator evidence (A1.3)",
    "A1.3rel.boole": "RULER_INTEGRITY reports comparator evidence (A1.3)",
    "A1.5gen": "each generated batch is screened whatever its outcome (shared 3, rule 5)",
    "A2.3": "S4 joins the paired diagnostic records (A2.3)", "A2.3.boole": "S4, per file",
    "B4d": "S4 joins the first damage view (A2.3)", "B4d.boole": "S4, per file",
    "A2.4": "A2.4adm admits or records NOT_ADMITTED (A2.4)",
    "A4.1Lf": "final race selection joins ladder evidence (A4.4)", "A4.2": "P1 failure is failed feasibility (A4.2)",
    "A4.3": "pilots set priority, never elimination (A4.3)", "A4.4audit": "T3 reports the one-use regret (A4.4)",
    "A4.7": "its candidates are selected on V whatever their training outcome (A4.7)",
    "A3.score": "rungs adjudicate a confirmation cohort (2B)", "A4.5score": "every claim adjudicates the cohort (2B)",
    "A5.lfm2.gen": "descendants are screened (A5)", "A5.lfm3.gen": "descendants are screened (A5)",
    "A5.lfm2.parent": "FAM_INTEGRITY judges the denominator (A5)", "A5.lfm3.parent": "FAM_INTEGRITY judges (A5)",
    "A5.lfm2.score": "T5a and T6 adjudicate (2C)", "A5.lfm3.score": "T5b and T6 adjudicate (2C)",
    "A6.score": "T7 adjudicates (A6)", "H_CONFIRM": "the broad claim adjudicates (shared 3, rule 11)",
    "B4p": "a failed dictionary view does not stop the ledger or overlay (B4, B5)",
    "B6": "failed labels leave provisional wiring (B7)", "B7sem": "provisional wiring feeds discovery (B7, B8)",
    "B8.site": "a site's discovery feeds its fresh confirmation (B8)", "B13.lfm2.disc": "family discovery (B13)",
    "B13.lfm3.disc": "family discovery (B13)", "CHILD.qwen.disc": "child discovery (B11, MAP-CHILD)",
    "CHILD.lfm2.disc": "child discovery", "CHILD.lfm3.disc": "child discovery",
}
# Registered declassifiers, with what they release and their source clause
DECLASSIFY = {
    "F2": "the frozen first-qualifying recipe identity and target specifications only (D14; logged as exposure)",
    "REPL_TARGET": "an awarded claim's frozen recipe, cohort and margins for replication (D7, A6)",
    "A4.5.done": "a fixed-schema, fixed-timing completion receipt with no verdict (conversion A4.7)",
    "A5.lfm2.done": "a fixed completion envelope, scientific or registered technical (conversion A5)",
    "A5.lfm3.done": "a fixed completion envelope (conversion A5)",
}
RESTRICTED_ROLES = {"evaluator", "auditor", "H", "adjudicator"}
OPEN_ROLES = {"dev", "steward"}
VERSION_CHAINS = {("RECIPE_SEL", "A4.7sel"), ("REC_CAND", "A3.2"), ("REC_CAND", "A3.3late"), ("REC_CAND", "A3.4b"),
                  ("ARM_CKPT", "A4.4armN")}
N["X2_FILE"]["producers"] = sorted(k for k in N if "strict_file" in PRODUCES.get(k, ()))
# Every executable node, and every authorization and input, rests on planning closure
for k, v in N.items():
    if v["kind"] in ("task", "authorization") and not any(d["on"] == "PLAN_CLOSED" for d in v["deps"]):
        v["deps"].append({"on": "PLAN_CLOSED", "need": P})


# ================================================================ relations
def anc_plain(G, i):
    seen, stack = set(), [i]
    while stack:
        x = stack.pop()
        for y in [d["on"] for d in G[x]["deps"]] + G[x].get("producers", []):
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def reaches(G, a, b):
    """a rests on b, not counting a registered version chain's step back to its earlier version."""
    seen, stack = set(), [a]
    while stack:
        x = stack.pop()
        nxt = [d["on"] for d in G[x]["deps"]] + [p for p in G[x].get("producers", []) if (x, p) not in VERSION_CHAINS]
        for y in nxt:
            if y == b:
                return True
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return False


def capability(G, i, memo, stack=()):
    """What i rests on as a successful capability: pass and cond chains, and for a typed input the
    intersection over its non-recursive producers. A done, receipt or disp edge carries no capability."""
    if i in memo:
        return memo[i]
    if i in stack:
        raise ValueError("cycle through " + " > ".join(stack + (i,)))
    g = set()
    for d in G[i]["deps"]:
        if d["need"] in (P, C):
            g |= {d["on"]} | capability(G, d["on"], memo, stack + (i,))
    common = None
    for p in G[i].get("producers", []):
        if reaches(G, p, i):
            continue
        gp = {p} | capability(G, p, memo, stack + (i,))
        common = gp if common is None else common & gp
    g |= common or set()
    memo[i] = g
    return g


def possible_info(G, i):
    """Every node whose information can reach i: every dependency and every alternative producer,
    stopping at registered declassifiers, which release a fixed schema."""
    seen, stack = set(), [i]
    while stack:
        x = stack.pop()
        for y in [d["on"] for d in G[x]["deps"]] + G[x].get("producers", []):
            if y not in seen:
                seen.add(y)
                if y not in DECLASSIFY:
                    stack.append(y)
    return seen


def topo(G):
    pending = {k: {d["on"] for d in v["deps"]} for k, v in G.items()}
    order = []
    while pending:
        now = sorted(k for k, v in pending.items() if not v)
        if not now:
            return None
        order += now
        for k in now:
            del pending[k]
        for v in pending.values():
            v.difference_update(now)
    return order


# ================================================================ static checks
ABSENT = [  # independence: no capability requirement on the second node
    ("F2", "B8.first"), ("F2", "B12"), ("F2", "B13freeze"), ("F2", "T4"), ("F2", "F-rungs"), ("F2", "T6"),
    ("T2", "T0"), ("A4.5score", "T0"), ("F0", "D9"), ("F0", "D6"), ("A4.5train", "D12"), ("A4.1", "A1.2c"),
    ("A4.5train", "A1.2c"), ("MAP-CLOSED", "A4.5score"), ("B10parent", "A4.5score"), ("B13freeze", "B9"),
    ("B13freeze", "B8.first"), ("B12", "B8.all"), ("B5native", "B4p"), ("A3.1", "A1.3parent"), ("A3.1", "A2.3"),
    ("A3.1", "F0"), ("A4.2", "T2score"), ("A4.4", "B12"), ("MAP-M4", "B9"), ("MAP-LFM3", "MAP-LFM2"), ("A4.3", "F0"),
    ("A3.3early", "A3.2"), ("A3.1", "A2.4"), ("B8.site", "B8.first"), ("B11", "B4d"), ("B12", "B8.first"),
    ("A4.4", "A4.1Lr"), ("A1.2build", "D1"), ("B1", "D1"), ("A1.3build", "D1"), ("MAP-LFM2", "F2"),
    ("MAP-LFM3", "B13.lfm2.close"), ("A4.4", "X4_READY"), ("A4.1", "T2score"), ("B10model", "A4.5score"),
    ("A4.5train", "A4.4"), ("A4.5train", "X4_READY"), ("T8", "A4.7"), ("A4.3", "A1.2import.prism"),
    ("A4.1", "A1.2import.prism"), ("MAP-GAUGE", "B4d"), ("B13.lfm2.gen", "F0"), ("B13.lfm2.paths", "F2"),
    ("B8.role", "B8.all"), ("T2score", "A1.2import.prism"), ("A4.5score", "A1.2import.prism"),
    ("B10parent", "A1.2import.prism"), ("B11.boole", "A1.2import.prism"), ("A3.4", "A1.2import.prism"),
    ("T2score", "T0"), ("A4.5score", "A1.3rel.prism"), ("B2", "B2.screen"), ("A1.1", "B2"), ("A1.1", "A1.3build"),
    ("A1.1", "EXCLUSION_LOCK"), ("EXCLUSION_LOCK", "A1.3build"), ("B3.parity", "B2"), ("A1.3build", "RULER_ITEMS"),
    ("B4d.boole", "A1.2import.prism"), ("B4d.boole", "A1.3build"), ("B4d.boole", "F0"), ("A4.1", "A1.5"),
    ("A1.4", "F0rel.prism"), ("A2.4", "A1.2import.prism"), ("B11", "B8.role"), ("B13.lfm2.paths", "B8.role"),
    ("A5.lfm2.conv", "B13.lfm2.close"), ("A4.6", "A4.4"), ("R-rungs", "A1.3rel.boole"), ("B10model", "B10parent"),
    ("B10model.lfm2", "AUDIT_AUTH"), ("B10model.lfm3", "B10parent"), ("A4.6einit", "START_SEL"),
    ("A3.score", "A1.2import.prism"), ("A3.4b", "A1.2import.prism"), ("A1.4", "A1.2import.prism"),
    ("H_ALLOC", "A4.5score"), ("H_ALLOC", "RULER_INTEGRITY_CORE"), ("B13.lfm2.struct", "B8.role"),
    ("A5.lfm3.score", "A5.lfm2.score"), ("MAP-CHILD", "B8.all"), ("MAP-CHILD", "B9"), ("A5.lfm2.parent", "A5.check350"),
    ("A5.lfm2.conv", "B13freeze"), ("RULER_ITEMS", "EVALUATOR"), ("SCREEN.static", "A1.3build")]
PRESENT = [  # mandatory capabilities
    ("T0", "D9"), ("MAP-FIRST", "D10"), ("MAP-WIRING", "D12"), ("MAP-LFM2", "D12"), ("MAP-1BIT", "D11"),
    ("A3.1", "L_rec"), ("A3.2", "F1s"), ("A4.3", "F1p"), ("A4.1Lr", "A4.4pilot"), ("B4d", "A2.3pre"),
    ("MAP-CLOSED", "MAP-M4"), ("A1.7", "D1"), ("EVALUATOR", "A1.3build"), ("A1.7", "F1p"), ("A4.6", "B12"),
    ("A4.6", "A1.5"), ("A2.2", "B1"), ("B4d", "RTN"), ("A3.3late", "REC_CKPT"), ("A3.4", "A2.4adm"),
    ("MAP-CLOSED", "B8.all"), ("MAP-CLOSED", "MAP-WIRING"), ("MAP-CLOSED", "MAP-M0"), ("MAP-CLOSED", "MAP-M1"),
    ("B9", "B8.all"), ("A1.2c", "D1"), ("A6.train", "RA_repl"), ("A5.lfm2.conv", "RA_transfer"),
    ("MAP-LFM2", "AUDIT_AUTH_LFM"), ("A1.2c", "RTN"), ("RTN", "A1.1"), ("A4.3", "A1.2build"), ("A1.7", "A1.1"),
    ("B8.role", "D12_ROLE"), ("B10parent", "D12_PATH"), ("MAP-GAUGE", "B11.prism"), ("MAP-GAUGE", "B11.boole"),
    ("A6.score", "RA_eval"), ("B13.lfm2.paths", "B13.lfm2.lock"), ("T6-LFM2", "T6_REG"), ("A1.5", "ADMIT_T"),
    ("A1.5gen", "ADMIT_PROMPTS"), ("B2", "ADMIT_D"), ("SCREEN", "EXCLUSION_LOCK"), ("B2.screen", "EXCLUSION_LOCK"),
    ("B11.boole", "A1.2import.boole"), ("T4", "A1.3rel.prism"), ("T2score", "RULER_INTEGRITY_CORE"),
    ("A3.score", "REC_SEL"), ("A4.5score", "RECIPE_SEL"), ("B11", "X2_FILE"), ("A1.5", "A1.1"), ("A3.1", "A1.1"),
    ("A3.3early", "A1.1"), ("A1.1", "B3.parity"), ("EXCLUSION_LOCK", "RULER_ITEMS"), ("F0", "RULER_ITEMS"),
    ("MAP-M1", "B3"), ("A1.4", "B3"), ("D12_ROLE", "B3"), ("A4.6", "START_SEL"), ("B10model", "EVALUATOR"),
    ("B13.lfm2.lock", "RULER_ITEMS"), ("B4d.boole", "A1.2import.boole"), ("B3", "A1.1"), ("A1.4", "PILOT_PAIR"),
    ("F1s", "V_READY"), ("V_READY", "ADMIT_VFINAL"), ("A4.1", "CALIB_T"), ("B10parent", "RULER_INTEGRITY_CORE"),
    ("B4d.boole", "A2.3pre.boole"), ("R-rungs", "ANCHOR_R"), ("R-rungs", "PRED_R"), ("A3.score", "A3.confirm"),
    ("F-rungs", "ANCHOR_F"), ("F-rungs", "PRED_F"), ("T6", "T6_CMP"), ("A5.lfm2.conv", "A5.check350"),
    ("A5.lfm2.score", "FAM_INTEGRITY.lfm2"), ("A5.lfm3.score", "FAM_LOCK.lfm3"), ("F2", "FAM_LOCK.lfm2"),
    ("B11", "PARENT_ATLAS"), ("B13.lfm2.paths", "B13.lfm2.role"), ("B8.confirm", "ROLE_SET"),
    ("H_CONFIRM", "H_ADMIT"), ("H_ALLOC", "STEWARD_READY"), ("H_ALLOC", "H_CLAIM"), ("B10model", "PARENT_PATHS"),
    ("A2.4core", "A2.4fp.boole"), ("A4.4", "ARM_CKPT"), ("A5.lfm2.conv", "ADMIT_T.lfm2"),
    ("B10model.lfm2", "AUDIT_AUTH_LFM"), ("B10model", "AUDIT_AUTH"), ("B10model", "CHILD.qwen.role"), ("B10model.lfm2", "CHILD.lfm2.role"), ("CHILD.lfm2.disc", "CHILD.lfm2.struct"),
    ("RULER_ITEMS", "STEWARD_READY"), ("A5.check350", "F2"), ("A5.lfm2.gen", "ADMIT_PROMPTS.lfm2"),
    ("T6_CMP.lfm2", "F2"), ("T6_CMP.lfm3", "FAM_INTEGRITY.lfm3"), ("B13.lfm2.struct", "A5.lfm2.pin"),
    ("B13.lfm2.struct", "ADMIT_D.lfm2"), ("MAP-CHILD", "CHILD.qwen.joint"), ("MAP-CHILD", "CHILD.qwen.sites"), ("MAP-CHILD.lfm3", "CHILD.lfm3.joint"),
    ("MAP-WIRING", "VALID_WIRING"), ("B8.roletest", "ROLE_HYP"), ("A2.4", "A2.1cfg.boole"),
    ("A2.3pre.boole", "A2.1cfg.boole"), ("A6.train", "REPL_TARGET"), ("QUAL", "ANCHOR_F"), ("T8", "RULER_INTEGRITY_CORE"),
    ("A4.4cut", "F1s"), ("A4.4armN", "STAGE_CERT"), ("A3.ckptsel", "F1s"), ("A1.1", "PLAN_CLOSED"),
    ("B1", "PLAN_CLOSED"), ("A1.2build", "PLAN_CLOSED"), ("A5.lfm2.floorscore", "FAM_INTEGRITY.lfm2")]


def check(G, O, absent=ABSENT, present=PRESENT):
    """Every static check on graph G with operations O. Returns named failures."""
    bad = []
    for k in G:
        if k not in O:
            bad.append("operations not declared (even an empty set) for " + k)
    for k, v in G.items():
        seen = set()
        for d in v["deps"]:
            t, need = d["on"], d["need"]
            if t not in G:
                bad.append("unknown dependency %s -> %s" % (k, t))
                continue
            if need not in EDGE_TYPES:
                bad.append("unknown edge type %s -> %s: %s" % (k, t, need))
                continue
            if (t, need) in seen:
                bad.append("duplicate edge %s -> %s" % (k, t))
            seen.add((t, need))
            tk = G[t]["kind"]
            if need == C and t not in CONDITIONAL:
                bad.append("cond edge onto an unregistered conditional %s -> %s" % (k, t))
            if tk == "authorization" and need != P:
                bad.append("authorization edge not pass: %s -> %s" % (k, t))
            if need == D and t not in DONE_OK:
                bad.append("done edge onto a capability, not registered evidence: %s -> %s" % (k, t))
            if need == RC and G[t]["kind"] != "receipt":
                bad.append("receipt edge not onto a registered receipt endpoint: %s -> %s" % (k, t))
            if need == DISP and v["kind"] != "receipt":
                bad.append("disp edge outside a receipt endpoint: %s -> %s" % (k, t))
        for p in v.get("producers", []):
            if p not in G:
                bad.append("unknown producer %s of %s" % (p, k))
    if any(b.startswith(("unknown dependency", "unknown producer", "operations not declared")) for b in bad):
        return bad
    if topo(G) is None:
        return ["cycle in dependencies"]
    memo = {}
    try:
        for k in G:
            capability(G, k, memo)
    except ValueError as e:
        return [str(e)]
    for a, b in absent:
        if b in memo[a]:
            bad.append("must not require: %s -> %s" % (a, b))
    for a, b in present:
        if b not in memo[a]:
            bad.append("must require: %s -> %s" % (a, b))
    ras = {k for k, v in G.items() if v["kind"] == "authorization"}
    for k, v in G.items():
        ops = O.get(k, set())
        unknown = ops - MODEL_OPS - STATIC_OPS
        if unknown:
            bad.append("undeclared operations %s: %s" % (k, sorted(unknown)))
        if ops and v["kind"] != "task":
            bad.append("a non-task node declares operations: " + k)
        model = bool(ops & MODEL_OPS)
        direct = {d["on"] for d in v["deps"]} & ras
        want = CAMPAIGN.get(k, set())
        if model and direct != want:
            bad.append("run authorizations of %s are %s, its registered campaign is %s" % (k, sorted(direct), sorted(want)))
        if not model and direct and v["kind"] == "task":
            bad.append("static task carries a run authorization: " + k)
        if model and not {"D1", "D2"} <= memo[k]:
            bad.append("model task without D1 and D2: " + k)
        if v["kind"] in ("task", "authorization") and "PLAN_CLOSED" not in memo[k]:
            bad.append("does not rest on planning closure: " + k)
        for op in ops:
            for req in REQUIRES.get(op, []):
                if req == "FLOOR":
                    req = FLOOR.get(k, "B3")
                if req not in memo[k] and (op, k, req) not in REQUIRE_EXCEPT:
                    bad.append("%s does %s but does not rest on %s" % (k, op, req))
        if ROLE.get(k) in OPEN_ROLES:
            leak = sorted(x for x in possible_info(G, k) if ROLE.get(x) in RESTRICTED_ROLES)
            if leak:
                bad.append("%s node %s can receive restricted information from %s" % (ROLE[k], k, ", ".join(leak)))
    for k, v in G.items():
        if v["kind"] == "receipt" and k not in DECLASSIFY:
            bad.append("receipt endpoint not registered as a declassifier: " + k)
        if ROLE.get(k) == "declass" and k not in DECLASSIFY:
            bad.append("unregistered declassifier: " + k)
    for k in DECLASSIFY:
        if k not in G or ROLE.get(k) != "declass":
            bad.append("registered declassifier missing or not marked: " + k)
    produced_kinds = {}
    for k, kinds in PRODUCES.items():
        for kd in kinds:
            produced_kinds.setdefault(kd, set()).add(k)
    for k, v in G.items():
        if v["kind"] != "input":
            continue
        prods = v.get("producers", [])
        kind = INPUT_KIND.get(k)
        if kind is None:
            bad.append("input without a registered kind: " + k)
            continue
        if not prods:
            bad.append("input without producers: " + k)
        if len(prods) != len(set(prods)):
            bad.append("duplicate producer of " + k)
        for p in prods:
            if G.get(p, {}).get("kind") not in ("task", "predicate", "trophy"):
                bad.append("producer of %s is not a task, predicate or awarded claim: %s" % (k, p))
            elif kind not in PRODUCES.get(p, set()):
                bad.append("producer %s of %s does not emit kind %s" % (p, k, kind))
        missing = produced_kinds.get(kind, set()) - set(prods)
        if missing and kind not in SHARED_KINDS:
            bad.append("%s omits registered producers of kind %s: %s" % (k, kind, sorted(missing)))
        if {d["on"] for d in v["deps"]} & set(prods):
            bad.append("input depends on its own producer: " + k)
        rec = [p for p in prods if reaches(G, p, k)]
        for p in rec:
            if (k, p) not in VERSION_CHAINS:
                bad.append("unregistered recursive producer %s of %s" % (p, k))
        if prods and len(rec) == len(prods):
            bad.append("input with no base producer: " + k)
    for k in G:
        if "pack" in O.get(k, set()) and "strict_file" not in PRODUCES.get(k, set()):
            bad.append("packing task %s registers no strict_file output" % k)
    return bad


# ================================================================ lawful schedules
def simulate(G, forced=None, decisions=None):
    """A lawful schedule: decisions and authorizations PASS unless overridden; every node that becomes
    ready runs and PASSes unless forced; an input passes when a legal producer passed. Returns states;
    a node never reached has no state."""
    forced = dict(forced or {})
    st = {}
    for k, v in G.items():
        if v["kind"] == "decision":
            st[k] = (decisions or {}).get(k, "PASS")
    changed = True
    while changed:
        changed = False
        for k, v in G.items():
            if k in st:
                continue
            if not all(edge_ok(d["need"], st.get(d["on"])) for d in v["deps"]):
                continue
            if v["kind"] == "input" and not any(st.get(p) == "PASS" for p in v.get("producers", [])):
                continue
            if v["kind"] == "receipt":
                st[k] = "PASS"
            else:
                st[k] = forced.get(k, "PASS")
            changed = True
    return st


def edge_ok(need, s):
    if need == P:
        return s == "PASS"
    if need == C:
        return s in ("PASS", "NOT_APPLICABLE")
    if need in (D, RC):
        return s in TERMINAL
    if need == DISP:
        return s in TERMINAL or s == TECH
    raise ValueError("unknown dependency type: " + str(need))


def can_run(st, k, G=None):
    G = G or N
    return all(edge_ok(d["need"], st.get(d["on"])) for d in G[k]["deps"])


# ================================================================ run
if __name__ == "__main__":
    problems = check(N, OPS)
    for p_ in problems:
        print("FAIL " + p_)
    assert not problems, "static checks failed"
    Path(__file__).with_name("workflow.json").write_text(json.dumps(
        {k: dict(v, ops=sorted(OPS[k]), role=ROLE[k], produces=sorted(PRODUCES.get(k, ()))) for k, v in N.items()},
        indent=1) + "\n")
    kinds = {}
    for v in N.values():
        kinds[v["kind"]] = kinds.get(v["kind"], 0) + 1
    print("Graph: %d nodes (%s), %d dependencies, no cycle." % (
        len(N), ", ".join("%d %s" % (n, k) for k, n in sorted(kinds.items())), sum(len(v["deps"]) for v in N.values())))
    print("Static: %d independence checks, %d required capabilities; %d model tasks, each with its registered campaign, "
          "D1, D2 and planning closure; every operation's requirements met; every done edge onto registered evidence; "
          "every typed input's producers of the right kind; no development or steward node can receive restricted "
          "information except through %d registered declassifiers." % (
              len(ABSENT), len(PRESENT), sum(1 for k in N if OPS[k] & MODEL_OPS), len(DECLASSIFY)))

    MUTATIONS = []

    def mutation(name, expect):
        def wrap(fn):
            MUTATIONS.append((name, expect, fn))
            return fn
        return wrap

    def edge(G, a, b, need):
        next(e for e in G[a]["deps"] if e["on"] == b)["need"] = need

    def add(G, a, b, need=P):
        G[a]["deps"].append({"on": b, "need": need})

    def swap(G, a, old, new):
        next(e for e in G[a]["deps"] if e["on"] == old)["on"] = new

    M = [
        # the first reviewer's eleven, carried forward
        ("a screen depends on a counted parent score", "can receive restricted information from A1.3parent",
         lambda G, O: add(G, "SCREEN.static", "A1.3parent", D)),
        ("A4.7 waits for the T4 verdict", "dev node A4.7 can receive restricted information",
         lambda G, O: add(G, "A4.7", "T4", P)),
        ("a transfer's run authorization accepts FAIL", "authorization edge not pass: A5.lfm3.conv",
         lambda G, O: edge(G, "A5.lfm3.conv", "RA_transfer", D)),
        ("X2_FILE omits A4.2", "X2_FILE omits registered producers", lambda G, O: G["X2_FILE"]["producers"].remove("A4.2")),
        ("A4.7 reads A4.5's score directly", "receipt edge not onto a registered receipt endpoint: A4.7 -> A4.5score", lambda G, O: swap(G, "A4.7", "A4.5.done", "A4.5score")),
        ("a KL task with no floor", "X.kl does kl but does not rest on B3",
         lambda G, O: (G.__setitem__("X.kl", {"what": "x", "kind": "task", "deps": [{"on": "RA_diag", "need": P},
                                              {"on": "PLAN_CLOSED", "need": P}]}), O.__setitem__("X.kl", {"fwd", "kl"}),
                       CAMPAIGN.__setitem__("X.kl", {"RA_diag"}))),
        ("training text loses the frozen teacher", "must require: A1.5 -> A1.1",
         lambda G, O: [G[n].__setitem__("deps", [d for d in G[n]["deps"] if d["on"] != "A1.1"]) for n in ("A1.5", "A1.5gen")]),
        ("an unregistered recursive producer", "unregistered recursive producer A4.6sel of START_SEL",
         lambda G, O: G["START_SEL"]["producers"].append("A4.6sel")),
        ("a selection task without the selection lock", "A3.sel does selV but does not rest on V_READY",
         lambda G, O: G["A3.sel"].__setitem__("deps", [d for d in G["A3.sel"]["deps"] if d["on"] not in ("F1s", "V_READY")])),
        ("a development task can see H", "dev node A4.4 can receive restricted information",
         lambda G, O: add(G, "A4.4", "H_CONFIRM", D)),
        ("an unknown edge type", "unknown edge type A4.4", lambda G, O: G["A4.4"]["deps"][0].__setitem__("need", "maybe")),
        # the second reviewer's eighteen (review of 74d9b2c, section 1)
        ("01 A3.1 accepts a failed recovery lock", "done edge onto a capability, not registered evidence: A3.1 -> L_rec",
         lambda G, O: edge(G, "A3.1", "L_rec", D)),
        ("02 role test after a rejected role lock", "done edge onto a capability, not registered evidence: B13.lfm3.roletest -> B13.lfm3.rolelock",
         lambda G, O: edge(G, "B13.lfm3.roletest", "B13.lfm3.rolelock", D)),
        ("03 role test under the data campaign", "run authorizations of B13.lfm3.roletest are ['RA_data']",
         lambda G, O: swap(G, "B13.lfm3.roletest", "RA_map", "RA_data")),
        ("04 static fingerprint reads counted results", "dev node A2.1 can receive restricted information from A1.3parent",
         lambda G, O: add(G, "A2.1", "A1.3parent", D)),
        ("05 frozen training reads comparator results", "dev node A4.5train can receive restricted information",
         lambda G, O: add(G, "A4.5train", "T6_CMP", D)),
        ("06 family data reads an early audit", "dev node A5.lfm3.gen can receive restricted information from B13.lfm2.gen",
         lambda G, O: add(G, "A5.lfm3.gen", "B13.lfm2.gen", D)),
        ("07 receipt from a trophy", "receipt edge not onto a registered receipt endpoint: A4.7 -> T4",
         lambda G, O: add(G, "A4.7", "T4", RC)),
        ("08 a decision produces a pilot pair", "producer of PILOT_PAIR is not a task, predicate or awarded claim: D1",
         lambda G, O: G["PILOT_PAIR"]["producers"].append("D1")),
        ("09 the original Boole score anchors the projected lineage", "producer A1.3rel.boole of ANCHOR_R does not emit kind anchor_rec",
         lambda G, O: G["ANCHOR_R"]["producers"].append("A1.3rel.boole")),
        ("10 a packer and its X2 registration removed together", "X2_FILE omits registered producers of kind strict_file: ['A4.1Lr']",
         lambda G, O: (O["A4.1Lr"].discard("pack"), G["X2_FILE"]["producers"].remove("A4.1Lr"))),
        ("11 a decision produces a recipe", "producer of RECIPE_SEL is not a task, predicate or awarded claim: D5",
         lambda G, O: G["RECIPE_SEL"]["producers"].append("D5")),
        ("12 an operations record is missing", "operations not declared (even an empty set) for A2.1",
         lambda G, O: O.pop("A2.1")),
        ("13 comparator scoring accepts failed core integrity", "done edge onto a capability, not registered evidence: T6_CMP -> RULER_INTEGRITY_CORE",
         lambda G, O: add(G, "T6_CMP", "RULER_INTEGRITY_CORE", D)),
        ("14 fresh recovery training reads parent results", "dev node A3.confirm can receive restricted information from A1.3parent",
         lambda G, O: add(G, "A3.confirm", "A1.3parent", D)),
        ("15 native map reads parent results", "dev node B7native can receive restricted information from A1.3parent",
         lambda G, O: add(G, "B7native", "A1.3parent", D)),
        ("16 a decision produces a role result", "producer of ROLE_RESULT is not a task, predicate or awarded claim: D12",
         lambda G, O: G["ROLE_RESULT"]["producers"].append("D12")),
        ("17 a duplicate producer", "duplicate producer of PILOT_PAIR", lambda G, O: G["PILOT_PAIR"]["producers"].append("RTN")),
        ("18 cond on an unconditional decision", "cond edge onto an unregistered conditional B13.lfm3.rolelock -> D12",
         lambda G, O: edge(G, "B13.lfm3.rolelock", "D12", C)),
        # the first reviewer's new ones for this round
        ("a mandatory step and its producer entry removed together", "PILOT_PAIR omits registered producers",
         lambda G, O: G["PILOT_PAIR"]["producers"].remove("A4.1")),
        ("a decision declares operations", "a non-task node declares operations: D3", lambda G, O: O.__setitem__("D3", {"fwd"})),
        ("an LFM3 score without the LFM2 receipt", "must not require",
         lambda G, O: add(G, "A5.lfm3.score", "A5.lfm2.score", P)),
        ("LFM2 scored on a failed denominator", "done edge onto a capability, not registered evidence: A5.lfm2.score -> FAM_INTEGRITY.lfm2",
         lambda G, O: edge(G, "A5.lfm2.score", "FAM_INTEGRITY.lfm2", D)),
        ("H confirmation without its admission", "H_CONFIRM does scoreH but does not rest on H_ADMIT",
         lambda G, O: G["H_CONFIRM"].__setitem__("deps", [d for d in G["H_CONFIRM"]["deps"] if d["on"] != "H_ADMIT"])),
        ("an unregistered declassifier", "registered declassifier missing or not marked",
         lambda G, O: ROLE.__setitem__("F2", "dev")),
        ("a development node depends on a restricted archive", "dev node B12 can receive restricted information",
         lambda G, O: add(G, "B12", "X5", P)),
        ("a planning-closure edge removed from a root task", "does not rest on planning closure: B1",
         lambda G, O: G["B1"].__setitem__("deps", [d for d in G["B1"]["deps"] if d["on"] != "PLAN_CLOSED"])),
        ("disp used outside a receipt endpoint", "disp edge outside a receipt endpoint: T5a",
         lambda G, O: edge(G, "T5a", "A5.lfm2.score", DISP)),
        ("a family child loses its own floor registration", "CHILD.lfm2.sites does interv but does not rest on B3",
         lambda G, O: FLOOR.pop("CHILD.lfm2.sites")),
    ]
    for name, expect, fn in M:
        G2, O2 = copy.deepcopy(N), copy.deepcopy(OPS)
        saved = (dict(ROLE), {k: set(v) for k, v in CAMPAIGN.items()}, dict(FLOOR))
        fn(G2, O2)
        try:
            found = check(G2, O2)
        except Exception as e:                    # an exception is not a rejection
            found = ["EXCEPTION " + repr(e)]
        ROLE.clear(); ROLE.update(saved[0]); CAMPAIGN.clear(); CAMPAIGN.update(saved[1])
        FLOOR.clear(); FLOOR.update(saved[2])
        hit = [c for c in found if expect in c]
        print(("PASS " if hit else "FAIL ") + "rejects: " + name + (" (" + hit[0] + ")" if hit else " " + repr(found[:2])))
        assert hit, name

    # ------------------------------------------------ readiness rules
    base = simulate(N)
    R = []
    R.append(("Before planning closes, no task runs",
              not any(N[k]["kind"] == "task" for k in simulate(N, decisions={"PLAN_CLOSED": "BLOCKED_OWNER"})
                      if k in N and N[k]["kind"] == "task")))
    R.append(("With every decision ruled, every node is reachable on a lawful schedule",
              not [k for k in N if k not in base]))
    try:
        edge_ok("maybe", "PASS")
        R.append(("An unknown edge type is an error", False))
    except ValueError:
        R.append(("An unknown edge type is an error", True))
    R.append(("A rejected decision is no permission: D8 FAIL blocks A1.1",
              "A1.1" not in simulate(N, decisions={"D8": "FAIL"})))
    R.append(("D8 NOT_APPLICABLE lets A1.1 run", "A1.1" in simulate(N, decisions={"D8": "NOT_APPLICABLE"})))
    R.append(("A missing run authorization blocks its model tasks",
              "A1.2c" not in simulate(N, forced={"RA_ref": "BLOCKED_OWNER"})))
    R.append(("A receipt endpoint passes on a registered technical disposition",
              "A5.lfm3.score" in simulate(N, forced={"A5.lfm2.score": TECH})))
    for name, ok in R:
        print(("PASS " if ok else "FAIL ") + name)
    assert all(ok for _, ok in R)

    # ------------------------------------------------ noninterference
    restricted = [k for k in N if ROLE[k] in RESTRICTED_ROLES and N[k]["kind"] in ("task", "predicate")]
    leaks = []
    for r in restricted:
        a, b = simulate(N, forced={r: "PASS"}), simulate(N, forced={r: "FAIL"})
        for x in N:
            if ROLE[x] in OPEN_ROLES and (x in a) != (x in b):
                via = [z for z in DECLASSIFY if r in anc_plain(N, z) and (z == x or z in anc_plain(N, x))]
                if not via:
                    leaks.append((r, x))
    print(("PASS " if not leaks else "FAIL ") + "Noninterference: flipping each of %d restricted outcomes changes no "
          "development or steward schedule except through a registered declassifier" % len(restricted))
    assert not leaks, leaks[:5]

    # ------------------------------------------------ scenarios on lawful schedules
    def runs(k, **forced):
        return k in simulate(N, forced=forced)
    S = [
        ("Historical band fails, integrity passes: T2 still scored", runs("T2score", T0="FAIL")),
        ("Stock runtime cannot load the strict file: floors and confirmation go on",
         runs("A4.1", **{"A1.2c": "FAIL"}) and runs("A4.5score", **{"A1.2c": "FAIL"})),
        ("No compatible published dictionary: ledger and overlay still run",
         runs("B5native", B4p="FAIL") and runs("B5overlay", B4p="FAIL")),
        ("No X4: the plain race, confirmation and F2 still run",
         runs("A4.4", B12="FAIL") and runs("A4.5score", B12="FAIL") and runs("F2", B12="FAIL")),
        ("T4 fails but the recipe qualifies: F2 runs", runs("F2", T4="FAIL")),
        ("LFM2's transfer fails: LFM3 is still scored", runs("A5.lfm3.score", **{"A5.lfm2.score": "FAIL"})),
        ("LFM2 cannot be scored at all: a registered technical disposition still lets LFM3 be scored",
         runs("A5.lfm3.score", **{"A5.lfm2.score": TECH}) and not runs("T5a", **{"A5.lfm2.score": TECH})),
        ("LFM2's parent denominator is invalid: no LFM2 student or comparator score; LFM3 goes on",
         not runs("A5.lfm2.score", **{"FAM_INTEGRITY.lfm2": "FAIL"}) and not runs("T6_CMP.lfm2", **{"FAM_INTEGRITY.lfm2": "FAIL"})
         and runs("A5.lfm3.conv", **{"FAM_INTEGRITY.lfm2": "FAIL"})),
        ("The 350M engineering check fails: both primary conversions wait, parent audits go on",
         not runs("A5.lfm2.conv", **{"A5.check350": "FAIL"}) and runs("A5.lfm2.parent", **{"A5.check350": "FAIL"})
         and runs("B13.lfm2.gen", **{"A5.check350": "FAIL"})),
        ("No LFM comparator or floor is scored before the primary attempt of its family",
         "A5.lfm2.done" in anc_plain(N, "T6_CMP.lfm2") and "A5.lfm2.done" in anc_plain(N, "A5.lfm2.floorscore")),
        ("One site fails to close: X4, parent paths, other sites and LFM maps go on",
         runs("B12", **{"B8.confirm": "FAIL"}) and runs("B10parent", **{"B8.confirm": "FAIL"})
         and runs("B13.lfm2.close", **{"B8.confirm": "FAIL"})),
        ("Conversion never qualifies: parent paths, MAP-M4 and the LFM maps go on",
         runs("MAP-M4", QUAL="FAIL") and runs("MAP-LFM3", QUAL="FAIL")),
        ("No recovery winner: the formula board and transfer go on",
         runs("F2", **{"A3.sel": "FAIL"}) and not runs("A3.confirm", **{"A3.sel": "FAIL"})),
        ("Recovery training starts before any ruler score, F0 or S4",
         not ({"A1.3parent", "F0", "A2.3"} & anc_plain(N, "A3.1"))),
        ("Evaluator not approved: no counted score; foundation work runs",
         not runs("A1.3parent", EVALUATOR="FAIL") and runs("A1.2build", EVALUATOR="FAIL") and runs("B1", EVALUATOR="FAIL")),
        ("Steward boundary fails: no protected manifest, screen or H; the codec and byte work run",
         not runs("RULER_ITEMS", STEWARD_READY="FAIL") and not runs("H_ALLOC", STEWARD_READY="FAIL")
         and runs("A1.2layout", STEWARD_READY="FAIL")),
        ("Boole projection not admitted: PrismML recovery goes on, the Boole branch waits",
         not runs("A3.4", **{"A2.4adm": "FAIL"}) and runs("A3.ckptsel", **{"A2.4adm": "FAIL"})),
        ("PrismML's import fails: floors, confirmation, parent paths, Boole's view, audit and projection go on;"
         " PrismML recovery, T1, T4 and T0 wait",
         all(runs(k, **{"A1.2import.prism": "FAIL"}) for k in ("A4.1", "T2score", "A4.5score", "B10parent", "B4d.boole",
                                                              "B11.boole", "A2.4", "A1.4"))
         and not any(runs(k, **{"A1.2import.prism": "FAIL"}) for k in ("A3.1", "T1", "T4", "T0"))),
        ("Core integrity fails: every counted Qwen score waits",
         not any(runs(k, RULER_INTEGRITY_CORE="FAIL") for k in ("T2score", "A4.5score", "A1.3rel.prism", "A3.score",
                                                                 "B10parent", "H_CONFIRM"))),
        ("A static-only admission path completes D without a model screen", runs("B2", **{"B2.screen": "FAIL"})),
        ("An unpinned reference set blocks every screen; an unscreened batch never enters T",
         not runs("SCREEN", EXCLUSION_LOCK="FAIL") and not runs("A1.5", **{"A1.5desc": "FAIL", "SCREEN": "FAIL",
                                                                              "SCREEN.static": "FAIL"})),
        ("LFM2's map stays open: LFM3's map goes on", runs("MAP-LFM3", **{"B13.lfm2.close": "FAIL"})),
        ("An LFM file is audited against its own family atlas, with no Qwen role", runs("B11", **{"B8.roletest": "FAIL"})),
        ("A rung needs its anchor; the cohort is scored without it",
         not runs("R-rungs", **{"A3.anchor.boole": "FAIL", "A1.3rel.prism": "FAIL"})
         and runs("A3.score", **{"A3.anchor.boole": "FAIL", "A1.3rel.prism": "FAIL"})),
        ("A formula rung and the first qualification need the canonical floor's score; confirmation does not",
         not runs("F-rungs", T2score="FAIL") and not runs("QUAL", T2score="FAIL") and runs("A4.5score", T2score="FAIL")),
        ("A failed start comparison leaves plain race arms and the E_init arm running",
         runs("A4.4arm0", **{"A4.startsel": "FAIL"}) and runs("A4.6einit", **{"A4.startsel": "FAIL"})),
        ("A child map needs its own closure, not the parent's", not runs("MAP-CHILD", **{"CHILD.qwen.joint": "FAIL"})
         and runs("MAP-CHILD", B9="FAIL")),
        ("Semantic wiring counts only validated roles", not runs("MAP-WIRING", **{"B8.roletest": "FAIL"})),
        ("H confirmation needs its own admission", not runs("H_CONFIRM", H_ADMIT="FAIL")),
        ("A first confirmation at 99% earns T8 with no further campaign",
         "A4.7" not in capability(N, "T8", {}) and runs("T8", **{"A4.7": "FAIL", "A4.7sel": "FAIL"})),
        ("A finished scientific FAIL keeps its consumers that accept evidence",
         runs("A4.4", **{"A4.2": "FAIL"}) and runs("A2.4adm", **{"A2.4": "FAIL"})),
    ]
    for name, ok in S:
        print(("PASS " if ok else "FAIL ") + name)
    assert all(ok for _, ok in S)
    closed = simulate(N)
    first = sorted(k for k in N if N[k]["kind"] == "task" and all(
        d["on"] in ("PLAN_CLOSED",) or N[d["on"]]["kind"] == "decision" for d in N[k]["deps"]))
    print("Dependency readiness once planning is closed and decisions are ruled (no authorization implied):",
          ", ".join(first))
    print("All checks passed. Static and synthetic only; no model was run.")
