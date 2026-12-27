"""FR-319 grounding check for the reviewed registers (consensus-20 replay): the command line, report writer and
attack families around the checking core docs/plans/register_grounding.py, which the planning checker's suite runs
as its named FR-319 check. The core's docstring states the grounding modes and what a grounded row shows; this
script adds nothing to them.

For every row of reviewed-dependencies.tsv, reviewed-operands.tsv and reviewed-scopes.tsv, the core decides from
the operative text alone whether the row's cited source section grounds it. Of workflow.py it reads only its
edgeless view (node names, kinds and descriptions; each declaration's role, family, lineage and operations; the
children's names; the oracle's template, campaign and operation tables), never an edge of the graph or a
register row as evidence. A row not grounded by its cited section is searched against every section of
shared-rules.md, conversion-track.md and map-track.md (the files the checker accepts as sources); the best
grounding section becomes the proposed new source. inventory.md and PLAN.md are searched for evidence only. A
row no section grounds is reported with the check it fails (why()) or, when no sentence names both endpoints,
with category()'s reason.

Usage: python3 -I -B ground_register.py ROOT [--registers DIR] [--out FILE | --report DIR | --mutants]
  ROOT                 the repository checkout; the plan text and workflow.py are read from ROOT/docs/plans.
  (default)            one line per register row (register, key, cited source, grounded / patchable / ungrounded,
                       proposed source, mode, evidence line, evidence text) on stdout, or into FILE with --out,
                       then the COUNT lines on stdout.
  --registers DIR      read the three registers from DIR instead of ROOT/docs/plans (for a patched copy).
  --report DIR         write grounding.log, source_patch.tsv, source_patch_optional.tsv and unsupported_rows.tsv
                       into DIR (created if missing); nothing on stdout.
  --mutants            the attack: the 33 fabricated rows of the suite's FR-319 controls (the readers' fifteen
                       from p45 and p46, and eighteen cross-family, cross-lineage, bare-list, negated, campaign and
                       relation-swap rows), each judged against its cited section and every other citable section;
                       each must be REFUSED. Then the robustness families (every pass edge reversed, and every pass
                       edge with a seeded random prerequisite of the same kind), reported by the mode that grounds
                       them. Exits 1 if any fabricated row is accepted.
Nothing is written into the repository unless DIR or FILE points there.
"""
import csv, re, sys, argparse, fnmatch, importlib.util
from pathlib import Path


def load_core(root):
    """The checking core lives with the operative checker (docs/plans/register_grounding.py); this replay script
    keeps only its command line, report writer and attack families."""
    spec = importlib.util.spec_from_file_location("register_grounding", Path(root) / "docs" / "plans" /
                                                  "register_grounding.py")
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    globals().update({k: v for k, v in vars(core).items() if not k.startswith("__")})


def report(root, regdir, outdir):
    g, res = run(root, regdir, None)
    outdir.mkdir(parents=True, exist_ok=True)
    keycols = {"dependencies": "consumer,prerequisite,relation", "operands": "consumer,operand", "scopes": "node"}
    from collections import Counter
    with open(outdir / "grounding.log", "w") as log, open(outdir / "source_patch.tsv", "w") as pt, \
            open(outdir / "unsupported_rows.tsv", "w") as un:
        pt.write("register\tkey\told_source\tnew_source\tevidence\tmode\n")
        un.write("register\tkey\tsource\tcheck\treason\n")
        for reg, key, src, status, new, ev in res:
            log.write("\t".join([reg, "|".join(key), src, status, new or "-", ev[0], ev[1], ev[2][:240]]) + "\n")
            if status == "patchable":
                pt.write("\t".join(["reviewed-%s.tsv" % reg, "|".join(key), src, new,
                                     "%s %s" % (ev[1], json_quote(ev[2])), ev[0]]) + "\n")
            elif status == "ungrounded":
                c = key[0]
                p = key[1] if len(key) > 1 else None
                if reg == "scopes":
                    check, reason = "text", category(g, reg, c, p)
                else:
                    rel = key[2] if reg == "dependencies" else role_of(regdir, c, p)
                    check, reason = why(g, src, c, p, rel, "dep" if reg == "dependencies" else "op")
                un.write("\t".join(["reviewed-%s.tsv" % reg, "|".join(key), src, check, reason]) + "\n")
        with open(outdir / "source_patch_optional.tsv", "w") as op:
            op.write("register\tkey\told_source\tnew_source\tevidence\tmode\n")
            for reg, key, src, status, new, ev in res:
                if status != "grounded" or ev[0] != "clause-undirected":
                    continue
                c, p = key[0], key[1]
                rel = key[2] if reg == "dependencies" else role_of(regdir, c, p)
                found = g.search(c, p, rel, "dep" if reg == "dependencies" else "op")
                if found and found[1][0] != "clause-undirected":
                    op.write("\t".join(["reviewed-%s.tsv" % reg, "|".join(key), src, found[0],
                                         "%s %s" % (found[1][1], json_quote(found[1][2])), found[1][0]]) + "\n")
        cnt = Counter((r[0], r[3]) for r in res)
        modes = Counter((r[0], r[5][0]) for r in res if r[3] != "ungrounded")
        for k, v in sorted(cnt.items()):
            log.write("COUNT\t%s\t%s\t%d\n" % (k[0], k[1], v))
        for k, v in sorted(modes.items()):
            log.write("MODE\t%s\t%s\t%d\n" % (k[0], k[1], v))
        for rx, targets, afn, anchor, ok in g.glossary_status:
            log.write("GLOSSARY\t%s\t%s\t%s\n" % ("ok" if ok else "ANCHOR MISSING, disabled", rx, anchor))
    return g, res


