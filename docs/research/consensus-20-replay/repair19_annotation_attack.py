"""The readers' fabricated-edge attack (p45, p46) on Repair 19's own FR-319 grounding: annotation() of
docs/research/repair-19-support/source_register_semantic_review.py, run unchanged on the register state of the
filed Repair 19 snapshot (02d1fb8). Each fabricated dependency row (an edge that is in neither the register nor the
plan text) is given to annotation() with its cited source, and the label it returns is printed. Repair 19 treated
every label other than "unsupported" as a reviewed grounding; the attack counts how many fabricated rows get one.

The snapshot's plans folder is not part of the working tree; extract it from the repository's history into a
folder outside the checkout, for example `git archive 02d1fb8 docs/plans | tar -x -C DIR`, and give DIR (or
DIR/docs/plans). Before anything runs, every file of that folder is checked byte for byte against the SHA-256 the
snapshot itself recorded for it in docs/research/repair-19-support/coverage.tsv, and the two filed review scripts
(source_register_semantic_review.py and the source_register_coverage.py it imports) against theirs; any mismatch
stops the run. The scripts and the plans folder are copied into a temporary tree laid out as the repository (the
scripts find workflow.py and the registers two folders above their own), which is removed at the end; nothing is
written into the repository or into DIR.

Controls: three registered rows of the same snapshot are annotated too (each must get a label other than
"unsupported"), and one fabricated row whose cited source matches no step or shared group must be "unsupported",
so the labels are shown to come from the source heading and not from a default.

Usage: python3 -I -B repair19_annotation_attack.py REPO DIR
Prints one line per row (consumer, relation, prerequisite, cited source, label, clause), then the count of
fabricated rows labelled reviewed. Exits 1 if the inputs do not match their recorded hashes or a control fails;
the count itself is the finding, not a pass condition."""
import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(sys.argv[1]).resolve()
base = Path(sys.argv[2]).resolve()
BASE = base / "docs" / "plans" if (base / "docs" / "plans").is_dir() else base
SUPPORT = REPO / "docs" / "research" / "repair-19-support"
SCRIPTS = ("source_register_semantic_review.py", "source_register_coverage.py")

FABRICATED = [   # (reader, consumer, prerequisite, relation, cited source)
    ("p45", "A4.startgen.weight", "B13freeze", "pass", "conversion-track.md#A4.4"),
    ("p45", "A4.startgen", "B8.all", "pass", "conversion-track.md#A4.4"),
    ("p45", "A1.1", "ADMIT_VAUDIT.1", "pass", "conversion-track.md#A1.1"),
    ("p45", "B11.qwen", "A4.5score", "pass", "map-track.md#B11"),
    ("p45", "A5.lfm2.conv", "R_SCORE.qwen", "done", "conversion-track.md#A5"),
    ("p45", "A4.4", "H_CONFIRM.qwen", "pass", "shared-rules.md#3"),
    ("p46", "MAP-CLOSED", "T3", "pass", "map-track.md#B9"),
    ("p46", "CHILD.qwen.struct", "T6_REG", "pass", "map-track.md#B11"),
    ("p46", "T8", "MAP-WIRING", "pass", "conversion-track.md#2A"),
    ("p46", "F2", "MAP-CLOSED", "pass", "conversion-track.md#A1.6"),
    ("p46", "A4.5train", "X4_READY", "pass", "conversion-track.md#A4.5"),
    ("p46", "TDATA.race.raw", "MAP-CLOSED", "pass", "shared-rules.md#3"),
    ("p46", "CLAIM_CAND.qwen", "B8.all", "pass", "shared-rules.md#3"),
    ("p46", "A1.1", "B9", "pass", "shared-rules.md#D8"),
    ("p46", "T3", "F1p", "done", "conversion-track.md#A4.4"),
]
NEGATIVE = ("control", "MAP-CLOSED", "T3", "pass", "inventory.md#1A")   # no step or shared group has this source
REGISTERED = 3   # the first rows of the snapshot's reviewed-dependencies.tsv, annotated as positive controls

DRIVER = r'''
import json, runpy, sys
sys.path.insert(0, sys.argv[1])
m = runpy.run_path(sys.argv[1] + "/source_register_semantic_review.py", run_name="attack")
out = []
for c, t, q, s in json.loads(sys.argv[2]):
    out.append(list(m["annotation"](dict(consumer=c, prerequisite=t, relation=q, source=s))))
print(json.dumps(out))
'''


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


