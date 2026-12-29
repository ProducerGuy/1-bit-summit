"""N21-03 (consensus 23): every script a closure-ledger test cell names is either
run by the current replay driver or marked historical in that cell.

Usage: python3 -I -B docs/research/consensus-23-replay/ledger_tests_witness.py REPO
Static. A script counts as marked historical when, at one of its mentions in the
cell, the parenthesis that follows it (or else the text up to the next semicolon) says "historical", "exits 1 on the current
tree" or "witness of the defect". A script counts as current when the Repair 28
driver (replay_frozen_c28.py) names it, directly, through the parallel copy that
runs it, or through expected_cases.py, which requires its known historical cases
and only those to fail. The witness also plants two faults in memory (a historical mark removed,
an unknown script added) and requires both to be refused.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
ledger = (root / "docs/plans/closure-ledger.md").read_text(encoding="utf-8")
driver = (root / "docs/research/consensus-23-replay/replay_frozen_c28.py").read_text(encoding="utf-8")
# Scripts run through a copy whose name differs from the script the ledger names.
ALIASES = {"whole_suite_mutants_v13.py": "v13-parallel.py",
           "whole_suite_mutants_repair19.py": "r19-parallel.py",
           "integration_attacks.py": "expected_cases.py',root,'integration_attacks'",
           "plan_text_attacks.py": "expected_cases.py',root,'plan_text_attacks'"}
MARKS = ("historical", "exits 1 on the current tree", "witness of the defect")
PATH = re.compile(r"`?(\.\./research/[^\s`;,()]+\.py)`?")


def judge(text):
    """Return (named, problems) for one ledger text."""
    named, problems = 0, []
    for line in text.split("\n"):
        m = re.match(r"^\| ([A-Z0-9-]+) \|", line)
        if not m:
            continue
        cell = line.split(" | ")[-1]
        marked, seen = set(), []
        for hit in PATH.finditer(cell):
            named += 1
            rel = hit.group(1)
            seen.append(rel)
            rest = cell[hit.end():]
            if rest.startswith(" ("):
                tail = rest[:rest.find(")") + 1]
            else:
                tail = rest.split(";", 1)[0]
            if any(mark in tail for mark in MARKS):
                marked.add(rel)
        for rel in dict.fromkeys(seen):
            name = rel.rsplit("/", 1)[1]
            if not (root / "docs/plans" / rel).resolve().is_file():
                problems.append((m.group(1), rel, "missing"))
            elif rel in marked or name in driver or ALIASES.get(name, "\0") in driver:
                continue
            else:
                problems.append((m.group(1), rel, "neither run by the driver nor marked historical"))
    return named, problems


named, problems = judge(ledger)
for p in problems:
    print("BAD", *p)
print("ledger-named script references:", named, "problems:", len(problems))
mark = "(historical: exits 1 since the register schema moved past 1"
assert ledger.count(mark) == 1, "the S-36 mark this witness plants against has moved"
planted = {"historical mark removed": ledger.replace(mark, "("),
           "unknown script added": ledger.replace("| `../research/consensus-23-replay/fr330_consensus23_pins.py` |",
                                                  "| `../research/consensus-23-replay/fr330_consensus23_pins.py`; "
                                                  "`../research/repair-19-support/citation_attacks.py` |", 1)}
bad_plants = 0
for label, text in planted.items():
    refused = len(judge(text)[1]) > len(problems)
    bad_plants += not refused
    print("OK " if refused else "BAD", "planted:", label)
sys.exit(1 if problems or bad_plants else 0)
