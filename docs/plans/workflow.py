"""The planning checker: the declared execution graph of both tracks, checked against the reviewed
contract (contract.py) and the ruling-level requirements below (ORACLE).

Run with: python3 workflow.py
It writes workflow.json beside itself and prints the check results. Standard library only. No model
is loaded, trained or scored.

What it does, and what it does not. It validates declarations: declared dependencies, declared access
roles and flows, declared artifact kinds and producers, permitted outcomes on each non-pass edge, and
lawful execution order. It catches contradictions between those declarations, the contract and the
rulings. It does not enforce anything at run time: the production gate enforces actual dependencies,
prevents unauthorized access, verifies actual artifact identities and the evidence behind outcomes,
and enforces execution order, and every requirement relocated to it has a named acceptance test in
shared-rules.md, section 2E. Passing this checker grants no specification, launch or run.

Edge types:
  pass     the predecessor is PASS (an approval, lock, admission, integrity result or certificate)
  cond     a registered conditional decision (contract CONDITIONAL): PASS, or NOT_APPLICABLE
  done     the exact (consumer, predecessor) pair is in the edge policy, with its allowed valid terminal
           statuses (PASS, FAIL, INCONCLUSIVE) and, only for a registered optional predecessor, UNAVAILABLE
  receipt  onto a registered receipt, by a registered recipient only
  disp     only from a receipt onto its own request's disposition
  outcome  only from a disposition onto its registered scored source; an observation, never a blocking edge
A scorer's FAIL is a valid scientific record with a failing result; a technical failure is TECH and
is never evidence. A disposition becomes SCIENTIFIC when its scored source reaches a valid terminal
record, or OPERATIONAL only through an explicit, independently authorized terminal-control event;
it is set once, and waiting, pending approval or temporary quiescence is never terminal. An optional
step becomes UNAVAILABLE only through its own registered disposition event, never at a global fixed
point.
"""
import copy
import hashlib
import json
from pathlib import Path

P, C, D, RC, DISP, OBS = "pass", "cond", "done", "receipt", "disp", "outcome"
EDGE_TYPES = {P, C, D, RC, DISP, OBS}
TERMINAL = {"PASS", "FAIL", "INCONCLUSIVE"}
FAMS = ("lfm2", "lfm3")
ALLF = ("qwen",) + FAMS
DECL_FIELDS = ("role", "fam", "lin", "ops", "ra", "out", "floor")

N, DECL, IKIND = {}, {}, {}


def node(i, what, deps=(), kind="task", role="dev", fam="shared", lin="none", ops=(), ra=(), out=(), producers=None,
         floor=None):
    assert i not in N, ("duplicate", i)
    N[i] = {"what": what, "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps] + [{"on": r, "need": P}
                                                                                            for r in ra]}
    if producers is not None:
        N[i]["producers"] = list(producers)
    DECL[i] = {"role": role, "fam": fam, "lin": lin, "ops": set(ops), "ra": set(ra), "out": set(out), "floor": floor}


def task(i, what, deps=(), **k):
    node(i, what, deps, kind="task", **k)


def inp(i, what, deps, producers, ik=None, **k):
    node(i, what, deps, kind="input", producers=producers, **k)
    IKIND[i] = ik


def pred(i, what, deps, **k):
    node(i, what, deps, kind="predicate", **k)


def claim(i, what, deps, role="adjudicator", **k):
    node(i, what, deps, kind="trophy", role=role, **k)


def request(rid, what, deps, source, note, fam):
    """A registered request, its restricted disposition and its fixed-schema receipt."""
    node("REQ." + rid, "registered request: " + what, deps, kind="request", role="control", fam=fam)
    node("DISP." + rid, "disposition of " + rid + ": scientific record or authorized operational disposition",
         [("REQ." + rid, P), (source, OBS)], kind="disposition", role="control", fam=fam)
    node("RECEIPT." + rid, "fixed-schema status-free receipt of " + rid + " (" + note + ")",
         [("DISP." + rid, DISP)], kind="receipt", role="declass", fam=fam)