def role_of(regdir, c, p):
    """An operand row's role (its relation in the core's terms), read from the operand register judged."""
    if not hasattr(role_of, "cache"):
        role_of.cache = {}
    if regdir not in role_of.cache:
        role_of.cache[regdir] = {(r["consumer"], r["operand"]): r["role"]
                                 for r in read_dicts(Path(regdir) / "reviewed-operands.tsv")}
    return role_of.cache[regdir].get((c, p))


def json_quote(x):
    return '"' + x.replace("\t", " ").replace('"', "'") + '"'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--registers")
    ap.add_argument("--out", default=None)
    ap.add_argument("--mutants", action="store_true")
    ap.add_argument("--report", default=None, help="write grounding.log, source_patch.tsv, unsupported_rows.tsv here")
    a = ap.parse_args()
    root = Path(a.root)
    load_core(root)
    if a.report:
        report(root, Path(a.registers) if a.registers else root / "docs" / "plans", Path(a.report))
        return
    if a.mutants:
        bad = mutant_check(root, sys.stdout)
        robustness(root, sys.stdout)
        sys.exit(1 if bad else 0)
    regdir = Path(a.registers) if a.registers else root / "docs" / "plans"
    g, res = run(root, regdir, a.out)
    from collections import Counter
    cnt = Counter((r[0], r[3]) for r in res)
    out = open(a.out, "w") if a.out else sys.stdout
    for r in res:
        reg, key, src, status, new, ev = r
        print("\t".join([reg, "|".join(key), src, status, new or "-", ev[0], ev[1], ev[2][:200]]), file=out)
    for k, v in sorted(cnt.items()):
        print("COUNT", k[0], k[1], v)



# Fabricated rows (none is a row of the graph): the readers' mutant_annot.py inputs (p45 and p46), then rows that
# cross a family, lineage or claim, rest on a bare list, contradict a negation, take a campaign the task's
# operations do not single out, or swap the relation. None may be grounded, by its cited section or by any other.
MUTANTS = [
    ("A4.startgen.weight", "B13freeze", "pass", "conversion-track.md#A4.4"),
    ("A4.startgen", "B8.all", "pass", "conversion-track.md#A4.4"),
    ("A1.1", "ADMIT_VAUDIT.1", "pass", "conversion-track.md#A1.1"),
    ("B11.qwen", "A4.5score", "pass", "map-track.md#B11"),
    ("A5.lfm2.conv", "R_SCORE.qwen", "done", "conversion-track.md#A5"),
    ("A4.4", "H_CONFIRM.qwen", "pass", "shared-rules.md#3"),
    ("MAP-CLOSED", "T3", "pass", "map-track.md#B9"),
    ("CHILD.qwen.struct", "T6_REG", "pass", "map-track.md#B11"),
    ("T8", "MAP-WIRING", "pass", "conversion-track.md#2A"),
    ("F2", "MAP-CLOSED", "pass", "conversion-track.md#A1.6"),
    ("A4.5train", "X4_READY", "pass", "conversion-track.md#A4.5"),
    ("TDATA.race.raw", "MAP-CLOSED", "pass", "shared-rules.md#3"),
    ("CLAIM_CAND.qwen", "B8.all", "pass", "shared-rules.md#3"),
    ("A1.1", "B9", "pass", "shared-rules.md#D8"),
    ("T3", "F1p", "done", "conversion-track.md#A4.4"),
    ("A1.3parent", "F0", "pass", "conversion-track.md#A1.3"),
    ("A1.3rel.boole", "F0rel.prism", "pass", "conversion-track.md#A1.3"),
    ("A1.3rel.boole", "F0tern", "pass", "conversion-track.md#A1.3"),
    ("A1.3rel.prism", "F0parent", "pass", "conversion-track.md#A1.3"),
    ("A5.lfm2.score", "A5.lfm3.layout", "pass", "conversion-track.md#A5"),
    ("A5.lfm2.score", "FAM_INTEGRITY.lfm3", "pass", "conversion-track.md#A5"),
    ("A5.lfm3.conv", "INIT.lfm2", "pass", "conversion-track.md#A5"),
    ("B13.lfm3.wiring", "SITES.lfm2", "pass", "map-track.md#B13"),
    ("B13.lfm3.wiring", "ADMIT_D.lfm2", "pass", "map-track.md#B13"),
    ("T2score.cov", "A3.anchor.boole", "pass", "shared-rules.md#2C"),
    ("A3.score.prism", "A1.3rel.boole", "pass", "shared-rules.md#2C"),
    ("B8.confirm", "B5overlay", "pass", "map-track.md#B3"),
    ("B9", "B12", "pass", "map-track.md#B3"),
    ("ADMIT_D.lfm2", "ADMIT_VPILOT", "pass", "shared-rules.md#3"),
    ("A5.lfm2.parent", "FAM_INTEGRITY.lfm2", "pass", "conversion-track.md#A5"),
    ("B3.parity", "RA_transfer", "pass", "shared-rules.md#2C"),
    ("A4.2", "B3", "done", "conversion-track.md#A4.2"),
    ("A4.Qscreen", "B3", "producer", "conversion-track.md#A4.2"),
]


