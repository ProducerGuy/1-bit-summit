"""FR-330, N23-03 and N24-01 (consensus 23): the four consensus 23 errata are
mandatory corrections of named ledger entries, pinned to their exact corrected
records and places. Adapted from ../consensus-22-replay/fr330_consensus22_pins.py.

Usage: python3 -I -B docs/research/consensus-23-replay/fr330_consensus23_pins.py REPO
The index as it stands passes. For each erratum: dropping its ledger binding,
binding it to another ledger entry, moving a reviewed place, adding a corrected
record or removing the erratum's reviewed corrections is refused. Static only;
nothing is written.
"""
import copy, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "docs" / "plans"))
import research_citations as rc

reg, amd = rc.load(root / rc.INDEX), rc.load(root / rc.AMENDMENTS)
counts = rc.validate(root, reg, amd)
print("control: the index as it stands passes", counts)
assert len(rc.REQUIRED_CONSENSUS23) == 4, len(rc.REQUIRED_CONSENSUS23)
REFUSED = {"FR330_LEDGER_CORRECTION_MISSING", "FR330_LEDGER_CORRECTION_SCOPE",
           "FR330_ERRATUM_UNREVIEWED", "FR330_DISPOSITION_CONTEXT", "FR330_LEDGER_REUSE_MISSING"}
bad = 0
for (record, marker), (ledger_id, scope) in sorted(rc.REQUIRED_CONSENSUS23.items()):
    label = "%s %s" % (Path(record).name, marker.split("): ", 1)[1])
    for case in ("binding dropped", "bound to another entry", "place moved", "record added", "corrections removed"):
        a = copy.deepcopy(amd)
        target = [e for e in a["amendments"] if e["research"] == record and e["text"].startswith(marker)]
        assert len(target) == 1, (record, marker)
        e = target[0]
        mine = [b for b in a["ledger_bindings"] if b["research"] == record and b["erratum_sha256"] == e["sha256"]]
        assert [b["id"] for b in mine] == [ledger_id], (label, [b["id"] for b in mine])
        if case == "binding dropped":
            a["ledger_bindings"] = [b for b in a["ledger_bindings"] if b not in mine]
        elif case == "bound to another entry":
            mine[0]["id"] = "S-33" if ledger_id != "S-33" else "N22-01"
        elif case == "place moved":
            e["corrects"][0]["place"] = "line 1"
        elif case == "record added":
            e["corrects"].append({"record": "docs/research/consensus-1.md", "place": "line 1", "statement": "added"})
        else:
            e["corrects"] = []
        try:
            rc.validate(root, reg, a)
            got = "ACCEPTED"
        except rc.FR330Error as err:
            got = err.code
        ok = got in REFUSED
        bad += not ok
        print("%s  %s [%s]: %s -> %s" % ("OK " if ok else "BAD", label, ledger_id, case, got))
print("CASES BAD: %d" % bad)
sys.exit(1 if bad else 0)
