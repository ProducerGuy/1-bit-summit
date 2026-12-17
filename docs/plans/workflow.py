"""The execution graph of both tracks, checked against a separately reviewed contract (contract.py).

Run with: python3 workflow.py
It writes workflow.json beside itself and prints the check results. Standard library only.

What this file is, and is not. It is an executable specification of the plan's contracts at three
levels, reported separately: (1) static declaration conformance of the graph against the reviewed
contract; (2) optimistic abstract reachability on lawful schedules; (3) a small synthetic instance
harness for identity joins, complete sets and version chains. It is not the production gate and
proves no operating-system isolation; the gate enforces the same contract per instance at every
process boundary (shared-rules.md, sections 2C and 2E). No model is run.

The contract (contract.py) is a separate reviewed file: roles and the flow matrix, operation rules,
per-node obligations (role, scope, operations, campaign, outputs, floor), the exact policy for every
non-pass edge, declassifier and receipt contracts, optional dispositions and complete-set
universes. This file declares the graph; the checker compares every declaration with the contract
and reports any missing, extra or different entry by name, with no defaults. The contract's SHA-256
is recorded in contract.sha256; a contract change without a recorded amendment fails the run.

Edge types:
  pass     the predecessor is PASS (approval, lock, admission, integrity result, certificate)
  cond     a registered conditional decision (contract.CONDITIONAL): PASS, or NOT_APPLICABLE
  done     the exact (consumer, predecessor) pair is in contract.EDGE_POLICY with its allowed
           statuses: valid terminal scientific evidence, and UNAVAILABLE only where the policy
           names an optional disposition
  receipt  onto a registered receipt endpoint only, by a registered recipient
  disp     only from a receipt endpoint onto its own request's disposition
  outcome  only from a disposition onto its registered scored source: read when terminal, never awaited
Requests, dispositions and receipts (C1 of the review of d47cbc8): each registered request (REQ)
gets a restricted disposition (DISP) that is either the scientific record of its scored source or,
once nothing else can happen, an explicit operational disposition (blocked prerequisite, invalid
denominator, unusable artifact, exhausted retries, owner stop). The receipt (RECEIPT) depends only
on its disposition and emits the same fixed, status-free schema at the registered slot.

Three results are reported separately. Static: conformance to the contract plus the hand-written rules
(operation capabilities, data consumption, floors, packing, role pins, flow, declassifier contracts,
receipts, family and lineage scope, required and prohibited capabilities, Track A's freedom from map
work). Mutations: each broken graph is rejected twice, once as submitted and once with every generated
contract table regenerated from the broken graph, where the named hand-written rule must still catch it.
Schedules and the instance harness: lawful-schedule scenarios, noninterference across pass, fail,
technical failure and never-run outcomes, and synthetic identity, complete-set and version-chain checks.
"""
import copy
import hashlib
import json
from pathlib import Path

P, C, D, RC, DISP = "pass", "cond", "done", "receipt", "disp"
EDGE_TYPES = {P, C, D, RC, DISP}
TERMINAL = {"PASS", "FAIL", "INCONCLUSIVE"}
FAMS = ("lfm2", "lfm3")
ALLF = ("qwen",) + FAMS

N, DECL = {}, {}


def node(i, what, deps=(), kind="task", role="dev", fam=None, lin=None, ops=(), ra=(), out=(), producers=None,
         floor=None):
    assert i not in N, ("duplicate", i)
    N[i] = {"what": what, "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps] + [{"on": r, "need": P}
                                                                                            for r in ra]}
    if producers is not None:
        N[i]["producers"] = list(producers)
    DECL[i] = {"role": role, "fam": fam, "lin": lin, "ops": set(ops), "ra": set(ra), "out": set(out), "floor": floor}


def task(i, what, deps=(), **k):
    node(i, what, deps, kind="task", **k)


IKIND = {}


def inp(i, what, deps, producers, ik=None, **k):
    """A typed input; ik is its artifact kind (inferred later when every producer emits exactly one shared kind)."""
    node(i, what, deps, kind="input", producers=producers, **k)
    IKIND[i] = ik


def pred(i, what, deps, **k):
    node(i, what, deps, kind="predicate", **k)


def claim(i, what, deps, role="adjudicator", **k):
    node(i, what, deps, kind="trophy", role=role, **k)


def request(rid, what, deps, source, recipients_note, fam=None):
    """A registered request, its restricted disposition and its fixed-schema receipt."""
    node("REQ." + rid, "registered request: " + what, deps, kind="request", role="control", fam=fam)
    node("DISP." + rid, "disposition of " + rid + ": scientific record or explicit operational disposition",
         [("REQ." + rid, P), (source, "outcome")], kind="disposition", role="control", fam=fam)
    node("RECEIPT." + rid, "fixed-schema status-free receipt of " + rid + " (" + recipients_note + ")",
         [("DISP." + rid, DISP)], kind="receipt", role="declass", fam=fam)


EDGE_TYPES.add("outcome")    # only from a disposition onto its scored source: terminal, or nothing yet

# ================================================================ decisions, closure, boundaries
node("PLAN_CLOSED", "planning closed: both reviewers report no defect on one commit; the owner acknowledges",
     kind="decision", role="dev")
for d in ["D%d" % k for k in range(1, 16)]:
    node(d, "decision " + d, kind="decision")
node("AUDIT_AUTH", "the Qwen benchmark-path audit context is approved", kind="decision")
node("AUDIT_AUTH_LFM", "the LFM family audit campaign is approved (D14's only early exception)", kind="decision")
node("AUDIT_ONLY_AUTH", "sealed benchmark audits of otherwise unscored eligible artifacts are approved",
     kind="decision")
task("STEWARD_READY", "steward environment installed, boundary tested synthetically", [("D13", P)])
task("EVALUATOR", "isolated evaluator installed, boundary tested with planted forbidden records",
     [("D13", P), ("A1.3build", P)])
task("AUDITOR_READY", "path-audit context installed, boundary tested", [("D13", P)])
task("RESERVE_AUDITOR_READY", "reserve-audit context installed, boundary tested", [("D13", P)])
RA = ["RA_ref", "RA_data", "RA_pilot", "RA_diag", "RA_recovery", "RA_race", "RA_eval", "RA_map", "RA_transfer",
      "RA_repl"]
for c in RA:
    node(c, "run authorization template " + c, [("D1", P), ("D2", P)], kind="authorization")

# ================================================================ bytes, protected items, screening, admissions
task("B1", "byte inventory, hand-off X0", out={"byte_inventory"})
claim("MAP-M0", "byte inventory complete", [("B1", P)], role="dev")
task("RULER_ITEMS", "protected item manifest inside the steward environment", [("D4", P), ("STEWARD_READY", P)],
     role="steward_priv")
node("RULER_ITEMS.pub", "opaque random identity receipt of the protected item manifest", [("RULER_ITEMS", P)],
     kind="task", role="declass")
task("EXCLUSION_LOCK", "protected reference, detectors and controls pinned", [("RULER_ITEMS", P)], role="steward_priv")
node("EXCLUSION.pub", "opaque identity receipt of the exclusion lock", [("EXCLUSION_LOCK", P)], kind="task",
     role="declass")