def train_port(name, fam, lin, static, students, prompts, ra, gen_role="dev", extra=()):
    """A training-data port: admitted static data (generated teacher targets or raw text) and, for an
    on-policy objective, a loop in which the current student generates from admitted prompts, the steward
    screens and admits the batch, and training scores it with the pinned teacher. The student's own
    checkpoint feeds the next batch: a registered version chain (contract RECURSIVE). A context with no
    on-policy students has the static producers only."""
    if not students:
        for s in static:
            DECL[s]["out"].add("tdata_" + name)
        inp("TDATA." + name, name + ": admitted static training data", [("EXCLUSION.pub", P)], list(static),
            ik="tdata_" + name, role="declass", fam=fam, lin=lin)
        return
    inp("CKPT." + name, name + ": the current student checkpoint of this training context", list(extra), students,
        ik="student_ckpt_" + name, fam=fam, lin=lin, role=gen_role)
    for s in students:
        DECL[s]["out"].add("student_ckpt_" + name)
    task("ONGEN." + name, name + ": on-policy batch from the current student on admitted prompts",
         [("CKPT." + name, P), (prompts, P)], role=gen_role, fam=fam, lin=lin, ops={"genStudent"}, ra=[ra],
         out={"onpolicy_batch"})
    task("ONDESC." + name, name + ": descendant screen and admission of each on-policy batch",
         [("ONGEN." + name, D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam=fam, lin=lin,
         ops={"embed"}, ra=["RA_data"], out={"tdata_" + name})
    for s in static:
        DECL[s]["out"].add("tdata_" + name)
    inp("TDATA." + name, name + ": admitted training data for this context, static or on-policy",
        [("EXCLUSION.pub", P)], list(static) + ["ONDESC." + name], ik="tdata_" + name, role="declass", fam=fam,
        lin=lin)


# ================================================================ decisions, closure, boundaries
node("PLAN_CLOSED", "planning closed: both reviewers report no defect on one commit; the owner acknowledges",
     kind="decision")
for d in ["D%d" % k for k in range(1, 16)]:
    node(d, "decision " + d, kind="decision")
node("AUDIT_AUTH", "the Qwen benchmark-path audit context is approved", kind="decision")
node("AUDIT_AUTH_LFM", "the LFM family audit campaign is approved (D14's only early exception)", kind="decision")
node("AUDIT_ONLY_AUTH", "sealed benchmark audits of otherwise unscored eligible artifacts are approved",
     kind="decision")
task("GATE_READY", "the production gate installed for the closed plan, its acceptance tests passed (section 2E)",
     [("D13", P)])
task("STEWARD_READY", "steward environment installed, boundary tested synthetically", [("D13", P)])
task("EVALUATOR", "isolated evaluator installed, boundary tested with planted forbidden records",
     [("D13", P), ("A1.3build", P)])
task("AUDITOR_READY", "path-audit context installed, boundary tested", [("D13", P)])
task("RESERVE_AUDITOR_READY", "reserve-audit context installed, boundary tested", [("D13", P)])
RA = ["RA_ref", "RA_data", "RA_pilot", "RA_diag", "RA_recovery", "RA_race", "RA_eval", "RA_map", "RA_transfer",
      "RA_repl"]
for c in RA:
    node(c, "run authorization template " + c, [("D1", P), ("D2", P), ("GATE_READY", P)], kind="authorization")

# ================================================================ bytes, protected items, screening, admissions
task("B1", "byte inventory, hand-off X0", fam="qwen", out={"byte_inventory"})
claim("MAP-M0", "byte inventory complete", [("B1", P)], role="dev", fam="qwen")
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
task("LABEL_TOOL", "local labelling model pinned and admitted for map labels", [("D10", P)], out={"label_tool"})
ADM = [  # (input id, kind, family, producers)
    ("ADMIT_PROMPTS", "prompt_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_D", "d_admission", "qwen", ["SCREEN", "SCREEN.static", "B2.screen"]),
    ("CALIB_T", "calib_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_TRAW", "raw_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_VPILOT", "vpilot_admission", "qwen", ["SCREEN", "SCREEN.static"]),
    ("ADMIT_ENG", "eng_admission", "lfm2", ["SCREEN.static"]),
    ("PROXY_ADMIT", "proxy_admission", "shared", ["SCREEN.static"]),
    ("FIXTURE", "fixture_admission", "shared", ["SYNTH_FIX", "SCREEN.static"])]
for f in FAMS:
    ADM += [("ADMIT_PROMPTS." + f, "prompt_admission", f, ["SCREEN", "SCREEN.static"]),
            ("ADMIT_D." + f, "d_admission", f, ["SCREEN", "SCREEN.static"]),
            ("CALIB_T." + f, "calib_admission", f, ["SCREEN", "SCREEN.static"]),
            ("ADMIT_TRAW." + f, "raw_admission", f, ["SCREEN", "SCREEN.static"])]
ADM = [(i, k_ + "_" + fam, fam, pr) for i, k_, fam, pr in ADM]
for i, kind_, fam, prods in ADM:
    # synthetic fixtures need no exclusion lock; a real-text fixture comes only through the static screen, which does
    inp(i, "admitted " + kind_.replace("_", " "), [] if i == "FIXTURE" else [("EXCLUSION.pub", P)], prods,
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
task("A1.2import.prism", "verified import of PrismML's file", [("A1.2build", P)], fam="qwen", lin="prism",
     out={"released_binary_prism", "legal_fixed_file"})
task("A1.2import.boole", "verified import of Boole's file", [("A1.2build", P)], fam="qwen",
     out={"released_binary_boole"})
task("A1.2import.tern", "verified import of the ternary release (C55 diagnostic)", [("A1.2build", P)], fam="qwen",
     out={"ternary_diagnostic"})
task("A1.2layout", "T1b on X0's actual layouts", [("A1.2build", P), ("B1", P)], fam="qwen")
task("RTN", "strict round-to-nearest file of the effective parent, the rounding floor",
     [("A1.2layout", P), ("A1.1", P)], fam="qwen", lin="formula", ops={"pack"},
     out={"strict_file", "legal_fixed_file", "start_candidate"})
task("A1.2c", "actual generation from a strict file in an unmodified upstream runtime",
     [("A1.2layout", P), ("RTN", P), ("FIXTURE", P)], fam="qwen", ops={"fwdFix"}, ra=["RA_ref"])
claim("T1", "T1a, T1b and T1c", [("A1.2import.prism", P), ("A1.2layout", P), ("A1.2c", P)], role="dev", fam="qwen")
for rel in ("prism", "boole"):
    task("A2.1cfg." + rel, rel + ": coordinate and configuration check per package",
         [("B1", P), ("A1.2import." + rel, P)], fam="qwen", lin="prism" if rel == "prism" else "none")
task("A2.3pre", "PrismML runtime preflight on admitted non-R fixtures",
     [("A2.1cfg.prism", P), ("A1.1", P), ("FIXTURE", P)], fam="qwen", lin="prism", ops={"fwdFix", "teacherQ"},
     ra=["RA_ref"])
task("A2.3pre.boole", "Boole runtime preflight on admitted non-R fixtures",
     [("A2.1cfg.boole", P), ("A1.1", P), ("FIXTURE", P)], fam="qwen", ops={"fwdFix", "teacherQ"}, ra=["RA_ref"])

# ================================================================ ruler
task("A1.3build", "ruler rewrite: parsers, sandbox, scorer fixtures (synthetic only)", [("D4", P)])
task("F0", "lock F0, core", [("A1.1", P), ("A1.2layout", P), ("A1.3build", P), ("RULER_ITEMS.pub", P), ("D3", P),
                             ("D4", P), ("D5", P), ("D15", P)], fam="qwen")
for rel, pre in (("prism", "A2.3pre"), ("boole", "A2.3pre.boole")):
    task("F0rel." + rel, "lock F0rel for " + rel, [("F0", P), ("A1.2import." + rel, P), ("A2.1cfg." + rel, P),
                                                   (pre, P)], fam="qwen", lin="prism" if rel == "prism" else "none")
SC = [("RULER_INTEGRITY_CORE", P), ("EVALUATOR", P), ("F0", P)]
task("A1.3parent", "score the pinned parent twice; its archive is the parent's generations",
     [("F0", P), ("EVALUATOR", P)], role="evaluator", fam="qwen", ops={"score"}, ra=["RA_eval"],
     out={"parent_archive"})
pred("RULER_INTEGRITY_CORE", "ten-task coverage, fixtures, parity and stored-form checks on the parent",
     [("A1.3parent", D)], role="evaluator", fam="qwen")
task("A1.3rel.prism", "score PrismML's released file", [("F0rel.prism", P)] + SC, role="evaluator", fam="qwen",
     lin="prism", ops={"score"}, ra=["RA_eval"],
     out={"anchor_rec_prism", "pred_rec_prism", "released_archive_prism", "comparator_score"})
task("A1.3rel.boole", "score Boole's original file, a baseline, never the projected anchor", [("F0rel.boole", P)] + SC,
     role="evaluator", fam="qwen", ops={"score"}, ra=["RA_eval"], out={"released_archive_boole", "comparator_score"})
task("A1.3tern", "C55 diagnostic: score the ternary release", [("A1.2import.tern", P)] + SC, role="evaluator",
     fam="qwen", ops={"score"}, ra=["RA_eval"])
pred("RULER_INTEGRITY", "the core plus both comparators' valid records",
     [("RULER_INTEGRITY_CORE", P), ("A1.3rel.prism", D), ("A1.3rel.boole", D)], role="evaluator", fam="qwen")
claim("T0", "integrity with all named baselines", [("RULER_INTEGRITY", P), ("D9", P)], fam="qwen")

# ================================================================ data T, V
task("F1p", "lock F1, pilot part", [("D2", P), ("D3", P)])
task("A1.5gen", "teacher generation from admitted prompts", [("A1.1", P), ("F1p", P), ("ADMIT_PROMPTS", P)],
     fam="qwen", ops={"genTeacher", "teacherQ"}, ra=["RA_data"], out={"generated_batch"})
task("A1.5desc", "screen and target-cache admission of each generated batch",
     [("A1.5gen", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen", ops={"embed"},
     ra=["RA_data"], out={"target_admission"})
inp("ADMIT_TGEN", "admitted teacher-generated targets and cache", [("EXCLUSION.pub", P)], ["A1.5desc"],
    ik="target_admission", role="declass", fam="qwen")
task("RAW_ASM", "admitted raw text assembled into a training set, file-only", [("ADMIT_TRAW", P), ("F1p", P)],
     fam="qwen")
task("A1.5", "teacher-target loss and gradient verification", [("ADMIT_TGEN", P), ("A1.1", P), ("F1p", P)],
     fam="qwen", ops={"train", "readT", "teacherQ"}, ra=["RA_pilot"])
task("A1.4write", "V_pilot and candidate reserve sources written independently", fam="qwen")
inp("PILOT_PAIR", "a fixed legal comparator bound to the effective parent", [("A1.1", P)],
    ["RTN", "A1.2import.prism", "A4.1cov"], fam="qwen")
task("A1.4", "reserve pilot", [("F1p", P), ("A1.1", P), ("B3", P), ("ADMIT_VPILOT", P), ("A1.4write", P),
                               ("PILOT_PAIR", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "kl", "pilotV", "readD", "teacherQ"}, ra=["RA_pilot"])
task("A1.4design", "V_select and V_audit sampling design frozen from the pilot, without candidate outcomes",
     [("A1.4", P)], fam="qwen")
for v, after in (("1", ("A1.4design", P)), ("2", ("A4.7design", P))):
    task("V_ALLOC." + v, "panel version " + v + ": independent draws, screens and allocation of the selection panel"
         + (" and the audit panel" if v == "1" else ", disjoint from every earlier panel"),
         [after, ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen",
         out={"vselect_admission_" + v} | ({"vaudit_admission_1"} if v == "1" else set()))
    inp("ADMIT_VSELECT." + v, "admitted selection panel, version " + v, [("EXCLUSION.pub", P)], ["V_ALLOC." + v],
        ik="vselect_admission_" + v, role="declass", fam="qwen")
inp("ADMIT_VAUDIT.1", "admitted audit panel, to the reserve auditor only", [("EXCLUSION.pub", P)], ["V_ALLOC.1"],
    ik="vaudit_admission_1", role="declass", fam="qwen")
task("V_READY", "V_select admitted and its query ledger opened", [("A1.4design", P), ("ADMIT_VSELECT.1", P)],
     fam="qwen")
task("F1s", "lock F1, selection part", [("V_READY", P), ("F1p", P)], fam="qwen")
train_port("static", "qwen", "none", ["A1.5desc", "RAW_ASM"], [], "ADMIT_PROMPTS", "RA_pilot")
task("A1.7", "training memory and throughput", [("F1p", P), ("A1.1", P), ("TDATA.static", P)], fam="qwen",
     ops={"train", "readTD", "teacherQ"}, ra=["RA_pilot"])

# ================================================================ diagnostics
task("A2.1", "S2 forensics on PrismML's packages", [("A2.1cfg.prism", P)], fam="qwen", lin="prism")
task("A2.2", "S3 grouping check", [("A1.2build", P), ("B1", P)], fam="qwen")
task("A2.3", "S4 on PrismML's file", [("A2.3pre", P), ("B3", P), ("ADMIT_D", P)], fam="qwen", lin="prism",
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
task("A3.1", "PrismML stage 1 from its verified import", [("L_rec", P), ("A2.1cfg.prism", P), ("TDATA.static", P)],
     fam="qwen", lin="prism", ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "stage1_prism", "rec_cand_prism"})
task("A3.3gen.early", "on-policy batch from the registered initializer's student", [("L_rec", P),
     ("A2.1cfg.prism", P), ("ADMIT_PROMPTS", P)], fam="qwen", lin="prism", ops={"genStudent"},
     ra=["RA_recovery"], out={"onpolicy_batch"})
task("A3.3desc.early", "descendant screen and admission of each on-policy batch",
     [("A3.3gen.early", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen",
     lin="prism", ops={"embed"}, ra=["RA_data"], out={"onpolicy_admission_early"})
inp("ONPOL.early", "an admitted on-policy batch, early stage", [("EXCLUSION.pub", P)], ["A3.3desc.early"],
    role="declass", fam="qwen", lin="prism")
task("A3.3early", "on-policy stage from the registered initializer", [("L_rec", P), ("A2.1cfg.prism", P),
     ("ONPOL.early", P)], fam="qwen", lin="prism", ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "rec_cand_prism"})
task("A3.4", "Boole stage 1 from its admitted projection", [("A2.4adm", P), ("L_rec", P), ("TDATA.static", P)],
     fam="qwen", lin="boole", ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "stage1_boole", "rec_cand_boole"})
inp("STAGE1.prism", "a PrismML stage-1 checkpoint", [("L_rec", P)], ["A3.1"], ik="stage1_prism", fam="qwen",
    lin="prism")
inp("STAGE1.boole", "a Boole stage-1 checkpoint", [("L_rec", P)], ["A3.4"], ik="stage1_boole", fam="qwen",
    lin="boole")
for lin in ("prism", "boole"):
    task("A3.ckptsel." + lin, lin + ": stage-1 checkpoint selected on V_select",
         [("STAGE1." + lin, P), ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin=lin,
         ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_recovery"], out={"ckpt1_" + lin})
    inp("REC_CKPT1." + lin, lin + ": selected stage-1 checkpoint certificate", [("F1s", P)],
        ["A3.ckptsel." + lin], fam="qwen", lin=lin)
task("A3.2", "PrismML stage 2 from its selected A3.1 checkpoint", [("REC_CKPT1.prism", P), ("L_rec", P),
     ("TDATA.static", P)], fam="qwen", lin="prism", ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "stage2_prism", "rec_cand_prism"})
inp("STAGE2.prism", "a PrismML stage-2 checkpoint", [("L_rec", P)], ["A3.2"], ik="stage2_prism", fam="qwen",
    lin="prism")
task("A3.ckptsel.prism2", "PrismML stage-2 checkpoint selected on V_select",
     [("STAGE2.prism", P), ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin="prism",
     ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_recovery"], out={"ckpt2_prism"})
inp("REC_CKPT2.prism", "selected PrismML stage-2 checkpoint certificate", [("F1s", P)], ["A3.ckptsel.prism2"],
    fam="qwen", lin="prism")
task("A3.3gen.late", "on-policy batch from the selected A3.2 student", [("REC_CKPT2.prism", P), ("L_rec", P),
     ("ADMIT_PROMPTS", P)], fam="qwen", lin="prism", ops={"genStudent"}, ra=["RA_recovery"],
     out={"onpolicy_batch"})
task("A3.3desc.late", "descendant screen and admission, late stage",
     [("A3.3gen.late", D), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam="qwen",
     lin="prism", ops={"embed"}, ra=["RA_data"], out={"onpolicy_admission_late"})
inp("ONPOL.late", "an admitted on-policy batch, late stage", [("EXCLUSION.pub", P)], ["A3.3desc.late"],
    role="declass", fam="qwen", lin="prism")
task("A3.3late", "on-policy stage from the selected A3.2 checkpoint", [("REC_CKPT2.prism", P), ("L_rec", P),
     ("ONPOL.late", P)], fam="qwen", lin="prism", ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_recovery"],
     out={"strict_file", "rec_cand_prism"})
task("A3.4b", "Boole stage 2 from its selected stage-1 checkpoint", [("REC_CKPT1.boole", P), ("A2.4adm", P),
     ("L_rec", P), ("TDATA.static", P)], fam="qwen", lin="boole", ops={"train", "readTD", "teacherQ", "pack"},
     ra=["RA_recovery"], out={"strict_file", "rec_cand_boole"})
inp("REC_CAND.prism", "a PrismML-lineage candidate", [("L_rec", P)], ["A3.1", "A3.2", "A3.3early", "A3.3late"],
    ik="rec_cand_prism", fam="qwen", lin="prism")
inp("REC_CAND.boole", "a Boole-lineage candidate", [("L_rec", P)], ["A3.4", "A3.4b"], ik="rec_cand_boole",
    fam="qwen", lin="boole")
task("A3.anchor.boole", "score of the admitted Boole projection, the Boole lineage's anchor", [("A2.4adm", P)] + SC,
     role="evaluator", fam="qwen", lin="boole", ops={"score"}, ra=["RA_eval"],
     out={"anchor_rec_boole", "pred_rec_boole", "binary_archive"})
for lin, anchor_src in (("prism", "A1.3rel.prism"), ("boole", "A3.anchor.boole")):
    task("A3.sel." + lin, lin + ": final recovery selection on V_select",
         [("REC_CAND." + lin, P), ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin=lin,
         ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_recovery"], out={"rec_selection_" + lin})
    inp("REC_SEL." + lin, lin + ": the selected recovery recipe", [("F1s", P)], ["A3.sel." + lin], fam="qwen", lin=lin)
    task("A3.confirm." + lin, lin + ": fresh confirmation cohort from the original start",
         [("REC_SEL." + lin, P), ("L_rec", P), ("TDATA.recconf." + lin, P)], fam="qwen", lin=lin,
         ops={"trainF", "readTD", "teacherQ", "pack"}, ra=["RA_recovery"],
         out={"strict_file", "claim_candidate_qwen"})
    train_port("recconf." + lin, "qwen", lin, ["A1.5desc", "RAW_ASM"], ["A3.confirm." + lin], "ADMIT_PROMPTS",
               "RA_recovery")
    task("A3.score." + lin, lin + ": sealed scores of the confirmation cohort", [("A3.confirm." + lin, P), ("D6", P)] + SC,
         role="evaluator", fam="qwen", lin=lin, ops={"score"}, ra=["RA_eval"],
         out={"pred_rec_" + lin, "binary_archive", "r_score_qwen"})
    inp("ANCHOR_R." + lin, lin + ": the lineage's fixed scored anchor", [("D15", P)], [anchor_src],
        ik="anchor_rec_" + lin, role="evaluator", fam="qwen", lin=lin)
    inp("PRED_R." + lin, lin + ": the lineage's sealed predecessor score", [("D15", P)],
        [anchor_src, "A3.score." + lin], ik="pred_rec_" + lin, role="evaluator", fam="qwen", lin=lin)
    claim("R-rungs." + lin, lin + ": R75 to R95 per version", [("A3.score." + lin, D), ("ANCHOR_R." + lin, P),
          ("PRED_R." + lin, P), ("D6", P), ("D15", P)], fam="qwen", lin=lin)

# ================================================================ formula board
task("A4.1cov", "the canonical unfolded covariance-solved strict floor, the formula anchor's artifact",
     [("F0", P), ("A1.2layout", P), ("B3", P), ("CALIB_T", P)], fam="qwen", lin="formula",
     ops={"fwd", "calT", "teacherQ", "pack"}, ra=["RA_diag"],
     out={"strict_file", "start_candidate", "legal_fixed_file"})
task("T2score.rtn", "the rounding floor scored", [("RTN", P)] + SC, role="evaluator", fam="qwen", lin="formula",
     ops={"score"}, ra=["RA_eval"], out={"binary_archive"})
task("T2score.cov", "the covariance floor scored", [("A4.1cov", P)] + SC, role="evaluator", fam="qwen", lin="formula",
     ops={"score"}, ra=["RA_eval"], out={"anchor_form", "pred_form", "binary_archive"})
claim("T2", "both canonical floors scored", [("T2score.rtn", D), ("T2score.cov", D)], fam="qwen", lin="formula")
task("A4.1Lf", "forward-only bottleneck ladder on D and V_pilot", [("A4.1cov", P), ("A1.4", P), ("ADMIT_D", P),
     ("ADMIT_VPILOT", P)], fam="qwen", lin="formula", ops={"fwd", "kl", "pilotV", "readD", "teacherQ"},
     ra=["RA_diag"])
task("A4.3", "small-decoder pilots on the pinned proxy", [("F1p", P), ("A1.2build", P), ("PROXY_ADMIT", P)],
     ops={"trainP"}, ra=["RA_pilot"])
task("A4.4spec", "objective-neutral common baseline specification and optimizer fixture", [("A4.3", D), ("A1.7", P)],
     fam="qwen", lin="formula")
RACE_STUDENTS = ["A4.4arm0", "A4.4armRaw", "A4.4armN", "A4.6", "A4.6einit", "A4.7"]
task("A4.4pilot", "common baseline piloted on Qwen development data", [("A4.4spec", P), ("A1.5", P),
     ("TDATA.static", P), ("A1.2layout", P)], fam="qwen", lin="formula", ops={"train", "readTD", "teacherQ", "pack"},
     ra=["RA_race"], out={"strict_file"})
task("A4.1Lr", "retraining ladder, strict controls", [("A4.1Lf", D), ("A4.4pilot", P), ("TDATA.race", P)],
     fam="qwen", lin="formula", ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file"})
task("A4.2", "compensating start P1", [("A4.1cov", P), ("A4.3", D), ("CALIB_T", P)], fam="qwen", lin="formula",
     ops={"fwd", "calT", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file", "start_candidate"})
task("A4.startgen", "registered start generators P2, P4, P5, P6 and alternative sign patterns",
     [("F0", P), ("A1.2layout", P), ("B3", P), ("CALIB_T", P)], fam="qwen", lin="formula",
     ops={"fwd", "calT", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file", "start_candidate"})
inp("START_CAND", "an immutable legal start candidate", [("F0", P)], ["RTN", "A4.1cov", "A4.2", "A4.startgen"],
    ik="start_candidate", fam="qwen", lin="formula")
task("RACE_DESIGN", "frozen design inventory: starts, mechanisms, objectives, controls, seeds, stages, budgets, cuts",
     [("F1p", P), ("D3", P)], fam="qwen", lin="formula")
task("A4.4arm0", "first fixed stage of one arm from one start", [("START_CAND", P), ("A4.4pilot", P), ("A1.5", P),
     ("RACE_DESIGN", P), ("TDATA.race", P)], fam="qwen", lin="formula", ops={"train", "readTD", "teacherQ", "pack"},
     ra=["RA_race"], out={"strict_file", "arm_checkpoint"})
task("A4.4armRaw", "the registered raw-text objective arm", [("START_CAND", P), ("A4.4spec", P), ("RACE_DESIGN", P),
     ("TDATA.race", P), ("A1.2layout", P)], fam="qwen", lin="formula", ops={"train", "readTD", "pack"},
     ra=["RA_race"], out={"strict_file", "arm_checkpoint"})
inp("ARM_CKPT", "an arm checkpoint with its training record", [("RACE_DESIGN", P)],
    ["A4.4arm0", "A4.4armRaw", "A4.4armN"], ik="arm_checkpoint", fam="qwen", lin="formula")
task("A4.4cut", "a stage cut or next-stage choice on V_select", [("ARM_CKPT", P), ("F1s", P), ("V_READY", P),
     ("B3", P), ("RACE_DESIGN", P)], fam="qwen", lin="formula", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"],
     out={"stage_cert"})
inp("STAGE_CERT", "a versioned stage certificate", [("F1s", P)], ["A4.4cut"], fam="qwen", lin="formula")
task("A4.4armN", "a later fixed stage from a certified checkpoint, its arm's registered objective",
     [("STAGE_CERT", P), ("A1.2layout", P), ("TDATA.race", P)], fam="qwen", lin="formula",
     ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file", "arm_checkpoint"})
pred("RACE_COMPLETE", "every required arm, control and cut of the frozen design has its record",
     [("RACE_DESIGN", P), ("A4.4arm0", D), ("A4.4armRaw", D), ("A4.4armN", D), ("A4.4cut", D), ("A4.2", D),
      ("A4.1Lf", D)], fam="qwen", lin="formula")
task("A4.4", "final race selection on V_select over the complete design", [("RACE_COMPLETE", P), ("ARM_CKPT", P),
     ("F1s", P), ("V_READY", P), ("B3", P)], fam="qwen", lin="formula", ops={"fwd", "selV", "kl", "teacherQ"},
     ra=["RA_race"], out={"recipe_selection", "selected_set"})
inp("SELECTED_SET", "the locked compared candidate set of a selection version", [("F1s", P)], ["A4.4"],
    ik="selected_set", fam="qwen", lin="formula", role="declass")
task("A4.4audit", "V_audit: selector regret on the locked compared set, read once", [("SELECTED_SET", P),
     ("RESERVE_AUDITOR_READY", P), ("ADMIT_VAUDIT.1", P), ("B3", P)], role="reserve_audit", fam="qwen",
     lin="formula", ops={"fwd", "auditV", "teacherQ"}, ra=["RA_race"])
claim("T3", "the complete design run", [("A4.4", P), ("A4.4audit", D)], fam="qwen", lin="formula")
task("A4.startsel", "registered starts compared on V_select", [("START_CAND", P), ("F1s", P), ("V_READY", P),
     ("B3", P)], fam="qwen", lin="formula", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"],
     out={"start_selection"})
inp("START_SEL", "a V-selected legal start certificate", [("F1s", P)], ["A4.startsel"], fam="qwen", lin="formula")
task("A4.6", "map-guided arms from the selected start", [("X4_READY", P), ("START_SEL", P), ("A1.5", P),
     ("A4.4pilot", P), ("TDATA.race", P)], fam="qwen", lin="formula", ops={"train", "readTD", "teacherQ", "pack"},
     ra=["RA_race"], out={"strict_file", "guided_candidate"})
task("A4.6einit", "map-guided E_init arm with its matched initialization control", [("X4_READY", P), ("A1.5", P),
     ("A4.4pilot", P), ("TDATA.race", P)], fam="qwen", lin="formula", ops={"train", "readTD", "teacherQ", "pack"},
     ra=["RA_race"], out={"strict_file", "guided_candidate"})
inp("GUIDED_CAND", "a map-guided candidate", [("A4.4pilot", P)], ["A4.6", "A4.6einit"], ik="guided_candidate",
    fam="qwen", lin="formula")
task("A4.6sel", "map-guided selection on V_select", [("GUIDED_CAND", P), ("F1s", P), ("V_READY", P), ("B3", P)],
     fam="qwen", lin="formula", ops={"fwd", "selV", "kl", "teacherQ"}, ra=["RA_race"], out={"recipe_selection"})
task("A4.7", "toward 99%: further candidates after the A4.5 request's receipt", [("RECEIPT.a45", RC),
     ("TDATA.race", P), ("A1.1", P), ("A1.2layout", P), ("RACE_DESIGN", P)], fam="qwen", lin="formula",
     ops={"train", "readTD", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file"})
train_port("race", "qwen", "formula", ["A1.5desc", "RAW_ASM"], RACE_STUDENTS, "ADMIT_PROMPTS", "RA_race")
task("A4.7design", "the next selection panel's design, from the reserve pilot only", [("A1.4", P),
     ("RECEIPT.a45", RC)], fam="qwen", lin="formula")
task("F1s.v2", "selection lock for the fresh panel's selector version", [("ADMIT_VSELECT.2", P), ("F1p", P)],
     fam="qwen", lin="formula")
task("A4.7sel", "selection among further candidates on the fresh panel", [("A4.7", D), ("F1s.v2", P),
     ("ADMIT_VSELECT.2", P), ("B3", P)], fam="qwen", lin="formula", ops={"fwd", "selVfresh", "kl", "teacherQ"},
     ra=["RA_race"], out={"recipe_selection"})
inp("RECIPE_SEL", "a selected recipe certificate", [("F1p", P)], ["A4.4", "A4.6sel", "A4.7sel"],
    ik="recipe_selection", fam="qwen", lin="formula")
task("A4.5train", "fresh confirmation cohort of a frozen recipe version, its registered objective, packed",
     [("RECIPE_SEL", P), ("TDATA.conf", P), ("D6", P), ("A1.2layout", P)], fam="qwen", lin="formula",
     ops={"trainF", "readTD", "teacherQ", "pack"}, ra=["RA_race"], out={"strict_file", "claim_candidate_qwen"})
train_port("conf", "qwen", "formula", ["A1.5desc", "RAW_ASM"], ["A4.5train"], "ADMIT_PROMPTS", "RA_race")
request("a45", "an A4.5 confirmation cohort", [("RECIPE_SEL", P)], "A4.5score", "to A4.7 only", "qwen")
task("A4.5score", "sealed scores of that cohort", [("A4.5train", P), ("D6", P), ("REQ.a45", P)] + SC,
     role="evaluator", fam="qwen", lin="formula", ops={"score"}, ra=["RA_eval"],
     out={"pred_form", "binary_archive", "r_score_qwen"})
inp("ANCHOR_F", "the formula board's canonical covariance-floor anchor score", [("D15", P)], ["T2score.cov"],
    ik="anchor_form", role="evaluator", fam="qwen", lin="formula")
inp("PRED_F", "the formula lineage's sealed predecessor score", [("D15", P)], ["T2score.cov", "A4.5score"],
    ik="pred_form", role="evaluator", fam="qwen", lin="formula")
claim("T4", "non-inferior to the released file", [("A4.5score", D), ("A1.3rel.prism", D)], fam="qwen",
      out={"awarded_T4"})
claim("F-rungs", "F75 to F95 per version", [("A4.5score", D), ("ANCHOR_F", P), ("PRED_F", P), ("D6", P), ("D15", P)],
      fam="qwen", lin="formula")
task("T6_REG", "dated comparator registry and eligibility rule, frozen before any challenger score", [("D3", P)])
task("T6_CMP", "registered Qwen comparators scored", [("T6_REG", P)] + SC, role="evaluator", fam="qwen",
     ops={"score"}, ra=["RA_eval"], out={"comparator_score"})
claim("T6", "Qwen against its registered comparator", [("A4.5score", D), ("T6_CMP", D), ("T6_REG", P)], fam="qwen",
      lin="formula")
pred("QUAL", "a qualifying Qwen recipe: retention bound at least 70%, guardrails against anchor and predecessor",
     [("A4.5score", D), ("ANCHOR_F", P), ("PRED_F", P), ("RULER_INTEGRITY_CORE", P), ("D3", P), ("D5", P),
      ("D14", P)], role="adjudicator", fam="qwen", lin="formula", out={"first_qualified"})
inp("FIRST_QUAL", "the first qualifying submission by the private ordered request ledger", [("D14", P)], ["QUAL"],
    role="adjudicator", fam="qwen", lin="formula")
claim("T8", "99% by the direct contrast, with the D3 guardrail against anchor and predecessor",
      [("A4.5score", D), ("RULER_INTEGRITY_CORE", P), ("ANCHOR_F", P), ("PRED_F", P), ("D5", P)], fam="qwen",
      lin="formula", out={"awarded_T8"})

# ================================================================ transfer
for f in FAMS:
    task("A5." + f + ".pin", f + ": the single effective-parent registry entry, parity on fixtures", [("FIXTURE", P)],
         fam=f, ops={"fwdFix"}, ra=["RA_ref"], out={"effective_parent"})
    task("FAM_LOCK." + f, f + ": family scoring protocol lock", [("A5." + f + ".pin", P), ("RULER_ITEMS.pub", P),
         ("A1.3build", P), ("D4", P)], fam=f)
node("F2", "lock F2: the first qualified recipe and both target specifications; releases only the frozen recipe identity",
     [("FIRST_QUAL", P), ("D3", P)] + [("A5." + f + ".pin", P) for f in FAMS] + [("FAM_LOCK." + f, P) for f in FAMS],
     kind="task", role="declass")
task("A5.check350", "the frozen implementation's LFM2-350M engineering check", [("F2", P), ("ADMIT_ENG", P),
     ("A1.2build", P), ("FIXTURE", P)], fam="lfm2", ops={"fwdFix", "trainE"}, ra=["RA_transfer"])
for f in FAMS:
    a = "A5." + f
    task(a + ".gen", f + ": target generation from admitted family prompts", [("F2", P), ("ADMIT_PROMPTS." + f, P),
         ("A5." + f + ".pin", P)], fam=f, ops={"genTeacher_" + f, "teacher_" + f}, ra=["RA_data"],
         out={"generated_batch"})
    task(a + ".desc", f + ": descendant screen and target cache", [(a + ".gen", D), ("EXCLUSION_LOCK", P),
         ("STEWARD_READY", P)], role="steward_priv", fam=f, ops={"embed"}, ra=["RA_data"],
         out={"target_admission_" + f})
    task("RAW_ASM." + f, f + ": admitted raw text assembled into a training set, file-only",
         [("ADMIT_TRAW." + f, P), ("F2", P)], fam=f)
    task(a + ".parent", f + ": parent denominator and repeatability", [("F2", P), ("FAM_LOCK." + f, P),
         ("EVALUATOR", P)], role="evaluator", fam=f, ops={"scoreParent_" + f}, ra=["RA_eval"])
    pred("FAM_INTEGRITY." + f, f + ": valid parent denominator, repeatability, coverage", [(a + ".parent", D)],
         role="evaluator", fam=f)
    task(a + ".conv", f + ": frozen conversion with the recipe's registered objective, packed before scoring",
         [("F2", P), ("A5.check350", P), ("TDATA." + f, P), ("F1p", P), ("A1.2build", P)], fam=f, lin="formula",
         ops={"trainF", "teacher_" + f, "readTD", "pack"}, ra=["RA_transfer"],
         out={"strict_file_" + f, "claim_candidate_" + f})
    train_port(f, f, "formula", [a + ".desc", "RAW_ASM." + f], [a + ".conv"], "ADMIT_PROMPTS." + f, "RA_transfer")
    request(f, f + "'s primary transfer", [("F2", P)], a + ".score",
            "to the next family's primary score and this family's comparator, floor and audit scores", f)
    deps = [(a + ".conv", P), ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), ("REQ." + f, P)]
    if f == "lfm3":
        deps.append(("RECEIPT.lfm2", RC))
    task(a + ".score", f + ": primary transfer scored", deps, role="evaluator", fam=f, lin="formula",
         ops={"score_" + f}, ra=["RA_eval"], out={"binary_archive_" + f, "r_score_" + f})
    task(a + ".floor", f + ": the target's strict floor, a mandatory attempted diagnostic", [("F2", P),
         ("A5." + f + ".pin", P), ("CALIB_T." + f, P), ("A1.2build", P)], fam=f,
         ops={"fwd", "calT_" + f, "teacher_" + f, "pack"}, ra=["RA_transfer"], out={"strict_file_" + f})
    task(a + ".floorscore", f + ": floor scored after the primary request", [(a + ".floor", P),
         ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), ("RECEIPT." + f, RC)], role="evaluator",
         fam=f, ops={"score_" + f}, ra=["RA_eval"], out={"binary_archive_" + f})
    task("T6_CMP." + f, f + ": registered comparators scored after the primary request", [("T6_REG", P), ("F2", P),
         ("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P), ("EVALUATOR", P), ("RECEIPT." + f, RC)],
         role="evaluator", fam=f, ops={"score_" + f}, ra=["RA_eval"], out={"comparator_score"})
claim("T5a", "transfer test on LFM2", [("A5.lfm2.score", D), ("FAM_INTEGRITY.lfm2", P)], fam="lfm2", lin="formula",
      out={"awarded_T5a"})
claim("T5b", "transfer test on LFM3", [("A5.lfm3.score", D), ("FAM_INTEGRITY.lfm3", P)], fam="lfm3", lin="formula",
      out={"awarded_T5b"})
claim("T6-LFM2", "LFM2 against its registered comparator", [("A5.lfm2.score", D), ("T6_CMP.lfm2", D)], fam="lfm2")
claim("T6-LFM3", "LFM3 against its registered comparator", [("A5.lfm3.score", D), ("T6_CMP.lfm3", D)], fam="lfm3")

# ================================================================ replication, per awarded claim, isolated
CLAIMS = {"T4": "qwen", "T8": "qwen", "T5a": "lfm2", "T5b": "lfm3"}
for cl, f in CLAIMS.items():
    teach = "teacherQ" if f == "qwen" else "teacher_" + f
    integ = [("RULER_INTEGRITY_CORE", P), ("F0", P)] if f == "qwen" else [("FAM_INTEGRITY." + f, P),
                                                                          ("FAM_LOCK." + f, P)]
    pin = ("A1.1", P) if f == "qwen" else ("A5." + f + ".pin", P)
    sop = "score" if f == "qwen" else "score_" + f
    static = ["A1.5desc", "RAW_ASM"] if f == "qwen" else ["A5." + f + ".desc", "RAW_ASM." + f]
    prompts = "ADMIT_PROMPTS" if f == "qwen" else "ADMIT_PROMPTS." + f
    inp("REPL_TARGET." + cl, cl + ": the award's private replication package", [("D7", P)], [cl],
        ik="awarded_" + cl, role="declass", fam=f, lin="formula")
    for mode in ("replay", "fresh"):
        task("A6." + mode + "." + cl, cl + ": " + ("exact replay" if mode == "replay" else "fresh replication") +
             ", packed, in the isolated replicator", [("REPL_TARGET." + cl, P), ("D7", P), ("F1p", P),
                                                      ("TDATA.rep." + cl, P), pin, ("A1.2build", P)],
             role="replicator", fam=f, lin="formula", ops={"trainF", teach, "readTD", "pack"}, ra=["RA_repl"],
             out={"replica_file_" + f})
        task("A6." + mode + "score." + cl, cl + ": " + mode + " scored", [("A6." + mode + "." + cl, P),
             ("EVALUATOR", P)] + integ, role="evaluator", fam=f, lin="formula", ops={sop}, ra=["RA_eval"],
             out={"replica_archive_" + f})
    train_port("rep." + cl, f, "formula", static, ["A6.replay." + cl, "A6.fresh." + cl], prompts, "RA_repl",
               gen_role="replicator")
    claim("T7a." + cl, cl + ": exact replay matches", [("A6.replayscore." + cl, D)], fam=f, lin="formula")
    claim("T7b." + cl, cl + ": fresh replication equivalent", [("A6.freshscore." + cl, D)], fam=f, lin="formula")

# ================================================================ sealed audits of otherwise unscored artifacts
for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    sop = "score" if f == "qwen" else "score_" + f
    integ = [("RULER_INTEGRITY_CORE", P), ("F0", P)] if f == "qwen" else [("FAM_INTEGRITY." + f, P),
                                                                          ("FAM_LOCK." + f, P), ("RECEIPT." + f, RC)]
    task("AUDITSCORE." + f, f + ": sealed benchmark audit of an eligible unscored strict file; never counted",
         [("X2_FILE" + sfx, P), ("AUDIT_ONLY_AUTH", P), ("EVALUATOR", P)] + integ, role="evaluator", fam=f,
         ops={sop}, ra=["RA_eval"], out={"binary_archive" if f == "qwen" else "binary_archive_" + f})

# ================================================================ hold-out H, per family
for f in ALLF:
    integ = [("RULER_INTEGRITY_CORE", P)] if f == "qwen" else [("FAM_INTEGRITY." + f, P), ("FAM_LOCK." + f, P)]
    prods = ["A4.5train", "A3.confirm.prism", "A3.confirm.boole"] if f == "qwen" else ["A5." + f + ".conv"]
    rprods = ["A4.5score", "A3.score.prism", "A3.score.boole"] if f == "qwen" else ["A5." + f + ".score"]
    task("H_CLAIM." + f, f + ": restricted claim registration: cohort, reference, protocol, endpoint, power, alpha, "
         "required R evidence", [("D3", P)], role="adjudicator", fam=f)
    node("H_SPEC." + f, f + ": the safe endpoint specification released to the independent author",
         [("H_CLAIM." + f, P)], kind="task", role="declass", fam=f)
    task("H_AUTHOR." + f, f + ": independent authoring of a candidate panel, with no protected item universe",
         [("H_SPEC." + f, P)], role="h_author", fam=f)
    task("H_SCREEN." + f, f + ": the steward's overlap screen against R, T, V, D and other H; sealed membership",
         [("H_AUTHOR." + f, P), ("EXCLUSION_LOCK", P), ("STEWARD_READY", P)], role="steward_priv", fam=f,
         ops={"embed"}, ra=["RA_data"])
    node("H_ADMIT." + f, f + ": the admitted H panel, released to the H evaluator only", [("H_SCREEN." + f, P)],
         kind="task", role="declass", fam=f)
    inp("CLAIM_CAND." + f, f + ": a frozen cohort whose claim needs H", [("D3", P)], prods,
        ik="claim_candidate_" + f, fam=f)
    task("H_CONFIRM." + f, f + ": isolated H confirmation, to the adjudicator only", [("H_ADMIT." + f, P),
         ("H_CLAIM." + f, P), ("CLAIM_CAND." + f, P), ("EVALUATOR", P)] + integ, role="H", fam=f,
         ops={"scoreH_" + f}, ra=["RA_eval"])
    inp("R_SCORE." + f, f + ": the claim's required R score record, keyed by claim, cohort and lineage", [("D3", P)],
        rprods, ik="r_score_" + f, role="evaluator", fam=f)
    claim("BROAD_CLAIM." + f, f + ": a registered broad claim joined with exactly its required R evidence",
          [("H_CONFIRM." + f, D), ("H_CLAIM." + f, P), ("R_SCORE." + f, P)], fam=f)

# ================================================================ map, Qwen
task("SITES.qwen", "the closed structural site and operation universe of the Qwen parent", [("B1", P)], fam="qwen")
task("B4.basis", "per-site dictionary compatibility: a published basis, a local fallback fit, or native-only",
     [("B3", P), ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "dict"}, ra=["RA_map"], out={"basis"}, floor="B3")
inp("BASIS", "a compatible basis certificate per affected site", [("B3", P)], ["B4.basis"], fam="qwen")
task("B4p", "first measurement on the parent", [("B3", P), ("BASIS", P), ("ADMIT_D", P)], fam="qwen",
     ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
claim("MAP-FIRST", "all 56 sites measured", [("B4p", P), ("D10", P), ("SITES.qwen", P)], role="dev", fam="qwen")
task("B4d", "first damage view on PrismML's file", [("B4p", D), ("BASIS", P), ("A2.3pre", P), ("RTN", P),
     ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
task("B4d.boole", "first damage view on Boole's file", [("B4p", D), ("BASIS", P), ("A2.3pre.boole", P), ("RTN", P),
     ("ADMIT_D", P)], fam="qwen", ops={"fwd", "readD", "teacherQ"}, ra=["RA_map"])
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
inp("ROLE_HYP", "an immutable registered role hypothesis", [("D12_ROLE", P)], ["B6", "B8.first", "B8.site"],
    ik="role_hypothesis", fam="qwen")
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
    task(b + ".inventory", f + ": the frozen contribution inventory of the family's sites",
         [(b + ".struct", P), ("SITES." + f, P)], role=r, fam=f)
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
    pred(b + ".roleset", f + ": the complete role set of the family inventory", [(b + ".role", P),
         (b + ".inventory", P)], role=r, fam=f)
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

# ================================================================ files, atlases, paths, archives: per family and publisher
for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    inp("X2_FILE" + sfx, f + ": an exact packed strict file with lineage and version", [("A1.2build", P)], [],
        ik="strict_file" if f == "qwen" else "strict_file_" + f, fam=f)
    inp("PARENT_ATLAS" + sfx, f + ": a partial parent atlas of this family", [("D12", P)],
        ["ATLAS"] if f == "qwen" else ["B13." + f + ".atlas"], role="dev" if f == "qwen" else "fmap_" + f, fam=f)
    inp("PARENT_PATHS" + sfx, f + ": per-item parent traces of this family", [("D12", P)],
        ["B10parent"] if f == "qwen" else ["B13." + f + ".paths"], role="auditor", fam=f)
    inp("X5" + sfx, f + ": one evaluated 1-bit artifact's archive and audit permission", [("EVALUATOR", P)], [],
        ik="binary_archive" if f == "qwen" else "binary_archive_" + f, role="evaluator", fam=f)
for rel in ("prism", "boole"):
    rl = "prism" if rel == "prism" else "none"
    inp("RELEASED_FILE." + rel, "the verified released " + rel + " binary file, outside the strict format",
        [("A1.2build", P)], ["A1.2import." + rel], ik="released_binary_" + rel, fam="qwen", lin=rl)
    inp("X5.rel" + rel, "the released " + rel + " file's evaluated archive", [("EVALUATOR", P)], ["A1.3rel." + rel],
        ik="released_archive_" + rel, role="evaluator", fam="qwen", lin=rl)

# B11 and the child's own map, per family and per released file
CHILDREN = {"qwen": ("X2_FILE", "PARENT_ATLAS", "PARENT_PATHS", "X5", "ADMIT_D", "dev", "auditQ", "AUDIT_AUTH", None),
            "lfm2": ("X2_FILE.lfm2", "PARENT_ATLAS.lfm2", "PARENT_PATHS.lfm2", "X5.lfm2", "ADMIT_D.lfm2", "fmap_lfm2",
                     "audit_lfm2", "AUDIT_AUTH_LFM", None),
            "lfm3": ("X2_FILE.lfm3", "PARENT_ATLAS.lfm3", "PARENT_PATHS.lfm3", "X5.lfm3", "ADMIT_D.lfm3", "fmap_lfm3",
                     "audit_lfm3", "AUDIT_AUTH_LFM", None),
            "relprism": ("RELEASED_FILE.prism", "PARENT_ATLAS", "PARENT_PATHS", "X5.relprism", "ADMIT_D", "dev",
                         "auditQ", "AUDIT_AUTH", "A2.3pre"),
            "relboole": ("RELEASED_FILE.boole", "PARENT_ATLAS", "PARENT_PATHS", "X5.relboole", "ADMIT_D", "dev",
                         "auditQ", "AUDIT_AUTH", "A2.3pre.boole")}
for c, (fin, atlas, paths, x5, dadm, r, aop, aauth, preflight) in CHILDREN.items():
    f = c if c in FAMS else "qwen"
    ln = "prism" if c == "relprism" else "none"
    rd = "readD" if f == "qwen" else "readD_" + f
    k = "CHILD." + c
    pref = "B3" if f == "qwen" else "B13." + f + ".struct"   # the parent's own floor, a separate reference
    task(k + ".struct", c + " child: inventory, rebuild, parity, native ledger and its own floor on its exact bytes",
         [(fin, P), (dadm, P)] + ([(preflight, P)] if preflight else []), role=r, fam=f, lin=ln, ops={"fwd", rd},
         ra=["RA_map"])
    task("B11." + c, c + ": full damage gauge on the exact file", [(fin, P), (atlas, P), ("A1.2build", P), (dadm, P),
         (k + ".struct", P), (pref, P)], role=r, fam=f, lin=ln, ops={"fwd", rd, "dict", "interv"}, ra=["RA_map"],
         floor=k + ".struct")
    task(k + ".sites_universe", c + " child: its closed site universe", [(k + ".struct", P)], role=r, fam=f, lin=ln)
    task(k + ".inventory", c + " child: its frozen contribution inventory", [(k + ".struct", P),
         (k + ".sites_universe", P)], role=r, fam=f, lin=ln)
    task(k + ".locks", c + " child: role, site and path locks from its own pilot", [("D12", P), (k + ".struct", P)],
         role=r, fam=f, lin=ln)
    task(k + ".disc", c + " child: dictionaries, labels and discovery", [(k + ".struct", P), ("LABEL_TOOL", P),
         (dadm, P)], role=r, fam=f, lin=ln, ops={"fwd", rd, "dict", "labelModel", "interv"}, ra=["RA_map"],
         out={"child_role_hypothesis_" + c}, floor=k + ".struct")
    inp("CHILD_ROLE_HYP." + c, c + " child: a registered role hypothesis", [(k + ".locks", P)], [k + ".disc"], role=r,
        fam=f, lin=ln)
    task(k + ".roletest", c + " child: preregistered role test", [("CHILD_ROLE_HYP." + c, P), (k + ".locks", P),
         (k + ".struct", P), (dadm, P)], role=r, fam=f, lin=ln, ops={"fwd", rd, "interv"}, ra=["RA_map"],
         out={"child_role_result_" + c}, floor=k + ".struct")
    inp("CHILD_ROLE_RESULT." + c, c + " child: a valid role-test result", [(k + ".locks", P)], [k + ".roletest"],
        role=r, fam=f, lin=ln)
    pred(k + ".role", c + " child: role certificate", [("CHILD_ROLE_RESULT." + c, P), (k + ".locks", P)], role=r, fam=f,
         lin=ln)
    pred(k + ".roleset", c + " child: complete role set", [(k + ".role", P), (k + ".inventory", P)], role=r, fam=f,
         lin=ln)
    pred(k + ".wiring", c + " child: validated wiring", [(k + ".roleset", P), (k + ".struct", P)], role=r, fam=f, lin=ln)
    task(k + ".sites", c + " child: every site closure", [(k + ".roleset", P), (k + ".locks", P), (k + ".struct", P),
         (dadm, P)], role=r, fam=f, lin=ln, ops={"fwd", rd, "interv"}, ra=["RA_map"], floor=k + ".struct")
    pred(k + ".allsites", c + " child: complete-set join", [(k + ".sites", P), (k + ".sites_universe", P)], role=r,
         fam=f, lin=ln)
    task(k + ".joint", c + " child: joint closure and widening", [(k + ".allsites", P), (k + ".struct", P), (dadm, P)],
         role=r, fam=f, lin=ln, ops={"fwd", rd, "interv"}, ra=["RA_map"], floor=k + ".struct")
    task("B10model." + c, c + ": the file's per-item paths beside the same family's parent traces", [(x5, P),
         (atlas, P), (paths, P), (k + ".role", P), (k + ".locks", P), (aauth, P), ("AUDITOR_READY", P)],
         role="auditor", fam=f, lin=ln, ops={aop, "fwd", "interv"}, ra=["RA_map"], floor=k + ".struct")
    claim("MAP-CHILD." + c, c + ": the file's own six-level map", [(k + ".struct", P), (k + ".wiring", P),
          (k + ".allsites", P), (k + ".joint", P), ("B10model." + c, P), ("B11." + c, P)], fam=f, lin=ln)
    claim("MAP-1BIT." + c, c + ": MAP-1BIT per content hash", [("B11." + c, P), ("D11", P)], role=r, fam=f, lin=ln)
claim("MAP-GAUGE", "three-view audit of both released files", [("B11.relprism", P), ("B11.relboole", P)], role="dev",
      fam="qwen")
claim("MAP-CLOSED", "the finish: all six levels on one map version, no unresolved role in the declared domain",
      [("MAP-M0", P), ("MAP-M1", P), ("MAP-M2", P), ("MAP-WIRING", P), ("B8.all", P), ("B9", P), ("MAP-M4", P)],
      fam="qwen")

# producers of the per-family file and archive inputs, from the declared outputs
for f in ALLF:
    sfx = "" if f == "qwen" else "." + f
    N["X2_FILE" + sfx]["producers"] = sorted(k for k, v in DECL.items() if IKIND["X2_FILE" + sfx] in v["out"])
    N["X5" + sfx]["producers"] = sorted(k for k, v in DECL.items() if IKIND["X5" + sfx] in v["out"])
# every task, authorization and request rests on planning closure
for k, v in N.items():
    if v["kind"] in ("task", "authorization", "request") and not any(d["on"] == "PLAN_CLOSED" for d in v["deps"]):
        v["deps"].append({"on": "PLAN_CLOSED", "need": P})
for i in N:
    if N[i]["kind"] == "input":
        if IKIND.get(i) is None:
            ks = set.intersection(*[DECL[p]["out"] for p in N[i]["producers"]])
            assert len(ks) == 1, (i, ks)
            IKIND[i] = ks.pop()
        DECL[i]["ikind"] = IKIND[i]


# ================================================================ the contract, loaded from its own file
CONTRACT_PATH = Path(__file__).with_name("contract.py")
CT = {}
exec(compile(CONTRACT_PATH.read_text(), str(CONTRACT_PATH), "exec"), CT)
CONTRACT_SHA = hashlib.sha256(CONTRACT_PATH.read_bytes()).hexdigest()
RECORDED_SHA = Path(__file__).with_name("contract.sha256").read_text().split()[0]

# ================================================================ ORACLE: ruling-level requirements
# Written by hand from the rulings and plans, and kept out of the contract so that a contract edit cannot
# weaken them. A change here is a plan amendment. Sources are file and section.
FAMILIES = {"qwen", "lfm2", "lfm3", "shared"}
LINEAGES = {"none", "prism", "boole", "formula"}
NEUTRAL = {"shared", "none"}
VALID = {"PASS", "FAIL", "INCONCLUSIVE"}
OPEN_ROLES = {"dev"}
ROLES_ORACLE = {"dev", "steward_priv", "evaluator", "auditor", "reserve_audit", "fmap_lfm2", "fmap_lfm3", "H",
                "h_author", "replicator", "adjudicator", "control", "declass"}
RECEIPT_FIELDS = ["request_id", "slot"]
PORT_SCHEMA = {   # exact released fields per declassifier port (shared-rules.md, 2C item 9)
    "receipt": ["request_id", "slot"],
    "freeze": ["recipe_identity", "recipe_version", "target_specs"],
    "replication": ["claim_id", "recipe_identity", "cohort_ids", "protocol", "margins", "seed_rule"],
    "admission": ["admission_id", "manifest_hash", "kept_bytes_handle"],
    "audit_panel": ["admission_id", "manifest_hash", "kept_bytes_handle"],
    "replica_data": ["admission_id", "manifest_hash", "kept_bytes_handle"],
    "opaque_lock": ["opaque_id"],
    "h_spec": ["claim_id", "endpoint_spec", "task_format", "power_parameters"],
    "h_admit": ["claim_id", "panel_id", "panel_handle"],
    "selected_set": ["selection_version", "candidate_ids"],
}
PORT_RECIPIENT_ROLES = {   # who may receive each port
    "receipt": {"dev", "evaluator"},
    "freeze": {"dev", "evaluator", "control"},
    "replication": {"replicator"},
    "admission": {"dev", "fmap_lfm2", "fmap_lfm3", "replicator", "declass"},
    "audit_panel": {"reserve_audit"},
    "replica_data": {"replicator"},
    "opaque_lock": {"dev", "fmap_lfm2", "fmap_lfm3", "declass"},
    "h_spec": {"h_author"},
    "h_admit": {"H"},
    "selected_set": {"reserve_audit"},
}
FORBIDDEN_REACH = {   # role -> roles it must never reach except through a declassifier (closure of FLOW)
    "steward_priv": {"dev", "H", "h_author", "evaluator", "replicator", "reserve_audit", "auditor", "fmap_lfm2",
                     "fmap_lfm3", "adjudicator", "control"},
    "evaluator": {"dev", "steward_priv", "h_author", "replicator", "fmap_lfm2", "fmap_lfm3", "reserve_audit"},
    "auditor": {"dev", "evaluator", "replicator", "steward_priv"},
    "reserve_audit": {"dev", "evaluator", "replicator", "steward_priv"},
    "H": {"dev", "evaluator", "h_author", "steward_priv", "auditor", "replicator", "fmap_lfm2", "fmap_lfm3"},
    "h_author": {"dev", "H", "evaluator", "auditor", "adjudicator"},
    "replicator": {"dev", "fmap_lfm2", "fmap_lfm3", "reserve_audit"},
    "fmap_lfm2": {"dev", "fmap_lfm3", "replicator"},
    "fmap_lfm3": {"dev", "fmap_lfm2", "replicator"},
    "adjudicator": {"dev", "evaluator", "replicator"},
    "control": {"dev", "steward_priv", "replicator"},
}
OP_ORACLE = {   # the least each operation must rest on (contract OP_RULES may add, never remove)
    "score": ["EVALUATOR", "RULER_INTEGRITY_CORE", "F0"],
    "score_lfm2": ["EVALUATOR", "FAM_INTEGRITY.lfm2", "FAM_LOCK.lfm2"],
    "score_lfm3": ["EVALUATOR", "FAM_INTEGRITY.lfm3", "FAM_LOCK.lfm3"],
    "scoreParent_lfm2": ["EVALUATOR", "FAM_LOCK.lfm2", "F2"], "scoreParent_lfm3": ["EVALUATOR", "FAM_LOCK.lfm3", "F2"],
    "scoreH_qwen": ["H_ADMIT.qwen", "RULER_INTEGRITY_CORE", "EVALUATOR"],
    "scoreH_lfm2": ["H_ADMIT.lfm2", "FAM_INTEGRITY.lfm2", "EVALUATOR"],
    "scoreH_lfm3": ["H_ADMIT.lfm3", "FAM_INTEGRITY.lfm3", "EVALUATOR"],
    "auditQ": ["AUDIT_AUTH", "AUDITOR_READY", "RULER_INTEGRITY_CORE"],
    "audit_lfm2": ["AUDIT_AUTH_LFM", "AUDITOR_READY"], "audit_lfm3": ["AUDIT_AUTH_LFM", "AUDITOR_READY"],
    "auditV": ["ADMIT_VAUDIT.1", "RESERVE_AUDITOR_READY", "SELECTED_SET"],
    "selV": ["V_READY", "F1s"], "selVfresh": ["ADMIT_VSELECT.2", "F1s.v2"],
    "embed": ["EXCLUSION_LOCK", "STEWARD_READY"],
    "genTeacher": ["A1.1", "ADMIT_PROMPTS"], "genTeacher_lfm2": ["A5.lfm2.pin", "ADMIT_PROMPTS.lfm2"],
    "genTeacher_lfm3": ["A5.lfm3.pin", "ADMIT_PROMPTS.lfm3"],
    "fwdFix": ["FIXTURE"], "pack": ["A1.2build"], "kl": ["B3"], "train": ["F1p"], "trainF": ["F1p"],
    "readD": ["ADMIT_D"], "readD_lfm2": ["ADMIT_D.lfm2"], "readD_lfm3": ["ADMIT_D.lfm3"],
    "readT": ["ADMIT_TGEN"], "calT": ["CALIB_T"], "calT_lfm2": ["CALIB_T.lfm2"], "calT_lfm3": ["CALIB_T.lfm3"],
    "teacherQ": ["A1.1"], "teacher_lfm2": ["A5.lfm2.pin"], "teacher_lfm3": ["A5.lfm3.pin"],
    "pilotV": ["ADMIT_VPILOT", "F1p"], "trainP": ["PROXY_ADMIT"], "trainE": ["ADMIT_ENG", "F2"],
    "labelModel": ["LABEL_TOOL"],
}
MODEL_OPS = {"fwd", "fwdFix", "kl", "pilotV", "selV", "selVfresh", "auditV", "train", "trainF", "trainP", "trainE",
             "readTD", "readT", "readD", "readD_lfm2", "readD_lfm3", "calT", "calT_lfm2", "calT_lfm3", "genTeacher",
             "genTeacher_lfm2", "genTeacher_lfm3", "genStudent", "teacherQ", "teacher_lfm2", "teacher_lfm3", "embed",
             "score", "score_lfm2", "score_lfm3", "scoreParent_lfm2", "scoreParent_lfm3", "scoreH_qwen", "scoreH_lfm2",
             "scoreH_lfm3", "auditQ", "audit_lfm2", "audit_lfm3", "audit_gen_lfm2", "audit_gen_lfm3", "dict", "interv",
             "labelModel"}
OP_CAMPAIGN = {   # the run authorizations each operation may run under (shared-rules.md, D2 and 2C)
    "auditQ": {"RA_map"}, "auditV": {"RA_race"}, "audit_gen_lfm2": {"RA_eval"}, "audit_gen_lfm3": {"RA_eval"},
    "audit_lfm2": {"RA_map"}, "audit_lfm3": {"RA_map"}, "calT": {"RA_diag", "RA_race"},
    "calT_lfm2": {"RA_transfer"}, "calT_lfm3": {"RA_transfer"}, "dict": {"RA_map"}, "embed": {"RA_data"},
    "fwd": {"RA_diag", "RA_map", "RA_pilot", "RA_race", "RA_recovery", "RA_ref", "RA_transfer"},
    "fwdFix": {"RA_ref", "RA_transfer"}, "genStudent": {"RA_race", "RA_recovery", "RA_repl", "RA_transfer"},
    "genTeacher": {"RA_data"}, "genTeacher_lfm2": {"RA_data"}, "genTeacher_lfm3": {"RA_data"},
    "interv": {"RA_diag", "RA_map"}, "kl": {"RA_diag", "RA_pilot", "RA_race", "RA_recovery"},
    "labelModel": {"RA_map"}, "pack": {"RA_diag", "RA_race", "RA_recovery", "RA_repl", "RA_transfer", "RA_ref"},
    "pilotV": {"RA_diag", "RA_pilot"}, "readD": {"RA_diag", "RA_map", "RA_pilot", "RA_ref"},
    "readD_lfm2": {"RA_map"}, "readD_lfm3": {"RA_map"}, "readT": {"RA_pilot"},
    "readTD": {"RA_pilot", "RA_race", "RA_recovery", "RA_repl", "RA_transfer"}, "score": {"RA_eval"},
    "scoreH_lfm2": {"RA_eval"}, "scoreH_lfm3": {"RA_eval"}, "scoreH_qwen": {"RA_eval"},
    "scoreParent_lfm2": {"RA_eval"}, "scoreParent_lfm3": {"RA_eval"}, "score_lfm2": {"RA_eval"},
    "score_lfm3": {"RA_eval"}, "selV": {"RA_race", "RA_recovery"}, "selVfresh": {"RA_race"},
    "teacherQ": {"RA_data", "RA_diag", "RA_map", "RA_pilot", "RA_race", "RA_recovery", "RA_ref", "RA_repl"},
    "teacher_lfm2": {"RA_data", "RA_repl", "RA_transfer"}, "teacher_lfm3": {"RA_data", "RA_repl", "RA_transfer"},
    "train": {"RA_pilot", "RA_race", "RA_recovery"}, "trainE": {"RA_transfer"},
    "trainF": {"RA_race", "RA_recovery", "RA_repl", "RA_transfer"}, "trainP": {"RA_pilot"},
}
CROSSINGS = {   # the only registered crossings of family or lineage (shared-rules.md, 2C item 9, Scope)
    ("A5.lfm3.conv", "A5.check350"), ("A5.lfm3.score", "RECEIPT.lfm2"),
    ("B13.lfm2.struct", "B13freeze"), ("B13.lfm3.struct", "B13freeze"),
}
RECEIPT_REQUIRED = [   # consumer, receipt (conversion A4.7, A5; shared 2C item 9)
    ("A4.7", "RECEIPT.a45"), ("A4.7design", "RECEIPT.a45"), ("A5.lfm3.score", "RECEIPT.lfm2"),
    ("A5.lfm2.floorscore", "RECEIPT.lfm2"), ("A5.lfm3.floorscore", "RECEIPT.lfm3"),
    ("T6_CMP.lfm2", "RECEIPT.lfm2"), ("T6_CMP.lfm3", "RECEIPT.lfm3"),
    ("AUDITSCORE.lfm2", "RECEIPT.lfm2"), ("AUDITSCORE.lfm3", "RECEIPT.lfm3"),
]


RECEIPT_SOURCE = {"a45": "A4.5score", "lfm2": "A5.lfm2.score", "lfm3": "A5.lfm3.score"}


# ruling-level policy: the plans' registered exceptions, version chains, data-consumption rules, floors,
# role pins, optional steps, evidence inputs, approved reasons and lock nodes (moved here from the contract so
# that no contract edit can widen them)
DATA_OPS = {"readD", "readD_lfm2", "readD_lfm3", "readT", "readTD", "pilotV", "selV", "selVfresh", "auditV", "calT",
            "calT_lfm2", "calT_lfm3", "auditQ", "audit_lfm2", "audit_lfm3", "fwdFix", "genStudent", "genTeacher",
            "genTeacher_lfm2", "genTeacher_lfm3"}
REQUIRE_EXCEPT = {   # (operation, node, capability): the parent scorer establishes the integrity the others need
    ("score", "A1.3parent", "RULER_INTEGRITY_CORE"),
}
CONDITIONAL = {"D8": {"consumers": ["A1.1"]}}
RECURSIVE = {   # input -> producers that are later versions resting on an earlier certified version of the same input
    "ARM_CKPT": ["A4.4armN"], "RECIPE_SEL": ["A4.7sel"],
    "TDATA.race": ["ONDESC.race"], "TDATA.conf": ["ONDESC.conf"],
    "TDATA.recconf.prism": ["ONDESC.recconf.prism"], "TDATA.recconf.boole": ["ONDESC.recconf.boole"],
    "TDATA.lfm2": ["ONDESC.lfm2"], "TDATA.lfm3": ["ONDESC.lfm3"],
    "TDATA.rep.T4": ["ONDESC.rep.T4"], "TDATA.rep.T8": ["ONDESC.rep.T8"],
    "TDATA.rep.T5a": ["ONDESC.rep.T5a"], "TDATA.rep.T5b": ["ONDESC.rep.T5b"],
}
CONSUME = {   # a node consuming admitted data declares an operation that reads it
    "ADMIT_TGEN": ["readT"], "TDATA.*": ["readTD"], "ONPOL.early": ["readTD"], "ONPOL.late": ["readTD"],
    "ADMIT_D": ["readD"], "ADMIT_D.lfm2": ["readD_lfm2"], "ADMIT_D.lfm3": ["readD_lfm3"],
    "ADMIT_TRAW": ["readTD"], "ADMIT_TRAW.lfm2": ["readTD"], "ADMIT_TRAW.lfm3": ["readTD"],
    "ADMIT_VPILOT": ["pilotV"], "ADMIT_VSELECT.1": ["selV"], "ADMIT_VSELECT.2": ["selVfresh"],
    "ADMIT_VAUDIT.1": ["auditV"], "SELECTED_SET": ["auditV"],
    "CALIB_T": ["calT"], "CALIB_T.lfm2": ["calT_lfm2"], "CALIB_T.lfm3": ["calT_lfm3"],
    "ADMIT_PROMPTS": ["genTeacher", "genStudent"], "ADMIT_PROMPTS.lfm2": ["genTeacher_lfm2", "genStudent"],
    "ADMIT_PROMPTS.lfm3": ["genTeacher_lfm3", "genStudent"],
    "PROXY_ADMIT": ["trainP"], "ADMIT_ENG": ["trainE"], "FIXTURE": ["fwdFix"],
}
CONSUME_EXEMPT = {   # handling admitted files without reading their contents into a model
    "ADMIT_D": ["B2"], "ADMIT_TRAW": ["RAW_ASM"], "ADMIT_TRAW.lfm2": ["RAW_ASM.lfm2"],
    "ADMIT_TRAW.lfm3": ["RAW_ASM.lfm3"], "ADMIT_VSELECT.1": ["V_READY"], "ADMIT_VSELECT.2": ["F1s.v2"],
}
FLOOR_NODES = {"B3": "qwen", "B13.lfm2.struct": "lfm2", "B13.lfm3.struct": "lfm3", "CHILD.qwen.struct": "qwen",
               "CHILD.lfm2.struct": "lfm2", "CHILD.lfm3.struct": "lfm3", "CHILD.relprism.struct": "qwen",
               "CHILD.relboole.struct": "qwen"}
OP_IMPLIES = {"train": "pack", "trainF": "pack"}
OP_IMPLIES_EXEMPT = {"A1.5", "A1.7"}   # loss verification and throughput only; no candidate
OP_ROLE = {   # operations that may run only in these roles
    "embed": ["steward_priv"], "score": ["evaluator"], "score_lfm2": ["evaluator"], "score_lfm3": ["evaluator"],
    "scoreParent_lfm2": ["evaluator"], "scoreParent_lfm3": ["evaluator"], "audit_gen_lfm2": ["evaluator"],
    "audit_gen_lfm3": ["evaluator"], "scoreH_qwen": ["H"], "scoreH_lfm2": ["H"], "scoreH_lfm3": ["H"],
    "auditQ": ["auditor"], "audit_lfm2": ["auditor"], "audit_lfm3": ["auditor"], "auditV": ["reserve_audit"],
    "readD_lfm2": ["fmap_lfm2"], "readD_lfm3": ["fmap_lfm3"], "genStudent": ["dev", "replicator"],
    "trainF": ["dev", "replicator"],
}
NODE_ROLE_PIN = {   # protected nodes whose role is fixed by name
    "RULER_ITEMS": "steward_priv", "EXCLUSION_LOCK": "steward_priv", "SCREEN": "steward_priv",
    "SCREEN.static": "steward_priv", "B2.screen": "steward_priv", "A1.5desc": "steward_priv",
    "A3.3desc.early": "steward_priv", "A3.3desc.late": "steward_priv", "A5.lfm2.desc": "steward_priv",
    "A5.lfm3.desc": "steward_priv", "V_ALLOC.1": "steward_priv", "V_ALLOC.2": "steward_priv",
    "H_AUTHOR.qwen": "h_author", "H_AUTHOR.lfm2": "h_author", "H_AUTHOR.lfm3": "h_author",
    "H_SCREEN.qwen": "steward_priv", "H_SCREEN.lfm2": "steward_priv", "H_SCREEN.lfm3": "steward_priv",
    "H_CONFIRM.qwen": "H", "H_CONFIRM.lfm2": "H", "H_CONFIRM.lfm3": "H", "A4.4audit": "reserve_audit",
    "RULER_INTEGRITY_CORE": "evaluator", "FAM_INTEGRITY.lfm2": "evaluator", "FAM_INTEGRITY.lfm3": "evaluator",
    "QUAL": "adjudicator", "FIRST_QUAL": "adjudicator", "H_CLAIM.qwen": "adjudicator",
    "H_CLAIM.lfm2": "adjudicator", "H_CLAIM.lfm3": "adjudicator",
}
OPTIONAL = {   # optional by plan: attempted, or closed as UNAVAILABLE by its own registered disposition event
    "A4.3": "the proxy pilots are a design aid; the baseline is specified from A1.7 without them",
    "A4.1Lf": "the forward-only ladder informs, never gates, the retraining ladder and the race",
    "A4.2": "start P1 is one registered start among several",
    "A4.4armN": "a later stage runs only from a certified continuation the design registered",
    "A4.4arm0": "an arm whose objective's data cannot be admitted is closed only by the design's registered "
                "infeasibility rule for that element",
    "B4p": "the first parent measurement informs the damage view and the freeze; the freeze rests on native interfaces",
    "B6": "labels need the label tool; discovery proceeds on native evidence without labels",
    "B7sem": "semantic wiring is a hypothesis aid; discovery proceeds on native wiring",
}
EVIDENCE_INPUTS = {   # inputs satisfied by any valid scientific record, whatever its verdict
    "ANCHOR_F", "PRED_F", "ANCHOR_R.prism", "ANCHOR_R.boole", "PRED_R.prism", "PRED_R.boole", "R_SCORE.qwen",
    "R_SCORE.lfm2", "R_SCORE.lfm3", "X5", "X5.lfm2", "X5.lfm3", "X5.relprism", "X5.relboole", "PARENT_ARCHIVE.qwen",
    "PARENT_ARCHIVE.lfm2", "PARENT_ARCHIVE.lfm3",
}
REASON_IDS = {   # approved reasons for a non-pass edge
    "VALID_RECORD": "the consumer reads a valid scientific record, whatever its verdict",
    "OPTIONAL_RESULT": "the consumer uses an optional step's result when it ran, or its registered unavailability",
    "ADMIT_OUTCOME": "admission reads the run's outcome and records NOT_ADMITTED with a reason",
    "DESIGN_MEMBER": "completeness reads each registered design member's record",
    "SCREEN_BATCH": "the steward screens each generated batch",
    "PARENT_RECORD": "an integrity predicate reads the parent scorer's record",
}
LOCK_NODES = {   # approvals, locks and integrity results: never consumed by a done edge
    "F0", "F0rel.prism", "F0rel.boole", "F1p", "F1s", "F1s.v2", "L_rec", "FAM_LOCK.lfm2", "FAM_LOCK.lfm3",
    "D12_ROLE", "D12_SITE", "D12_PATH", "STEWARD_READY", "EVALUATOR", "AUDITOR_READY", "RESERVE_AUDITOR_READY",
    "GATE_READY", "RULER_INTEGRITY_CORE", "FAM_INTEGRITY.lfm2", "FAM_INTEGRITY.lfm3", "V_READY", "EXCLUSION_LOCK",
    "RULER_ITEMS", "RACE_DESIGN", "A1.4design", "A4.7design", "B13.lfm2.lock", "B13.lfm3.lock",
    "B13.lfm2.rolelock", "B13.lfm2.sitelock", "B13.lfm2.pathlock", "B13.lfm3.rolelock", "B13.lfm3.sitelock",
    "B13.lfm3.pathlock", "LABEL_TOOL",
}
SITE_COUNT = {"qwen": 56}


def floor_of(k, fam):
    """Each subject's own numerical floor (map-track.md, B11 and MAP-CHILD; B13; shared 2C item 9)."""
    for c in ("qwen", "lfm2", "lfm3", "relprism", "relboole"):
        if k.startswith(("CHILD." + c + ".", "B11." + c, "B10model." + c)):
            return "CHILD." + c + ".struct"
    if k.startswith("B13."):
        return k.split(".")[0] + "." + k.split(".")[1] + ".struct"
    return "B3" if fam == "qwen" else None


EARLIER_RESTS = [   # the capability obligations carried from earlier rounds, renamed to this graph
    ("A5.lfm2.score", "FAM_INTEGRITY.lfm2"), ("A5.lfm3.score", "FAM_INTEGRITY.lfm3"), ("QUAL", "ANCHOR_F"),
    ("QUAL", "PRED_F"), ("QUAL", "RULER_INTEGRITY_CORE"), ("QUAL", "D14"), ("T8", "ANCHOR_F"), ("T8", "PRED_F"),
    ("F2", "QUAL"), ("A3.2", "REC_CKPT1.prism"), ("A3.3late", "REC_CKPT2.prism"), ("A3.4b", "REC_CKPT1.boole"),
    ("A4.7sel", "F1s.v2"), ("T3", "RACE_COMPLETE"), ("B13freeze", "B3"), ("B13freeze", "B5native"),
    ("B10parent", "PARENT_ARCHIVE.qwen"), ("B13.lfm2.paths", "PARENT_ARCHIVE.lfm2"),
    ("B13.lfm3.paths", "PARENT_ARCHIVE.lfm3"), ("H_CONFIRM.lfm2", "FAM_INTEGRITY.lfm2"),
    ("H_CONFIRM.lfm3", "FAM_INTEGRITY.lfm3"), ("A6.freshscore.T5a", "FAM_INTEGRITY.lfm2"),
    ("A6.freshscore.T5b", "FAM_INTEGRITY.lfm3"), ("A6.fresh.T5a", "T5a"), ("A6.fresh.T5b", "T5b"),
    ("A6.fresh.T4", "T4"), ("A6.fresh.T8", "T8"), ("CHILD.lfm2.struct", "ADMIT_D.lfm2"),
    ("CHILD.lfm3.struct", "ADMIT_D.lfm3"), ("ANCHOR_F", "T2score.cov"), ("ANCHOR_R.boole", "A2.4adm"),
    ("ROLE_HYP", "RA_map"), ("ROLE_HYP", "B3"), ("A6.fresh.T5b", "REPL_TARGET.T5b"), ("A2.4", "A1.4"),
    ("B11.lfm2", "B13.lfm2.atlas"), ("B11.lfm3", "B13.lfm3.atlas"), ("B10model.lfm2", "B13.lfm2.paths"),
    ("B10model.lfm3", "B13.lfm3.paths"), ("A4.5train", "RECIPE_SEL"), ("A3.3late", "ONPOL.late"),
    ("A3.3early", "ONPOL.early"), ("T0", "D9"), ("MAP-FIRST", "D10"), ("MAP-WIRING", "D12"), ("MAP-LFM2", "D12"),
    ("MAP-1BIT.qwen", "D11"), ("A3.1", "L_rec"), ("A3.2", "F1s"), ("A4.3", "F1p"), ("A4.1Lr", "A4.4pilot"),
    ("B4d", "A2.3pre"), ("MAP-CLOSED", "MAP-M4"), ("A1.7", "D1"), ("EVALUATOR", "A1.3build"), ("A1.7", "F1p"),
    ("A4.6", "B12"), ("A4.6", "A1.5"), ("A2.2", "B1"), ("B4d", "RTN"), ("A3.4", "A2.4adm"), ("MAP-CLOSED", "B8.all"),
    ("MAP-CLOSED", "MAP-WIRING"), ("MAP-CLOSED", "MAP-M0"), ("MAP-CLOSED", "MAP-M1"), ("B9", "B8.all"),
    ("A1.2c", "D1"), ("A6.fresh.T4", "RA_repl"), ("A5.lfm2.conv", "RA_transfer"), ("MAP-LFM2", "AUDIT_AUTH_LFM"),
    ("A1.2c", "RTN"), ("RTN", "A1.1"), ("A4.3", "A1.2build"), ("A1.7", "A1.1"), ("B8.role", "D12_ROLE"),
    ("B10parent", "D12_PATH"), ("A6.freshscore.T4", "RA_eval"), ("B13.lfm2.paths", "B13.lfm2.lock"),
    ("A1.5", "ADMIT_TGEN"), ("A1.5gen", "ADMIT_PROMPTS"), ("B2", "ADMIT_D"), ("SCREEN", "EXCLUSION_LOCK"),
    ("B2.screen", "EXCLUSION_LOCK"), ("T2score.cov", "RULER_INTEGRITY_CORE"), ("A3.score.prism", "REC_SEL.prism"),
    ("A4.5score", "RECIPE_SEL"), ("B11.qwen", "X2_FILE"), ("A1.5", "A1.1"), ("A3.1", "A1.1"), ("A3.3early", "A1.1"),
    ("A1.1", "B3.parity"), ("EXCLUSION_LOCK", "RULER_ITEMS"), ("F0", "RULER_ITEMS"), ("MAP-M1", "B3"),
    ("A1.4", "B3"), ("D12_ROLE", "B3"), ("A4.6", "START_SEL"), ("B10model.qwen", "EVALUATOR"),
    ("B13.lfm2.lock", "RULER_ITEMS"), ("B4d.boole", "A1.2import.boole"), ("B3", "A1.1"), ("A1.4", "PILOT_PAIR"),
    ("F1s", "V_READY"), ("A4.1cov", "CALIB_T"), ("B10parent", "RULER_INTEGRITY_CORE"),
    ("B4d.boole", "A2.3pre.boole"), ("R-rungs.prism", "ANCHOR_R.prism"), ("R-rungs.prism", "PRED_R.prism"),
    ("A3.score.prism", "A3.confirm.prism"), ("F-rungs", "ANCHOR_F"), ("F-rungs", "PRED_F"),
    ("A5.lfm2.conv", "A5.check350"), ("A5.lfm3.score", "FAM_LOCK.lfm3"), ("F2", "FAM_LOCK.lfm2"),
    ("B11.qwen", "PARENT_ATLAS"), ("B13.lfm2.paths", "B13.lfm2.role"), ("B8.confirm", "ROLE_SET"),
    ("H_CONFIRM.qwen", "H_ADMIT.qwen"), ("B10model.qwen", "PARENT_PATHS"), ("A2.4core", "A2.4fp.boole"),
    ("A4.4", "ARM_CKPT"), ("B10model.lfm2", "AUDIT_AUTH_LFM"), ("B10model.qwen", "AUDIT_AUTH"),
    ("B10model.qwen", "CHILD.qwen.role"), ("B10model.lfm2", "CHILD.lfm2.role"),
    ("CHILD.lfm2.disc", "CHILD.lfm2.struct"), ("RULER_ITEMS", "STEWARD_READY"), ("A5.check350", "F2"),
    ("A5.lfm2.gen", "ADMIT_PROMPTS.lfm2"), ("T6_CMP.lfm2", "F2"), ("T6_CMP.lfm3", "FAM_INTEGRITY.lfm3"),
    ("B13.lfm2.struct", "A5.lfm2.pin"), ("B13.lfm2.struct", "ADMIT_D.lfm2"), ("MAP-CHILD.qwen", "CHILD.qwen.joint"),
    ("MAP-CHILD.qwen", "CHILD.qwen.sites"), ("MAP-CHILD.lfm3", "CHILD.lfm3.joint"), ("MAP-WIRING", "VALID_WIRING"),
    ("B8.roletest", "ROLE_HYP"), ("A2.4", "A2.1cfg.boole"), ("A2.3pre.boole", "A2.1cfg.boole"),
    ("A6.fresh.T4", "REPL_TARGET.T4"), ("T8", "RULER_INTEGRITY_CORE"), ("A4.4cut", "F1s"),
    ("A4.4armN", "STAGE_CERT"), ("A3.ckptsel.prism", "F1s"), ("A1.1", "PLAN_CLOSED"), ("B1", "PLAN_CLOSED"),
    ("A1.2build", "PLAN_CLOSED"), ("A5.lfm2.floorscore", "FAM_INTEGRITY.lfm2"),
]
EARLIER_INDEPENDENT = [
    ("A4.7", "A4.5score"), ("A4.7", "A4.5train"), ("A5.lfm3.score", "A5.lfm2.score"),
    ("A5.lfm3.score", "A5.lfm2.conv"), ("A5.lfm2.conv", "A5.lfm2.parent"), ("A5.lfm3.conv", "A5.lfm3.parent"),
    ("A5.lfm2.conv", "A5.lfm2.score"), ("F2", "A5.lfm2.score"), ("F2", "A5.lfm3.score"), ("A4.4", "A4.3"),
    ("A4.4", "A4.1Lf"), ("B13freeze", "B4p"), ("B13.lfm2.struct", "QUAL"), ("B13.lfm2.struct", "A4.5score"),
    ("B13.lfm3.struct", "QUAL"), ("CHILD.lfm2.struct", "RTN"), ("CHILD.lfm3.struct", "RTN"),
    ("A4.5train", "RULER_INTEGRITY_CORE"), ("A6.fresh.T4", "A5.lfm2.score"), ("A6.freshscore.T5a", "T5b"),
    ("A6.freshscore.T5b", "T5a"), ("QUAL", "A1.3rel.prism"), ("ANCHOR_R.boole", "A1.3rel.boole"),
    ("B10model.lfm3", "B10parent"), ("B11.lfm2", "ATLAS"), ("B11.lfm3", "ATLAS"), ("CHILD.lfm2.struct", "X2_FILE"),
    ("A3.4", "A1.2import.prism"), ("F2", "B8.first"), ("F2", "B12"), ("F2", "B13freeze"), ("F2", "T4"),
    ("F2", "F-rungs"), ("F2", "T6"), ("T2", "T0"), ("A4.5score", "T0"), ("F0", "D9"), ("F0", "D6"),
    ("A4.5train", "D12"), ("A4.1cov", "A1.2c"), ("A4.5train", "A1.2c"), ("MAP-CLOSED", "A4.5score"),
    ("B10parent", "A4.5score"), ("B13freeze", "B9"), ("B13freeze", "B8.first"), ("B12", "B8.all"),
    ("B5native", "B4p"), ("A3.1", "A1.3parent"), ("A3.1", "A2.3"), ("A3.1", "F0"), ("A4.2", "T2score.cov"),
    ("A4.4", "B12"), ("MAP-M4", "B9"), ("MAP-LFM3", "MAP-LFM2"), ("A4.3", "F0"), ("A3.3early", "A3.2"),
    ("A3.1", "A2.4"), ("B8.site", "B8.first"), ("B11.qwen", "B4d"), ("B12", "B8.first"), ("A4.4", "A4.1Lr"),
    ("A1.2build", "D1"), ("B1", "D1"), ("A1.3build", "D1"), ("MAP-LFM2", "F2"), ("MAP-LFM3", "B13.lfm2.joint"),
    ("A4.4", "X4_READY"), ("A4.1cov", "T2score.cov"), ("B10model.qwen", "A4.5score"), ("A4.5train", "A4.4"),
    ("A4.5train", "X4_READY"), ("T8", "A4.7"), ("A4.3", "A1.2import.prism"), ("A4.1cov", "A1.2import.prism"),
    ("MAP-GAUGE", "B4d"), ("B13.lfm2.gen", "F0"), ("B13.lfm2.paths", "F2"), ("B8.role", "B8.all"),
    ("T2score.cov", "A1.2import.prism"), ("A4.5score", "A1.2import.prism"), ("B10parent", "A1.2import.prism"),
    ("T2score.cov", "T0"), ("A4.5score", "A1.3rel.prism"), ("B2", "B2.screen"), ("A1.1", "B2"),
    ("A1.1", "A1.3build"), ("A1.1", "EXCLUSION_LOCK"), ("EXCLUSION_LOCK", "A1.3build"), ("B3.parity", "B2"),
    ("A1.3build", "RULER_ITEMS"), ("B4d.boole", "A1.2import.prism"), ("B4d.boole", "A1.3build"), ("B4d.boole", "F0"),
    ("A4.1cov", "A1.5"), ("A1.4", "F0rel.prism"), ("A2.4", "A1.2import.prism"), ("B11.lfm2", "B8.role"),
    ("B11.lfm3", "B8.role"), ("B13.lfm2.paths", "B8.role"), ("A5.lfm2.conv", "B13.lfm2.joint"), ("A4.6", "A4.4"),
    ("R-rungs.prism", "A1.3rel.boole"), ("B10model.lfm2", "B10parent"), ("B10model.lfm2", "AUDIT_AUTH"),
    ("A4.6einit", "START_SEL"), ("A3.score.boole", "A1.2import.prism"), ("A3.4b", "A1.2import.prism"),
    ("A1.4", "A1.2import.prism"), ("B13.lfm2.struct", "B8.role"), ("MAP-CHILD.qwen", "B8.all"),
    ("MAP-CHILD.qwen", "B9"), ("A5.lfm2.parent", "A5.check350"), ("A5.lfm2.conv", "B13freeze"),
    ("RULER_ITEMS", "EVALUATOR"), ("SCREEN.static", "A1.3build"),
]


def R(rid, node, *parts, mode="rests", src=""):
    return [(rid, node, p, mode, src) for p in parts]


REQUIREMENTS = (   # (id, node, component, mode, source); rests: a pass-chain capability; evidence: a valid record
    R("T0", "T0", "RULER_INTEGRITY", "RULER_INTEGRITY_CORE", "D9", src="conversion 2A, T0")
    + R("T0e", "T0", "A1.3parent", "A1.3rel.prism", "A1.3rel.boole", mode="evidence", src="conversion 2A, T0")
    + R("T1", "T1", "A1.2import.prism", "A1.2layout", "A1.2c", "B1", "A1.2build", "RTN", src="conversion 2A, T1")
    + R("T2", "T2", "T2score.rtn", "T2score.cov", mode="evidence", src="conversion 2A, T2")
    + R("T3", "T3", "A4.4", "RACE_COMPLETE", "RACE_DESIGN", "F1s", src="conversion 2A, T3; A4.4")
    + R("T3e", "T3", "A4.4audit", "A4.4armRaw", "A4.4arm0", "A4.4cut", mode="evidence", src="conversion A4.4")
    + R("T4", "T4", "A4.5score", "A1.3rel.prism", mode="evidence", src="conversion 2A, T4")
    + R("FR", "F-rungs", "ANCHOR_F", "PRED_F", "D6", "D15", src="conversion 2B; D15")
    + R("FRe", "F-rungs", "A4.5score", "T2score.cov", mode="evidence", src="conversion 2B")
    + R("T6", "T6", "T6_REG", src="conversion 2A, T6 comparators")
    + R("T6e", "T6", "A4.5score", "T6_CMP", mode="evidence", src="conversion 2A, T6")
    + R("T8", "T8", "RULER_INTEGRITY_CORE", "ANCHOR_F", "PRED_F", "D5", src="conversion 2A, T8; 2B")
    + R("T8e", "T8", "A4.5score", mode="evidence", src="conversion 2A, T8")
    + R("QUAL", "QUAL", "ANCHOR_F", "PRED_F", "RULER_INTEGRITY_CORE", "D3", "D5", "D14", src="conversion 2B; D14")
    + R("QUALe", "QUAL", "A4.5score", mode="evidence", src="conversion 2B")
    + R("F2", "F2", "FIRST_QUAL", "QUAL", "A5.lfm2.pin", "A5.lfm3.pin", "FAM_LOCK.lfm2", "FAM_LOCK.lfm3",
        src="conversion A5 item 1; D14")
    + R("T5a", "T5a", "FAM_INTEGRITY.lfm2", src="conversion 2A, T5a; A5")
    + R("T5ae", "T5a", "A5.lfm2.score", "F2", "A5.check350", "REQ.lfm2", mode="evidence", src="conversion A5")
    + R("T5b", "T5b", "FAM_INTEGRITY.lfm3", src="conversion 2A, T5b; A5")
    + R("T5be", "T5b", "A5.lfm3.score", "F2", "A5.check350", "REQ.lfm3", mode="evidence", src="conversion A5")
    + R("T6L2", "T6-LFM2", "A5.lfm2.score", "T6_CMP.lfm2", mode="evidence", src="conversion 2A, T6")
    + R("T6L3", "T6-LFM3", "A5.lfm3.score", "T6_CMP.lfm3", mode="evidence", src="conversion 2A, T6")
    + [x for cl in ("T4", "T8", "T5a", "T5b") for x in
       R("T7a." + cl, "T7a." + cl, "A6.replayscore." + cl, mode="evidence", src="conversion A6; D7")
       + R("T7b." + cl, "T7b." + cl, "A6.freshscore." + cl, mode="evidence", src="conversion A6; D7")
       + R("T7r." + cl, "A6.fresh." + cl, "REPL_TARGET." + cl, cl, "D7", src="conversion A6; D7")
       + R("T7p." + cl, "A6.replay." + cl, "REPL_TARGET." + cl, cl, "D7", src="conversion A6; D7")]
    + [x for lin in ("prism", "boole") for x in
       R("RR." + lin, "R-rungs." + lin, "ANCHOR_R." + lin, "PRED_R." + lin, "D6", "D15", src="conversion A3; D15")
       + R("RRe." + lin, "R-rungs." + lin, "A3.score." + lin, "REC_SEL." + lin, "A3.confirm." + lin,
           mode="evidence", src="conversion A3")]
    + R("ANCB", "ANCHOR_R.boole", "A2.4adm", "A3.anchor.boole", src="conversion A3; D15")
    + R("ANCF", "ANCHOR_F", "T2score.cov", "A4.1cov", src="conversion 2B; D15")
    + [x for f in ("qwen", "lfm2", "lfm3") for x in
       R("BC." + f, "BROAD_CLAIM." + f, "H_CLAIM." + f, "R_SCORE." + f, src="shared 3, rule 11")
       + R("BCe." + f, "BROAD_CLAIM." + f, "H_CONFIRM." + f, "H_ADMIT." + f, "H_SCREEN." + f, "H_AUTHOR." + f,
           mode="evidence", src="shared 3, rule 11")
       + R("HC." + f, "H_CONFIRM." + f, "H_ADMIT." + f, "H_CLAIM." + f, "CLAIM_CAND." + f, "EVALUATOR",
           "RULER_INTEGRITY_CORE" if f == "qwen" else "FAM_INTEGRITY." + f, src="shared 3, rule 11")]
    + R("M0", "MAP-M0", "B1", src="map 1, MAP-M0")
    + R("M1", "MAP-M1", "B3", src="map 1, MAP-M1")
    + R("MF", "MAP-FIRST", "B4p", "BASIS", "SITES.qwen", "D10", src="map 1, MAP-FIRST; B4")
    + R("M2", "MAP-M2", "B5native", src="map 1, MAP-M2")
    + R("MW", "MAP-WIRING", "B7native", "VALID_WIRING", "ROLE_SET", "B7cov", "ROLE_INVENTORY", "D12",
        src="map 1, MAP-WIRING; B7")
    + R("ML", "MAP-L-sites", "B8.confirm", "ROLE_SET", "D12_SITE", src="map B8")
    + R("M4", "MAP-M4", "B10parent", "PARENT_ARCHIVE.qwen", "RULER_INTEGRITY_CORE", "D12_PATH", src="map B10")
    + R("MG", "MAP-GAUGE", "B11.relprism", "B11.relboole", "CHILD.relprism.struct", "CHILD.relboole.struct",
        "A2.3pre", "A2.3pre.boole", "ATLAS", src="map 1, MAP-GAUGE; B11")
    + R("MC", "MAP-CLOSED", "MAP-M0", "MAP-M1", "MAP-M2", "MAP-WIRING", "B8.all", "B9", "MAP-M4", "SITES.qwen",
        src="map 1, MAP-CLOSED")
    + [x for f in ("lfm2", "lfm3") for x in
       R("MLFM." + f, "MAP-" + f.upper(), "B13." + f + ".wiring", "B13." + f + ".allsites", "B13." + f + ".joint",
         "B13." + f + ".paths", "B13." + f + ".inventory", "SITES." + f, "PARENT_ARCHIVE." + f, src="map B13")]
    + [x for c, fp, x5 in (("qwen", "", "X5"), ("lfm2", ".lfm2", "X5.lfm2"), ("lfm3", ".lfm3", "X5.lfm3"),
                           ("relprism", "", "X5.relprism"), ("relboole", "", "X5.relboole")) for x in
       R("MCH." + c, "MAP-CHILD." + c, "CHILD." + c + ".struct", "CHILD." + c + ".wiring", "CHILD." + c + ".allsites",
         "CHILD." + c + ".joint", "CHILD." + c + ".inventory", "B10model." + c, "B11." + c, "PARENT_PATHS" + fp, x5,
         src="map MAP-CHILD")
       + R("M1B." + c, "MAP-1BIT." + c, "B11." + c, "D11", "CHILD." + c + ".struct", src="map 1, MAP-1BIT")]
    + R("G1", "A1.1", "B1", "B3.parity", "FIXTURE", src="conversion A1.1")
    + R("G2", "A1.2layout", "B1", "A1.2build", src="conversion A1.2, T1b")
    + R("G3", "RTN", "A1.2layout", "A1.1", src="conversion A4.1")
    + R("G4", "A1.2c", "RTN", "A1.2layout", "FIXTURE", src="conversion A1.2, T1c")
    + R("G5", "A4.5score", "A4.5train", "REQ.a45", "D6", src="conversion A4.5")
    + [x for f in ("lfm2", "lfm3") for x in
       R("G6." + f, "A5." + f + ".score", "A5." + f + ".conv", "REQ." + f, "FAM_INTEGRITY." + f, "FAM_LOCK." + f,
         src="conversion A5")
       + R("G7." + f, "CHILD." + f + ".struct", "ADMIT_D." + f, "X2_FILE." + f, src="map MAP-CHILD")
       + R("G8." + f, "B13." + f + ".paths", "PARENT_ARCHIVE." + f, src="map B13")
       + R("G9." + f, "A6.freshscore.T5" + ("a" if f == "lfm2" else "b"), "FAM_INTEGRITY." + f, src="conversion A6")]
    + R("G10", "A3.2", "REC_CKPT1.prism", src="conversion A3")
    + R("G11", "A3.3late", "REC_CKPT2.prism", "ONPOL.late", src="conversion A3")
    + R("G12", "A3.4b", "REC_CKPT1.boole", src="conversion A3")
    + R("G13", "A4.7sel", "F1s.v2", "ADMIT_VSELECT.2", src="conversion A4.7")
    + R("G14", "A4.4audit", "ADMIT_VAUDIT.1", "SELECTED_SET", "RESERVE_AUDITOR_READY", src="conversion A4.4")
    + R("G15", "B13freeze", "B3", "B5native", src="map B13")
    + R("G16", "B10parent", "PARENT_ARCHIVE.qwen", src="map B10")
    + R("G17", "B4d", "BASIS", src="map B4")
    + R("G18", "B4d.boole", "BASIS", src="map B4")
    + R("G19", "CHILD.relprism.struct", "A2.3pre", src="map B11")
    + R("G20", "CHILD.relboole.struct", "A2.3pre.boole", src="map B11")
    + R("G21", "ROLE_HYP", "RA_map", "B3", src="map B8")
    + R("G22", "A3.3early", "ONPOL.early", src="conversion A3.3")
    + R("G23", "F1s.v2", "ADMIT_VSELECT.2", src="conversion A4.7")
    + R("G24", "V_READY", "ADMIT_VSELECT.1", src="shared 3, V row")
    + [("E%03d" % i, a_, b_, "rests", "earlier rounds (consensus 7 and 8)") for i, (a_, b_) in enumerate(EARLIER_RESTS)]
)
INDEPENDENT = [   # the first must not rest on the second (a pass-chain capability)
    ("QUAL", "T4"), ("QUAL", "T6"), ("QUAL", "T8"), ("QUAL", "A1.3rel.prism"), ("F2", "T4"), ("F2", "T8"),
    ("A4.7", "A4.5score"), ("A4.7", "A4.5train"), ("A5.lfm3.score", "A5.lfm2.score"),
    ("A5.lfm3.score", "FAM_INTEGRITY.lfm2"), ("A5.lfm3.score", "A5.lfm2.conv"), ("A5.lfm2.conv", "A5.lfm2.parent"),
    ("A5.lfm3.conv", "A5.lfm3.parent"), ("F2", "A5.lfm2.score"), ("F2", "A5.lfm3.score"),
    ("B13.lfm2.struct", "QUAL"), ("B13.lfm3.struct", "QUAL"), ("B13.lfm2.struct", "A4.5score"),
    ("CHILD.lfm2.struct", "RTN"), ("CHILD.lfm3.struct", "RTN"), ("CHILD.lfm2.struct", "X2_FILE"),
    ("ANCHOR_R.boole", "A1.3rel.boole"),
    ("B11.lfm2", "B8.role"), ("B11.lfm3", "B8.role"), ("B11.lfm2", "ATLAS"), ("B11.lfm3", "ATLAS"),
    ("B10model.lfm2", "B10parent"), ("B10model.lfm3", "B10parent"), ("A3.score.boole", "A1.2import.prism"),
    ("A3.4", "A1.2import.prism"), ("A6.freshscore.T5a", "T5b"), ("A6.freshscore.T5b", "T5a"),
    ("A6.fresh.T4", "T8"), ("A6.fresh.T8", "T4"), ("A4.5train", "RULER_INTEGRITY_CORE"), ("A4.5train", "EVALUATOR"),
    ("A4.4armRaw", "A1.5"), ("A4.4armRaw", "ADMIT_TGEN"), ("A4.4armRaw", "A4.4pilot"), ("A4.5train", "A1.5"),
    ("A4.4", "A4.4audit"), ("V_READY", "ADMIT_VAUDIT.1"), ("H_AUTHOR.qwen", "EXCLUSION_LOCK"),
    ("H_AUTHOR.qwen", "RULER_ITEMS"), ("A1.1", "EXCLUSION_LOCK"), ("B5native", "B4.basis"),
    ("T1", "A4.5score"), ("A3.1", "A4.3"), ("A1.2c", "A1.4"),
] + EARLIER_INDEPENDENT
# Absence cases asked for in the 0d7387d review (P1-12): each holds both as a capability and on every lawful schedule.
ABSENCE = [
    ("A3.1", "A4.4"), ("A3.3early", "A4.3"), ("A4.4armRaw", "A1.5desc"), ("T1", "A4.4"),
    ("A5.lfm2.conv", "A1.2import.prism"), ("A5.lfm2.conv", "A1.2import.boole"), ("A5.lfm2.conv", "A1.2import.tern"),
    ("A5.lfm2.conv", "A5.lfm3.parent"), ("A5.lfm3.conv", "A5.lfm2.parent"), ("A5.lfm2.score", "A5.lfm3.parent"),
    ("B13.lfm2.struct", "B13.lfm3.struct"), ("B13.lfm3.struct", "B13.lfm2.struct"),
    ("CHILD.lfm2.struct", "A1.2import.prism"), ("CHILD.lfm2.struct", "CHILD.lfm3.struct"),
    ("B11.relprism", "A1.2import.boole"), ("B11.relboole", "A1.2import.prism"),
    ("A1.3rel.prism", "A1.2import.boole"), ("A1.3rel.boole", "A1.2import.prism"),
    ("B5native", "B6"), ("B5native", "LABEL_TOOL"), ("QUAL", "B12"), ("F2", "B4p"),
]
INDEPENDENT = INDEPENDENT + ABSENCE
# The exact direct readers of each selection and audit panel (rulings P0-03): the first selection panel serves the
# registered first selectors under one query ledger, A4.7 reads only its fresh panel, and the audit panel and the
# released compared set reach the reserve auditor alone.
PANEL_READERS = {
    "V_READY": {"A3.ckptsel.boole", "A3.ckptsel.prism", "A3.ckptsel.prism2", "A3.sel.boole", "A3.sel.prism", "A4.4",
                "A4.4cut", "A4.6sel", "A4.startsel", "F1s"},
    "ADMIT_VSELECT.1": {"V_READY"}, "ADMIT_VSELECT.2": {"A4.7sel", "F1s.v2"},
    "ADMIT_VAUDIT.1": {"A4.4audit"}, "SELECTED_SET": {"A4.4audit"},
}
NO_WAIT = [   # the first must not wait, on any lawful schedule, for the second (blocking edges of every kind)
    ("A3.1", "A4.3"), ("A3.1", "A4.4"), ("A3.1", "A4.4pilot"), ("A4.4armRaw", "A1.5desc"), ("A4.4armRaw", "A1.5"),
    ("A4.4armRaw", "A1.5gen"), ("A4.5train", "A1.5"), ("A5.lfm3.score", "A5.lfm2.score"), ("B5native", "B4.basis"),
    ("B13freeze", "B8.confirm"), ("T1", "A4.4"), ("A4.5score", "T6_REG"), ("A4.5score", "B12"),
    ("A5.lfm2.conv", "B13.lfm2.struct"), ("A5.lfm3.conv", "B13.lfm3.struct"),
]
SCHED_FREE_ORACLE = ["A4.4", "A4.4cut", "A4.5train", "A4.5score", "QUAL", "F2", "T4", "T8", "A5.lfm2.conv",
                     "A5.lfm3.conv", "A3.1", "A3.sel.prism", "A3.sel.boole"]
TRACK_B_PREFIX = ("B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12", "B13", "MAP", "CHILD", "ATLAS", "ROLE_",
                  "VALID_WIRING", "X4_READY", "PARENT_ATLAS", "PARENT_PATHS", "BASIS", "SITES", "D12_")
NO_DONE_TARGET_KINDS = {"input", "decision", "authorization", "request", "receipt", "disposition"}


# ================================================================ graph walks
PRODUCER_LOOP = "producer loop: an input's producer rests on the input outside its registered recursive versions"


def producer_loop(G):
    full = {k: {"deps": v["deps"] + [{"on": p, "need": P} for p in v.get("producers", [])
                                     if p not in RECURSIVE.get(k, ()) and p in G]} for k, v in G.items()}
    return [PRODUCER_LOOP] if topo(full) is None else []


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


def anc_plain(G, i):
    seen, stack = set(), [i]
    while stack:
        x = stack.pop()
        for y in [d["on"] for d in G[x]["deps"]] + G[x].get("producers", []):
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def walk(G, i, memo, rec, kinds, stack=(), optional=()):
    """Nodes i rests on through the given edge kinds, with the intersection over a typed input's non-recursive
    producers. A done edge onto a registered optional step is skipped when optional is given (its disposition
    resolves the wait without the step). Any unregistered cycle is an error."""
    if i in memo:
        return memo[i]
    if i in stack:
        raise ValueError("cycle through " + " > ".join(stack + (i,)))
    g = set()
    for d in G[i]["deps"]:
        if d["need"] in kinds and not (d["need"] == D and d["on"] in optional):
            g |= {d["on"]} | walk(G, d["on"], memo, rec, kinds, stack + (i,), optional)
    common = None
    for p in G[i].get("producers", []):
        if p in rec.get(i, ()):
            continue
        gp = {p} | walk(G, p, memo, rec, kinds, stack + (i,), optional)
        common = gp if common is None else common & gp
    g |= common or set()
    memo[i] = g
    return g


CAP = (P, C)
EVID = (P, C, D)
BLOCK = (P, C, D, RC, DISP)   # every blocking edge; an outcome edge is an observation


def capability(G, i, memo, rec):
    return walk(G, i, memo, rec, CAP)


# ================================================================ the static check
OP_UNIVERSE = {   # every primitive operation a task may declare; a new one is a plan amendment
    "auditQ", "auditV", "audit_gen_lfm2", "audit_gen_lfm3", "audit_lfm2", "audit_lfm3", "calT", "calT_lfm2",
    "calT_lfm3", "dict", "embed", "fwd", "fwdFix", "genStudent", "genTeacher", "genTeacher_lfm2", "genTeacher_lfm3",
    "interv", "kl", "labelModel", "pack", "pilotV", "readD", "readD_lfm2", "readD_lfm3", "readT", "readTD", "score",
    "scoreH_lfm2", "scoreH_lfm3", "scoreH_qwen", "scoreParent_lfm2", "scoreParent_lfm3", "score_lfm2", "score_lfm3",
    "selV", "selVfresh", "teacherQ", "teacher_lfm2", "teacher_lfm3", "train", "trainE", "trainF", "trainP"}
CONTRACT_TABLES = {"DECLASSIFY", "DEPS", "EDGE_POLICY", "FLOW", "INPUTS", "KIND_OWNER", "MODEL_OPS", "NODES", "OPEN",
                   "OP_RULES", "RECEIPTS", "ROLES"}


def check(G, DL, ct=None, recorded=RECORDED_SHA):
    """Every static check of graph G with declarations DL against contract ct and the oracle. Named failures."""
    ct = ct or CT
    bad = []
    if recorded is not None and recorded != CONTRACT_SHA:
        bad.append("contract changed without a recorded amendment (contract.sha256)")
    # 0. schema: the contract has exactly its tables; every declaration has exactly the required fields
    tables = {k for k in ct if not k.startswith("__")}
    if tables != CONTRACT_TABLES:
        return bad + ["schema: the contract has tables %s, required %s" % (sorted(tables), sorted(CONTRACT_TABLES))]
    rows = {"NODES": {"fam", "floor", "kind", "lin", "ops", "out", "ra", "role"}, "INPUTS": {"kind", "producers"},
            "EDGE_POLICY": {"reason", "statuses"}, "DECLASSIFY": {"fields", "from", "port", "to"},
            "RECEIPTS": {"fields", "source", "to"}}
    for t, want in rows.items():
        for key, row in ct[t].items():
            if not isinstance(row, dict) or set(row) != want:
                bad.append("schema: contract %s row %s has fields %s, required %s" % (
                    t, key, sorted(row) if isinstance(row, dict) else type(row).__name__, sorted(want)))
    for key, row in ct["DEPS"].items():
        if not isinstance(row, list) or any(not (isinstance(x, tuple) and len(x) == 2 and
                                                 all(isinstance(y, str) for y in x)) for x in row):
            bad.append("schema: contract DEPS row %s is not a list of (node, edge type) pairs" % key)
    roles = set(ct["ROLES"])
    if set(ct["FLOW"]) != roles - {"declass"}:
        bad.append("schema: the flow matrix has rows %s, required every role but the declassifier" % sorted(ct["FLOW"]))
    for key, row in ct["FLOW"].items():
        if not set(row) <= roles:
            bad.append("schema: flow row %s names unknown roles %s" % (key, sorted(set(row) - roles)))
    if set(ct["OP_RULES"]) != OP_UNIVERSE:
        bad.append("schema: the operation rules cover %s, the operation universe differs by %s" % (
            len(ct["OP_RULES"]), sorted(set(ct["OP_RULES"]) ^ OP_UNIVERSE)))
    if any(x.startswith("schema:") for x in bad):
        return bad
    for k in sorted(G):
        if k not in DL:
            bad.append("schema: no declaration for " + k)
            continue
        want = set(DECL_FIELDS) | ({"ikind"} if G[k]["kind"] == "input" else set())
        if set(DL[k]) != want:
            bad.append("schema: %s has fields %s, required %s" % (k, sorted(DL[k]), sorted(want)))
            continue
        d = DL[k]
        if not all(isinstance(d[x], set) for x in ("ops", "ra", "out")):
            bad.append("schema: %s operations, campaign and outputs must be sets" % k)
        if d["fam"] not in FAMILIES or d["lin"] not in LINEAGES:
            bad.append("schema: %s has scope %r/%r outside the enumerated values" % (k, d["fam"], d["lin"]))
        if d["role"] not in ct["ROLES"]:
            bad.append("schema: role outside the closed set: %s %r" % (k, d["role"]))
        if d["floor"] is not None and not isinstance(d["floor"], str):
            bad.append("schema: %s floor must be a node name or None" % k)
    for k in DL:
        if k not in G:
            bad.append("schema: declaration for a node not in the graph: " + k)
    if set(ct["ROLES"]) != ROLES_ORACLE:
        bad.append("oracle: the role set must be exactly %s" % sorted(ROLES_ORACLE))
    if ct["OPEN"] != OPEN_ROLES:
        bad.append("oracle: the open role set must be exactly %s" % sorted(OPEN_ROLES))
    if bad:
        return bad
    # 1. conformance with the contract, both ways, exact
    for k in sorted(set(G) | set(ct["NODES"])):
        if k not in G or k not in ct["NODES"]:
            bad.append(("contract node missing from the graph: " if k not in G else "graph node not in the contract: ")
                       + k)
            continue
        want, have = ct["NODES"][k], dict(DL[k], kind=G[k]["kind"])
        for fld in ("kind", "role", "fam", "lin", "ops", "ra", "out", "floor"):
            w, h = want.get(fld), have.get(fld)
            if isinstance(h, set):
                w, h = sorted(w or ()), sorted(h)
            if w != h:
                bad.append("conformance: %s declares %s %r, contract %r" % (k, fld, h, w))
        deps = [(d["on"], d["need"]) for d in G[k]["deps"]]
        if len(deps) != len(set(deps)):
            bad.append("duplicate dependency in " + k)
        if sorted(set(deps)) != sorted(tuple(x) for x in ct["DEPS"].get(k, ())):
            bad.append("conformance: dependencies of %s differ from the contract" % k)
        if G[k]["kind"] == "input":
            sp = ct["INPUTS"].get(k)
            if sp is None:
                bad.append("conformance: input not registered: " + k)
            else:
                if DL[k]["ikind"] != sp["kind"]:
                    bad.append("conformance: %s declares kind %s, contract %s" % (k, DL[k]["ikind"], sp["kind"]))
                if sorted(G[k].get("producers", [])) != sorted(sp["producers"]):
                    bad.append("conformance: producers of %s differ from the contract" % k)
    # 2. edges and their policy
    policy, seen_policy = ct["EDGE_POLICY"], set()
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
            if need == C and k not in CONDITIONAL.get(t, {}).get("consumers", ()):
                bad.append("cond edge not registered for this consumer: %s -> %s" % (k, t))
            if need == RC and (tk != "receipt" or k not in ct["RECEIPTS"].get(t[len("RECEIPT."):], {}).get("to", ())):
                bad.append("receipt edge not to a registered recipient of a receipt: %s -> %s" % (k, t))
            if need == DISP and not (v["kind"] == "receipt" and t == "DISP." + k[len("RECEIPT."):]):
                bad.append("disp edge outside its receipt: %s -> %s" % (k, t))
            if need == OBS and not (v["kind"] == "disposition" and
                                    ct["RECEIPTS"].get(k[len("DISP."):], {}).get("source") == t):
                bad.append("outcome edge not from a registered disposition to its source: %s -> %s" % (k, t))
            if need == P and tk in ("receipt", "disposition"):
                bad.append("pass edge onto a %s: %s -> %s" % (tk, k, t))
            if need == D:
                if tk in NO_DONE_TARGET_KINDS or t in LOCK_NODES:
                    bad.append("done edge onto an approval, lock, admission or control node: %s -> %s" % (k, t))
                pol = policy.get((k, t))
                if pol is None:
                    bad.append("done edge with no exact policy entry: %s -> %s" % (k, t))
                    continue
                seen_policy.add((k, t))
                allowed = VALID | ({"UNAVAILABLE"} if t in OPTIONAL else set())
                st = set(pol.get("statuses", ()))
                if not st or not st <= allowed:
                    bad.append("policy %s -> %s allows %s, outside %s" % (k, t, sorted(st), sorted(allowed)))
                if pol.get("reason") not in REASON_IDS:
                    bad.append("policy %s -> %s has no approved reason ID" % (k, t))
    for kt in set(policy) - seen_policy:
        bad.append("policy entry with no matching done edge: %s -> %s" % kt)
    for opt in OPTIONAL:
        if opt not in G:
            bad.append("optional disposition for an unknown node: " + opt)
    # requests, dispositions, receipts: exact shapes and fields
    for rid, rc in ct["RECEIPTS"].items():
        if any(x not in G for x in ("REQ." + rid, "DISP." + rid, "RECEIPT." + rid)):
            bad.append("receipt contract without its request, disposition and receipt: " + rid)
            continue
        if list(rc.get("fields", ())) != RECEIPT_FIELDS:
            bad.append("receipt %s releases %s, the fixed schema is %s" % (rid, rc.get("fields"), RECEIPT_FIELDS))
        dd = sorted((d["on"], d["need"]) for d in G["DISP." + rid]["deps"])
        if dd != sorted([("REQ." + rid, P), (rc["source"], OBS)]):
            bad.append("disposition DISP.%s must read exactly its request and its registered source" % rid)
        rd = sorted((d["on"], d["need"]) for d in G["RECEIPT." + rid]["deps"])
        if rd != [("DISP." + rid, DISP)]:
            bad.append("receipt RECEIPT.%s must depend on exactly its disposition" % rid)
        if not any(d["on"] == "REQ." + rid and d["need"] == P for d in G[rc["source"]]["deps"]):
            bad.append("scored source %s does not accept only its live request REQ.%s" % (rc["source"], rid))
        actual = sorted(c for c, u in G.items() if any(d["on"] == "RECEIPT." + rid and d["need"] == RC
                                                       for d in u["deps"]))
        if actual != sorted(rc["to"]):
            bad.append("receipt %s recipients %s differ from the registered %s" % (rid, actual, sorted(rc["to"])))
    for c, r in RECEIPT_REQUIRED:
        if c not in G or not any(d["on"] == r and d["need"] == RC for d in G[c]["deps"]):
            bad.append("oracle: %s must consume %s" % (c, r))
    for c, u in G.items():
        for d in u["deps"]:
            if d["need"] == RC and (c, d["on"]) not in RECEIPT_REQUIRED:
                bad.append("oracle: %s is not a registered recipient of %s" % (c, d["on"]))
    for rid, src in RECEIPT_SOURCE.items():
        if ct["RECEIPTS"].get(rid, {}).get("source") != src:
            bad.append("oracle: receipt %s must read its registered source %s" % (rid, src))
    order = topo(G)
    if order is None:
        return bad + ["cycle in dependencies"]
    bad += producer_loop(G)
    # 3. typed inputs
    for k, v in G.items():
        if v["kind"] != "input":
            continue
        prods = v.get("producers", [])
        if not prods:
            bad.append("input without producers: " + k)
        if len(prods) != len(set(prods)):
            bad.append("duplicate producer of " + k)
        for p in prods:
            if p not in G:
                bad.append("unknown producer %s of %s" % (p, k))
                continue
            if G[p]["kind"] not in ("task", "predicate", "trophy"):
                bad.append("producer of %s is not a task, predicate or awarded claim: %s" % (k, p))
            if DL[k]["ikind"] not in DL[p]["out"]:
                bad.append("producer %s of %s does not emit kind %s" % (p, k, DL[k]["ikind"]))
            for fld in ("fam", "lin"):
                a, b = DL[k][fld], DL[p][fld]
                if a not in NEUTRAL and b not in NEUTRAL and a != b:
                    bad.append("producer %s of %s has %s %s, the input %s" % (p, k, fld, b, a))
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
                if a not in NEUTRAL and b not in NEUTRAL and a != b and (k, t) not in CROSSINGS:
                    bad.append("%s crosses %s %s -> %s %s without a registered crossing" % (k, fld, a, t, b))
    # 5. operations, capabilities and campaigns
    rec = RECURSIVE
    for i, ps in rec.items():
        for p in ps:
            if i not in G or p not in G[i].get("producers", []):
                bad.append("registered recursive producer %s of %s is not a producer" % (p, i))
    memo = {}
    try:
        for k in G:
            capability(G, k, memo, rec)
    except ValueError as e:
        return bad + [str(e)]
    if set(ct["MODEL_OPS"]) != MODEL_OPS:
        bad.append("oracle: the contract's model operations differ from the oracle's")
    for op, need in OP_ORACLE.items():
        missing = set(need) - set(ct["OP_RULES"].get(op, ()))
        if missing:
            bad.append("oracle: operation %s must require %s" % (op, sorted(missing)))
    for k, v in G.items():
        ops = DL[k]["ops"]
        for op in ops:
            if op not in ct["OP_RULES"]:
                bad.append("operation with no rule: %s on %s" % (op, k))
                continue
            for req in ct["OP_RULES"][op]:
                if req == "FLOOR":
                    req = DL[k]["floor"]
                    if req is None:
                        bad.append("%s does %s with no declared floor" % (k, op))
                        continue
                if req not in memo[k] and (op, k, req) not in REQUIRE_EXCEPT:
                    bad.append("%s does %s but does not rest on %s" % (k, op, req))
        if "fwd" in ops and not (ops & set(DATA_OPS)):
            bad.append("%s runs a forward pass with no declared data scope" % k)
        model = bool(ops & MODEL_OPS)
        direct = {d["on"] for d in v["deps"] if G[d["on"]]["kind"] == "authorization"}
        if model and not direct:
            bad.append("model task with no direct run authorization: " + k)
        if model and direct != DL[k]["ra"]:
            bad.append("direct run authorizations of %s differ from its declaration" % k)
        if not model and direct:
            bad.append("non-model task carries a run authorization: " + k)
        if model and v["kind"] != "task":
            bad.append("a non-task node declares model operations: " + k)
        for op in ops & MODEL_OPS:
            if not DL[k]["ra"] & OP_CAMPAIGN.get(op, set()):
                bad.append("oracle: %s does %s under %s, allowed %s" % (k, op, sorted(DL[k]["ra"]),
                                                                       sorted(OP_CAMPAIGN.get(op, ()))))
        for ra in DL[k]["ra"]:
            if not any(ra in OP_CAMPAIGN.get(op, ()) for op in ops):
                bad.append("oracle: %s holds campaign %s that none of its operations may use" % (k, ra))
        if v["kind"] in ("task", "authorization", "request") and "PLAN_CLOSED" not in memo[k]:
            bad.append("does not rest on planning closure: " + k)
        if v["kind"] == "authorization" and "GATE_READY" not in memo[k]:
            bad.append("oracle: run authorization without the installed production gate: " + k)
    # 6. information flow
    flow, dec = ct["FLOW"], ct["DECLASSIFY"]
    for k, v in G.items():
        links = [d["on"] for d in v["deps"]] + v.get("producers", [])
        for s in links:
            rs, rk = DL[s]["role"], DL[k]["role"]
            if rs == "declass":
                if k not in dec.get(s, {}).get("to", ()):
                    bad.append("%s receives from declassifier %s without being a registered recipient" % (k, s))
            elif rk not in flow.get(rs, ()):
                bad.append("flow not allowed: %s (%s) -> %s (%s)" % (s, rs, k, rk))
    for k in G:
        if DL[k]["role"] != "declass":
            continue
        if k not in dec:
            bad.append("unregistered declassifier: " + k)
            continue
        c_ = dec[k]
        srcs = {d["on"] for d in G[k]["deps"]} | set(G[k].get("producers", []))
        if srcs != set(c_["from"]):
            bad.append("declassifier %s takes %s, contract %s" % (k, sorted(srcs), sorted(c_["from"])))
        recips = {c for c, u in G.items() if k in {d["on"] for d in u["deps"]} | set(u.get("producers", []))}
        if recips != set(c_["to"]):
            bad.append("declassifier %s recipients %s differ from the contract %s" % (k, sorted(recips),
                                                                                     sorted(c_["to"])))
        port = c_.get("port")
        if port not in PORT_SCHEMA:
            bad.append("declassifier %s has no registered port" % k)
            continue
        if list(c_.get("fields", ())) != PORT_SCHEMA[port]:
            bad.append("declassifier %s releases %s, port %s releases exactly %s" % (k, c_.get("fields"), port,
                                                                                   PORT_SCHEMA[port]))
        for r in recips:
            if DL[r]["role"] not in PORT_RECIPIENT_ROLES[port]:
                bad.append("oracle: %s port %s reaches %s in role %s" % (k, port, r, DL[r]["role"]))
    for k in dec:
        if k not in G or DL[k]["role"] != "declass":
            bad.append("registered declassifier missing or not marked: " + k)
    for r, forbid in FORBIDDEN_REACH.items():
        seen, stack = set(), [r]
        while stack:
            x = stack.pop()
            for y in flow.get(x, ()):
                if y not in seen and y != "declass":
                    seen.add(y)
                    stack.append(y)
        if seen & forbid:
            bad.append("oracle: the flow matrix lets %s reach %s" % (r, sorted(seen & forbid)))
    return bad


def extra_rules(G, DL, ct):
    """Data consumption, training ports, floors, packing, role pins, the oracle's requirements, independence,
    non-waiting and Track A's freedom from map work."""
    bad = []
    for k, v in G.items():
        for d in v["deps"]:
            need = CONSUME.get(d["on"])
            if need is None and d["on"].startswith("TDATA."):
                need = CONSUME["TDATA.*"]
            if need and not (DL[k]["ops"] & set(need)) and k not in CONSUME_EXEMPT.get(d["on"], ()):
                bad.append("%s consumes %s without an operation that reads it" % (k, d["on"]))
        if DL[k]["ops"] & {"train", "trainF"} and k not in OP_IMPLIES_EXEMPT:
            if not any(d["on"].startswith(("TDATA.", "ONPOL.")) and d["need"] == P for d in v["deps"]):
                bad.append("%s trains without a registered training-data port" % k)
        fl = DL[k]["floor"]
        if fl is not None:
            want = floor_of(k, DL[k]["fam"])
            if fl not in FLOOR_NODES:
                bad.append("%s declares an unregistered floor %s" % (k, fl))
            elif want is not None and fl != want:
                bad.append("oracle: %s must use its own subject's floor %s, not %s" % (k, want, fl))
        for op, must in OP_IMPLIES.items():
            if op in DL[k]["ops"] and must not in DL[k]["ops"] and k not in OP_IMPLIES_EXEMPT:
                bad.append("%s does %s without %s" % (k, op, must))
        if "pack" in DL[k]["ops"] and not any(o.startswith(("strict_file", "replica_file")) for o in DL[k]["out"]):
            bad.append("%s packs but emits no strict file" % k)
        for op in DL[k]["ops"]:
            want = OP_ROLE.get(op)
            if want and DL[k]["role"] not in want:
                bad.append("%s does %s in role %s, allowed %s" % (k, op, DL[k]["role"], sorted(want)))
        want = NODE_ROLE_PIN.get(k)
        if want and DL[k]["role"] != want:
            bad.append("%s has role %s, pinned %s" % (k, DL[k]["role"], want))
        if k.startswith(("A6.replay.", "A6.fresh.", "ONGEN.rep.")) and DL[k]["role"] != "replicator":
            bad.append("oracle: replication work %s must run in the isolated replicator" % k)
    rec = RECURSIVE
    cap, evid, block = {}, {}, {}
    for rid, nd, comp, mode, _ in REQUIREMENTS:
        if nd not in G or comp not in G:
            bad.append("oracle %s: %s or %s missing" % (rid, nd, comp))
            continue
        got = walk(G, nd, cap, rec, CAP) if mode == "rests" else walk(G, nd, evid, rec, EVID)
        if comp not in got:
            bad.append("oracle %s: %s must %s %s" % (rid, nd, "rest on" if mode == "rests" else "read a valid record of",
                                                    comp))
    for a, b in INDEPENDENT + NO_WAIT + ABSENCE:
        if a not in G or b not in G:
            bad.append("oracle: an independence obligation names a missing node: %s, %s" % (a, b))
    for t, want in PANEL_READERS.items():
        got = {k for k, v in G.items() if any(d["on"] == t for d in v["deps"])}
        for k in sorted(got - want):
            bad.append("oracle: %s is not a registered reader of the panel %s" % (k, t))
        for k in sorted(want - got):
            bad.append("oracle: the registered reader %s does not read the panel %s" % (k, t))
    for a in SCHED_FREE_ORACLE:
        if a not in G:
            bad.append("oracle: a scheduling obligation names a missing node: %s" % a)
    for a, b in INDEPENDENT:
        if a in G and b in G and b in walk(G, a, cap, rec, CAP):
            bad.append("oracle: %s must not rest on %s" % (a, b))
    opt = set(OPTIONAL)
    for a, b in NO_WAIT + ABSENCE:
        if a in G and b in G and b in walk(G, a, block, rec, BLOCK, optional=opt):
            bad.append("oracle: %s must not wait for %s" % (a, b))
    for a in SCHED_FREE_ORACLE:
        if a in G:
            hit = sorted(x for x in walk(G, a, block, rec, BLOCK, optional=opt) if x.startswith(TRACK_B_PREFIX))
            if hit:
                bad.append("oracle: %s must wait for Track B work: %s" % (a, hit[:4]))
    return bad


def full_check(G, DL, ct=None, recorded=RECORDED_SHA):
    """Both layers of rules, every named failure reported. A schema failure stops the second layer, since its
    walks need well-formed declarations. An exception is reported, never counted as a named rejection."""
    ct = ct or CT
    try:
        bad = check(G, DL, ct, recorded)
    except Exception as e:
        try:
            loop = producer_loop(G)
        except Exception:
            loop = []
        return loop + ["EXCEPTION " + type(e).__name__ + ": " + str(e)]
    if any(x.startswith(("schema:", "cycle")) for x in bad):
        return bad
    try:
        return bad + [x for x in extra_rules(G, DL, ct) if x not in bad]
    except Exception as e:
        return bad + ["EXCEPTION " + type(e).__name__ + ": " + str(e)]


# ================================================================ lawful schedules (optimistic abstract reachability)
UNAVAILABLE, BLOCKED, TECH, OPERATIONAL = "UNAVAILABLE", "BLOCKED", "TECH", "OPERATIONAL"


def edge_ok(G, consumer, d, st, ct=None):
    ct = ct or CT
    need, s = d["need"], st.get(d["on"])
    if need == P:
        return s == "PASS"
    if need == C:
        return s in ("PASS", "NOT_APPLICABLE")
    if need == D:
        return s in ct["EDGE_POLICY"].get((consumer, d["on"]), {}).get("statuses", ())
    if need == RC:
        return s == "PASS"
    if need == DISP:
        return s in ("SCIENTIFIC", OPERATIONAL)
    if need == OBS:
        return True
    raise ValueError("unknown dependency type: " + str(need))


def simulate(G=None, forced=None, decisions=None, ct=None):
    """Decisions come only from fixtures (default PASS). Other nodes run when their dependencies are met and
    PASS unless forced: FAIL or INCONCLUSIVE (a valid scientific record), TECH (no valid record), BLOCKED
    (never runs), UNAVAILABLE (a registered optional step's own disposition event; any other node is an
    error) or OPERATIONAL (a disposition's independently authorized terminal-control event, applied once its
    request is registered and only if no valid record exists). A typed input passes when a legal producer
    passed; an evidence input when a producer has a valid terminal record. A disposition is SCIENTIFIC once
    its source has a valid record; it is set once, and its source never runs after a terminal disposition."""
    G, ct = G or N, ct or CT
    forced = dict(forced or {})
    for k, v in forced.items():
        if v == UNAVAILABLE and k not in OPTIONAL:
            raise ValueError("UNAVAILABLE forced on a node with no registered optional disposition: " + k)
        if v == OPERATIONAL and G.get(k, {}).get("kind") != "disposition":
            raise ValueError("an operational disposition event on a non-disposition: " + k)
    st = {k: (decisions or {}).get(k, "PASS") for k, v in G.items() if v["kind"] == "decision"}
    for k, v in forced.items():
        if v == UNAVAILABLE:
            st[k] = UNAVAILABLE
    src_of = {rc["source"]: "DISP." + rid for rid, rc in ct["RECEIPTS"].items()}
    order = topo(G)
    changed = True
    while changed:
        changed = False
        for k in order:
            v = G[k]
            if k in st or forced.get(k) == BLOCKED:
                continue
            if k in src_of and st.get(src_of[k]) is not None:
                continue
            if v["kind"] == "disposition":
                req = next(d["on"] for d in v["deps"] if d["need"] == P)
                src = next(d["on"] for d in v["deps"] if d["need"] == OBS)
                if st.get(req) != "PASS":
                    continue
                if st.get(src) in VALID:
                    st[k] = "SCIENTIFIC"
                    changed = True
                elif forced.get(k) == OPERATIONAL:
                    st[k] = OPERATIONAL
                    changed = True
                continue
            if not all(edge_ok(G, k, d, st, ct) for d in v["deps"]):
                continue
            if v["kind"] == "input":
                okset = VALID if k in EVIDENCE_INPUTS else {"PASS"}
                if not any(st.get(p) in okset for p in v.get("producers", [])):
                    continue
            st[k] = "PASS" if v["kind"] == "receipt" else forced.get(k, "PASS")
            changed = True
    return st


def derive(G, DL, ct):
    """The snapshot tables recomputed from a graph (layer 2 of the mutation test): the dependency set, node
    declarations, inputs and kind owners, declassifier sources and recipients, and receipt sources and
    recipients follow the graph. Policy stays as authored: an existing non-pass edge keeps its policy row, a
    new one gets none (default deny), and a declassifier keeps its authored port and fields."""
    nodes = {k: {"kind": G[k]["kind"], "role": d.get("role"), "fam": d.get("fam"), "lin": d.get("lin"),
                 "ops": sorted(d.get("ops") or ()), "ra": sorted(d.get("ra") or ()), "out": sorted(d.get("out") or ()),
                 "floor": d.get("floor")} for k, d in DL.items() if k in G}
    deps = {k: sorted({(d["on"], d["need"]) for d in v["deps"]}) for k, v in G.items()}
    inputs = {k: {"kind": DL[k].get("ikind"), "producers": sorted(G[k].get("producers", []))}
              for k in G if G[k]["kind"] == "input"}
    owner = {}
    for k, sp in inputs.items():
        owner.setdefault(sp["kind"], []).append(k)
    pol = {(k, d["on"]): ct["EDGE_POLICY"][(k, d["on"])] for k, v in G.items() for d in v["deps"]
           if d["need"] == D and (k, d["on"]) in ct["EDGE_POLICY"]}
    dec = {}
    for k, old in ct["DECLASSIFY"].items():
        if k in G:
            dec[k] = dict(old, **{"from": sorted({d["on"] for d in G[k]["deps"]} | set(G[k].get("producers", []))),
                                   "to": sorted(c for c, u in G.items()
                                                if k in {d["on"] for d in u["deps"]} | set(u.get("producers", [])))})
    rec = {}
    for rid, old in ct["RECEIPTS"].items():
        to = sorted(c for c, u in G.items() if any(d["on"] == "RECEIPT." + rid and d["need"] == RC for d in u["deps"]))
        src = [d["on"] for d in G.get("DISP." + rid, {"deps": []})["deps"] if d["need"] == OBS]
        rec[rid] = dict(old, to=to, source=src[0] if len(src) == 1 else old["source"])
    return {"NODES": nodes, "DEPS": deps, "INPUTS": inputs, "KIND_OWNER": owner, "EDGE_POLICY": pol,
            "DECLASSIFY": dec, "RECEIPTS": rec}


if __name__ == "__main__":
    out = {"nodes": N, "declarations": {k: {**v, "ops": sorted(v["ops"]), "ra": sorted(v["ra"]),
                                            "out": sorted(v["out"])} for k, v in DECL.items()}}
    Path(__file__).with_name("workflow.json").write_text(json.dumps(out, indent=1, sort_keys=True))
    results = []

    def report(name, ok, detail=""):
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + (" (" + detail + ")" if detail and not ok else ""))

    # ------------------------------------------------ static
    kinds = {}
    for v in N.values():
        kinds[v["kind"]] = kinds.get(v["kind"], 0) + 1
    print("Graph: %d nodes (%s), %d dependencies." % (len(N), ", ".join("%d %s" % (n, k) for k, n in sorted(kinds.items())),
                                                      sum(len(v["deps"]) for v in N.values())))
    print("Contract: %s (recorded %s)." % (CONTRACT_SHA[:16], RECORDED_SHA[:16]))
    bad = full_check(N, DECL)
    report("Static: the declarations conform to the contract, and the contract and graph meet every ruling-level "
           "requirement", not bad, "; ".join(bad[:6]))
    print("  %d requirements, %d independence and %d no-wait obligations, %d operation minima, %d campaign rules, "
          "%d release ports." % (len(REQUIREMENTS), len(INDEPENDENT), len(NO_WAIT), len(OP_ORACLE), len(OP_CAMPAIGN),
                                 len(PORT_SCHEMA)))

    # ------------------------------------------------ requirement truth tables
    misses = []
    for rid, nd, comp, mode, _ in REQUIREMENTS:
        kind = N[comp]["kind"]
        if kind == "decision":
            s = simulate(decisions={comp: "FAIL"})
        else:
            s = simulate(forced={comp: TECH})
        if s.get(nd) is not None:
            misses.append(rid + " " + nd + " without " + comp)
    report("Truth tables: each of %d required components without a valid record, all others present, leaves its "
           "consumer unreached" % len(REQUIREMENTS), not misses, str(misses[:5]))

    # ------------------------------------------------ mutations, in two layers
    def ed(G, a, b):
        return next(e for e in G[a]["deps"] if e["on"] == b)

    def add(G, a, b, need=P):
        G[a]["deps"].append({"on": b, "need": need})

    def drop(G, a, b):
        G[a]["deps"] = [d for d in G[a]["deps"] if d["on"] != b]

    def newnode(G, DL, i, kind, deps, role="dev", fam="shared", lin="none", ops=(), ra=(), out=(), floor=None,
                producers=None):
        G[i] = {"what": "mutant", "kind": kind, "deps": [{"on": a, "need": b} for a, b in deps]}
        if producers is not None:
            G[i]["producers"] = list(producers)
        DL[i] = {"role": role, "fam": fam, "lin": lin, "ops": set(ops), "ra": set(ra), "out": set(out), "floor": floor}

    def pol(C, a, b):
        C["EDGE_POLICY"][(a, b)] = {"statuses": ["FAIL", "INCONCLUSIVE", "PASS"], "reason": "VALID_RECORD"}

    M = [  # (name, the reason expected with every snapshot table regenerated from the broken graph, mutation)
        # the second reviewer's mutations of 0d7387d (audit.py and full_suite_mutations.py, M01 to M23)
        ("G01 T1 without actual generation", "oracle T1: T1 must rest on A1.2c",
         lambda G, DL, C: drop(G, "T1", "A1.2c")),
        ("G02 layout without the byte inventory", "oracle G2: A1.2layout must rest on B1",
         lambda G, DL, C: drop(G, "A1.2layout", "B1")),
        ("G03 the stock-runtime check under the data campaign", "oracle: A1.2c does fwdFix under ['RA_data']",
         lambda G, DL, C: (ed(G, "A1.2c", "RA_ref").__setitem__("on", "RA_data"), DL["A1.2c"].__setitem__("ra", {"RA_data"}))),
        ("G04 H made to reach the evaluator by a flow edit", "oracle: the flow matrix lets H reach",
         lambda G, DL, C: (C["FLOW"]["H"].append("evaluator"), add(G, "A1.3tern", "H_CONFIRM.qwen", D),
                           pol(C, "A1.3tern", "H_CONFIRM.qwen"))),
        ("G05 a receipt releases the recipe identity", "receipt a45 releases",
         lambda G, DL, C: C["RECEIPTS"]["a45"]["fields"].append("recipe_identity")),
        ("G05b a receipt port releases the recipe identity", "declassifier RECEIPT.a45 releases",
         lambda G, DL, C: C["DECLASSIFY"]["RECEIPT.a45"]["fields"].append("recipe_identity")),
        ("G06 a disposition also waits on an award", "disposition DISP.a45 must read exactly",
         lambda G, DL, C: add(G, "DISP.a45", "T4")),
        ("G07 the raw arm's record dropped from completeness", "oracle T3e: T3 must read a valid record of A4.4armRaw",
         lambda G, DL, C: drop(G, "RACE_COMPLETE", "A4.4armRaw")),
        ("G08 the second scorer loses the first receipt", "oracle: A5.lfm3.score must consume RECEIPT.lfm2",
         lambda G, DL, C: drop(G, "A5.lfm3.score", "RECEIPT.lfm2")),
        ("G09 a T8 award feeds the T4 replication", "producer T8 of REPL_TARGET.T4 does not emit kind awarded_T4",
         lambda G, DL, C: G["REPL_TARGET.T4"].__setitem__("producers", ["T8"])),
        ("G10 a child uses the parent's floor", "oracle: CHILD.qwen.sites must use its own subject's floor",
         lambda G, DL, C: (add(G, "CHILD.qwen.sites", "B3"), DL["CHILD.qwen.sites"].__setitem__("floor", "B3"))),
        ("G11 a technical failure counts as evidence", "policy T4 -> A4.5score allows",
         lambda G, DL, C: C["EDGE_POLICY"][("T4", "A4.5score")]["statuses"].append("TECH")),
        ("G12 the score rule loses core integrity", "oracle: operation score must require ['RULER_INTEGRITY_CORE']",
         lambda G, DL, C: (C["OP_RULES"]["score"].remove("RULER_INTEGRITY_CORE"),
                           drop(G, "A1.3tern", "RULER_INTEGRITY_CORE"))),
        ("G13 early recovery waits on proxy pilots", "oracle: A3.1 must not",
         lambda G, DL, C: add(G, "A3.1", "A4.3")),
        ("G14 the open role set emptied", "oracle: the open role set must be exactly",
         lambda G, DL, C: C.__setitem__("OPEN", set())),
        ("G15 qualification reads the T8 award", "oracle: QUAL must not rest on T8",
         lambda G, DL, C: add(G, "QUAL", "T8")),
        ("G16 an unrelated recipient of a receipt", "oracle: A2.4fp.opt is not a registered recipient of RECEIPT.a45",
         lambda G, DL, C: add(G, "A2.4fp.opt", "RECEIPT.a45", RC)),
        ("G17 a scorer moved to development", "A1.3tern does score in role dev",
         lambda G, DL, C: DL["A1.3tern"].__setitem__("role", "dev")),
        ("G17b a new role added to the closed set and a scorer moved into it", "oracle: the role set must be exactly",
         lambda G, DL, C: (C["ROLES"].add("scratch"), C["FLOW"].__setitem__("scratch", ["dev"]),
                           DL["A1.3tern"].__setitem__("role", "scratch"))),
        ("G18 an input's declared kind differs from the contract", "producer RTN of PILOT_PAIR does not emit kind strict_file_lfm2"
         if False else "PILOT_PAIR does not emit kind",
         lambda G, DL, C: DL["PILOT_PAIR"].__setitem__("ikind", "strict_file_lfm2")),
        ("G19 a missing scope field", "schema: A2.1 has fields",
         lambda G, DL, C: DL["A2.1"].pop("lin")),
        ("G20 a strict packer without the actual layout", "oracle G3: RTN must rest on A1.2layout",
         lambda G, DL, C: drop(G, "RTN", "A1.2layout")),
        ("G21 the two Qwen awards swap replication targets", "does not emit kind awarded_T4",
         lambda G, DL, C: (G["REPL_TARGET.T4"].__setitem__("producers", ["T8"]),
                           G["REPL_TARGET.T8"].__setitem__("producers", ["T4"]))),
        ("G22 a duplicated pass edge", "duplicate dependency in T1",
         lambda G, DL, C: add(G, "T1", "A1.2c")),
        ("G23 an unused freeze recipient left in the contract", "declassifier F2 recipients",
         lambda G, DL, C: C["DECLASSIFY"]["F2"]["to"].append("A2.4fp.opt")),
        # the second reviewer's mutations of d47cbc8, ported
        ("R01 the second transfer loses its receipt", "oracle: A5.lfm3.score must consume RECEIPT.lfm2",
         lambda G, DL, C: drop(G, "A5.lfm3.score", "RECEIPT.lfm2")),
        ("R02 a disposition reads a claim instead of its source", "oracle: receipt lfm2 must read its registered source",
         lambda G, DL, C: ed(G, "DISP.lfm2", "A5.lfm2.score").__setitem__("on", "T5a")),
        ("R03 a disposition no longer reads its source", "disposition DISP.a45 must read exactly",
         lambda G, DL, C: drop(G, "DISP.a45", "A4.5score")),
        ("R04 A4.7 waits for a passing receipt as a pass edge", "pass edge onto a receipt: A4.7 -> RECEIPT.a45",
         lambda G, DL, C: ed(G, "A4.7", "RECEIPT.a45").__setitem__("need", P)),
        ("R05 an unclassified role reads the parent score", "schema: role outside the closed set",
         lambda G, DL, C: (DL["A2.4fp.opt"].__setitem__("role", "unclassified"), add(G, "A2.4fp.opt", "A1.3parent", D))),
        ("R06 a fingerprint produces a replication target", "does not emit kind awarded_T4",
         lambda G, DL, C: G["REPL_TARGET.T4"]["producers"].append("A2.4fp.opt")),
        ("R07 a forensic task reads the protected manifest", "flow not allowed: RULER_ITEMS (steward_priv) -> A2.1",
         lambda G, DL, C: add(G, "A2.1", "RULER_ITEMS")),
        ("R08 an evaluator task waits on H", "flow not allowed: H_CONFIRM.qwen (H) -> A1.3tern",
         lambda G, DL, C: (add(G, "A1.3tern", "H_CONFIRM.qwen", D), pol(C, "A1.3tern", "H_CONFIRM.qwen"))),
        ("R09 a retraining ladder loses its campaign", "model task with no direct run authorization: A4.1Lr",
         lambda G, DL, C: (drop(G, "A4.1Lr", "RA_race"), DL["A4.1Lr"]["ra"].clear())),
        ("R10 and its operations too", "A4.1Lr consumes TDATA.race without an operation that reads it",
         lambda G, DL, C: (drop(G, "A4.1Lr", "RA_race"), DL["A4.1Lr"]["ra"].clear(), DL["A4.1Lr"]["ops"].clear(),
                           DL["A4.1Lr"]["out"].clear(), G["X2_FILE"]["producers"].remove("A4.1Lr"))),
        ("R11 an LFM3 child discovery uses planning closure as its floor", "declares an unregistered floor PLAN_CLOSED",
         lambda G, DL, C: DL["CHILD.lfm3.disc"].__setitem__("floor", "PLAN_CLOSED")),
        ("R12 LFM3 generation without admitted prompts", "A5.lfm3.gen does genTeacher_lfm3 but does not rest on ADMIT_PROMPTS.lfm3",
         lambda G, DL, C: drop(G, "A5.lfm3.gen", "ADMIT_PROMPTS.lfm3")),
        ("R13 LFM3 scored without its family integrity", "A5.lfm3.score does score_lfm3 but does not rest on FAM_INTEGRITY.lfm3",
         lambda G, DL, C: drop(G, "A5.lfm3.score", "FAM_INTEGRITY.lfm3")),
        ("R14 LFM2 comparators scored without family integrity", "T6_CMP.lfm2 does score_lfm2 but does not rest on FAM_INTEGRITY.lfm2",
         lambda G, DL, C: drop(G, "T6_CMP.lfm2", "FAM_INTEGRITY.lfm2")),
        ("R15 the original Boole score anchors the projected lineage", "does not emit kind anchor_rec_boole",
         lambda G, DL, C: G["ANCHOR_R.boole"].__setitem__("producers", ["A1.3rel.boole"])),
        ("R16 LFM3 D admitted by the Qwen screen", "does not emit kind d_admission_lfm3",
         lambda G, DL, C: G["ADMIT_D.lfm3"].__setitem__("producers", ["B2.screen"])),
        ("R17 a grouping check produces role hypotheses", "oracle G21: ROLE_HYP must rest on RA_map",
         lambda G, DL, C: (DL["A2.2"]["out"].add("role_hypothesis"), G["ROLE_HYP"]["producers"].append("A2.2"))),
        ("R18 PrismML stage 1 waits on proxy pilots", "done edge with no exact policy entry: A3.1 -> A4.3",
         lambda G, DL, C: add(G, "A3.1", "A4.3", D)),
        ("R19 the LFM3 floor without its calibration admission", "runs a forward pass with no declared data scope",
         lambda G, DL, C: (drop(G, "A5.lfm3.floor", "CALIB_T.lfm3"), DL["A5.lfm3.floor"]["ops"].discard("calT_lfm3"))),
        ("R20 a decision depends on the byte inventory", "a decision has dependencies: D8",
         lambda G, DL, C: add(G, "D8", "B1")),
        ("R21 the race waits on map weights, with a policy entry", "oracle: A4.4 must wait for Track B work",
         lambda G, DL, C: (add(G, "A4.4", "B12", D), pol(C, "A4.4", "B12"))),
        ("R22 a role record is missing", "schema: role outside the closed set: A2.1 None",
         lambda G, DL, C: DL["A2.1"].__setitem__("role", None)),
        ("R23 a role lock treated as conditional", "cond edge not registered for this consumer: D12_ROLE -> D12",
         lambda G, DL, C: ed(G, "D12_ROLE", "D12").__setitem__("need", "cond")),
        ("R24 an extra declassifier over the parent score", "unregistered declassifier: X.leak",
         lambda G, DL, C: (newnode(G, DL, "X.leak", "task", [("A1.3parent", D), ("PLAN_CLOSED", P)], role="declass"),
                           add(G, "B12", "X.leak"), pol(C, "X.leak", "A1.3parent"))),
        ("R25 a receipt feeds H confirmation", "disp edge outside its receipt: H_CONFIRM.qwen",
         lambda G, DL, C: add(G, "H_CONFIRM.qwen", "RECEIPT.a45", DISP)),
        ("R26 a packer, its strict-file kind and its file registration removed together", "A4.1Lr does train without pack",
         lambda G, DL, C: (DL["A4.1Lr"]["ops"].discard("pack"), DL["A4.1Lr"]["out"].discard("strict_file"),
                           G["X2_FILE"]["producers"].remove("A4.1Lr"))),
        ("R27 labels lose their operations and campaign", "B6 consumes ADMIT_D without an operation that reads it",
         lambda G, DL, C: (DL["B6"]["ops"].clear(), drop(G, "B6", "RA_map"), DL["B6"]["ra"].clear(),
                           DL["B6"].__setitem__("floor", None))),
        ("R28 a receipt edge onto a non-receipt", "receipt edge not to a registered recipient of a receipt: A4.7 -> T4",
         lambda G, DL, C: add(G, "A4.7", "T4", RC)),
        # the earlier rounds' mutations, ported
        ("E01 a screen depends on a counted parent score", "flow not allowed: A1.3parent (evaluator) -> SCREEN.static",
         lambda G, DL, C: (add(G, "SCREEN.static", "A1.3parent", D), pol(C, "SCREEN.static", "A1.3parent"))),
        ("E02 A4.7 waits for the T4 verdict", "flow not allowed: T4 (adjudicator) -> A4.7",
         lambda G, DL, C: add(G, "A4.7", "T4", P)),
        ("E03 a transfer's run authorization accepts FAIL", "authorization edge not pass: A5.lfm3.conv",
         lambda G, DL, C: ed(G, "A5.lfm3.conv", "RA_transfer").__setitem__("need", D)),
        ("E04 the strict-file input omits a packer", "emitters of kind strict_file not listed",
         lambda G, DL, C: G["X2_FILE"]["producers"].remove("A4.2")),
        ("E05 A4.7 reads A4.5's score directly", "flow not allowed: A4.5score (evaluator) -> A4.7",
         lambda G, DL, C: (ed(G, "A4.7", "RECEIPT.a45").update({"on": "A4.5score", "need": D}), pol(C, "A4.7", "A4.5score"))),
        ("E06 a KL task with no floor", "X.kl does kl but does not rest on B3",
         lambda G, DL, C: newnode(G, DL, "X.kl", "task", [("RA_diag", P), ("PLAN_CLOSED", P), ("ADMIT_D", P)],
                                  ops={"fwd", "kl", "readD"}, ra={"RA_diag"}, fam="qwen")),
        ("E07 teacher generation loses the frozen teacher", "A1.5gen does genTeacher but does not rest on A1.1",
         lambda G, DL, C: [drop(G, n, "A1.1") for n in ("A1.5", "A1.5gen")]),
        ("E08 an unregistered recursive producer", "cycle through",
         lambda G, DL, C: (G["START_SEL"]["producers"].append("A4.6sel"), DL["A4.6sel"]["out"].add("start_selection"))),
        ("E09 a selection task without the selection lock", "A3.sel.prism does selV but does not rest on V_READY",
         lambda G, DL, C: [drop(G, "A3.sel.prism", x) for x in ("F1s", "V_READY")]),
        ("E10 a development task can see H", "flow not allowed: H_CONFIRM.qwen (H) -> A4.4",
         lambda G, DL, C: (add(G, "A4.4", "H_CONFIRM.qwen", D), pol(C, "A4.4", "H_CONFIRM.qwen"))),
        ("E11 an unknown edge type", "unknown edge type A4.4", lambda G, DL, C: G["A4.4"]["deps"][0].__setitem__("need", "maybe")),
        ("E12 A3.1 accepts a failed recovery lock", "done edge onto an approval, lock, admission or control node: A3.1 -> L_rec",
         lambda G, DL, C: (ed(G, "A3.1", "L_rec").__setitem__("need", D), pol(C, "A3.1", "L_rec"))),
        ("E13 role test under the data campaign", "direct run authorizations of B13.lfm3.roletest differ",
         lambda G, DL, C: ed(G, "B13.lfm3.roletest", "RA_map").__setitem__("on", "RA_data")),
        ("E14 static fingerprint reads counted results", "flow not allowed: A1.3parent (evaluator) -> A2.1",
         lambda G, DL, C: (add(G, "A2.1", "A1.3parent", D), pol(C, "A2.1", "A1.3parent"))),
        ("E15 frozen training reads comparator results", "flow not allowed: T6_CMP (evaluator) -> A4.5train",
         lambda G, DL, C: (add(G, "A4.5train", "T6_CMP", D), pol(C, "A4.5train", "T6_CMP"))),
        ("E16 family data reads an early audit", "flow not allowed: B13.lfm2.gen (evaluator) -> A5.lfm3.gen",
         lambda G, DL, C: (add(G, "A5.lfm3.gen", "B13.lfm2.gen", D), pol(C, "A5.lfm3.gen", "B13.lfm2.gen"))),
        ("E17 a decision produces a pilot pair", "producer of PILOT_PAIR is not a task",
         lambda G, DL, C: (G["PILOT_PAIR"]["producers"].append("D1"), DL["D1"]["out"].add("legal_fixed_file"))),
        ("E18 a duplicate producer", "duplicate producer of PILOT_PAIR",
         lambda G, DL, C: G["PILOT_PAIR"]["producers"].append("RTN")),
        ("E19 an LFM3 score on the LFM2 score", "oracle: A5.lfm3.score must not rest on A5.lfm2.score",
         lambda G, DL, C: add(G, "A5.lfm3.score", "A5.lfm2.score", P)),
        ("E20 LFM2 scored on a failed denominator", "done edge onto an approval, lock, admission or control node: A5.lfm2.score -> FAM_INTEGRITY.lfm2",
         lambda G, DL, C: (ed(G, "A5.lfm2.score", "FAM_INTEGRITY.lfm2").__setitem__("need", D),
                           pol(C, "A5.lfm2.score", "FAM_INTEGRITY.lfm2"))),
        ("E21 H confirmation without its admission", "H_CONFIRM.qwen does scoreH_qwen but does not rest on H_ADMIT.qwen",
         lambda G, DL, C: drop(G, "H_CONFIRM.qwen", "H_ADMIT.qwen")),
        ("E22 the freeze declassifier becomes a development node", "flow not allowed",
         lambda G, DL, C: DL["F2"].__setitem__("role", "dev")),
        ("E23 a development node depends on a restricted archive", "flow not allowed: X5 (evaluator) -> B7native",
         lambda G, DL, C: add(G, "B7native", "X5")),
        ("E24 a planning-closure edge removed from a root task", "does not rest on planning closure: B1",
         lambda G, DL, C: drop(G, "B1", "PLAN_CLOSED")),
        ("E25 a child loses its own floor", "CHILD.lfm2.sites does interv with no declared floor",
         lambda G, DL, C: DL["CHILD.lfm2.sites"].__setitem__("floor", None)),
        ("E26 a child uses the parent's floor across families", "CHILD.lfm2.sites crosses fam lfm2 -> B3 qwen",
         lambda G, DL, C: (DL["CHILD.lfm2.sites"].__setitem__("floor", "B3"), add(G, "CHILD.lfm2.sites", "B3"))),
        ("E27 a role test accepts a failed role lock", "done edge onto an approval, lock, admission or control node: B13.lfm3.roletest -> B13.lfm3.rolelock",
         lambda G, DL, C: (ed(G, "B13.lfm3.roletest", "B13.lfm3.rolelock").__setitem__("need", D),
                           pol(C, "B13.lfm3.roletest", "B13.lfm3.rolelock"))),
        ("E28 a decision produces a recipe", "producer of RECIPE_SEL is not a task",
         lambda G, DL, C: (G["RECIPE_SEL"]["producers"].append("D5"), DL["D5"]["out"].add("recipe_selection"))),
        ("E29 an operations record is missing", "schema: A4.4 operations, campaign and outputs must be sets",
         lambda G, DL, C: DL["A4.4"].__setitem__("ops", None)),
        ("E30 comparator scoring accepts failed core integrity", "done edge onto an approval, lock, admission or control node: T6_CMP -> RULER_INTEGRITY_CORE",
         lambda G, DL, C: (ed(G, "T6_CMP", "RULER_INTEGRITY_CORE").__setitem__("need", D),
                           pol(C, "T6_CMP", "RULER_INTEGRITY_CORE"))),
        ("E31 fresh recovery training reads parent results", "flow not allowed: A1.3parent (evaluator) -> A3.confirm.prism",
         lambda G, DL, C: (add(G, "A3.confirm.prism", "A1.3parent", D), pol(C, "A3.confirm.prism", "A1.3parent"))),
        ("E32 the native map reads parent results", "flow not allowed: A1.3parent (evaluator) -> B7native",
         lambda G, DL, C: (add(G, "B7native", "A1.3parent", D), pol(C, "B7native", "A1.3parent"))),
        ("E33 a decision produces a role result", "producer of ROLE_RESULT is not a task",
         lambda G, DL, C: (G["ROLE_RESULT"]["producers"].append("D12"), DL["D12"]["out"].add("role_result"))),
        ("E34 a mandatory producer and its entry removed together", "emitters of kind legal_fixed_file not listed",
         lambda G, DL, C: G["PILOT_PAIR"]["producers"].remove("A4.1cov")),
        ("E35 a decision declares operations", "a non-task node declares model operations: D3",
         lambda G, DL, C: DL["D3"].__setitem__("ops", {"fwd"})),
        ("N01 an LFM2 child built on a Qwen file", "CHILD.lfm2.struct crosses fam lfm2 -> X2_FILE qwen",
         lambda G, DL, C: ed(G, "CHILD.lfm2.struct", "X2_FILE.lfm2").__setitem__("on", "X2_FILE")),
        ("N02 a Qwen strict file enters the LFM2 file input", "producer A4.1cov of X2_FILE.lfm2 has fam qwen",
         lambda G, DL, C: (G["X2_FILE.lfm2"]["producers"].append("A4.1cov"), DL["A4.1cov"]["out"].add("strict_file_lfm2"))),
        ("N03 the protected manifest moves to an open role and a forensic task reads it", "RULER_ITEMS has role dev, pinned steward_priv",
         lambda G, DL, C: (DL["RULER_ITEMS"].__setitem__("role", "dev"), add(G, "A2.1", "RULER_ITEMS"))),
        ("N04 the family map reads the Qwen qualification", "flow not allowed: QUAL (adjudicator) -> B13.lfm2.struct",
         lambda G, DL, C: (add(G, "B13.lfm2.struct", "QUAL", D), pol(C, "B13.lfm2.struct", "QUAL"))),
        ("N05 Track A reads the LFM2 family map", "flow not allowed: B13.lfm2.atlas (fmap_lfm2) -> A4.6",
         lambda G, DL, C: add(G, "A4.6", "B13.lfm2.atlas")),
        ("N06 a receipt carries its source's status", "receipt RECEIPT.lfm2 must depend on exactly its disposition",
         lambda G, DL, C: (add(G, "RECEIPT.lfm2", "A5.lfm2.score", D), pol(C, "RECEIPT.lfm2", "A5.lfm2.score"))),
        ("N07 qualification waits on a parent guardrail", "oracle: QUAL must not rest on A1.3rel.prism",
         lambda G, DL, C: add(G, "QUAL", "A1.3rel.prism")),
        ("N08 the LFM3 transfer replicates on the LFM2 award", "oracle T7r.T5b: A6.fresh.T5b must rest on T5b",
         lambda G, DL, C: (ed(G, "REPL_TARGET.T5b", "T5b").__setitem__("on", "T5a") if False else None,
                           G["REPL_TARGET.T5b"].__setitem__("producers", ["T5a"]), DL["T5a"]["out"].add("awarded_T5b"))),
        ("N09 the reserve audit runs in a development role", "A4.4audit does auditV in role dev",
         lambda G, DL, C: DL["A4.4audit"].__setitem__("role", "dev")),
        ("N10 the A4.7 selection reuses V_select", "A4.7sel does selV but does not rest on V_READY",
         lambda G, DL, C: (DL["A4.7sel"]["ops"].discard("selVfresh"), DL["A4.7sel"]["ops"].add("selV"))),
        ("N11 PrismML stage 2 from an unselected checkpoint", "oracle G10: A3.2 must rest on REC_CKPT1.prism",
         lambda G, DL, C: ed(G, "A3.2", "REC_CKPT1.prism").__setitem__("on", "STAGE1.prism")),
        ("N12 a Boole candidate enters the PrismML selection", "producer A3.4 of REC_CAND.prism has lin boole",
         lambda G, DL, C: (G["REC_CAND.prism"]["producers"].append("A3.4"), DL["A3.4"]["out"].add("rec_cand_prism"))),
        ("N14 an LFM comparator scored before the primary receipt", "oracle: T6_CMP.lfm2 must consume RECEIPT.lfm2",
         lambda G, DL, C: drop(G, "T6_CMP.lfm2", "RECEIPT.lfm2")),
        ("N15 H for LFM2 uses Qwen core integrity only", "H_CONFIRM.lfm2 does scoreH_lfm2 but does not rest on FAM_INTEGRITY.lfm2",
         lambda G, DL, C: ed(G, "H_CONFIRM.lfm2", "FAM_INTEGRITY.lfm2").__setitem__("on", "RULER_INTEGRITY_CORE")),
        ("N16 family-map discovery labelled development", "flow not allowed",
         lambda G, DL, C: DL["B13.lfm2.disc"].__setitem__("role", "dev")),
        ("N17 a declassifier releases an unlisted field", "declassifier F2 releases",
         lambda G, DL, C: C["DECLASSIFY"]["F2"].__setitem__("fields", C["DECLASSIFY"]["F2"]["fields"] + ["scores"])),
        ("N18 the flow matrix lets the evaluator reach development", "oracle: the flow matrix lets evaluator reach ['dev'",
         lambda G, DL, C: C["FLOW"].__setitem__("evaluator", C["FLOW"]["evaluator"] + ["dev"])),
        ("N19 a covariance anchor from the rounding floor", "does not emit kind anchor_form",
         lambda G, DL, C: G["ANCHOR_F"].__setitem__("producers", ["T2score.rtn"])),
        ("N20 the LFM2 conversion reads its family's parent denominator", "flow not allowed: FAM_INTEGRITY.lfm2 (evaluator) -> A5.lfm2.conv",
         lambda G, DL, C: add(G, "A5.lfm2.conv", "FAM_INTEGRITY.lfm2")),
        # fresh attacks on this commit's new parts
        ("F01 replication moved to development", "oracle: replication work A6.fresh.T4 must run in the isolated replicator",
         lambda G, DL, C: DL["A6.fresh.T4"].__setitem__("role", "dev")),
        ("F02 a replica file enters the open strict-file input", "replica_file_qwen" if False else "does not emit kind strict_file",
         lambda G, DL, C: G["X2_FILE"]["producers"].append("A6.fresh.T4")),
        ("F03 development reads the audit panel", "oracle: ADMIT_VAUDIT.1 port audit_panel reaches A4.4",
         lambda G, DL, C: (add(G, "A4.4", "ADMIT_VAUDIT.1"), DL["A4.4"]["ops"].add("auditV"))),
        ("F04 the audit panel moved into the selection admission", "oracle G14: A4.4audit must rest on ADMIT_VAUDIT.1",
         lambda G, DL, C: ed(G, "A4.4audit", "ADMIT_VAUDIT.1").__setitem__("on", "ADMIT_VSELECT.1")),
        ("F05 the fresh panel reuses the first selection admission", "oracle G13: A4.7sel must rest on ADMIT_VSELECT.2",
         lambda G, DL, C: (ed(G, "A4.7sel", "ADMIT_VSELECT.2").__setitem__("on", "ADMIT_VSELECT.1"),
                           ed(G, "F1s.v2", "ADMIT_VSELECT.2").__setitem__("on", "ADMIT_VSELECT.1"))),
        ("F06 the H author reads the exclusion lock", "flow not allowed: EXCLUSION_LOCK (steward_priv) -> H_AUTHOR.qwen",
         lambda G, DL, C: add(G, "H_AUTHOR.qwen", "EXCLUSION_LOCK")),
        ("F07 H screening moved into the H role", "H_SCREEN.qwen does embed in role H",
         lambda G, DL, C: DL["H_SCREEN.qwen"].__setitem__("role", "H")),
        ("F08 a broad claim joined to the formula score only", "oracle BC.qwen: BROAD_CLAIM.qwen must rest on R_SCORE.qwen",
         lambda G, DL, C: (drop(G, "BROAD_CLAIM.qwen", "R_SCORE.qwen"), add(G, "BROAD_CLAIM.qwen", "A4.5score", D),
                           pol(C, "BROAD_CLAIM.qwen", "A4.5score"))),
        ("F09 a scorer runs without its live request", "scored source A5.lfm2.score does not accept only its live request",
         lambda G, DL, C: drop(G, "A5.lfm2.score", "REQ.lfm2")),
        ("F10 a run authorization without the installed gate", "oracle: run authorization without the installed production gate: RA_eval",
         lambda G, DL, C: drop(G, "RA_eval", "GATE_READY")),
        ("F11 the raw arm made to need the teacher pilot", "oracle: A4.4armRaw must not",
         lambda G, DL, C: add(G, "A4.4armRaw", "A4.4pilot")),
        ("F12 confirmation tied to the teacher-target verification", "oracle: A4.5train must not",
         lambda G, DL, C: add(G, "A4.5train", "A1.5")),
        ("F13 training with no registered data port", "A4.4armN trains without a registered training-data port",
         lambda G, DL, C: (drop(G, "A4.4armN", "TDATA.race"), DL["A4.4armN"]["ops"].discard("readTD"))),
        ("F14 the released-file gauge skips its own parity", "oracle G19: CHILD.relprism.struct must rest on A2.3pre",
         lambda G, DL, C: drop(G, "CHILD.relprism.struct", "A2.3pre")),
        ("F15 the first damage view without a basis", "oracle G17: B4d must rest on BASIS",
         lambda G, DL, C: drop(G, "B4d", "BASIS")),
        ("F16 the freeze reads qualification directly, skipping the ordered first record", "oracle F2: F2 must rest on FIRST_QUAL",
         lambda G, DL, C: ed(G, "F2", "FIRST_QUAL").__setitem__("on", "QUAL")),
        ("F17 an optional disposition on a required lock", "allows ['FAIL', 'INCONCLUSIVE', 'PASS', 'UNAVAILABLE']",
         lambda G, DL, C: C["EDGE_POLICY"][("T3", "A4.4audit")]["statuses"].append("UNAVAILABLE")),
        ("F18 a non-pass edge with an invented reason", "has no approved reason ID",
         lambda G, DL, C: C["EDGE_POLICY"][("T4", "A4.5score")].__setitem__("reason", "because")),
        ("F19 the receipt released to a restricted role", "oracle: RECEIPT.a45 port receipt reaches A4.4audit",
         lambda G, DL, C: (add(G, "A4.4audit", "RECEIPT.a45", RC), C["RECEIPTS"]["a45"]["to"].append("A4.4audit"))),
        ("F20 a family-map flow to the other family", "oracle: the flow matrix lets fmap_lfm2 reach ['fmap_lfm3']",
         lambda G, DL, C: C["FLOW"]["fmap_lfm2"].append("fmap_lfm3")),
        ("F21 the steward released straight to H", "oracle: the flow matrix lets steward_priv reach ['H'",
         lambda G, DL, C: C["FLOW"]["steward_priv"].append("H")),
        ("F22 a model operation reclassified as non-model", "oracle: the contract's model operations differ",
         lambda G, DL, C: C.__setitem__("MODEL_OPS", set(C["MODEL_OPS"]) - {"embed"})),
        ("F23 a lineage scope left unset", "schema: A3.1 has scope",
         lambda G, DL, C: DL["A3.1"].__setitem__("lin", None)),
        ("F24 the replication package released to development", "oracle: REPL_TARGET.T4 port replication reaches B12",
         lambda G, DL, C: add(G, "B12", "REPL_TARGET.T4")),
        ("F25 LFM audit-only scoring before the primary receipt", "oracle: AUDITSCORE.lfm3 must consume RECEIPT.lfm3",
         lambda G, DL, C: drop(G, "AUDITSCORE.lfm3", "RECEIPT.lfm3")),
        ("F26 LFM2's conversion waits for PrismML's import", "oracle: A5.lfm2.conv must not wait for A1.2import.prism",
         lambda G, DL, C: add(G, "A5.lfm2.conv", "A1.2import.prism", D)),
        ("F27 early recovery rests on the main race", "oracle: A3.1 must not rest on A4.4",
         lambda G, DL, C: add(G, "A3.1", "A4.4")),
        ("F28 the released-file gauge rests on the other publisher's import",
         "oracle: B11.relprism must not rest on A1.2import.boole",
         lambda G, DL, C: add(G, "B11.relprism", "A1.2import.boole")),
        ("F30 the reserve auditor reads the selection panel", "oracle: A4.4audit is not a registered reader of the panel V_READY",
         lambda G, DL, C: add(G, "A4.4audit", "V_READY")),
        ("F31 the A4.7 selector reuses the exhausted panel", "oracle: A4.7sel is not a registered reader of the panel V_READY",
         lambda G, DL, C: add(G, "A4.7sel", "V_READY")),
        ("F32 a policy table re-added to the contract", "schema: the contract has tables",
         lambda G, DL, C: C.__setitem__("OP_ROLE", {"score": ["evaluator", "dev"]})),
        ("F33 a contract table deleted", "schema: the contract has tables",
         lambda G, DL, C: C.pop("FLOW")),
        ("F34 a contract row gains an unregistered field", "schema: contract EDGE_POLICY row",
         lambda G, DL, C: C["EDGE_POLICY"][("A1.5desc", "A1.5gen")].__setitem__("allow_tech", True)),
        ("F35 a release port gains a hidden recipient list", "schema: contract DECLASSIFY row",
         lambda G, DL, C: C["DECLASSIFY"]["ADMIT_D"].__setitem__("also_to", ["A4.4"])),
        ("F36 a flow row for an unknown role", "schema: the flow matrix has rows",
         lambda G, DL, C: C["FLOW"].__setitem__("ghost", ["dev"])),
        ("F37 an operation outside the universe", "schema: the operation rules cover",
         lambda G, DL, C: C["OP_RULES"].__setitem__("teleport", [])),
        ("F29 native structure rests on the label tool", "oracle: B5native must not rest on LABEL_TOOL",
         lambda G, DL, C: add(G, "B5native", "LABEL_TOOL")),
    ]
    CONTRACT_ONLY = {"G23"}   # edits to a snapshot table that regeneration would erase: judged as submitted
    caught = 0
    for name, expect, fn in M:
        G2, DL2, C2 = copy.deepcopy(N), copy.deepcopy(DECL), copy.deepcopy(CT)
        try:
            fn(G2, DL2, C2)
        except Exception as e:
            report("mutation applies: " + name, False, repr(e))
            continue
        a = full_check(G2, DL2, C2, None)
        C3 = dict(C2)
        C3.update(derive(G2, DL2, C2))
        b = full_check(G2, DL2, C3, None)
        judged = a if name.split()[0] in CONTRACT_ONLY else b
        hit = [x for x in judged if expect in x and not x.startswith("EXCEPTION")]
        ok_a = bool(a) and not any(x.startswith("EXCEPTION") for x in a[:1])
        caught += bool(hit)
        report("rejects: " + name, ok_a and bool(hit), "as submitted: %r; snapshot regenerated: %r" % (a[:1], b[:2]))
    print("  %d of %d mutations rejected as submitted and, with every snapshot table regenerated from the broken "
          "graph, by the named rule." % (caught, len(M)))

    INDEPENDENT.append(("A3.1", "NO_SUCH_NODE"))
    try:
        got = full_check(N, DECL, CT, None)
    finally:
        INDEPENDENT.pop()
    report("An independence obligation naming a missing node is an error, never vacuously met",
           any("names a missing node" in x for x in got), str(got[:2]))

    # ------------------------------------------------ lawful schedules
    base = simulate()
    unreached = [k for k in N if k not in base and k not in OPTIONAL and N[k]["kind"] != "disposition"]
    report("With every decision ruled, every node reaches a status on a lawful schedule", not unreached,
           str(unreached[:8]))
    report("Before planning closes, no task runs", not any(
        N[k]["kind"] == "task" for k in simulate(decisions={"PLAN_CLOSED": "BLOCKED"})))
    for bad_event, label in (({"A1.1": UNAVAILABLE}, "UNAVAILABLE on a node with no optional disposition"),
                             ({"A4.5score": OPERATIONAL}, "an operational disposition on a non-disposition")):
        try:
            simulate(forced=bad_event)
            report("Rejected: " + label, False)
        except ValueError:
            report("Rejected: " + label, True)

    def st(**forced):
        return simulate(forced=forced)

    def ran(k, s):
        return s.get(k) not in (None, UNAVAILABLE)

    S = []
    s = st(**{"A5.lfm2.score": TECH})
    S.append(("P0-01: LFM2's scorer gives no valid record and no terminal-control event exists: its disposition stays "
              "open, nothing downstream of its receipt runs, LFM3's request is not closed",
              "DISP.lfm2" not in s and "RECEIPT.lfm2" not in s and "DISP.lfm3" not in s and not ran("A5.lfm3.score", s)))
    s = st(**{"A5.lfm2.score": TECH, "DISP.lfm2": OPERATIONAL})
    S.append(("P0-01: with LFM2's authorized operational disposition, the fixed receipt is emitted, LFM3 is scored "
              "and gets its own SCIENTIFIC disposition, LFM2's comparators, floor and audit scoring run, no T5a",
              s.get("DISP.lfm2") == OPERATIONAL and s.get("RECEIPT.lfm2") == "PASS" and ran("A5.lfm3.score", s)
              and s.get("DISP.lfm3") == "SCIENTIFIC" and ran("T6_CMP.lfm2", s) and ran("A5.lfm2.floorscore", s)
              and ran("AUDITSCORE.lfm2", s) and not ran("T5a", s)))
    s = st(**{"A5.lfm2.score": "FAIL"})
    S.append(("A scientific LFM2 failure: a SCIENTIFIC disposition and the same receipt; LFM3 scored",
              s.get("DISP.lfm2") == "SCIENTIFIC" and s.get("RECEIPT.lfm2") == "PASS" and ran("A5.lfm3.score", s)))
    s = st(**{"REQ.lfm2": "FAIL"})
    S.append(("P0-01: LFM2's request not registered: its scorer never runs; LFM3's primary score and audit scoring "
              "wait for a receipt", not ran("A5.lfm2.score", s) and not ran("A5.lfm3.score", s)
              and not ran("AUDITSCORE.lfm3", s)))
    s = st(**{"RA_eval": "FAIL"})
    S.append(("P0-01: no evaluation authorization: no score, no disposition, no receipt, no A4.7",
              "DISP.a45" not in s and "RECEIPT.a45" not in s and not ran("A4.7", s)))
    s = st(**{"A4.5score": TECH, "DISP.a45": OPERATIONAL})
    S.append(("A4.5's scorer fails technically and the authority closes it: the receipt lets A4.7 run",
              s.get("RECEIPT.a45") == "PASS" and ran("A4.7", s)))
    s = st(**{"A4.5score": "FAIL"})
    S.append(("A4.5's cohort fails scientifically: the receipt lets A4.7 run", ran("A4.7", s)))
    s = st(**{"DISP.a45": OPERATIONAL})
    S.append(("P0-01: a disposition set once: a valid score arrives first, so the later control event changes nothing",
              s.get("DISP.a45") == "SCIENTIFIC"))
    s = st(**{"A4.3": UNAVAILABLE})
    S.append(("No proxy pilots, by its registered disposition: the race goes on",
              ran("A4.4", s) and ran("A4.2", s)))
    s = st(**{"A4.3": BLOCKED})
    S.append(("P1-12: proxy pilots pending with no disposition: early recovery still runs", ran("A3.1", s)))
    s = st(**{"B4p": UNAVAILABLE})
    S.append(("No first parent measurement: the freeze and both family maps go on",
              ran("B13freeze", s) and ran("MAP-LFM2", s) and ran("MAP-LFM3", s)))
    s = st(LABEL_TOOL="FAIL", B6=UNAVAILABLE)
    S.append(("No label tool: Qwen discovery goes on without labels", ran("B8.first", s) and ran("MAP-CLOSED", s)))
    s = st(QUAL="FAIL")
    S.append(("No qualifying recipe: no LFM child map; the family maps and the Qwen map go on",
              not ran("CHILD.lfm2.struct", s) and ran("MAP-LFM2", s) and ran("MAP-CLOSED", s)
              and ran("MAP-CHILD.qwen", s)))
    s = st(T8="FAIL")
    S.append(("T4 awarded and T8 not: only T4's replication runs", ran("A6.fresh.T4", s) and not ran("A6.fresh.T8", s)))
    for o in ("PASS", "FAIL", TECH, BLOCKED):
        s = st(T4=o)
        S.append(("P0-02: T4 %s: no development task changes" % o, all(
            simulate().get(k) == s.get(k) for k in N if DECL[k]["role"] == "dev" and not k.startswith("RECEIPT"))))
    s = st(**{"A4.4armRaw": BLOCKED})
    S.append(("A required arm never runs: the design is incomplete and T3 is not awarded",
              not ran("RACE_COMPLETE", s) and not ran("T3", s)))
    s = st(**{"A1.5desc": "FAIL", "A4.4arm0": UNAVAILABLE})
    S.append(("P1-08: no teacher targets: raw text alone admits training data, the raw arm runs, the race completes "
              "under the arm's registered infeasibility rule, and confirmation runs",
              ran("TDATA.race", s) and ran("A4.4armRaw", s) and ran("RACE_COMPLETE", s) and ran("A4.5train", s)))
    s = st(**{"A3.1": "FAIL"})
    S.append(("PrismML stage 1 fails: no PrismML stage 2; the Boole lineage runs to its rungs",
              not ran("A3.2", s) and ran("R-rungs.boole", s)))
    s = st(**{"A1.3rel.boole": "FAIL"})
    S.append(("A valid low Boole score: integrity and T0 still read it; it is never the projected lineage's anchor",
              ran("RULER_INTEGRITY", s) and ran("ANCHOR_R.boole", s)))
    s = st(**{"A1.3rel.boole": TECH})
    S.append(("P1-03: a technically failed comparator score: no T0", not ran("T0", s)))
    s = st(**{"T2score.cov": "FAIL"})
    S.append(("A valid but poor covariance floor is still the anchor: rungs and qualification can be tested",
              ran("ANCHOR_F", s) and ran("QUAL", s)))
    s = st(**{"T2score.cov": TECH})
    S.append(("P1-11: an unscorable anchor: no QUAL, F-rungs or T8 award; confirmation, T4 and T6 go on",
              not ran("QUAL", s) and not ran("F-rungs", s) and not ran("T8", s) and ran("A4.5score", s)
              and ran("T4", s) and ran("T6", s)))
    s = st(**{"A2.3pre": "FAIL", "A2.3pre.boole": "FAIL"})
    S.append(("P1-09: both runtime preflights fail: no released-file child, gauge or MAP-GAUGE",
              not ran("B11.relprism", s) and not ran("B11.relboole", s) and not ran("MAP-GAUGE", s)))
    s = st(**{"B4.basis": "FAIL", "B4p": UNAVAILABLE})
    S.append(("P1-09: no basis: no dictionary damage view; the native ledger, the freeze and family structure run",
              not ran("B4d", s) and not ran("B4d.boole", s) and ran("B5native", s) and ran("B13freeze", s)
              and ran("B13.lfm2.struct", s)))
    s = st(**{"A4.5train": "FAIL"})
    S.append(("P0-04: no formula cohort: a recovery cohort's broad claim joins its own R score",
              ran("H_CONFIRM.qwen", s) and ran("BROAD_CLAIM.qwen", s)))
    s = st(T6_REG=BLOCKED)
    S.append(("P1-07: no comparator registry: confirmation is scored, T6 is never awarded",
              ran("A4.5score", s) and not ran("T6", s)))
    s = st(**{"FAM_INTEGRITY.lfm2": "FAIL", "DISP.lfm2": OPERATIONAL})
    S.append(("An invalid LFM2 denominator, closed by the authority: LFM3 and its H go on, no LFM2 student or H",
              not ran("A5.lfm2.score", s) and not ran("H_CONFIRM.lfm2", s) and ran("A5.lfm3.score", s)
              and ran("H_CONFIRM.lfm3", s)))
    s = st(**{"A3.3desc.early": "FAIL"})
    S.append(("An unscreened on-policy batch never enters recovery", not ran("A3.3early", s)))
    s = st(**{"ONDESC.conf": "FAIL", "A1.5desc": "FAIL", "RAW_ASM": "FAIL"})
    S.append(("P1-08: no admitted data for the confirmation context: no confirmation training", not ran("A4.5train", s)))
    s = st(**{"B13.lfm2.joint": "FAIL"})
    S.append(("LFM2's map stays open: LFM3's map goes on", ran("MAP-LFM3", s)))
    s = st(**{"B8.confirm": "FAIL"})
    S.append(("One site fails to close: X4, parent paths and the LFM maps go on",
              ran("B12", s) and ran("B10parent", s) and ran("MAP-LFM2", s)))
    s = st(B12="FAIL")
    S.append(("No X4: the plain race, confirmation and F2 still run", ran("A4.4", s) and ran("A4.5score", s)
                                                                      and ran("F2", s)))
    s = st(T4="FAIL")
    S.append(("T4 fails but the recipe qualifies: F2 runs", ran("F2", s)))
    s = st(**{"A5.check350": "FAIL"})
    S.append(("The 350M check fails: both primary conversions wait, parent audits go on",
              not ran("A5.lfm2.conv", s) and ran("A5.lfm2.parent", s) and ran("B13.lfm2.gen", s)))
    s = st(GATE_READY="FAIL")
    S.append(("P1-12: no installed production gate: no model task runs anywhere", not any(
        ran(k, s) for k in N if DECL[k]["ops"] & MODEL_OPS)))
    for name, ok in S:
        report(name, ok)

    # ------------------------------------------------ status regression (not a noninterference proof)
    restricted = [k for k in N if DECL[k]["role"] in CT["ROLES"] - OPEN_ROLES - {"declass"}
                  and N[k]["kind"] in ("task", "predicate", "trophy")]
    sources = {rc["source"]: "DISP." + rid for rid, rc in CT["RECEIPTS"].items()}
    releases = [z for z in CT["DECLASSIFY"] if not z.startswith("RECEIPT.")]
    ancm = {}

    def anc(x):
        if x not in ancm:
            ancm[x] = anc_plain(N, x)
        return ancm[x]
    opens = [x for x in N if DECL[x]["role"] in OPEN_ROLES]
    leaks = []
    for r in restricted:
        views = []
        for o in ("PASS", "FAIL", TECH):
            ev = {r: o}
            if o == TECH and r in sources:
                ev[sources[r]] = OPERATIONAL
            sim = simulate(forced=ev)
            views.append({x: sim.get(x) for x in opens})
        for x in opens:
            if len({v[x] for v in views}) > 1 and not [z for z in releases if r in anc(z) and (z == x or z in anc(x))]:
                leaks.append((r, x))
    report("Status regression: across a valid pass, a valid failure and a technical failure (closed by its authority "
           "where it is a request's source) of each of %d restricted nodes, no development status changes except "
           "downstream of a registered release other than a receipt" % len(restricted), not leaks, str(leaks[:4]))

    print("Dependency readiness once planning is closed and decisions are ruled (no authorization implied):",
          ", ".join(sorted(k for k in N if N[k]["kind"] == "task" and all(
              d["on"] == "PLAN_CLOSED" or N[d["on"]]["kind"] == "decision" for d in N[k]["deps"]))))
    print("%d checks, %d passed. Static and synthetic only; no model was run." % (len(results), sum(results)))
    assert all(results)
