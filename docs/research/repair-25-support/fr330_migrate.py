"""Migrate the exact reviewed Repair 24 dispositions without approving changes.

Use: python3 -I -B fr330_migrate.py REPAIR24 REPAIR25 OUTPUT_DIR
The immutable baseline is validated using its own validator. Only its original
reviewed keys and exact recorded context receive the new scope digest. A later
candidate generation from this migrated baseline marks changed pairs PENDING.
Never writes either checkout. No model, no network.
"""
import importlib.util
import json
from pathlib import Path
import sys

def module(name, root):
    spec = importlib.util.spec_from_file_location(name, root / "docs/plans/research_citations.py")
    rc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rc)
    return rc

oldroot, newroot, output = (Path(s).resolve() for s in sys.argv[1:4])
assert oldroot != newroot and oldroot not in output.parents and newroot not in output.parents
old = module("repair24_citations", oldroot)
new = module("repair25_citations", newroot)
r, a = (old.load(oldroot / path) for path in (old.INDEX, old.AMENDMENTS))
assert old.digest((oldroot / old.INDEX).read_bytes()) == "d4f4b3038b6578199daa1f4217875360681ab4aac3a55f13e8311c8888322881"
assert old.digest((oldroot / old.AMENDMENTS).read_bytes()) == "e7a17843b7472c5a12e799e59bb637978439198ed5ca4c77f3a64e56872d4758"
print("Original reviewed baseline:", old.validate(oldroot, r, a))
pairs = new.expected_pairs(r["citations"], a["amendments"])
seen = set()
for row in r["disposition"]:
    key = (row["file"], row["citation_sha256"], row["occurrence"], row["research"], row["erratum_sha256"])
    assert key not in seen and key in pairs
    exp = pairs[key]
    assert (row["line"], row["erratum_line"], row["via"]) == (exp["line"], exp["erratum_line"], exp["via"])
    row["review_scope_sha256"] = exp["review_scope_sha256"]
    seen.add(key)
assert seen == set(pairs)
r["schema"] = a["schema"] = new.SCHEMA
output.mkdir(parents=True, exist_ok=True)
for filename, table in (("register.json", r), ("amendments.json", a)):
    with (output / filename).open("x", encoding="utf-8") as f:
        json.dump(table, f, indent=2, ensure_ascii=False)
        f.write("\n")
print("Migrated", len(seen), "existing reviewed dispositions, no outcome/note/quote changed")