task("SCREEN.static", "file-only screening subjob over registered source batches",
     [("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv")
task("SCREEN", "model-assisted screening subjob over registered source batches",
     [("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", ops={"embed"}, ra=["RA_data"])
task("SYNTH_FIX", "synthetic parity and engineering fixtures, no real text")
task("LABEL_TOOL", "local labelling model pinned and admitted for map labels", [("D10", P)],
     out={"label_tool"})
ADM = [  # (input id, kind, family, producers)
    ("ADMIT_PROMPTS", "prompt_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_D", "d_admission", "qwen", ["SCREEN", "SCREEN.static", "B2.screen"]),
    ("CALIB_T", "calib_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_TRAW", "raw_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_VPILOT", "vpilot_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_ENG", "eng_admission", "lfm2", ["SCREEN.static"]),
    ("PROXY_ADMIT", "proxy_admission", None, ["SCREEN.static"]),
    ("FIXTURE", "fixture_admission", None, ["SYNTH_FIX", "SCREEN.static"])]
for f in FAMS:
    ADM += [("ADMIT_PROMPTS." + f, "prompt_admission", f, ["SCREEN", "SCREEN.static"]),
            ("ADMIT_D." + f, "d_admission", f, ["SCREEN", "SCREEN.static"]),
            ("CALIB_T." + f, "calib_admission", f, ["SCREEN", "SCREEN.static"])]
ADM = [(i, k_ + "_" + (fam or "any"), fam, pr) for i, k_, fam, pr in ADM]
for i, kind_, fam, prods in ADM:
    # synthetic fixtures need no exclusion lock; a real-text fixture comes only through the static screen, which does
    inp(i, "admitted " + kind_.replace("_", " ") + (" (" + fam + ")" if fam else ""),
        [] if i == "FIXTURE" else [("EXCLUSION.pub", P)], prods,
        ik=kind_, role="declass", fam=fam)
    for p_ in prods:
        if p_ in DECL:
            DECL[p_]["out"].add(kind_)
task("B2.screen", "model-assisted screen of D's strata", [("B1", P), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)],
     role="steward_priv", ops={"embed"}, ra=["RA_data"], out={"d_admission_qwen"})
task("B2", "map corpus D split and hashed", [("B1", P), ("ADMIT_D", P)], fam="qwen")

# ================================================================ parent, parity, floor
task("B3.parity", "parity per candidate graph D8 needs, on admitted fixtures", [("B1", P), ("FIXTURE", P)],
     fam="qwen", ops={"fwdFix"}, ra=["RA_ref"])
task("A1.1", "effective parent certificate", [("B1", P), ("B3.parity", P), ("D8", C), ("FIXTURE", P)], fam="qwen",
     ops={"fwdFix"}, ra=["RA_ref"], out={"effective_parent"})
task("B3", "the floor on D, bound to the effective parent", [("B3.parity", P), ("A1.1", P), ("B2", P), ("ADMIT_D", P)],
     fam="qwen", ops={"fwd", "readD", "teacherQ"}, ra=["RA_ref"])
claim("MAP-M1", "exact rebuild and floor", [("B3", P)], role="dev", fam="qwen")

# ================================================================ codec, imports, strict artifacts
task("A1.2build", "generic strict codec and synthetic fixtures")
task("A1.2import.prism", "verified import of PrismML's file", [("A1.2build", P)], fam="qwen",
     out={"released_binary", "legal_fixed_file"})
task("A1.2import.boole", "verified import of Boole's file", [("A1.2build", P)], fam="qwen", out={"released_binary"})
task("A1.2import.tern", "verified import of the ternary release (C55 diagnostic)", [("A1.2build", P)], fam="qwen",
     out={"ternary_diagnostic"})
task("A1.2layout", "T1b on X0's actual layouts", [("A1.2build", P), ("B1", P)], fam="qwen")
task("RTN", "strict round-to-nearest file of the effective parent, the rounding floor",
     [("A1.2layout", P), ("A1.1", P)], fam="qwen", ops={"pack"},
     out={"strict_file", "legal_fixed_file", "start_candidate"})
task("A1.2c", "actual generation from a strict file in an unmodified upstream runtime",
     [("A1.2layout", P), ("RTN", P), ("FIXTURE", P)], fam="qwen", ops={"fwdFix"}, ra=["RA_ref"])
claim("T1", "T1a, T1b and T1c", [("A1.2import.prism", P), ("A1.2layout", P), ("A1.2c", P)], role="dev", fam="qwen")
for rel in ("prism", "boole"):
    task("A2.1cfg." + rel, rel + ": coordinate and configuration check per package",
         [("B1", P), ("A1.2import." + rel, P)], fam="qwen")
task("A2.3pre", "PrismML runtime preflight on admitted non-R fixtures",
     [("A2.1cfg.prism", P), ("A1.1", P), ("FIXTURE", P)], fam="qwen", ops={"fwdFix", "teacherQ"}, ra=["RA_ref"])
task("A2.3pre.boole", "Boole runtime preflight on admitted non-R fixtures",
     [("A2.1cfg.boole", P), ("A1.1", P), ("FIXTURE", P)], fam="qwen", ops={"fwdFix", "teacherQ"}, ra=["RA_ref"])

# ================================================================ ruler
task("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures (synthetic only)", [("D4", P)])
task("F0", "lock F0, core", [("A1.1", P), ("A1.2layout", P), ("A1.3build", P), ("RULER_ITEMS.pub", P), ("D3", P),
                             ("D4", P), ("D5", P), ("D15", P)], fam="qwen")
for rel, pre in (("prism", "A2.3pre"), ("boole", "A2.3pre.boole")):
    task("F0rel." + rel, "lock F0rel for " + rel, [("F0", P), ("A1.2import." + rel, P), ("A2.1cfg." + rel, P),
                                                   (pre, P)], fam="qwen")
SC = [("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("F0", P)]
task("A1.3parent", "score the pinned parent twice; its archive is the parent's generations",
     [("F0", P), ("EVALUATOR", P)], role="evaluator", fam="qwen", ops={"score"}, ra=["RA_eval"],
     out={"parent_archive"})
pred("RULER_INTEGRITY_CORE", "ten-task coverage, fixtures, parity and stored-form checks on the parent",
     [("A1.3parent", D)], role="evaluator", fam="qwen")
task("A1.3rel.prism", "score PrismML's released file", [("F0rel.prism", P)] + SC, role="evaluator", fam="qwen",
     lin="prism", ops={"score"}, ra=["RA_eval"],
     out={"anchor_rec_prism", "pred_rec_prism", "released_archive", "comparator_score"})
task("A1.3rel.boole", "score Boole's original file, a baseline, never the projected anchor", [("F0rel.boole", P)] + SC,
     role="evaluator", fam="qwen", ops={"score"}, ra=["RA_eval"], out={"released_archive", "comparator_score"})
task("A1.3tern", "C55 diagnostic: score the ternary release", [("A1.2import.tern", P)] + SC, role="evaluator",
     fam="qwen", ops={"score"}, ra=["RA_eval"])
pred("RULER_INTEGRITY", "the core plus both comparators' evidence",
     [("RULER_INTEGRITY_CORE", P), ("A1.3rel.prism", D), ("A1.3rel.boole", D)], role="evaluator", fam="qwen")
claim("T0", "integrity with all named baselines", [("RULER_INTEGRITY", P), ("D9", P)], fam="qwen")

# ================================================================ data T, V
task("F1p", "lock F1, pilot part", [("D2", P), ("D3", P)])
task("A1.5gen", "teacher generation from admitted prompts", [("A1.1", P), ("F1p", P), ("ADMIT_PROMPTS", P)],
     fam="qwen", ops={"gen", "teacherQ"}, ra=["RA_data"], out={"generated_batch"})
task("A1.5desc", "screen and target-cache admission of each generated batch",
     [("A1.5gen", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen", ops={"embed"},
     ra=["RA_data"], out={"target_admission"})
inp("ADMIT_TGEN", "admitted teacher-generated targets and cache", [("EXCLUSION.pub", P)], ["A1.5desc"],
    role="declass", fam="qwen")
task("A1.5", "training text ready: loss and gradient verification", [("ADMIT_TGEN", P), ("A1.1", P), ("F1p", P)],
     fam="qwen", ops={"train", "readT", "teacherQ"}, ra=["RA_pilot"])
task("A1.4write", "V_pilot and candidate reserve sources written independently")
inp("PILOT_PAIR", "a fixed legal comparator bound to the effective parent", [("A1.1", P)],
    ["RTN", "A1.2import.prism", "A4.1cov"], fam="qwen")
task("A1.4", "reserve pilot", [("F1p", P), ("A1.1", P), ("B3", P), ("ADMIT_VPILOT", P), ("A1.4write", P),
                               ("PILOT_PAIR", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "kl", "pilotV", "readD", "teacherQ"}, ra=["RA_pilot"])
task("A1.4draw", "V_select and V_audit design frozen from the pilot, panels drawn", [("A1.4", P)], fam="qwen")
inp("ADMIT_VFINAL", "admitted V_select and V_audit", [("EXCLUSION.pub", P), ("A1.4draw", P)],
    ["SCREEN", "SCREEN.static"], ik="vfinal_admission_qwen", role="declass", fam="qwen")
for p_ in ("SCREEN", "SCREEN.static"):
    DECL[p_]["out"].add("vfinal_admission_qwen")
task("V_READY", "V_select and V_audit admitted and allocated", [("A1.4draw", P), ("ADMIT_VFINAL", P)], fam="qwen")
task("F1s", "lock F1, selection part", [("V_READY", P), ("F1p", P)], fam="qwen")
task("A1.7", "training memory and throughput", [("F1p", P), ("A1.1", P), ("ADMIT_TGEN", P)], fam="qwen",
     ops={"train", "readT", "teacherQ"}, ra=["RA_pilot"])

# ================================================================ diagnostics
task("A2.1", "S2 forensics on PrismML's packages", [("A2.1cfg.prism", P)], fam="qwen")
task("A2.2", "S3 grouping check", [("A1.2build", P), ("B1", P)], fam="qwen")
task("A2.3", "S4 on PrismML's file", [("A2.3pre", P), ("B3", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "kl", "readD", "teacherQ"}, ra=["RA_diag"])
task("A2.3.boole", "S4 on Boole's file", [("A2.3pre.boole", P), ("B3", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "kl", "readD", "teacherQ"}, ra=["RA_diag"])
task("A2.4fp.boole", "S5 fingerprint of Boole against the parent", [("A2.1cfg.boole", P), ("B1", P)], fam="qwen")
pred("A2.4core", "S5 core: both fingerprints in common coordinates", [("A2.1", P), ("A2.4fp.boole", P)], fam="qwen")
task("A2.4fp.opt", "S5 optional tiers, each its own adapter", [("B1", P)], fam="qwen")
task("A2.4", "Boole tied projection and its loss on V_pilot", [("A1.1", P), ("A2.1cfg.boole", P), ("F1p", P),
     ("A1.4", P), ("ADMIT_VPILOT", P)], fam="qwen", lin="boole", ops={"fwd", "pilotV", "teacherQ", "pack"},
     ra=["RA_diag"], out={"strict_file"})
pred("A2.4adm", "Boole projection admitted, or NOT_ADMITTED with reason", [("A2.4", D)], fam="qwen", lin="boole")
task("A2.4swap", "bidirectional block swaps with matched controls", [("A1.1", P), ("A2.1cfg.prism", P), ("B3", P),
     ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "teacherQ", "interv"}, ra=["RA_diag"], floor="B3")

# ================================================================ recovery board, per lineage
task("L_rec", "recovery pre-data lock", [("A1.2layout", P), ("A1.5", P), ("F1p", P)], fam="qwen")
task("A3.1", "PrismML stage 1 from its verified import", [("L_rec", P), ("A2.1cfg.prism", P), ("ADMIT_TGEN", P)],
     fam="qwen", lin="prism", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "stage1_prism", "rec_cand_prism"})
task("A3.3gen.early", "on-policy batch from the registered initializer's student", [("L_rec", P),
     ("A2.1cfg.prism", P), ("ADMIT_PROMPTS", P)], fam="qwen", lin="prism", ops={"gen", "teacherQ"},
     ra=["RA_recovery"], out={"onpolicy_batch"})
task("A3.3desc.early", "descendant screen and target cache of each on-policy batch",
     [("A3.3gen.early", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen",
     ops={"embed"}, ra=["RA_data"], out={"onpolicy_admission_early"})
inp("ONPOL.early", "an admitted on-policy batch, early stage", [("EXCLUSION.pub", P)], ["A3.3desc.early"],
    role="declass", fam="qwen", lin="prism")
task("A3.3early", "on-policy stage from the registered initializer", [("L_rec", P), ("A2.1cfg.prism", P),
     ("ONPOL.early", P)], fam="qwen", lin="prism", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "rec_cand_prism"})
task("A3.4", "Boole stage 1 from its admitted projection", [("A2.4adm", P), ("L_rec", P), ("ADMIT_TGEN", P)],
     fam="qwen", lin="boole", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "stage1_boole", "rec_cand_boole"})
inp("STAGE1.prism", "a PrismML stage-1 checkpoint", [("L_rec", P)], ["A3.1"], fam="qwen", lin="prism")
inp("STAGE1.boole", "a Boole stage-1 checkpoint", [("L_rec", P)], ["A3.4"], fam="qwen", lin="boole")
for lin in ("prism", "boole"):
    task("A3.ckptsel." + lin, lin + ": stage-1 checkpoint selected on V_select",
         [("STAGE1." + lin, P), ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin=lin,
         ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_recovery"], out={"ckpt1_" + lin})
    inp("REC_CKPT1." + lin, lin + ": selected stage-1 checkpoint certificate", [("F1s", P)],
        ["A3.ckptsel." + lin], fam="qwen", lin=lin)
task("A3.2", "PrismML stage 2 from its selected A3.1 checkpoint", [("REC_CKPT1.prism", P), ("L_rec", P),
     ("ADMIT_TGEN", P)], fam="qwen", lin="prism", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "stage2_prism", "rec_cand_prism"})
inp("STAGE2.prism", "a PrismML stage-2 checkpoint", [("L_rec", P)], ["A3.2"], fam="qwen", lin="prism")
task("A3.ckptsel.prism2", "PrismML stage-2 checkpoint selected on V_select",
     [("STAGE2.prism", P), ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin="prism",
     ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_recovery"], out={"ckpt2_prism"})
inp("REC_CKPT2.prism", "selected PrismML stage-2 checkpoint certificate", [("F1s", P)], ["A3.ckptsel.prism2"],
    fam="qwen", lin="prism")
task("A3.3gen.late", "on-policy batch from the selected A3.2 student", [("REC_CKPT2.prism", P), ("L_rec", P),
     ("ADMIT_PROMPTS", P)], fam="qwen", lin="prism", ops={"gen", "teacherQ"}, ra=["RA_recovery"],
     out={"onpolicy_batch"})
task("A3.3desc.late", "descendant screen and target cache, late stage",
     [("A3.3gen.late", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen",
     ops={"embed"}, ra=["RA_data"], out={"onpolicy_admission_late"})
inp("ONPOL.late", "an admitted on-policy batch, late stage", [("EXCLUSION.pub", P)], ["A3.3desc.late"],
    role="declass", fam="qwen", lin="prism")
task("A3.3late", "on-policy stage from the selected A3.2 checkpoint", [("REC_CKPT2.prism", P), ("L_rec", P),
     ("ONPOL.late", P)], fam="qwen", lin="prism", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "rec_cand_prism"})
task("A3.4b", "Boole stage 2 from its selected stage-1 checkpoint", [("REC_CKPT1.boole", P), ("A2.4adm", P),
     ("L_rec", P), ("ADMIT_TGEN", P)], fam="qwen", lin="boole", ops={"train", "readT", "teacherQ", "pack"},
     ra=["RA_recovery"], out={"strict_file", "rec_cand_boole"})
inp("REC_CAND.prism", "a PrismML-lineage candidate", [("L_rec", P)], ["A3.1", "A3.2", "A3.3early", "A3.3late"],
    fam="qwen", lin="prism")
inp("REC_CAND.boole", "a Boole-lineage candidate", [("L_rec", P)], ["A3.4", "A3.4b"], fam="qwen", lin="boole")
task("A3.anchor.boole", "score of the admitted Boole projection, the Boole lineage's anchor", [("A2.4adm", P)] + SC,
     role="evaluator", fam="qwen", lin="boole", ops={"score"}, ra=["RA_eval"],
     out={"anchor_rec_boole", "pred_rec_boole", "binary_archive"})
for lin, anchor_src in (("prism", "A1.3rel.prism"), ("boole", "A3.anchor.boole")):
    task("A3.sel." + lin, lin + ": final recovery selection on V_select",
         [("REC_CAND." + lin, P), ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin=lin,
         ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_recovery"], out={"rec_selection_" + lin})
    inp("REC_SEL." + lin, lin + ": the selected recovery recipe", [("F1s", P)], ["A3.sel." + lin], fam="qwen", lin=lin)
    task("A3.confirm." + lin, lin + ": fresh confirmation cohort from the original start",
         [("REC_SEL." + lin, P), ("L_rec", P), ("ADMIT_TGEN", P)], fam="qwen", lin=lin,
         ops={"trainF", "readT", "teacherQ", "pack"}, ra=["RA_recovery"],
         out={"strict_file", "claim_candidate_qwen"})
    task("A3.score." + lin, lin + ": sealed scores of the confirmation cohort", [("A3.confirm." + lin, P), ("D6", P)] + SC,
         role="evaluator", fam="qwen", lin=lin, ops={"score"}, ra=["RA_eval"],
         out={"pred_rec_" + lin, "binary_archive"})
    inp("ANCHOR_R." + lin, lin + ": the lineage's fixed scored anchor", [("D15", P)], [anchor_src], role="evaluator",
        fam="qwen", lin=lin)
    inp("PRED_R." + lin, lin + ": the lineage's sealed predecessor score", [("D15", P)],
        [anchor_src, "A3.score." + lin], role="evaluator", fam="qwen", lin=lin)
    claim("R-rungs." + lin, lin + ": R75 to R95 per version", [("A3.score." + lin, D), ("ANCHOR_R." + lin, P),
          ("PRED_R." + lin, P), ("D6", P), ("D15", P)], fam="qwen", lin=lin)

# ================================================================ formula board
task("A4.1cov", "the canonical unfolded covariance-solved strict floor, the formula anchor's artifact",
     [("F0", P), ("A1.2layout", P), ("B3", P), ("CALIB_T", P)], fam="qwen", lin="formula",
     ops={"fwd", "calT", "teacherQ", "pack"}, ra=["RA_diag"],
     out={"strict_file", "start_candidate", "legal_fixed_file"})
task("T2score.rtn", "the rounding floor scored", [("RTN", P)] + SC, role="evaluator", fam="qwen",
     ops={"score"}, ra=["RA_eval"], out={"binary_archive"})
task("T2score.cov", "the covariance floor scored", [("A4.1cov", P)] + SC, role="evaluator", fam="qwen", lin="formula",
     ops={"score"}, ra=["RA_eval"], out={"anchor_form", "pred_form", "binary_archive"})
claim("T2", "both canonical floors scored", [("T2score.rtn", P), ("T2score.cov", P)], fam="qwen")
task("A4.1Lf", "forward-only bottleneck ladder on D and V_pilot", [("A4.1cov", P), ("A1.4", P), ("ADMIT_D", P),
     ("ADMIT_VPILOT", P)], fam="qwen", ops={"fwd", "kl", "pilotV", "readD", "teacherQ"}, ra=["RA_diag"])
task("A4.3", "small-decoder pilots on the pinned proxy", [("F1p", P), ("A1.2build", P), ("PROXY_ADMIT", P)],
     ops={"trainP"}, ra=["RA_pilot"])
task("A4.4spec", "common baseline specification and optimizer fixture", [("A4.3", D), ("A1.7", P)], fam="qwen")
task("A4.4pilot", "common baseline piloted on Qwen development data", [("A4.4spec", P), ("A1.5", P), ("ADMIT_TGEN", P),
     ("A1.2layout", P)],
     fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file"})
task("A4.1Lr", "retraining ladder, strict controls", [("A4.1Lf", D), ("A4.4pilot", P), ("ADMIT_TGEN", P)],
     fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file"})
task("A4.2", "compensating start P1", [("A4.1cov", P), ("A4.3", D), ("CALIB_T", P)], fam="qwen",
     ops={"fwd", "calT", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file", "start_candidate"})
task("A4.startgen", "registered start generators P2, P4, P5, P6 and alternative sign patterns",
     [("F0", P), ("A1.2layout", P), ("B3", P), ("CALIB_T", P)], fam="qwen", ops={"fwd", "calT", "teacherQ", "pack"},
     ra=["RA_race"], out={"strict_file", "start_candidate"})
inp("START_CAND", "an immutable legal start candidate", [("F0", P)], ["RTN", "A4.1cov", "A4.2", "A4.startgen"],
    fam="qwen")
task("RACE_DESIGN", "frozen design inventory: starts, mechanisms, controls, seeds, stages, budgets, cut rules",
     [("F1p", P), ("D3", P)], fam="qwen")
task("A4.4arm0", "first fixed stage of one arm from one start", [("START_CAND", P), ("A4.4pilot", P), ("A1.5", P),
     ("RACE_DESIGN", P), ("ADMIT_TGEN", P)], fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"],
     out={"strict_file", "arm_checkpoint"})
task("A4.4armRaw", "the registered raw-text objective arm", [("START_CAND", P), ("A4.4pilot", P), ("RACE_DESIGN", P),
     ("ADMIT_TRAW", P)], fam="qwen", ops={"train", "readTraw", "pack"}, ra=["RA_race"],
     out={"strict_file", "arm_checkpoint"})
inp("ARM_CKPT", "an arm checkpoint with its training record", [("A4.4pilot", P)],
    ["A4.4arm0", "A4.4armRaw", "A4.4armN"], fam="qwen")
task("A4.4cut", "a stage cut or next-stage choice on V_select", [("ARM_CKPT", P), ("F1s", P), ("V_READY", P),
     ("B3", P), ("RACE_DESIGN", P)], fam="qwen", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"],
     out={"stage_cert"})
inp("STAGE_CERT", "a versioned stage certificate", [("F1s", P)], ["A4.4cut"], fam="qwen")
task("A4.4armN", "a later fixed stage from a certified checkpoint", [("STAGE_CERT", P), ("A4.4pilot", P),
     ("A1.5", P), ("ADMIT_TGEN", P)], fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"],
     out={"strict_file", "arm_checkpoint"})
pred("RACE_COMPLETE", "every required arm, control and cut of the frozen design has its record",
     [("RACE_DESIGN", P), ("A4.4arm0", D), ("A4.4armRaw", D), ("A4.4armN", D), ("A4.4cut", D), ("A4.2", D),
      ("A4.1Lf", D)], fam="qwen")
task("A4.4", "final race selection on V_select over the complete design", [("RACE_COMPLETE", P), ("ARM_CKPT", P),
     ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"],
     out={"recipe_selection"})
task("A4.4audit", "V_audit: selector regret on the locked compared set, read once", [("A4.4", P),
     ("RESERVE_AUDITOR_READY", P), ("V_READY", P), ("F1s", P)], role="reserve_audit", fam="qwen",
     ops={"fwd", "auditV", "teacherQ"}, ra=["RA_race"])
claim("T3", "the complete design run", [("A4.4", P), ("A4.4audit", D)], fam="qwen")
task("A4.startsel", "registered starts compared on V_select", [("START_CAND", P), ("F1s", P), ("V_READY", P),
     ("B3", P)], fam="qwen", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"], out={"start_selection"})
inp("START_SEL", "a V-selected legal start certificate", [("F1s", P)], ["A4.startsel"], fam="qwen")
task("A4.6", "map-guided arms from the selected start", [("X4_READY", P), ("START_SEL", P), ("A1.5", P),
     ("A4.4pilot", P), ("ADMIT_TGEN", P)], fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"],
     out={"strict_file", "guided_candidate"})
task("A4.6einit", "map-guided E_init arm with its matched initialization control", [("X4_READY", P), ("A1.5", P),
     ("A4.4pilot", P), ("ADMIT_TGEN", P)], fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"],
     out={"strict_file", "guided_candidate"})
inp("GUIDED_CAND", "a map-guided candidate", [("A4.4pilot", P)], ["A4.6", "A4.6einit"], fam="qwen")
task("A4.6sel", "map-guided selection on V_select", [("GUIDED_CAND", P), ("F1s", P), ("V_READY", P), ("B3", P)],
     fam="qwen", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"], out={"recipe_selection"})
task("A4.7", "toward 99%: further candidates after the A4.5 request's receipt", [("RECEIPT.a45", RC), ("A1.5", P),
     ("ADMIT_TGEN", P), ("A1.2layout", P)], fam="qwen", ops={"train", "readT", "teacherQ", "pack"}, ra=["RA_race"],
     out={"strict_file"})
task("A4.7vdraw", "a fresh selection panel drawn and admitted under its own query manifest", [("A1.4", P),
     ("ADMIT_VFINAL", P)], fam="qwen")
task("F1s.v2", "selection lock for the fresh panel's selector version", [("A4.7vdraw", P), ("F1p", P)], fam="qwen")
task("A4.7sel", "selection among further candidates on the fresh panel", [("A4.7", D), ("F1s.v2", P),
     ("A4.7vdraw", P), ("B3", P)], fam="qwen", ops={"fwd", "selVfresh", "kl", "teacherQ"}, ra=["RA_race"],
     out={"recipe_selection"})
inp("RECIPE_SEL", "a selected recipe certificate", [("F1p", P)], ["A4.4", "A4.6sel", "A4.7sel"], fam="qwen")
task("A4.5train", "fresh confirmation cohort of a frozen recipe version, packed", [("RECIPE_SEL", P), ("A1.5", P),
     ("ADMIT_TGEN", P), ("D6", P)], fam="qwen", lin="formula", ops={"trainF", "readT", "teacherQ", "pack"},
     ra=["RA_race"], out={"strict_file", "claim_candidate_qwen"})
task("A4.5score", "sealed scores of that cohort", [("A4.5train", P), ("D6", P)] + SC, role="evaluator", fam="qwen",
     lin="formula", ops={"score"}, ra=["RA_eval"], out={"pred_form", "binary_archive"})
request("a45", "an A4.5 confirmation cohort", [("RECIPE_SEL", P)], "A4.5score", "to A4.7 only", fam="qwen")
inp("ANCHOR_F", "the formula board's canonical covariance-floor anchor score", [("D15", P)], ["T2score.cov"],
    role="evaluator", fam="qwen", lin="formula")
inp("PRED_F", "the formula lineage's sealed predecessor score", [("D15", P)], ["T2score.cov", "A4.5score"],
    role="evaluator", fam="qwen", lin="formula")
claim("T4", "non-inferior to the released file", [("A4.5score", D), ("A1.3rel.prism", P)], fam="qwen",
      out={"awarded_qwen"})
claim("F-rungs", "F75 to F95 per version", [("A4.5score", D), ("ANCHOR_F", P), ("PRED_F", P), ("D6", P), ("D15", P)],
      fam="qwen", lin="formula")
task("T6_REG", "dated comparator registry and eligibility rule", [("D3", P)])
task("T6_CMP", "registered Qwen comparators scored", [("T6_REG", P)] + SC, role="evaluator", fam="qwen",
     ops={"score"}, ra=["RA_eval"], out={"comparator_score"})
claim("T6", "Qwen against its registered comparator", [("A4.5score", D), ("T6_CMP", P)], fam="qwen")
pred("QUAL", "a qualifying Qwen recipe: retention bound at least 70%, guardrails against anchor and predecessor",
     [("A4.5score", D), ("ANCHOR_F", P), ("PRED_F", P), ("RULER_INTEGRITY_CORE", P), ("D3", P), ("D5", P),
      ("D14", P)], role="adjudicator", fam="qwen")
claim("T8", "99% by the direct contrast, with the D3 guardrail against anchor and predecessor",
      [("A4.5score", D), ("RULER_INTEGRITY_CORE", P), ("ANCHOR_F", P), ("PRED_F", P), ("D5", P)], fam="qwen",
      out={"awarded_qwen"})

# ================================================================ transfer
for f in FAMS:
    task("A5." + f + ".pin", f + ": the single effective-parent registry entry, parity on fixtures", [("FIXTURE", P)],
         fam=f, ops={"fwdFix"}, ra=["RA_ref"], out={"effective_parent"})
    task("FAM_LOCK." + f, f + ": family scoring protocol lock", [("A5." + f + ".pin", P), ("RULER_ITEMS.pub", P),
         ("A1.3build", P), ("D4", P)], fam=f)
node("F2", "lock F2: the first awarded QUAL and both target specifications; releases only the frozen recipe identity",
     [("QUAL", P), ("D3", P)] + [("A5." + f + ".pin", P) for f in FAMS] + [("FAM_LOCK." + f, P) for f in FAMS],
     kind="task", role="declass")
task("A5.check350", "the frozen implementation's LFM2-350M engineering check", [("F2", P), ("ADMIT_ENG", P),
     ("A1.2build", P), ("FIXTURE", P)], fam="lfm2", ops={"fwdFix", "trainE"}, ra=["RA_transfer"])
for f in FAMS:
    a = "A5." + f
    task(a + ".gen", f + ": target generation from admitted family prompts", [("F2", P), ("ADMIT_PROMPTS." + f, P),
         ("A5." + f + ".pin", P)], fam=f, ops={"gen_" + f, "teacher_" + f}, ra=["RA_data"], out={"generated_batch"})
    task(a + ".desc", f + ": descendant screen and target cache", [(a + ".gen", D), ("EXCLUSION_LOCK", P),
         ("STEWARD_READY", P)], role="steward_priv", fam=f, ops={"embed"}, ra=["RA_data"],
         out={"target_admission_" + f})
    inp("ADMIT_TGEN." + f, f + ": admitted target text and cache", [("EXCLUSION.pub", P)], [a + ".desc"],
        role="declass", fam=f)
    task(a + ".parent", f + ": parent denominator and repeatability", [("F2", P), ("FAM_LOCK." + f, P),
         ("EVALUATOR", P)], role="evaluator", fam=f, ops={"scoreParent_" + f}, ra=["RA_eval"])
    pred("FAM_INTEGRITY." + f, f + ": valid parent denominator, repeatability, coverage", [(a + ".parent", D)],
         role="evaluator", fam=f)
    task(a + ".conv", f + ": frozen conversion, packed before scoring", [("F2", P), ("A5.check350", P),
         ("ADMIT_TGEN." + f, P), ("F1p", P)], fam=f, ops={"trainF", "teacher_" + f, "readT_" + f, "pack"},
         ra=["RA_transfer"], out={"strict_file_" + f, "claim_candidate_" + f})
    deps = [(a + ".conv", P), ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P)]
    if f == "lfm3":
        deps.append(("RECEIPT.lfm2", RC))
    task(a + ".score", f + ": primary transfer scored", deps, role="evaluator", fam=f, ops={"score_" + f},
         ra=["RA_eval"], out={"binary_archive_" + f})
    request(f, f + "'s primary transfer", [("F2", P)], a + ".score", "to the next family's primary score and this "
            "family's comparator and floor scores", fam=f)
    task(a + ".floor", f + ": the target's strict floor, a mandatory attempted diagnostic", [("F2", P),
         ("A5." + f + ".pin", P), ("CALIB_T." + f, P), ("A1.2build", P)], fam=f, ops={"fwd", "calT_" + f, "teacher_" + f, "pack"},
         ra=["RA_transfer"], out={"strict_file_" + f})
    task(a + ".floorscore", f + ": floor scored after the primary request", [(a + ".floor", P),
         ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), ("RECEIPT." + f, RC)], role="evaluator",
         fam=f, ops={"score_" + f}, ra=["RA_eval"], out={"binary_archive_" + f})
    task("T6_CMP." + f, f + ": registered comparators scored after the primary request", [("T6_REG", P), ("F2", P),
         ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), ("RECEIPT." + f, RC)],
         role="evaluator", fam=f, ops={"score_" + f}, ra=["RA_eval"], out={"comparator_score"})
claim("T5a", "transfer test on LFM2", [("A5.lfm2.score", D), ("FAM_INTEGRITY.lfm2", P)], fam="lfm2",
      out={"awarded_lfm2"})
claim("T5b", "transfer test on LFM3", [("A5.lfm3.score", D), ("FAM_INTEGRITY.lfm3", P)], fam="lfm3",
      out={"awarded_lfm3"})
claim("T6-LFM2", "LFM2 against its registered comparator", [("A5.lfm2.score", D), ("T6_CMP.lfm2", P)], fam="lfm2")
claim("T6-LFM3", "LFM3 against its registered comparator", [("A5.lfm3.score", D), ("T6_CMP.lfm3", P)], fam="lfm3")

# ================================================================ replication, per awarded claim
CLAIMS = {"T4": "qwen", "T8": "qwen", "T5a": "lfm2", "T5b": "lfm3"}
for cl, f in CLAIMS.items():
    teach = "teacherQ" if f == "qwen" else "teacher_" + f
    readt = "readT" if f == "qwen" else "readT_" + f
    adm = "ADMIT_TGEN" if f == "qwen" else "ADMIT_TGEN." + f
    integ = [("RULER_INTEGRITY_CORE", P), ("F0", P)] if f == "qwen" else [("FAM_INTEGRITY." + f, P),
                                                                          ("FAM_LOCK." + f, P)]
    pin = ("A1.1", P) if f == "qwen" else ("A5." + f + ".pin", P)
    sop = "score" if f == "qwen" else "score_" + f
    node("REPL_TARGET." + cl, cl + ": the awarded claim's frozen recipe, cohort, protocol and margins",
         [(cl, P), ("D7", P)], kind="input", producers=[cl], role="declass", fam=f)
    for mode in ("replay", "fresh"):
        task("A6." + mode + "." + cl, cl + ": " + ("exact replay" if mode == "replay" else "fresh replication") +
             ", packed", [("REPL_TARGET." + cl, P), ("D7", P), ("F1p", P), (adm, P), pin, ("A1.2build", P)], fam=f,
             ops={"trainF", teach, readt, "pack"}, ra=["RA_repl"],
             out={"strict_file" if f == "qwen" else "strict_file_" + f})
        task("A6." + mode + "score." + cl, cl + ": " + mode + " scored", [("A6." + mode + "." + cl, P), ("EVALUATOR", P)]
             + integ, role="evaluator", fam=f, ops={sop}, ra=["RA_eval"],
             out={"binary_archive" if f == "qwen" else "binary_archive_" + f})
    claim("T7a." + cl, cl + ": exact replay matches", [("A6.replayscore." + cl, D)], fam=f)
    claim("T7b." + cl, cl + ": fresh replication equivalent", [("A6.freshscore." + cl, D)], fam=f)

# ================================================================ sealed audits of otherwise unscored artifacts
for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    sop = "score" if f == "qwen" else "score_" + f
    integ = [("RULER_INTEGRITY_CORE", P), ("F0", P)] if f == "qwen" else [("FAM_INTEGRITY." + f, P),
                                                                          ("FAM_LOCK." + f, P)]
    task("AUDITSCORE." + f, f + ": sealed benchmark audit of an eligible unscored strict file; never counted",
         [("X2_FILE" + sfx, P), ("AUDIT_ONLY_AUTH", P), ("EVALUATOR", P)] + integ, role="evaluator", fam=f,
         ops={sop}, ra=["RA_eval"], out={"binary_archive" if f == "qwen" else "binary_archive_" + f})

# ================================================================ hold-out H, per family
for f in ALLF:
    integ = [("RULER_INTEGRITY_CORE", P)] if f == "qwen" else [("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P)]
    prods = ["A4.5train", "A3.confirm.prism", "A3.confirm.boole"] if f == "qwen" else ["A5." + f + ".conv"]
    task("H_CLAIM." + f, f + ": restricted claim registration: cohort, reference, protocol, endpoint, power, alpha",
         [("D3", P)], role="adjudicator", fam=f)
    task("H_ALLOC." + f, f + ": independently authored panel allocated", [("STEWARD_READY", P), ("EXCLUSION_LOCK", P),
         ("H_CLAIM." + f, P)], role="H", fam=f)
    task("H_ADMIT." + f, f + ": overlap screen against R, T, V, D and other H; sealed membership",
         [("H_ALLOC." + f, P), ("EXCLUSION_LOCK", P)], role="H", fam=f)
    inp("CLAIM_CAND." + f, f + ": a frozen cohort whose claim needs H", [("D3", P)], prods, fam=f)
    task("H_CONFIRM." + f, f + ": isolated H confirmation, to the adjudicator only", [("H_ADMIT." + f, P),
         ("H_CLAIM." + f, P), ("CLAIM_CAND." + f, P), ("EVALUATOR", P)] + integ, role="H", fam=f,
         ops={"scoreH_" + f}, ra=["RA_eval"])
    rev = ("A4.5score", D) if f == "qwen" else ("A5." + f + ".score", D)
    claim("BROAD_CLAIM." + f, f + ": a registered broad claim joined with its required R evidence",
          [("H_CONFIRM." + f, D), ("H_CLAIM." + f, P), rev], fam=f)

# ================================================================ map, Qwen
task("SITES.qwen", "the closed structural site and operation universe of the Qwen parent", [("B1", P)], fam="qwen")
task("B4.basis", "per-site dictionary compatibility: a published basis, a local fallback fit, or native-only",
     [("B3", P), ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "dict"}, ra=["RA_map"], out={"basis"}, floor="B3")
inp("BASIS", "a compatible basis certificate per affected site", [("B3", P)], ["B4.basis"], fam="qwen")
task("B4p", "first measurement on the parent", [("B3", P), ("BASIS", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
claim("MAP-FIRST", "all 56 sites measured", [("B4p", P), ("D10", P)], role="dev", fam="qwen")
task("B4d", "first damage view on PrismML's file", [("B4p", D), ("A2.3pre", P), ("RTN", P), ("ADMIT_D", P)],
     fam="qwen", ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
task("B4d.boole", "first damage view on Boole's file", [("B4p", D), ("A2.3pre.boole", P), ("RTN", P), ("ADMIT_D", P)],
     fam="qwen", ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
pred("S4.prism", "S4 evidence for PrismML's file", [("A2.3", D), ("B4d", D)], fam="qwen")
pred("S4.boole", "S4 evidence for Boole's file", [("A2.3.boole", D), ("B4d.boole", D)], fam="qwen")
task("B5native", "exact native ledger", [("B3", P), ("B2", P), ("ADMIT_D", P), ("SITES.qwen", P)], fam="qwen",
     ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
claim("MAP-M2", "exact native ledger", [("B5native", P)], role="dev", fam="qwen")
task("B5overlay", "semantic overlay on compatible bases", [("B5native", P), ("BASIS", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD", "dict"}, ra=["RA_map"], floor="B3")
task("B6", "labels proposed and role hypotheses", [("B5overlay", P), ("LABEL_TOOL", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD", "labelModel"}, ra=["RA_map"], out={"role_hypothesis"}, floor="B3")
task("B7native", "exact native wiring build, a static structural certificate", [("B5native", P)], fam="qwen")
task("B7cov", "measured coverage of conditioned native edges", [("B7native", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD"}, ra=["RA_map"])
task("B7sem", "provisional semantic wiring for hypothesis construction", [("B5overlay", P), ("B6", D), ("ADMIT_D", P)],
     fam="qwen", ops={"fwd", "readD"}, ra=["RA_map"])
for lk in ("ROLE", "SITE", "PATH"):
    task("D12_" + lk, "D12_" + lk + "_LOCK", [("D12", P), ("B3", P)], fam="qwen")
task("B8.first", "first-site discovery", [("B6", D), ("B7sem", D), ("B3", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD", "dict", "interv"}, ra=["RA_map"], out={"role_hypothesis"}, floor="B3")
task("B8.site", "site discovery, one per site", [("B6", D), ("B7sem", D), ("B3", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD", "dict", "interv"}, ra=["RA_map"], out={"role_hypothesis"}, floor="B3")
inp("ROLE_HYP", "an immutable registered role hypothesis", [("D12_ROLE", P)], ["B6", "B8.first", "B8.site"], fam="qwen")
task("B8.roletest", "a preregistered confirmatory role test", [("ROLE_HYP", P), ("D12_ROLE", P), ("ADMIT_D", P)],
     fam="qwen", ops={"fwd", "readD", "interv"}, ra=["RA_map"], out={"role_result"}, floor="B3")
inp("ROLE_RESULT", "a valid role-test result", [("D12_ROLE", P)], ["B8.roletest"], fam="qwen")
pred("B8.role", "a role certificate", [("ROLE_RESULT", P), ("D12_ROLE", P)], fam="qwen")
task("ROLE_INVENTORY", "the frozen contribution inventory of each site", [("B5native", P), ("SITES.qwen", P)],
     fam="qwen")
pred("ROLE_SET", "the exact role set a site's frozen inventory requires (a complete-set join)",
     [("B8.role", P), ("ROLE_INVENTORY", P)], fam="qwen")
pred("ATLAS", "a partial Qwen parent atlas with coverage and unresolved roles", [("B8.role", P), ("B5native", P)],
     fam="qwen", out={"parent_atlas_qwen"})
pred("VALID_WIRING", "validated semantic wiring over the complete inventory, unresolved coverage named",
     [("B7sem", D), ("B7cov", P), ("ROLE_SET", P), ("B7native", P)], fam="qwen")
claim("MAP-WIRING", "native and validated semantic wiring", [("B7native", P), ("VALID_WIRING", P), ("D12", P)],
      role="dev", fam="qwen")
task("B8.confirm", "a site's closure on a fresh panel", [("B8.site", D), ("ROLE_SET", P), ("D12_SITE", P),
     ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "interv"}, ra=["RA_map"], floor="B3")
claim("MAP-L-sites", "MAP-L{n}-{site}, each its own predicate", [("B8.confirm", P)], role="dev", fam="qwen")
pred("B8.all", "a complete-set join: every site of the universe closed, distinct and compatible on one version",
     [("MAP-L-sites", P), ("SITES.qwen", P)], fam="qwen")
task("B9", "joint closure and widening, non-site operations included", [("B8.all", P), ("B5native", P),
     ("D12_SITE", P), ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "interv"}, ra=["RA_map"], floor="B3")
inp("PARENT_ARCHIVE.qwen", "the Qwen parent's sealed scored generations", [("EVALUATOR", P)], ["A1.3parent"],
    role="evaluator", fam="qwen")
task("B10parent", "per-item benchmark paths of the parent", [("PARENT_ARCHIVE.qwen", P), ("RULER_INTEGRITY_CORE", P),
     ("B8.role", P), ("D12_PATH", P), ("AUDIT_AUTH", P), ("AUDITOR_READY", P)], role="auditor", fam="qwen",
     ops={"auditQ", "fwd", "interv"}, ra=["RA_map"], out={"parent_item_paths_qwen"}, floor="B3")
claim("MAP-M4", "every benchmark path of the parent (an all-items join)", [("B10parent", P)], fam="qwen")
task("B12", "map weights for the race (X4), one per role", [("B8.role", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD"}, ra=["RA_map"])
pred("X4_READY", "a delivered X4 certificate", [("B12", P)], fam="qwen")

# ================================================================ map, LFM families (family-map private)
task("B13freeze", "map method and adapter frozen: a version resting on native interfaces", [("B3", P),
     ("B5native", P), ("B4p", D)], fam="qwen")
for f in FAMS:
    b, r = "B13." + f, "fmap_" + f
    task("SITES." + f, f + ": the closed structural site and operation universe", [("A5." + f + ".pin", P)], fam=f)
    task(b + ".struct", f + ": parity on the shared pin, native ledger, family floor", [("B13freeze", P),
         ("A5." + f + ".pin", P), ("ADMIT_D." + f, P), ("SITES." + f, P)], role=r, fam=f,
         ops={"fwd", "readD_" + f}, ra=["RA_map"])
    for lk in ("rolelock", "sitelock", "pathlock"):
        task(b + "." + lk, f + ": " + lk + " from the family's own pilot", [("D12", P), (b + ".struct", P)], role=r,
             fam=f)
    task(b + ".disc", f + ": dictionaries, labels and discovery", [(b + ".struct", P), ("LABEL_TOOL", P),
         ("ADMIT_D." + f, P)], role=r, fam=f, ops={"fwd", "readD_" + f, "dict", "labelModel", "interv"},
         ra=["RA_map"], out={"role_hypothesis_" + f}, floor=b + ".struct")
    inp("ROLE_HYP." + f, f + ": a registered role hypothesis", [(b + ".rolelock", P)], [b + ".disc"], role=r, fam=f)
    task(b + ".roletest", f + ": preregistered role test", [("ROLE_HYP." + f, P), (b + ".rolelock", P),
         (b + ".struct", P), ("ADMIT_D." + f, P)], role=r, fam=f, ops={"fwd", "readD_" + f, "interv"}, ra=["RA_map"],
         out={"role_result_" + f}, floor=b + ".struct")
    inp("ROLE_RESULT." + f, f + ": a valid role-test result", [(b + ".rolelock", P)], [b + ".roletest"], role=r, fam=f)
    pred(b + ".role", f + ": family role certificate", [("ROLE_RESULT." + f, P), (b + ".rolelock", P)], role=r, fam=f)
    pred(b + ".roleset", f + ": the complete role set of the family inventory", [(b + ".role", P), ("SITES." + f, P)],
         role=r, fam=f)
    pred(b + ".atlas", f + ": partial family atlas", [(b + ".role", P), (b + ".struct", P)], role=r, fam=f,
         out={"parent_atlas_" + f})
    pred(b + ".wiring", f + ": validated wiring over the complete inventory", [(b + ".roleset", P), (b + ".struct", P)],
         role=r, fam=f)
    task(b + ".sites", f + ": every site closure", [(b + ".roleset", P), (b + ".sitelock", P), (b + ".struct", P),
         ("ADMIT_D." + f, P)], role=r, fam=f, ops={"fwd", "readD_" + f, "interv"}, ra=["RA_map"], floor=b + ".struct")
    pred(b + ".allsites", f + ": a complete-set join of the family's site universe", [(b + ".sites", P),
         ("SITES." + f, P)], role=r, fam=f)
    task(b + ".joint", f + ": joint closure and widening", [(b + ".allsites", P), (b + ".struct", P),
         ("ADMIT_D." + f, P)], role=r, fam=f, ops={"fwd", "readD_" + f, "interv"}, ra=["RA_map"], floor=b + ".struct")
    task(b + ".lock", f + ": LFM_AUDIT_LOCK", [(b + ".struct", P), ("RULER_ITEMS.pub", P), ("A1.3build", P),
         ("D4", P)], role=r, fam=f)
    task(b + ".gen", f + ": sealed parent generations, family integrity verified", [(b + ".lock", P), ("EVALUATOR", P),
         ("AUDIT_AUTH_LFM", P)], role="evaluator", fam=f, ops={"audit_gen_" + f}, ra=["RA_eval"],
         out={"parent_archive_" + f})
    inp("PARENT_ARCHIVE." + f, f + ": the family parent's sealed generations", [("EVALUATOR", P)], [b + ".gen"],
        role="evaluator", fam=f)
    task(b + ".paths", f + ": per-item parent paths", [("PARENT_ARCHIVE." + f, P), (b + ".pathlock", P),
         (b + ".role", P), (b + ".struct", P), ("AUDIT_AUTH_LFM", P), ("AUDITOR_READY", P)], role="auditor", fam=f,
         ops={"audit_" + f, "fwd", "interv"}, ra=["RA_map"], out={"parent_item_paths_" + f}, floor=b + ".struct")
    claim("MAP-" + f.upper(), f + ": the same six-level finish", [(b + ".wiring", P), (b + ".allsites", P),
          (b + ".joint", P), (b + ".paths", P)], fam=f)

# ================================================================ files, atlases, paths, archives: one input per family
for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    kind_strict = "strict_file" if f == "qwen" else "strict_file_" + f
    inp("X2_FILE" + sfx, f + ": an exact packed strict file with lineage and version", [("A1.2build", P)], [], fam=f)
    inp("PARENT_ATLAS" + sfx, f + ": a partial parent atlas of this family", [("D12", P)],
        ["ATLAS"] if f == "qwen" else ["B13." + f + ".atlas"], role="dev" if f == "qwen" else "fmap_" + f, fam=f)
    inp("PARENT_PATHS" + sfx, f + ": per-item parent traces of this family", [("D12", P)],
        ["B10parent"] if f == "qwen" else ["B13." + f + ".paths"], role="auditor", fam=f)
    inp("X5" + sfx, f + ": one evaluated 1-bit artifact's archive and audit permission", [("EVALUATOR", P)], [],
        role="evaluator", fam=f)
inp("RELEASED_FILE", "a verified released binary file outside the strict format", [("A1.2build", P)],
    ["A1.2import.prism", "A1.2import.boole"], fam="qwen")
inp("X5.rel", "a released binary file's evaluated archive", [("EVALUATOR", P)], ["A1.3rel.prism", "A1.3rel.boole"], role="evaluator",
    fam="qwen")

# B11 and the child's own map, per family and for the released class
CHILDREN = {"qwen": ("X2_FILE", "PARENT_ATLAS", "PARENT_PATHS", "X5", "ADMIT_D", "dev", "auditQ", "AUDIT_AUTH"),
            "lfm2": ("X2_FILE.lfm2", "PARENT_ATLAS.lfm2", "PARENT_PATHS.lfm2", "X5.lfm2", "ADMIT_D.lfm2", "fmap_lfm2",
                     "audit_lfm2", "AUDIT_AUTH_LFM"),
            "lfm3": ("X2_FILE.lfm3", "PARENT_ATLAS.lfm3", "PARENT_PATHS.lfm3", "X5.lfm3", "ADMIT_D.lfm3", "fmap_lfm3",
                     "audit_lfm3", "AUDIT_AUTH_LFM"),
            "rel": ("RELEASED_FILE", "PARENT_ATLAS", "PARENT_PATHS", "X5.rel", "ADMIT_D", "dev", "auditQ", "AUDIT_AUTH")}
for c, (fin, atlas, paths, x5, dadm, r, aop, aauth) in CHILDREN.items():
    f = "qwen" if c in ("qwen", "rel") else c
    rd = "readD" if f == "qwen" else "readD_" + f
    k = "CHILD." + c
    task("B11." + c, c + ": full damage gauge, one per file", [(fin, P), (atlas, P), ("A1.2build", P), (dadm, P),
         (k + ".struct", P)], role=r, fam=f, ops={"fwd", rd, "dict", "interv"}, ra=["RA_map"], floor=k + ".struct")
    task(k + ".struct", c + " child: inventory, rebuild, native ledger and its own floor on its exact bytes",
         [(fin, P), (dadm, P)], role=r, fam=f, ops={"fwd", rd}, ra=["RA_map"])
    task(k + ".sites_universe", c + " child: its closed site universe", [(k + ".struct", P)], role=r, fam=f)
    task(k + ".locks", c + " child: role, site and path locks from its own pilot", [("D12", P), (k + ".struct", P)],
         role=r, fam=f)
    task(k + ".disc", c + " child: dictionaries, labels and discovery", [(k + ".struct", P), ("LABEL_TOOL", P),
         (dadm, P)], role=r, fam=f, ops={"fwd", rd, "dict", "labelModel", "interv"}, ra=["RA_map"],
         out={"child_role_hypothesis_" + c}, floor=k + ".struct")
    inp("CHILD_ROLE_HYP." + c, c + " child: a registered role hypothesis", [(k + ".locks", P)], [k + ".disc"], role=r,
        fam=f)
    task(k + ".roletest", c + " child: preregistered role test", [("CHILD_ROLE_HYP." + c, P), (k + ".locks", P),
         (k + ".struct", P), (dadm, P)], role=r, fam=f, ops={"fwd", rd, "interv"}, ra=["RA_map"],
         out={"child_role_result_" + c}, floor=k + ".struct")
    inp("CHILD_ROLE_RESULT." + c, c + " child: a valid role-test result", [(k + ".locks", P)], [k + ".roletest"],
        role=r, fam=f)
    pred(k + ".role", c + " child: role certificate", [("CHILD_ROLE_RESULT." + c, P), (k + ".locks", P)], role=r, fam=f)
    pred(k + ".roleset", c + " child: complete role set", [(k + ".role", P), (k + ".sites_universe", P)], role=r, fam=f)
    pred(k + ".wiring", c + " child: validated wiring", [(k + ".roleset", P), (k + ".struct", P)], role=r, fam=f)
    task(k + ".sites", c + " child: every site closure", [(k + ".roleset", P), (k + ".locks", P), (k + ".struct", P),
         (dadm, P)], role=r, fam=f, ops={"fwd", rd, "interv"}, ra=["RA_map"], floor=k + ".struct")
    pred(k + ".allsites", c + " child: complete-set join", [(k + ".sites", P), (k + ".sites_universe", P)], role=r,
         fam=f)
    task(k + ".joint", c + " child: joint closure and widening", [(k + ".allsites", P), (k + ".struct", P), (dadm, P)],
         role=r, fam=f, ops={"fwd", rd, "interv"}, ra=["RA_map"], floor=k + ".struct")
    task("B10model." + c, c + ": the file's per-item paths beside the same family's parent traces", [(x5, P),
         (atlas, P), (paths, P), (k + ".role", P), (k + ".locks", P), (aauth, P), ("AUDITOR_READY", P)],
         role="auditor", fam=f, ops={aop, "fwd", "interv"}, ra=["RA_map"], floor=k + ".struct")
    claim("MAP-CHILD." + c, c + ": the file's own six-level map", [(k + ".struct", P), (k + ".wiring", P),
          (k + ".allsites", P), (k + ".joint", P), ("B10model." + c, P), ("B11." + c, P)], fam=f)
    claim("MAP-1BIT." + c, c + ": MAP-1BIT per content hash", [("B11." + c, P), ("D11", P)], role=r, fam=f)
for rel in ("prism", "boole"):
    task("B11.rel." + rel, "full damage gauge on the released " + rel + " file", [("ATLAS", P),
         ("A2.1cfg." + rel, P), ("ADMIT_D", P), ("B3", P)], fam="qwen", ops={"fwd", "readD", "teacherQ", "dict", "interv"},
         ra=["RA_map"], floor="B3")
claim("MAP-GAUGE", "three-view audit of both released files", [("B11.rel.prism", P), ("B11.rel.boole", P)], role="dev",
      fam="qwen")
claim("MAP-CLOSED", "the finish: all six levels on one map version, no unresolved role in the declared domain",
      [("MAP-M0", P), ("MAP-M1", P), ("MAP-M2", P), ("MAP-WIRING", P), ("B8.all", P), ("B9", P), ("MAP-M4", P)],
      fam="qwen")

# producers of the per-family file and archive inputs, from the declared outputs
for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    ks = "strict_file" if f == "qwen" else "strict_file_" + f
    ka = "binary_archive" if f == "qwen" else "binary_archive_" + f
    N["X2_FILE" + sfx]["producers"] = sorted(k for k, v in DECL.items() if ks in v["out"])
    N["X5" + sfx]["producers"] = sorted(k for k, v in DECL.items() if ka in v["out"])
# every task and authorization rests on planning closure
for k, v in N.items():
    if v["kind"] in ("task", "authorization", "request") and not any(d["on"] == "PLAN_CLOSED" for d in v["deps"]):
        v["deps"].append({"on": "PLAN_CLOSED", "need": P})

for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    IKIND["X2_FILE" + sfx] = "strict_file" if f == "qwen" else "strict_file_" + f
    IKIND["X5" + sfx] = "binary_archive" if f == "qwen" else "binary_archive_" + f
IKIND.update({"STAGE1.prism": "stage1_prism", "STAGE1.boole": "stage1_boole", "STAGE2.prism": "stage2_prism",
              "REC_CAND.prism": "rec_cand_prism", "REC_CAND.boole": "rec_cand_boole",
              "ANCHOR_R.prism": "anchor_rec_prism", "ANCHOR_R.boole": "anchor_rec_boole",
              "PRED_R.boole": "pred_rec_boole", "START_CAND": "start_candidate", "ARM_CKPT": "arm_checkpoint",
              "GUIDED_CAND": "guided_candidate", "ANCHOR_F": "anchor_form", "PRED_F": "pred_form",
              "CLAIM_CAND.qwen": "claim_candidate_qwen", "CLAIM_CAND.lfm2": "claim_candidate_lfm2",
              "CLAIM_CAND.lfm3": "claim_candidate_lfm3", "X5.rel": "released_archive"})
for i in N:
    if N[i]["kind"] == "input" and IKIND.get(i) is None:
        ks = set.intersection(*[DECL[p]["out"] for p in N[i]["producers"]])
        assert len(ks) == 1, (i, ks)
        IKIND[i] = ks.pop()
    if N[i]["kind"] == "input":
        DECL[i]["ikind"] = IKIND[i]


# ================================================================ the reviewed contract, loaded from its own file
CONTRACT_PATH = Path(__file__).with_name("contract.py")
CT = {}
exec(compile(CONTRACT_PATH.read_text(), str(CONTRACT_PATH), "exec"), CT)
CONTRACT_SHA = hashlib.sha256(CONTRACT_PATH.read_bytes()).hexdigest()
RECORDED_SHA = Path(__file__).with_name("contract.sha256").read_text().split()[0]


def anc_plain(G, i):
    seen, stack = set(), [i]
    while stack:
        x = stack.pop()
        for y in [d["on"] for d in G[x]["deps"]] + G[x].get("producers", []):
            if y not in seen:
                seen.add(y)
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


def capability(G, i, memo, stack=(), rec=None):
    """Successful capabilities i rests on: pass and cond chains, and for a typed input the intersection
    over its producers. done, receipt, disp and outcome edges carry none. A registered recursive producer
    (contract RECURSIVE: a later version that rests on an earlier certified version of the same input)
    is left out of the intersection: by induction it carries the base producers' capabilities, and the
    instance harness checks the version chain itself. Any other cycle through a producer is an error."""
    rec = CT["RECURSIVE"] if rec is None else rec
    if i in memo:
        return memo[i]
    if i in stack:
        raise ValueError("cycle through " + " > ".join(stack + (i,)))
    g = set()
    for d in G[i]["deps"]:
        if d["need"] in (P, C):
            g |= {d["on"]} | capability(G, d["on"], memo, stack + (i,), rec)
    common = None
    for p in G[i].get("producers", []):
        if p in rec.get(i, ()):
            continue
        gp = {p} | capability(G, p, memo, stack + (i,), rec)
        common = gp if common is None else common & gp
    g |= common or set()
    memo[i] = g
    return g


def check(G, DL, ct=None, recorded=None):
    """Every static check of graph G with declarations DL against the contract ct. Named failures only."""
    ct = ct or CT
    bad = []
    nodes_ct = ct["NODES"]
    if recorded is not None and recorded != CONTRACT_SHA:
        bad.append("contract changed without a recorded amendment (contract.sha256)")
    for k in DL:
        if not isinstance(DL[k].get("ops"), set):
            bad.append("operations not declared (even an empty set) for " + k)
    if bad:
        return bad
    # 1. declarations equal the contract, both ways, no defaults
    for k in sorted(set(G) | set(nodes_ct)):
        if k not in G:
            bad.append("contract node missing from the graph: " + k)
            continue
        if k not in nodes_ct:
            bad.append("graph node not in the contract: " + k)
            continue
        if k not in DL:
            bad.append("declarations missing for " + k)
            continue
        want, have = nodes_ct[k], dict(DL[k], kind=G[k]["kind"])
        for fld in ("kind", "role", "fam", "lin", "ops", "ra", "out", "floor"):
            w, h = want.get(fld), have.get(fld)
            if isinstance(w, (set, frozenset, list, tuple)) or isinstance(h, (set, frozenset)):
                w, h = set(w or ()), set(h or ())
            if w != h:
                bad.append("%s: declared %s %r, contract %r" % (k, fld, sorted(h) if isinstance(h, set) else h,
                                                               sorted(w) if isinstance(w, set) else w))
    for k, v in DL.items():
        if v.get("role") not in ct["ROLES"]:
            bad.append("role outside the closed set: %s %r" % (k, v.get("role")))
    if bad:
        return bad
    # 2. edges
    policy = ct["EDGE_POLICY"]
    seen_policy = set()
    for k, v in G.items():
        if v["kind"] == "decision" and v["deps"]:
            bad.append("a decision has dependencies: " + k)
        for d in v["deps"]:
            t, need = d["on"], d["need"]
            if t not in G:
                bad.append("unknown dependency %s -> %s" % (k, t))
                continue
            if need not in EDGE_TYPES:
                bad.append("unknown edge type %s -> %s: %s" % (k, t, need))
                continue
            tk = G[t]["kind"]
            if tk == "authorization" and need != P:
                bad.append("authorization edge not pass: %s -> %s" % (k, t))
            if need == C and t not in ct["CONDITIONAL"]:
                bad.append("cond edge onto an unregistered conditional %s -> %s" % (k, t))
            if need == C and k not in ct["CONDITIONAL"].get(t, {}).get("consumers", ()):
                bad.append("cond edge from an unregistered consumer %s -> %s" % (k, t))
            if need == RC and (tk != "receipt" or k not in ct["RECEIPTS"].get(t[len("RECEIPT."):], {}).get("to", ())):
                bad.append("receipt edge not to a registered recipient of a receipt endpoint: %s -> %s" % (k, t))
            if need == DISP and not (v["kind"] == "receipt" and t == "DISP." + k[len("RECEIPT."):]):
                bad.append("disp edge outside its receipt endpoint: %s -> %s" % (k, t))
            if need == "outcome" and not (v["kind"] == "disposition" and
                                          ct["RECEIPTS"].get(k[len("DISP."):], {}).get("source") == t):
                bad.append("outcome edge not from a registered disposition to its source: %s -> %s" % (k, t))
            if need == D:
                pol = policy.get((k, t))
                if pol is None:
                    bad.append("done edge with no exact policy entry: %s -> %s" % (k, t))
                else:
                    seen_policy.add((k, t))
            if need == P and tk in ("receipt", "disposition"):
                bad.append("pass edge onto a %s: %s -> %s" % (tk, k, t))
    for rid, rc in ct["RECEIPTS"].items():
        if "RECEIPT." + rid not in G or "REQ." + rid not in G or "DISP." + rid not in G:
            bad.append("receipt contract without its request, disposition and receipt nodes: " + rid)
            continue
        for c in rc["to"]:
            if c not in G or not any(d["on"] == "RECEIPT." + rid and d["need"] == RC for d in G[c]["deps"]):
                bad.append("registered receipt recipient lacks its receipt edge: %s -> RECEIPT.%s" % (c, rid))
    for kt in set(policy) - seen_policy:
        bad.append("policy entry with no matching done edge: %s -> %s" % kt)
    for opt in ct["OPTIONAL"]:
        if opt not in G:
            bad.append("optional disposition for an unknown node: " + opt)
    if topo(G) is None:
        return bad + ["cycle in dependencies"]
    # 3. typed inputs: exact producers, kinds, scopes
    for k, v in G.items():
        if v["kind"] != "input":
            continue
        spec = ct["INPUTS"].get(k)
        if spec is None:
            bad.append("input not registered: " + k)
            continue
        prods = v.get("producers", [])
        if len(prods) != len(set(prods)):
            bad.append("duplicate producer of " + k)
        if set(prods) != set(spec["producers"]):
            bad.append("producers of %s are %s, contract %s" % (k, sorted(prods), sorted(spec["producers"])))
        for p in prods:
            if p not in G:
                bad.append("unknown producer %s of %s" % (p, k))
                continue
            if G[p]["kind"] not in ("task", "predicate", "trophy"):
                bad.append("producer of %s is not a task, predicate or awarded claim: %s" % (k, p))
            if spec["kind"] not in DL[p]["out"]:
                bad.append("producer %s of %s does not emit kind %s" % (p, k, spec["kind"]))
            for fld in ("fam", "lin"):
                if DL[k][fld] and DL[p][fld] and DL[k][fld] != DL[p][fld]:
                    bad.append("producer %s of %s has %s %s, the input %s" % (p, k, fld, DL[p][fld], DL[k][fld]))
        if not prods:
            bad.append("input without producers: " + k)
    for kind_, owners in ct["KIND_OWNER"].items():
        emitters = {k for k, v in DL.items() if kind_ in v["out"]}
        listed = set().union(*[set(G[i].get("producers", [])) for i in owners if i in G])
        if emitters - listed:
            bad.append("emitters of kind %s not listed by %s: %s" % (kind_, owners, sorted(emitters - listed)))
    # 4. family and lineage scope of every edge
    for k, v in G.items():
        for d in v["deps"]:
            t = d["on"]
            for fld in ("fam", "lin"):
                a, b = DL[k][fld], DL[t][fld]
                if a and b and a != b and (k, t) not in ct["CROSS_SCOPE"]:
                    bad.append("%s crosses %s %s -> %s %s without a registered crossing" % (k, fld, a, t, b))
    # 5. capability obligations
    memo = {}
    for i, ps in ct["RECURSIVE"].items():
        for p in ps:
            if i not in G or p not in G.get(i, {}).get("producers", []):
                bad.append("registered recursive producer %s of %s is not a producer" % (p, i))
    try:
        for k in G:
            capability(G, k, memo, rec=ct["RECURSIVE"])
    except ValueError as e:
        return bad + [str(e)]
    ops_rules, data_ops, model_ops = ct["OP_RULES"], ct["DATA_OPS"], ct["MODEL_OPS"]
    for k, v in G.items():
        ops = DL[k]["ops"]
        for op in ops:
            if op not in ops_rules:
                bad.append("operation with no rule: %s on %s" % (op, k))
                continue
            for req in ops_rules[op]:
                if req == "FLOOR":
                    req = DL[k]["floor"]
                    if req is None:
                        bad.append("%s does %s with no declared floor" % (k, op))
                        continue
                if req not in memo[k] and (op, k, req) not in ct["REQUIRE_EXCEPT"]:
                    bad.append("%s does %s but does not rest on %s" % (k, op, req))
        if "fwd" in ops and not (ops & data_ops):
            bad.append("%s runs a forward pass with no declared data scope" % k)
        model = bool(ops & model_ops)
        direct = {d["on"] for d in v["deps"] if G[d["on"]]["kind"] == "authorization"}
        if model and not direct:
            bad.append("model task with no direct run authorization: " + k)
        if model and direct != DL[k]["ra"]:
            bad.append("direct run authorizations of %s differ from its declaration" % k)
        if not model and direct:
            bad.append("non-model task carries a run authorization: " + k)
        if model and v["kind"] != "task":
            bad.append("a non-task node declares model operations: " + k)
        if model and not {"D1", "D2"} <= memo[k]:
            bad.append("model task without D1 and D2: " + k)
        if v["kind"] in ("task", "authorization", "request") and "PLAN_CLOSED" not in memo[k]:
            bad.append("does not rest on planning closure: " + k)
    # 6. information flow, hop by hop
    flow, decl_ct = ct["FLOW"], ct["DECLASSIFY"]
    for k, v in G.items():
        links = [d["on"] for d in v["deps"]] + v.get("producers", [])
        for s in links:
            rs, rk = DL[s]["role"], DL[k]["role"]
            if rs == "declass":
                if k not in decl_ct.get(s, {}).get("to", ()):
                    bad.append("%s receives from declassifier %s without being a registered recipient" % (k, s))
            elif rk not in flow.get(rs, ()):
                bad.append("flow not allowed: %s (%s) -> %s (%s)" % (s, rs, k, rk))
        if DL[k]["role"] == "declass":
            if k not in decl_ct:
                bad.append("unregistered declassifier: " + k)
            else:
                srcs = set(links)
                if srcs != set(decl_ct[k]["from"]):
                    bad.append("declassifier %s takes %s, contract %s" % (k, sorted(srcs), sorted(decl_ct[k]["from"])))
                if not set(decl_ct[k]["fields"]) <= ct["RELEASABLE_FIELDS"]:
                    bad.append("declassifier %s releases unreleasable fields" % k)
    for k in decl_ct:
        if k not in G or DL[k]["role"] != "declass":
            bad.append("registered declassifier missing or not marked: " + k)
    # the flow matrix itself: no restricted role reaches an open role except through a declassifier
    for r in ct["RESTRICTED"]:
        seen, stack = set(), [r]
        while stack:
            x = stack.pop()
            for y in flow.get(x, ()):
                if y not in seen and y != "declass":
                    seen.add(y)
                    stack.append(y)
        if seen & ct["OPEN"]:
            bad.append("flow matrix lets %s reach %s" % (r, sorted(seen & ct["OPEN"])))
    # 7. required and prohibited capabilities, from the contract's lists
    for a, b in ct["ABSENT"]:
        if a in memo and b in memo[a]:
            bad.append("must not require: %s -> %s" % (a, b))
    for a, b in ct["PRESENT"]:
        if a not in memo or b not in memo[a]:
            bad.append("must require: %s -> %s" % (a, b))
    return bad


# ================================================================ lawful schedules (optimistic abstract reachability)
UNAVAILABLE, BLOCKED = "UNAVAILABLE", "BLOCKED"


def edge_ok(G, consumer, d, st, ct=None):
    ct = ct or CT
    need, s = d["need"], st.get(d["on"])
    if need == P:
        return s == "PASS"
    if need == C:
        return s in ("PASS", "NOT_APPLICABLE")
    if need == D:
        allowed = ct["EDGE_POLICY"].get((consumer, d["on"]), {}).get("statuses", ())
        return s in allowed
    if need == RC:
        return s == "PASS"
    if need == DISP:
        return s is not None
    if need == "outcome":
        return True            # a disposition reads its source when it has one
    raise ValueError("unknown dependency type: " + str(need))


def simulate(G=None, forced=None, decisions=None, ct=None):
    """Decisions come only from fixtures (default PASS); every other node runs when its dependencies are
    met and PASSes unless forced (FAIL, INCONCLUSIVE, BLOCKED for never runs, or TECH for a scorer that
    cannot produce a valid record). An input passes only when a legal producer passed. When nothing else
    can happen, each registered request with no scored source gets an operational disposition, and then
    each registered optional node that never ran is closed as UNAVAILABLE, one at a time."""
    G, ct = G or N, ct or CT
    forced = dict(forced or {})
    st = {k: (decisions or {}).get(k, "PASS") for k, v in G.items() if v["kind"] == "decision"}
    order = topo(G)

    def run():
        changed = True
        while changed:
            changed = False
            for k in order:
                v = G[k]
                if k in st:
                    continue
                if forced.get(k) == BLOCKED:
                    continue
                if not all(edge_ok(G, k, d, st, ct) for d in v["deps"]):
                    continue
                if v["kind"] == "input" and not any(st.get(p) == "PASS" for p in v.get("producers", [])):
                    continue
                if v["kind"] == "disposition":
                    src = next(d["on"] for d in v["deps"] if d["need"] == "outcome")
                    if st.get(src) in TERMINAL:
                        st[k] = "SCIENTIFIC"
                        changed = True
                    continue
                st[k] = "PASS" if v["kind"] == "receipt" else forced.get(k, "PASS")
                changed = True
    run()
    while True:
        pend = [k for k in order if G[k]["kind"] == "disposition" and k not in st and
                st.get(next(d["on"] for d in G[k]["deps"] if d["on"].startswith("REQ."))) == "PASS"]
        if pend:
            for k in pend:
                st[k] = "OPERATIONAL"
            run()
            continue
        opt = [k for k in order if k in ct["OPTIONAL"] and k not in st]
        if opt:
            st[opt[0]] = UNAVAILABLE
            run()
            continue
        break
    return st


# ================================================================ synthetic instance harness
def join_ok(consumer, record, fields=("family", "parent", "version", "class", "lineage")):
    """A typed join: every scope field the consumer names must equal the record's."""
    return all(record.get(f) == consumer[f] for f in fields if f in consumer)


def complete_set(universe, certs, version):
    """A complete-set join: each universe ID exactly once, one version, no extras."""
    ids = [c["id"] for c in certs]
    if len(ids) != len(set(ids)):
        return "duplicate"
    if set(ids) != set(universe):
        return "missing" if set(ids) < set(universe) else "extra or missing"
    if any(c["version"] != version for c in certs):
        return "mixed version"
    return "ok"


def version_chain(certs):
    """A recursive producer's well-founded chain: version 0 with no predecessor, then each version
    binds the immediately earlier one of the same lineage; unique IDs; an approval binds its own version."""
    byid = {}
    for c in certs:
        if c["id"] in byid:
            return "duplicate id"
        byid[c["id"]] = c
    for c in certs:
        if c["approval_version"] != c["version"]:
            return "stale approval"
        if c["version"] == 0:
            if c.get("pred") is not None:
                return "base with predecessor"
            continue
        p = byid.get(c.get("pred"))
        if p is None or p is c:
            return "missing or self predecessor"
        if p["lineage"] != c["lineage"]:
            return "wrong lineage"
        if p["version"] != c["version"] - 1:
            return "skipped version"
    return "ok"


def receipt_view(request_id, slot, disposition):
    """What development sees of a receipt: the same fixed fields whatever the disposition."""
    return {"request_id": request_id, "slot": slot}


def derive(G, DL):
    """The generated contract tables, recomputed from a graph: used only to test what the hand-written
    rules catch when a change to the graph is copied into the generated tables (the worst case)."""
    nodes = {k: {"kind": G[k]["kind"], "role": d["role"], "fam": d["fam"], "lin": d["lin"], "ops": sorted(d["ops"] or ()),
                 "ra": sorted(d["ra"]), "out": sorted(d["out"]), "floor": d["floor"]} for k, d in DL.items() if k in G}
    inputs = {k: {"kind": DL[k].get("ikind"), "producers": sorted(G[k].get("producers", []))}
              for k in G if G[k]["kind"] == "input"}
    owner = {}
    for k, sp in inputs.items():
        owner.setdefault(sp["kind"], []).append(k)
    return {"NODES": nodes, "INPUTS": inputs, "KIND_OWNER": owner}


def guaranteed(G, i, memo, rec):
    """Nodes i must wait for on every lawful schedule: every dependency of any type, and for a typed input
    the intersection over its non-recursive producers."""
    if i in memo:
        return memo[i]
    g = set()
    for d in G[i]["deps"]:
        g |= {d["on"]} | guaranteed(G, d["on"], memo, rec)
    common = None
    for p in G[i].get("producers", []):
        if p in rec.get(i, ()):
            continue
        gp = {p} | guaranteed(G, p, memo, rec)
        common = gp if common is None else common & gp
    g |= common or set()
    memo[i] = g
    return g


def extra_rules(G, DL, ct):
    """Hand-written rules beyond operation capabilities: data consumption, floors, packing, disposition
    shape and scheduling freedom of Track A from Track B."""
    bad = []
    for k, v in G.items():
        for d in v["deps"]:
            need = ct["CONSUME"].get(d["on"])
            if need and not (DL[k]["ops"] & set(need)) and k not in ct["CONSUME_EXEMPT"].get(d["on"], ()):
                bad.append("%s consumes %s without an operation that reads it" % (k, d["on"]))
        fl = DL[k]["floor"]
        if fl is not None:
            if fl not in ct["FLOOR_NODES"]:
                bad.append("%s declares an unregistered floor %s" % (k, fl))
            elif DL[k]["fam"] != ct["FLOOR_NODES"][fl]:
                bad.append("%s (%s) declares the %s floor %s" % (k, DL[k]["fam"], ct["FLOOR_NODES"][fl], fl))
        for op, must in ct["OP_IMPLIES"].items():
            if op in DL[k]["ops"] and must not in DL[k]["ops"] and k not in ct["OP_IMPLIES_EXEMPT"]:
                bad.append("%s does %s without %s" % (k, op, must))
        if "pack" in DL[k]["ops"] and not any(o.startswith("strict_file") for o in DL[k]["out"]):
            bad.append("%s packs but emits no strict file" % k)
        if v["kind"] == "disposition":
            rid = k[len("DISP."):]
            outs = [d["on"] for d in v["deps"] if d["need"] == "outcome"]
            reqs = [d["on"] for d in v["deps"] if d["on"] == "REQ." + rid and d["need"] == P]
            if outs != [ct["RECEIPTS"].get(rid, {}).get("source")] or len(reqs) != 1:
                bad.append("disposition %s does not read exactly its request and its registered source" % k)
        if v["kind"] == "receipt":
            if [(d["on"], d["need"]) for d in v["deps"] if d["on"] != "PLAN_CLOSED"] != [("DISP." + k[len("RECEIPT."):],
                                                                                         DISP)]:
                bad.append("receipt %s depends on something other than its disposition" % k)
    for k in G:
        for op in DL[k]["ops"]:
            want = ct["OP_ROLE"].get(op)
            if want and DL[k]["role"] not in want:
                bad.append("%s does %s in role %s, allowed %s" % (k, op, DL[k]["role"], sorted(want)))
        want = ct["NODE_ROLE_PIN"].get(k)
        if want and DL[k]["role"] != want:
            bad.append("%s has role %s, pinned %s" % (k, DL[k]["role"], want))
    memo, rec = {}, ct["RECURSIVE"]
    track_b = tuple(ct["TRACK_B_PREFIX"])
    for a in ct["SCHED_FREE"]:
        if a not in G:
            continue
        hit = sorted(x for x in guaranteed(G, a, memo, rec) if x.startswith(track_b) and x not in ct["TRACK_B_ALLOWED"])
        if hit:
            bad.append("%s must wait for Track B work: %s" % (a, hit[:4]))
    return bad


def full_check(G, DL, ct=None, recorded=RECORDED_SHA):
    ct = ct or CT
    bad = check(G, DL, ct, recorded)
    if not bad:
        bad = extra_rules(G, DL, ct)
    return bad


if __name__ == "__main__":
    out = {"nodes": N, "declarations": {k: {**v, "ops": sorted(v["ops"]), "ra": sorted(v["ra"]),
                                            "out": sorted(v["out"])} for k, v in DECL.items()}}
    Path(__file__).with_name("workflow.json").write_text(json.dumps(out, indent=1, sort_keys=True))
    results = []

    def report(name, ok, detail=""):
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + (" (" + detail + ")" if detail and not ok else ""))

    # ------------------------------------------------ level 1: static conformance and rules
    kinds = {}
    for v in N.values():
        kinds[v["kind"]] = kinds.get(v["kind"], 0) + 1
    print("Graph: %d nodes (%s), %d dependencies." % (len(N), ", ".join("%d %s" % (n, k) for k, n in sorted(kinds.items())),
                                                      sum(len(v["deps"]) for v in N.values())))
    print("Contract: %s (recorded %s)." % (CONTRACT_SHA[:16], RECORDED_SHA[:16]))
    bad = full_check(N, DECL)
    report("Static: the graph conforms to the contract and every hand-written rule holds", not bad,
           "; ".join(bad[:6]))
    print("  %d node entries, %d typed inputs, %d non-pass edge policies, %d declassifiers, %d receipts, %d operation "
          "rules, %d prohibited and %d required capabilities." % (len(CT["NODES"]), len(CT["INPUTS"]),
                                                                    len(CT["EDGE_POLICY"]), len(CT["DECLASSIFY"]),
                                                                    len(CT["RECEIPTS"]), len(CT["OP_RULES"]),
                                                                    len(CT["ABSENT"]), len(CT["PRESENT"])))

    # ------------------------------------------------ mutations
    def ed(G, a, b):
        return next(e for e in G[a]["deps"] if e["on"] == b)

    def add(G, a, b, need=P):
        G[a]["deps"].append({"on": b, "need": need})

    def drop(G, a, b):
        G[a]["deps"] = [d for d in G[a]["deps"] if d["on"] != b]

    def newnode(G, DL, i, kind, deps, role="dev", fam=None, ops=(), ra=(), out=(), floor=None, producers=None):
        G[i] = {"what": "mutant", "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps]}
        if producers is not None:
            G[i]["producers"] = list(producers)
        DL[i] = {"role": role, "fam": fam, "lin": None, "ops": set(ops), "ra": set(ra), "out": set(out), "floor": floor}

    M = [  # (name, mutation(G, DL, CT), reason expected when the generated tables follow the graph)
        # the second reviewer's twenty-eight (review of d47cbc8), ported to this graph
        ("R01 the second transfer loses its receipt", "lacks its receipt edge: A5.lfm3.score",
         lambda G, DL, C: drop(G, "A5.lfm3.score", "RECEIPT.lfm2")),
        ("R02 a disposition reads a claim instead of its source", "outcome edge not from a registered disposition",
         lambda G, DL, C: ed(G, "DISP.lfm2", "A5.lfm2.score").__setitem__("on", "T5a")),
        ("R03 a disposition no longer reads its source", "does not read exactly its request and its registered source",
         lambda G, DL, C: drop(G, "DISP.a45", "A4.5score")),
        ("R04 A4.7 waits for a passing receipt as a pass edge", "pass edge onto a receipt: A4.7 -> RECEIPT.a45",
         lambda G, DL, C: ed(G, "A4.7", "RECEIPT.a45").__setitem__("need", P)),
        ("R05 an unclassified role reads the parent score", "role outside the closed set",
         lambda G, DL, C: (DL["A2.4fp.opt"].__setitem__("role", "unclassified"), add(G, "A2.4fp.opt", "A1.3parent", D))),
        ("R06 a fingerprint produces a replication target", "does not emit kind awarded_qwen",
         lambda G, DL, C: G["REPL_TARGET.T4"]["producers"].append("A2.4fp.opt")),
        ("R07 a forensic task reads the protected manifest", "flow not allowed: RULER_ITEMS (steward_priv) -> A2.1",
         lambda G, DL, C: add(G, "A2.1", "RULER_ITEMS")),
        ("R08 an evaluator task waits on H", "flow not allowed: H_CONFIRM.qwen (H) -> A1.3tern",
         lambda G, DL, C: add(G, "A1.3tern", "H_CONFIRM.qwen", D)),
        ("R09 a retraining ladder loses its campaign", "model task with no direct run authorization: A4.1Lr",
         lambda G, DL, C: (drop(G, "A4.1Lr", "RA_race"), DL["A4.1Lr"]["ra"].clear())),
        ("R10 and its operations too", "A4.1Lr consumes ADMIT_TGEN without an operation that reads it",
         lambda G, DL, C: (drop(G, "A4.1Lr", "RA_race"), DL["A4.1Lr"]["ra"].clear(), DL["A4.1Lr"]["ops"].clear(),
                           DL["A4.1Lr"]["out"].clear(), G["X2_FILE"]["producers"].remove("A4.1Lr"))),
        ("R11 an LFM3 child discovery uses planning closure as its floor", "declares an unregistered floor PLAN_CLOSED",
         lambda G, DL, C: DL["CHILD.lfm3.disc"].__setitem__("floor", "PLAN_CLOSED")),
        ("R12 LFM3 generation without admitted prompts", "A5.lfm3.gen does gen_lfm3 but does not rest on ADMIT_PROMPTS.lfm3",
         lambda G, DL, C: drop(G, "A5.lfm3.gen", "ADMIT_PROMPTS.lfm3")),
        ("R13 LFM3 scored without its family integrity", "A5.lfm3.score does score_lfm3 but does not rest on FAM_INTEGRITY.lfm3",
         lambda G, DL, C: drop(G, "A5.lfm3.score", "FAM_INTEGRITY.lfm3")),
        ("R14 LFM2 comparators scored without family integrity", "T6_CMP.lfm2 does score_lfm2 but does not rest on FAM_INTEGRITY.lfm2",
         lambda G, DL, C: drop(G, "T6_CMP.lfm2", "FAM_INTEGRITY.lfm2")),
        ("R15 the original Boole score anchors the projected lineage", "does not emit kind anchor_rec_boole",
         lambda G, DL, C: G["ANCHOR_R.boole"].__setitem__("producers", ["A1.3rel.boole"])),
        ("R16 LFM3 D admitted by the Qwen screen", "does not emit kind d_admission_lfm3",
         lambda G, DL, C: G["ADMIT_D.lfm3"].__setitem__("producers", ["B2.screen"])),
        ("R17 a grouping check produces role hypotheses", "must require: ROLE_HYP -> RA_map",
         lambda G, DL, C: (DL["A2.2"]["out"].add("role_hypothesis"), G["ROLE_HYP"]["producers"].append("A2.2"))),
        ("R18 PrismML stage 1 waits on proxy pilots", "done edge with no exact policy entry: A3.1 -> A4.3",
         lambda G, DL, C: add(G, "A3.1", "A4.3", D)),
        ("R19 the LFM3 floor without its calibration admission", "runs a forward pass with no declared data scope",
         lambda G, DL, C: (drop(G, "A5.lfm3.floor", "CALIB_T.lfm3"), DL["A5.lfm3.floor"]["ops"].discard("calT_lfm3"))),
        ("R20 a decision depends on the byte inventory", "a decision has dependencies: D8",
         lambda G, DL, C: add(G, "D8", "B1")),
        ("R21 the race waits on map weights, with a policy entry", "A4.4 must wait for Track B work",
         lambda G, DL, C: (add(G, "A4.4", "B12", D), C["EDGE_POLICY"].__setitem__(("A4.4", "B12"), {
             "statuses": ["PASS", "FAIL", "INCONCLUSIVE"], "reason": "mutant"}))),
        ("R22 a role record is missing", "role outside the closed set: A2.1 None",
         lambda G, DL, C: DL["A2.1"].__setitem__("role", None)),
        ("R23 a role lock treated as conditional", "cond edge onto an unregistered conditional",
         lambda G, DL, C: ed(G, "D12_ROLE", "D12").__setitem__("need", "cond")),
        ("R24 an extra declassifier over the parent score", "unregistered declassifier: X.leak",
         lambda G, DL, C: (newnode(G, DL, "X.leak", "task", [("A1.3parent", D), ("PLAN_CLOSED", P)], role="declass"),
                           add(G, "B12", "X.leak"))),
        ("R25 a receipt feeds H confirmation", "disp edge outside its receipt endpoint: H_CONFIRM.qwen",
         lambda G, DL, C: add(G, "H_CONFIRM.qwen", "RECEIPT.a45", DISP)),
        ("R26 a packer, its strict-file kind and its file registration removed together",
         "A4.1Lr does train without pack",
         lambda G, DL, C: (DL["A4.1Lr"]["ops"].discard("pack"), DL["A4.1Lr"]["out"].discard("strict_file"),
                           G["X2_FILE"]["producers"].remove("A4.1Lr"))),
        ("R27 labels lose their operations and campaign", "B6 consumes ADMIT_D without an operation that reads it",
         lambda G, DL, C: (DL["B6"]["ops"].clear(), drop(G, "B6", "RA_map"), DL["B6"]["ra"].clear(),
                           DL["B6"]["floor"] and DL["B6"].__setitem__("floor", None))),
        ("R28 a receipt edge onto a non-receipt", "receipt edge not to a registered recipient of a receipt endpoint",
         lambda G, DL, C: add(G, "A4.7", "T4", RC)),
        # the earlier rounds' mutations, ported
        ("E01 a screen depends on a counted parent score", "flow not allowed: A1.3parent (evaluator) -> SCREEN.static",
         lambda G, DL, C: add(G, "SCREEN.static", "A1.3parent", D)),
        ("E02 A4.7 waits for the T4 verdict", "flow not allowed: T4 (adjudicator) -> A4.7",
         lambda G, DL, C: add(G, "A4.7", "T4", P)),
        ("E03 a transfer's run authorization accepts FAIL", "authorization edge not pass: A5.lfm3.conv",
         lambda G, DL, C: ed(G, "A5.lfm3.conv", "RA_transfer").__setitem__("need", D)),
        ("E04 X2_FILE omits a packer", "emitters of kind strict_file not listed",
         lambda G, DL, C: G["X2_FILE"]["producers"].remove("A4.2")),
        ("E05 A4.7 reads A4.5's score directly", "flow not allowed: A4.5score (evaluator) -> A4.7",
         lambda G, DL, C: ed(G, "A4.7", "RECEIPT.a45").update({"on": "A4.5score", "need": D})),
        ("E06 a KL task with no floor", "X.kl does kl but does not rest on B3",
         lambda G, DL, C: newnode(G, DL, "X.kl", "task", [("RA_diag", P), ("PLAN_CLOSED", P), ("ADMIT_D", P)],
                                  ops={"fwd", "kl", "readD"}, ra={"RA_diag"}, fam="qwen")),
        ("E07 training text loses the frozen teacher", "A1.5gen does gen but does not rest on A1.1",
         lambda G, DL, C: [drop(G, n, "A1.1") for n in ("A1.5", "A1.5gen")]),
        ("E08 an unregistered recursive producer", "cycle through",
         lambda G, DL, C: (G["START_SEL"]["producers"].append("A4.6sel"), DL["A4.6sel"]["out"].add("start_selection"))),
        ("E09 a selection task without the selection lock", "A3.sel.prism does selV but does not rest on V_READY",
         lambda G, DL, C: [drop(G, "A3.sel.prism", x) for x in ("F1s", "V_READY")]),
        ("E10 a development task can see H", "flow not allowed: H_CONFIRM.qwen (H) -> A4.4",
         lambda G, DL, C: add(G, "A4.4", "H_CONFIRM.qwen", D)),
        ("E11 an unknown edge type", "unknown edge type A4.4", lambda G, DL, C: G["A4.4"]["deps"][0].__setitem__("need", "maybe")),
        ("E12 A3.1 accepts a failed recovery lock", "done edge with no exact policy entry: A3.1 -> L_rec",
         lambda G, DL, C: ed(G, "A3.1", "L_rec").__setitem__("need", D)),
        ("E13 role test under the data campaign", "direct run authorizations of B13.lfm3.roletest differ",
         lambda G, DL, C: ed(G, "B13.lfm3.roletest", "RA_map").__setitem__("on", "RA_data")),
        ("E14 static fingerprint reads counted results", "flow not allowed: A1.3parent (evaluator) -> A2.1",
         lambda G, DL, C: add(G, "A2.1", "A1.3parent", D)),
        ("E15 frozen training reads comparator results", "flow not allowed: T6_CMP (evaluator) -> A4.5train",
         lambda G, DL, C: add(G, "A4.5train", "T6_CMP", D)),
        ("E16 family data reads an early audit", "flow not allowed: B13.lfm2.gen (evaluator) -> A5.lfm3.gen",
         lambda G, DL, C: add(G, "A5.lfm3.gen", "B13.lfm2.gen", D)),
        ("E17 a decision produces a pilot pair", "producer of PILOT_PAIR is not a task",
         lambda G, DL, C: (G["PILOT_PAIR"]["producers"].append("D1"), DL["D1"]["out"].add("legal_fixed_file"))),
        ("E18 a duplicate producer", "duplicate producer of PILOT_PAIR",
         lambda G, DL, C: G["PILOT_PAIR"]["producers"].append("RTN")),
        ("E19 an LFM3 score without the LFM2 receipt but on its score", "must not require: A5.lfm3.score -> A5.lfm2.score",
         lambda G, DL, C: add(G, "A5.lfm3.score", "A5.lfm2.score", P)),
        ("E20 LFM2 scored on a failed denominator", "done edge with no exact policy entry: A5.lfm2.score -> FAM_INTEGRITY.lfm2",
         lambda G, DL, C: ed(G, "A5.lfm2.score", "FAM_INTEGRITY.lfm2").__setitem__("need", D)),
        ("E21 H confirmation without its admission", "H_CONFIRM.qwen does scoreH_qwen but does not rest on H_ADMIT.qwen",
         lambda G, DL, C: drop(G, "H_CONFIRM.qwen", "H_ADMIT.qwen")),
        ("E22 the freeze declassifier becomes a development node", "flow not allowed: QUAL (adjudicator) -> F2",
         lambda G, DL, C: DL["F2"].__setitem__("role", "dev")),
        ("E23 a development node depends on a restricted archive", "flow not allowed: X5 (evaluator) -> B7native",
         lambda G, DL, C: add(G, "B7native", "X5")),
        ("E24 a planning-closure edge removed from a root task", "does not rest on planning closure: B1",
         lambda G, DL, C: drop(G, "B1", "PLAN_CLOSED")),
        ("E25 a child loses its own floor", "CHILD.lfm2.sites does interv with no declared floor",
         lambda G, DL, C: DL["CHILD.lfm2.sites"].__setitem__("floor", None)),
        ("E26 a child uses the parent's floor across families", "CHILD.lfm2.sites crosses fam lfm2 -> B3 qwen",
         lambda G, DL, C: (DL["CHILD.lfm2.sites"].__setitem__("floor", "B3"), add(G, "CHILD.lfm2.sites", "B3"))),
        ("E27 a role test accepts a failed role lock", "done edge with no exact policy entry: B13.lfm3.roletest -> B13.lfm3.rolelock",
         lambda G, DL, C: ed(G, "B13.lfm3.roletest", "B13.lfm3.rolelock").__setitem__("need", D)),
        ("E28 a decision produces a recipe", "producer of RECIPE_SEL is not a task",
         lambda G, DL, C: (G["RECIPE_SEL"]["producers"].append("D5"), DL["D5"]["out"].add("recipe_selection"))),
        ("E29 an operations record is missing", "operations not declared (even an empty set) for A4.4",
         lambda G, DL, C: DL["A4.4"].__setitem__("ops", None)),
        ("E30 comparator scoring accepts failed core integrity", "done edge with no exact policy entry: T6_CMP -> RULER_INTEGRITY_CORE",
         lambda G, DL, C: ed(G, "T6_CMP", "RULER_INTEGRITY_CORE").__setitem__("need", D)),
        ("E31 fresh recovery training reads parent results", "flow not allowed: A1.3parent (evaluator) -> A3.confirm.prism",
         lambda G, DL, C: add(G, "A3.confirm.prism", "A1.3parent", D)),
        ("E32 the native map reads parent results", "flow not allowed: A1.3parent (evaluator) -> B7native",
         lambda G, DL, C: add(G, "B7native", "A1.3parent", D)),
        ("E33 a decision produces a role result", "producer of ROLE_RESULT is not a task",
         lambda G, DL, C: (G["ROLE_RESULT"]["producers"].append("D12"), DL["D12"]["out"].add("role_result"))),
        ("E34 a mandatory producer and its entry removed together", "emitters of kind legal_fixed_file not listed",
         lambda G, DL, C: G["PILOT_PAIR"]["producers"].remove("A4.1cov")),
        ("E35 a decision declares operations", "a non-task node declares model operations: D3",
         lambda G, DL, C: DL["D3"].__setitem__("ops", {"fwd"})),
        # this round's: family scope, identity, flow and receipts
        ("N01 an LFM2 child built on a Qwen file", "CHILD.lfm2.struct crosses fam lfm2 -> X2_FILE qwen",
         lambda G, DL, C: ed(G, "CHILD.lfm2.struct", "X2_FILE.lfm2").__setitem__("on", "X2_FILE")),
        ("N02 a Qwen strict file enters the LFM2 file input", "producer A4.1cov of X2_FILE.lfm2 has fam qwen",
         lambda G, DL, C: (G["X2_FILE.lfm2"]["producers"].append("A4.1cov"), DL["A4.1cov"]["out"].add("strict_file_lfm2"))),
        ("N03 the protected manifest moves to an open role and a forensic task reads it", "RULER_ITEMS has role dev, pinned steward_priv",
         lambda G, DL, C: (DL["RULER_ITEMS"].__setitem__("role", "dev"), add(G, "A2.1", "RULER_ITEMS"))),
        ("N04 the family map reads the Qwen qualification", "flow not allowed: QUAL (adjudicator) -> B13.lfm2.struct",
         lambda G, DL, C: add(G, "B13.lfm2.struct", "QUAL", D)),
        ("N05 Track A reads the LFM2 family map", "flow not allowed: B13.lfm2.atlas (fmap_lfm2) -> A4.6",
         lambda G, DL, C: add(G, "A4.6", "B13.lfm2.atlas")),
        ("N06 a receipt carries its source's status", "done edge with no exact policy entry: RECEIPT.lfm2 -> A5.lfm2.score",
         lambda G, DL, C: add(G, "RECEIPT.lfm2", "A5.lfm2.score", D)),
        ("N07 T8 waits on a parent guardrail", "must not require: QUAL -> A1.3rel.prism",
         lambda G, DL, C: add(G, "QUAL", "A1.3rel.prism")),
        ("N08 the LFM3 transfer replicates on the LFM2 award", "must require: A6.fresh.T5b -> T5b",
         lambda G, DL, C: (ed(G, "REPL_TARGET.T5b", "T5b").__setitem__("on", "T5a"),
                           G["REPL_TARGET.T5b"].__setitem__("producers", ["T5a"]), DL["T5a"]["out"].add("awarded_lfm3"))),
        ("N09 the reserve audit runs in a development role", "A4.4audit does auditV in role dev",
         lambda G, DL, C: DL["A4.4audit"].__setitem__("role", "dev")),
        ("N10 the A4.7 selection reuses V_select", "A4.7sel does selV but does not rest on V_READY",
         lambda G, DL, C: (DL["A4.7sel"]["ops"].discard("selVfresh"), DL["A4.7sel"]["ops"].add("selV"))),
        ("N11 PrismML stage 2 from an unselected checkpoint", "must require: A3.2 -> REC_CKPT1.prism",
         lambda G, DL, C: ed(G, "A3.2", "REC_CKPT1.prism").__setitem__("on", "STAGE1.prism")),
        ("N12 a Boole candidate enters the PrismML selection", "producer A3.4 of REC_CAND.prism has lin boole",
         lambda G, DL, C: (G["REC_CAND.prism"]["producers"].append("A3.4"), DL["A3.4"]["out"].add("rec_cand_prism"))),
        ("N13 the race is complete without the raw-text arm", "policy entry with no matching done edge: RACE_COMPLETE -> A4.4armRaw",
         lambda G, DL, C: drop(G, "RACE_COMPLETE", "A4.4armRaw")),
        ("N14 an LFM score's comparator is read before the primary receipt", "lacks its receipt edge: T6_CMP.lfm2",
         lambda G, DL, C: drop(G, "T6_CMP.lfm2", "RECEIPT.lfm2")),
        ("N15 H for LFM2 uses Qwen core integrity only", "H_CONFIRM.lfm2 does scoreH_lfm2 but does not rest on FAM_INTEGRITY.lfm2",
         lambda G, DL, C: ed(G, "H_CONFIRM.lfm2", "FAM_INTEGRITY.lfm2").__setitem__("on", "RULER_INTEGRITY_CORE")),
        ("N16 B13 discovery labelled dev", "flow not allowed",
         lambda G, DL, C: DL["B13.lfm2.disc"].__setitem__("role", "dev")),
        ("N17 a declassifier releases an unlisted field", "releases unreleasable fields",
         lambda G, DL, C: C["DECLASSIFY"]["F2"].__setitem__("fields", C["DECLASSIFY"]["F2"]["fields"] + ["scores"])),
        ("N18 the flow matrix lets the evaluator reach development", "flow matrix lets evaluator reach ['dev']",
         lambda G, DL, C: C["FLOW"].__setitem__("evaluator", C["FLOW"]["evaluator"] + ["dev"])),
        ("N19 a covariance anchor from the rounding floor", "does not emit kind anchor_form",
         lambda G, DL, C: G["ANCHOR_F"].__setitem__("producers", ["T2score.rtn"])),
        ("N20 the LFM2 conversion reads its family's parent denominator", "flow not allowed: FAM_INTEGRITY.lfm2 (evaluator) -> A5.lfm2.conv",
         lambda G, DL, C: add(G, "A5.lfm2.conv", "FAM_INTEGRITY.lfm2")),
    ]
    caught_a, caught_b = 0, 0
    for name, expect, fn in M:
        G2, DL2, C2 = copy.deepcopy(N), copy.deepcopy(DECL), copy.deepcopy(CT)
        try:
            fn(G2, DL2, C2)
        except Exception as e:
            report("mutation applies: " + name, False, repr(e))
            continue
        try:
            a = full_check(G2, DL2, C2, None)
        except Exception as e:
            a = ["EXCEPTION " + repr(e)]
        C3 = dict(C2)
        C3.update(derive(G2, DL2))
        try:
            b = full_check(G2, DL2, C3, None)
        except Exception as e:
            b = ["EXCEPTION " + repr(e)]
        hit = [x for x in b if expect in x and not x.startswith("EXCEPTION")]
        caught_a += bool(a)
        caught_b += bool(hit)
        report("rejects: " + name, bool(a) and bool(hit), "as submitted: %r; with tables regenerated: %r" % (a[:1], b[:2]))
    print("  %d of %d mutations rejected as submitted (contract conformance or a rule); %d of %d rejected by the named "
          "hand-written rule even when every generated table is regenerated from the mutated graph." % (
              caught_a, len(M), caught_b, len(M)))

    # ------------------------------------------------ level 2: lawful schedules
    base = simulate()
    report("With every decision ruled, every node reaches a status on a lawful schedule",
           not [k for k in N if k not in base], str([k for k in N if k not in base][:8]))
    report("Before planning closes, no task runs",
           not any(N[k]["kind"] == "task" and v != UNAVAILABLE for k, v in simulate(decisions={"PLAN_CLOSED": "BLOCKED"}).items()))
    try:
        edge_ok(N, "A4.4", {"on": "A4.3", "need": "maybe"}, {})
        report("An unknown edge type is an error", False)
    except ValueError:
        report("An unknown edge type is an error", True)

    def st(**forced):
        return simulate(forced=forced)

    def ran(k, s):
        return s.get(k) not in (None, UNAVAILABLE)

    TECH = "TECH"
    S = []
    s = st(**{"A5.lfm2.score": TECH})
    S.append(("C1: LFM2's scorer cannot produce a valid record: an operational disposition, the fixed receipt, "
              "LFM3 scored, LFM2 comparators and floor still scored, no T5a",
              s.get("DISP.lfm2") == "OPERATIONAL" and s.get("RECEIPT.lfm2") == "PASS" and ran("A5.lfm3.score", s)
              and ran("T6_CMP.lfm2", s) and ran("A5.lfm2.floorscore", s) and not ran("T5a", s)))
    s = st(**{"A5.lfm2.conv": "FAIL"})
    S.append(("LFM2's conversion fails, so its scorer never runs: operational disposition, LFM3 scored",
              s.get("DISP.lfm2") == "OPERATIONAL" and ran("A5.lfm3.score", s)))
    s = st(**{"FAM_INTEGRITY.lfm2": "FAIL"})
    S.append(("LFM2's parent denominator is invalid: no LFM2 student, comparator, floor or H score; LFM3 goes on",
              not ran("A5.lfm2.score", s) and not ran("T6_CMP.lfm2", s) and not ran("A5.lfm2.floorscore", s)
              and not ran("H_CONFIRM.lfm2", s) and ran("A5.lfm3.score", s) and ran("H_CONFIRM.lfm3", s)))
    s = st(**{"A5.lfm2.score": "FAIL"})
    S.append(("LFM2's transfer fails scientifically: a scientific disposition, the same receipt, LFM3 scored",
              s.get("DISP.lfm2") == "SCIENTIFIC" and s.get("RECEIPT.lfm2") == "PASS" and ran("A5.lfm3.score", s)))
    for o in ("FAIL", TECH, BLOCKED):
        s = st(**{"A4.5score": o})
        S.append(("A4.5's cohort ends %s: the A4.5 receipt still lets A4.7 run" % o,
                  s.get("RECEIPT.a45") == "PASS" and ran("A4.7", s)))
    s = st(**{"A4.3": BLOCKED})
    S.append(("No proxy pilots: the specification, start P1 and the race go on with an UNAVAILABLE disposition",
              s.get("A4.3") == UNAVAILABLE and ran("A4.4", s) and ran("A4.2", s)))
    s = st(**{"B4p": BLOCKED})
    S.append(("No first parent measurement: the freeze and both family maps go on",
              s.get("B4p") == UNAVAILABLE and ran("B13freeze", s) and ran("MAP-LFM2", s) and ran("MAP-LFM3", s)))
    s = st(LABEL_TOOL="FAIL")
    S.append(("No label tool: Qwen discovery goes on without labels", ran("B8.first", s) and ran("MAP-CLOSED", s)))
    s = st(QUAL="FAIL")
    S.append(("C5: no qualifying recipe: no LFM child map of any file; the family maps and the Qwen map go on",
              not ran("CHILD.lfm2.struct", s) and not ran("CHILD.lfm3.struct", s) and ran("MAP-LFM2", s)
              and ran("MAP-CLOSED", s) and ran("MAP-CHILD.qwen", s)))
    s = st(T8="FAIL")
    S.append(("C6: T4 awarded and T8 not: only T4's replication runs", ran("A6.fresh.T4", s) and not ran("A6.fresh.T8", s)))
    s = st(T5a="FAIL")
    S.append(("C6: T5a not awarded: no LFM2 replication; LFM3's runs on its own award",
              not ran("A6.fresh.T5a", s) and ran("A6.fresh.T5b", s)))
    s = st(**{"A4.4armRaw": BLOCKED})
    S.append(("H6: a required arm never runs: the design is incomplete and T3 is not awarded",
              not ran("RACE_COMPLETE", s) and not ran("T3", s)))
    s = st(**{"A4.4armN": BLOCKED})
    S.append(("A design that stops at stage 0: completeness holds with an UNAVAILABLE later stage",
              ran("RACE_COMPLETE", s) and ran("T3", s)))
    s = st(**{"A4.4audit": "FAIL"})
    S.append(("The reserve audit reports regret: T3 still reads it", ran("T3", s)))
    s = st(**{"A3.1": "FAIL"})
    S.append(("H7: PrismML stage 1 fails: no PrismML stage 2; the Boole lineage runs to its rungs",
              not ran("A3.2", s) and ran("R-rungs.boole", s)))
    s = st(**{"A2.4adm": "FAIL"})
    S.append(("Boole projection not admitted: PrismML recovery goes on, the Boole branch waits",
              not ran("A3.4", s) and ran("A3.ckptsel.prism", s) and ran("R-rungs.prism", s)))
    s = st(**{"A1.3rel.boole": "FAIL"})
    S.append(("H7: the original Boole file's score is not the Boole lineage's anchor",
              ran("ANCHOR_R.boole", s)))
    s = st(**{"T2score.cov": "FAIL"})
    S.append(("A formula rung and the first qualification need the covariance floor's score; confirmation does not",
              not ran("F-rungs", s) and not ran("QUAL", s) and ran("A4.5score", s) and ran("T2score.rtn", s)))
    s = st(**{"A1.2c": "FAIL"})
    S.append(("Stock runtime cannot load the strict file: floors and confirmation go on",
              ran("A4.1cov", s) and ran("A4.5score", s)))
    s = st(**{"A1.2import.prism": "FAIL"})
    S.append(("PrismML's import fails: covariance floor, confirmation, parent paths, Boole's view and projection go on;"
              " PrismML recovery, T1 and T4 wait",
              all(ran(k, s) for k in ("A4.1cov", "T2score.cov", "A4.5score", "B10parent", "B4d.boole", "A2.4", "A1.4"))
              and not any(ran(k, s) for k in ("A3.1", "T1", "T4"))))
    s = st(RULER_INTEGRITY_CORE="FAIL")
    S.append(("Core integrity fails: every counted Qwen score waits",
              not any(ran(k, s) for k in ("T2score.cov", "A4.5score", "A1.3rel.prism", "A3.score.prism", "B10parent",
                                          "H_CONFIRM.qwen"))))
    s = st(EVALUATOR="FAIL")
    S.append(("Evaluator not approved: no counted score; foundation work runs",
              not ran("A1.3parent", s) and ran("A1.2build", s) and ran("B1", s)))
    s = st(STEWARD_READY="FAIL")
    S.append(("Steward boundary fails: no protected manifest, screen or H; the codec, byte work and parent certificate run",
              not ran("RULER_ITEMS", s) and not ran("H_ALLOC.qwen", s) and ran("A1.2layout", s) and ran("A1.1", s)))
    s = st(**{"B2.screen": "FAIL", "SCREEN": "FAIL"})
    S.append(("A static-only admission path completes D without a model screen", ran("B2", s)))
    s = st(**{"A1.5desc": "FAIL"})
    S.append(("An unscreened generated batch never enters T", not ran("A1.5", s)))
    s = st(**{"A3.3desc.early": "FAIL"})
    S.append(("H5: an unscreened on-policy batch never enters recovery", not ran("A3.3early", s)))
    s = st(**{"B13.lfm2.joint": "FAIL"})
    S.append(("LFM2's map stays open: LFM3's map goes on", ran("MAP-LFM3", s)))
    s = st(**{"B8.roletest": "FAIL"})
    S.append(("An LFM file is audited against its own family atlas, with no Qwen role",
              ran("B11.lfm2", s) and not ran("MAP-WIRING", s)))
    s = st(**{"B8.confirm": "FAIL"})
    S.append(("One site fails to close: X4, parent paths and the LFM maps go on",
              ran("B12", s) and ran("B10parent", s) and ran("MAP-LFM2", s)))
    s = st(**{"CHILD.qwen.joint": "FAIL"})
    S.append(("A child map needs its own closure", not ran("MAP-CHILD.qwen", s)))
    s = st(B9="FAIL")
    S.append(("A child map does not need the parent's joint closure", ran("MAP-CHILD.qwen", s)))
    s = st(**{"A4.7": "FAIL", "A4.7sel": "FAIL"})
    S.append(("A first confirmation at 99% earns T8 with no further campaign", ran("T8", s)))
    s = st(**{"A4.2": "FAIL"})
    S.append(("A finished scientific FAIL keeps its consumers that accept evidence",
              ran("RACE_COMPLETE", s) and ran("A4.4", s)))
    s = st(**{"A5.check350": "FAIL"})
    S.append(("The 350M engineering check fails: both primary conversions wait, parent audits go on",
              not ran("A5.lfm2.conv", s) and ran("A5.lfm2.parent", s) and ran("B13.lfm2.gen", s)))
    s = st(T0="FAIL")
    S.append(("Historical band missed, integrity passes: both floors still scored", ran("T2score.cov", s) and ran("T2", s)))
    s = st(B12="FAIL")
    S.append(("No X4: the plain race, confirmation and F2 still run",
              ran("A4.4", s) and ran("A4.5score", s) and ran("F2", s)))
    s = st(T4="FAIL")
    S.append(("T4 fails but the recipe qualifies: F2 runs", ran("F2", s)))
    s = st(**{"B4.basis": "FAIL"})
    S.append(("No compatible dictionary: the native ledger, the freeze and the family structure still run; the overlay waits",
              ran("B5native", s) and ran("B13freeze", s) and ran("B13.lfm2.struct", s) and not ran("B5overlay", s)))
    s = st(**{"A4.5score": "FAIL"})
    S.append(("A failed confirmation score does not hold the sealed audit of other eligible files",
              ran("AUDITSCORE.qwen", s)))
    for name, ok in S:
        report(name, ok)

    # ------------------------------------------------ noninterference
    restricted = [k for k in N if DECL[k]["role"] in CT["RESTRICTED"] and N[k]["kind"] in ("task", "predicate")]
    declass_nr = [z for z in CT["DECLASSIFY"] if not z.startswith("RECEIPT.")]
    ancm = {}

    def anc(x):
        if x not in ancm:
            ancm[x] = anc_plain(N, x)
        return ancm[x]
    leaks = []
    opens = [x for x in N if DECL[x]["role"] in CT["OPEN"]]
    for r in restricted:
        views = []
        for o in ("PASS", "FAIL", "TECH", BLOCKED):
            sim = simulate(forced={r: o})
            views.append({x: sim.get(x) for x in opens})
        for x in opens:
            if len({v[x] for v in views}) > 1:
                if not [z for z in declass_nr if r in anc(z) and (z == x or z in anc(x))]:
                    leaks.append((r, x))
    report("Noninterference: across PASS, FAIL, technical failure and never-run, each of %d restricted outcomes leaves "
           "every development status unchanged except through a registered non-receipt declassifier" % len(restricted),
           not leaks, str(leaks[:4]))

    # ------------------------------------------------ level 3: synthetic instance harness
    H = []
    cons = {"family": "lfm2", "parent": "lfm2-pin-1", "version": 3, "class": "strict"}
    H.append(("join: matching record accepted", join_ok(cons, dict(cons))))
    H.append(("join: Qwen strict file rejected for the LFM2 child", not join_ok(cons, dict(cons, family="qwen"))))
    H.append(("join: wrong parent pin rejected", not join_ok(cons, dict(cons, parent="lfm2-pin-0"))))
    H.append(("join: released binary rejected where a strict file is required", not join_ok(cons, dict(cons, **{
        "class": "released"}))))
    H.append(("join: stale version rejected", not join_ok(cons, dict(cons, version=2))))
    U = ["s%02d" % i for i in range(CT["SITE_COUNT"]["qwen"])]
    full = [{"id": u, "version": 1} for u in U]
    H.append(("complete set: all 56 on one version accepted", complete_set(U, full, 1) == "ok"))
    H.append(("complete set: 55 of 56 rejected", complete_set(U, full[:-1], 1) == "missing"))
    H.append(("complete set: a duplicate rejected", complete_set(U, full + [full[0]], 1) == "duplicate"))
    H.append(("complete set: mixed version rejected", complete_set(U, full[:-1] + [{"id": U[-1], "version": 2}], 1)
              == "mixed version"))
    H.append(("complete set: an extra site rejected", complete_set(U, full[:-1] + [{"id": "zz", "version": 1}], 1)
              == "extra or missing"))
    ch = [{"id": "a0", "version": 0, "pred": None, "lineage": "L", "approval_version": 0},
          {"id": "a1", "version": 1, "pred": "a0", "lineage": "L", "approval_version": 1},
          {"id": "a2", "version": 2, "pred": "a1", "lineage": "L", "approval_version": 2}]
    H.append(("version chain: well founded chain accepted", version_chain(ch) == "ok"))
    H.append(("version chain: skipped version rejected", version_chain([ch[0], dict(ch[2], pred="a0")]) ==
              "skipped version"))
    H.append(("version chain: duplicate id rejected", version_chain(ch + [ch[1]]) == "duplicate id"))
    H.append(("version chain: wrong lineage rejected", version_chain([ch[0], dict(ch[1], lineage="M")]) ==
              "wrong lineage"))
    H.append(("version chain: self predecessor rejected", version_chain([ch[0], dict(ch[1], pred="a1")]) ==
              "missing or self predecessor"))
    H.append(("version chain: stale approval rejected", version_chain([ch[0], dict(ch[1], approval_version=0)]) ==
              "stale approval"))
    H.append(("receipt: identical fields for scientific and operational dispositions",
              receipt_view("lfm2", 1, "SCIENTIFIC") == receipt_view("lfm2", 1, "OPERATIONAL")))
    for name, ok in H:
        report(name, ok)

    print("Dependency readiness once planning is closed and decisions are ruled (no authorization implied):",
          ", ".join(sorted(k for k in N if N[k]["kind"] == "task" and all(
              d["on"] == "PLAN_CLOSED" or N[d["on"]]["kind"] == "decision" for d in N[k]["deps"]))))
    print("%d checks, %d passed. Static and synthetic only; no model was run." % (len(results), sum(results)))
    assert all(results)
