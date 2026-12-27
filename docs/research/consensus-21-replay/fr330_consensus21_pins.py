"""N20-05 (consensus 21): the two consensus 21 errata are mandatory, place-pinned corrections.

Usage: python3 -I -B docs/research/consensus-21-replay/fr330_consensus21_pins.py REPO
For each erratum: the index as it stands passes; dropping its ledger binding is refused
(FR330_LEDGER_CORRECTION_MISSING); moving its reviewed place is refused
(FR330_LEDGER_CORRECTION_SCOPE). Static only; nothing is written.
"""
import copy, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "docs" / "plans"))
import research_citations as rc

reg, amd = rc.load(root / rc.INDEX), rc.load(root / rc.AMENDMENTS)
bad = 0
counts = rc.validate(root, reg, amd)
print("control: the index as it stands passes")
for record, marker in sorted(rc.REQUIRED_CONSENSUS21):
    name = Path(record).name
    for case, want in (("binding dropped", "FR330_LEDGER_CORRECTION_MISSING"), ("place moved", "FR330_LEDGER_CORRECTION_SCOPE")):
        a = copy.deepcopy(amd)
        target = [e for e in a["amendments"] if e["research"] == record and e["text"].startswith(marker)]
        assert len(target) == 1, (record, marker)
        if case == "binding dropped":
            a["ledger_bindings"] = [b for b in a["ledger_bindings"] if not (b["research"] == record and b["erratum_sha256"] == target[0]["sha256"])]
        else:
            target[0]["corrects"][0]["place"] = "line 1"
        try:
            rc.validate(root, reg, a)
            got = "ACCEPTED"
        except rc.FR330Error as e:
            got = e.code
        ok = got == want
        bad += not ok
        print("%s  %s: %s -> %s" % ("OK " if ok else "BAD", name, case, got))
print("CASES BAD: %d" % bad)
sys.exit(1 if bad else 0)