pins = {r["path"]: r["sha256"] for r in csv.DictReader(open(SUPPORT / "coverage.tsv", newline="", encoding="utf-8"),
                                                        delimiter="\t")}
bad = []
plans = sorted(p for p in BASE.iterdir() if p.is_file() and p.name != "__pycache__")
for p in plans:
    want = pins.get("docs/plans/" + p.name)
    if want != sha(p):
        bad.append("docs/plans/" + p.name)
recorded = sorted(k[len("docs/plans/"):] for k in pins if k.startswith("docs/plans/") and "/" not in k[len("docs/plans/"):])
missing = sorted(set(recorded) - {p.name for p in plans})
for name in SCRIPTS:
    if pins.get("docs/research/repair-19-support/" + name) != sha(SUPPORT / name):
        bad.append("docs/research/repair-19-support/" + name)
print("inputs: %d files of the snapshot's docs/plans and the 2 review scripts checked against "
      "repair-19-support/coverage.tsv; mismatched %s; recorded but absent %s" % (len(plans), bad or "none", missing or "none"))
if bad or missing:
    print("STOPPED: the given folder is not the plans folder of the filed Repair 19 snapshot")
    sys.exit(1)

reg = list(csv.DictReader(open(BASE / "reviewed-dependencies.tsv", newline="", encoding="utf-8"), delimiter="\t"))
real = {(r["consumer"], r["prerequisite"], r["relation"]) for r in reg}
clash = [f for f in FABRICATED + [NEGATIVE] if f[1:4] in real]
print("fabricated rows absent from the snapshot's register: %d of %d" % (len(FABRICATED) + 1 - len(clash),
                                                                          len(FABRICATED) + 1))
controls = [("registered", r["consumer"], r["prerequisite"], r["relation"], r["source"]) for r in reg[:REGISTERED]]
rows = FABRICATED + [NEGATIVE] + controls

tmp = Path(tempfile.mkdtemp())
try:
    shutil.copytree(BASE, tmp / "docs" / "plans", ignore=shutil.ignore_patterns("__pycache__"))
    sup = tmp / "docs" / "research" / "repair-19-support"
    sup.mkdir(parents=True)
    for name in SCRIPTS:
        shutil.copy2(SUPPORT / name, sup / name)
    run = subprocess.run([sys.executable, "-I", "-B", "-c", DRIVER, str(sup), json.dumps([r[1:] for r in rows])],
                         capture_output=True, text=True)
    if run.returncode != 0:
        print("STOPPED: annotation() did not run:", run.stderr.replace(str(tmp), "<tmp>").strip()[-400:])
        sys.exit(1)
    labels = json.loads(run.stdout.strip().splitlines()[-1])
finally:
    shutil.rmtree(tmp, ignore_errors=True)

for r, (status, clause, rule) in zip(rows, labels):
    print("%-10s %s %s %s [%s] -> %s | %s" % (r[0], r[1], r[2], r[3], r[4], status, clause))
fab = labels[:len(FABRICATED)]
by_reader = {}
for r, lab in zip(FABRICATED, fab):
    by_reader.setdefault(r[0], [0, 0])
    by_reader[r[0]][1] += 1
    by_reader[r[0]][0] += lab[0] != "unsupported"
labelled = sum(v[0] for v in by_reader.values())
print("FABRICATED ROWS LABELLED REVIEWED: %d of %d (%s)" % (
    labelled, len(FABRICATED), ", ".join("%s %d of %d" % (k, v[0], v[1]) for k, v in sorted(by_reader.items()))))
print("labels:", dict(sorted({s: sum(l[0] == s for l in fab) for s in {l[0] for l in fab}}.items())))
neg_ok = labels[len(FABRICATED)][0] == "unsupported"
pos_ok = all(l[0] != "unsupported" for l in labels[len(FABRICATED) + 1:])
print("controls: the fabricated row under a source no group names is %s; the %d registered rows are %s"
      % (labels[len(FABRICATED)][0], REGISTERED, [l[0] for l in labels[len(FABRICATED) + 1:]]))
ok = not clash and neg_ok and pos_ok
print("CONTROLS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
