"""Harness of the p09 in-process mutation probes (p09_m1.py to p09_m4.py): apply one change to an import of
workflow.py taken from a temporary copy of the plans folder, run full_check, restore every table touched.
A probe is "refused" when full_check returns named errors and none is an EXCEPTION string; "ACCEPTED" (no error)
and "EXCEPTION" are failures. Not run directly; each probe script imports it from its own folder.
setup(PATH) takes the plans folder, or the repository checkout whose docs/plans is used. The temporary copy is
removed at exit and its path is printed as <tmp>."""
import atexit, copy, shutil, sys, tempfile
from pathlib import Path

W = None
TMP = None
BAD = []


def setup(arg):
    """Copy the plans folder to a temporary folder (as docs/plans), import workflow from there, check the
    unmutated baseline is clean (full_check returns no error), and return the module."""
    global W, TMP
    src = Path(arg).resolve()
    plans = src if (src / "workflow.py").is_file() else src / "docs" / "plans"
    TMP = tempfile.mkdtemp()
    atexit.register(shutil.rmtree, TMP, True)
    dst = Path(TMP) / "docs" / "plans"
    shutil.copytree(plans, dst, ignore=shutil.ignore_patterns("__pycache__"))
    sys.path.insert(0, str(dst))
    import workflow
    sys.path.pop(0)
    W = workflow
    base = W.full_check(W.N, W.DECL)
    print("baseline", clean(base))
    if base:
        print("BASELINE NOT CLEAN: the probes cannot be judged on this tree")
        sys.exit(1)
    return W


def clean(x):
    return str(x).replace(TMP, "<tmp>") if TMP else str(x)


def run(label, apply):
    snap = {"CAT": copy.deepcopy(W.CAT), "N": copy.deepcopy(W.N), "DECL": copy.deepcopy(W.DECL), "CT": copy.deepcopy(W.CT)}
    gl = {k: copy.deepcopy(getattr(W, k)) for k in ("OPERAND_CONTRACT","OPERAND_ROLES","COMPARISON_SUBJECTS",
          "DIRECT_OPERANDS","OPTIONAL","OP_CAMPAIGN","FLOW","PORT_RECIPIENT_ROLES","TEMPLATE_PROFILES","SELECTORS",
          "CONTINUES","PANEL_READERS","REFERENCE_BY_OP","COMPOSITE_FORMS","ON_REFERENCE","OP_RULES","OP_ROLE",
          "NODE_ROLE_PIN","RECEIPT_REQUIRED","CROSSINGS","LOCK_NODES","MAP_GUIDED","EVIDENCE_INPUTS","CONSUME",
          "CONSUME_EXEMPT","FLOOR_NODES","KEY_DOMAIN","RECIPE_KEYS","START_CALIB_PORTS","RECURSIVE","EXCLUSIVE",
          "SCREENED","CANDIDATE_OPS","ASSET_MODELS","REQUIRE_EXCEPT","STRUCTURE_EVIDENCE","DICTIONARY_HANDLES")}
    try:
        apply(W)
        r = W.full_check(W.N, W.DECL)
    except Exception as e:
        r = ["HARNESS-EXCEPTION %s: %s" % (type(e).__name__, e)]
    finally:
        W.CAT.clear(); W.CAT.update(snap["CAT"])
        W.N.clear(); W.N.update(snap["N"]); W.DECL.clear(); W.DECL.update(snap["DECL"])
        W.CT.clear(); W.CT.update(snap["CT"])
        for k, v in gl.items():
            cur = getattr(W, k)
            if isinstance(cur, dict): cur.clear(); cur.update(v)
            elif isinstance(cur, set): cur.clear(); cur.update(v)
            elif isinstance(cur, list): cur[:] = v
    exc = [x for x in r if "EXCEPTION" in x]
    status = "ACCEPTED" if not r else ("EXCEPTION" if exc else "refused")
    if status != "refused":
        BAD.append(label)
    print("%-9s %s :: %s" % (status, label, clean((exc or r)[:2])))
    return r


def finish():
    """Print the tally and exit 1 if any probe was accepted or ended in an exception, or the tables were not
    restored (full_check on the restored module must be clean again)."""
    after = W.full_check(W.N, W.DECL)
    if after:
        BAD.append("tables not restored")
    print("PROBES BAD:", len(BAD), BAD if BAD else "")
    sys.exit(1 if BAD else 0)