def mutant_check(root, out):
    rows = [("mutant", (c, p, r), c, p, r, s, "dep") for c, p, r, s in MUTANTS]
    g, res = run(root, root / "docs" / "plans", None, extra_rows=rows)
    bad = 0
    for reg, key, src, status, new, ev in res:
        verdict = "REFUSED" if status == "ungrounded" else "ACCEPTED"
        bad += verdict == "ACCEPTED"
        reason = why(g, src, key[0], key[1], key[2], "dep")[0] if verdict == "REFUSED" else " | ".join(map(str, ev))
        print("MUTANT\t%s\t%s\t%s\t%s\t%s" % ("|".join(key), src, verdict, new or "-", reason), file=out)
    print("MUTANTS %d refused of %d" % (len(res) - bad, len(res)), file=out)
    return bad



def robustness(root, out, seed=20):
    """Two families of fabricated rows built from the register itself: every pass edge reversed (where the
    reverse is not itself a row), and every pass edge with its prerequisite replaced by a seeded random node
    of the same kind that is not a prerequisite of that consumer. Reports how many reach each mode."""
    import random
    from collections import Counter
    plans = root / "docs" / "plans"
    deps = read_dicts(plans / "reviewed-dependencies.tsv")
    have = {(r["consumer"], r["prerequisite"]) for r in deps}
    g = Grounder(root, plans)
    rnd = random.Random(seed)
    bykind = {}
    for x in sorted(g.w.N):
        bykind.setdefault(g.w.N[x]["kind"], []).append(x)
    rev, sub = [], []
    for r in deps:
        c, p, rel, src = r["consumer"], r["prerequisite"], r["relation"], r["source"]
        if rel != "pass":
            continue
        if (p, c) not in have:
            rev.append((p, c, rel, src))
        pool = [x for x in bykind[g.w.N[p]["kind"]] if (c, x) not in have and x != c]
        if pool:
            sub.append((c, rnd.choice(pool), rel, src))
    for name, rows in (("reversed", rev), ("substituted", sub)):
        cnt = Counter()
        for c, p, rel, src in rows:
            gr = g.ground_in(src, c, p, rel, "dep")
            how = "cited section" if gr else None
            if not gr:
                s = g.search(c, p, rel, "dep")
                gr = s[1] if s else None
                how = "other section" if gr else None
            mode = (gr[0] if gr[0].startswith("class") else gr[0].split(":")[0]) if gr else "refused"
            cnt[(mode, how)] += 1
        total = len(rows)
        strong = sum(v for (m, h), v in cnt.items() if m not in ("refused", "clause-undirected"))
        weak = sum(v for (m, h), v in cnt.items() if m == "clause-undirected")
        print("ROBUSTNESS\t%s\t%d rows\trefused %d\tdirected or rule %d\tundirected clause only %d"
              % (name, total, cnt[("refused", None)], strong, weak), file=out)
        for k, v in sorted(cnt.items(), key=lambda x: -x[1]):
            print("ROBUSTNESS\t%s\t%s\t%s\t%d" % (name, k[0], k[1], v), file=out)


if __name__ == "__main__":
    main()
