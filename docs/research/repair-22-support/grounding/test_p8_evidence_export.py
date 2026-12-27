"""Tests for P8 evidence export: static/synthetic only, no model."""
import csv
import importlib.util
import pathlib
import sys
import tempfile

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("export", here / "export_grounding_evidence.py")
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)


def must_refuse(call, label):
    try:
        call()
    except ValueError:
        print("PASS", label)
    else:
        raise AssertionError(label)


# Exercise the exact difference in source-evidence modes, independent of status.
for register, status, mode, expected in (
    ("dependencies", "grounded", "clause-undirected", "co_mention_only"),
    ("operands", "grounded", "clause-undirected", "co_mention_only"),
    ("dependencies", "patchable", "clause-undirected", "co_mention_only"),
    ("dependencies", "grounded", "clause", "clause_or_rule_evidence"),
    ("dependencies", "grounded", "depends", "clause_or_rule_evidence"),
    ("dependencies", "grounded", "blocks", "clause_or_rule_evidence"),
    ("dependencies", "grounded", "class:X5_SCORE", "clause_or_rule_evidence"),
    ("dependencies", "grounded", "list:X2_FILE.qwen", "clause_or_rule_evidence"),
    ("dependencies", "grounded", "claim:FR023-a", "clause_or_rule_evidence"),
    ("scopes", "grounded", "names", "scope_reference_only"),
    ("scopes", "grounded", "own step", "scope_reference_only"),
    ("dependencies", "ungrounded", "none", "no_grounding")
):
    assert export.evidence_class(register, status, mode) == expected
    print("PASS mode", register, status, mode)

must_refuse(lambda: export.evidence_class("scopes", "grounded", "clause-undirected"),
            "scope cannot be given dependency co-mention")
must_refuse(lambda: export.evidence_class("dependencies", "grounded", "invented"),
            "unknown mode refuses")
must_refuse(lambda: export.evidence_class("dependencies", "ungrounded", "class:X5_SCORE"),
            "unsupported cannot receive a positive mode")
with tempfile.TemporaryDirectory() as td:
    f = pathlib.Path(td) / "tool.log"
    a = "dependencies\tA|B|pass\tplan.md#1\tgrounded\tplan.md#1\tclause-undirected\tplan.md:1\tA ... B"
    b = "operands\tA|B\tplan.md#1\tgrounded\tplan.md#1\tclause\tplan.md:1\tA needs B"
    keys = {("dependencies", "A|B|pass"): "plan.md#1", ("operands", "A|B"): "plan.md#1"}
    f.write_text(a+"\n"+b+"\n")
    rr = export.classified_rows(f, keys)
    assert [r[6] for r in rr] == ["co_mention_only", "clause_or_rule_evidence"]
    print("PASS complete paired export")
    f.write_text(a+"\n")
    must_refuse(lambda: export.classified_rows(f, keys), "missing row refuses")
    f.write_text(a+"\n"+b+"\n"+a+"\n")
    must_refuse(lambda: export.classified_rows(f, keys), "duplicate row refuses")
    f.write_text(a.replace("plan.md#1", "plan.md#2")+"\n"+b+"\n")
    must_refuse(lambda: export.classified_rows(f, keys), "misanchored row refuses")
    f.write_text(a+"\n"+b.replace("\tgrounded\tplan.md#1", "\tgrounded\tplan.md#2")+"\n")
    must_refuse(lambda: export.classified_rows(f, keys), "misstated grounded source refuses")

# Actual returned evidence, not synthetic substitute. The expected count is read
# from the candidate's actual registers, not the historic 330, which may change.
root, output = map(pathlib.Path, sys.argv[1:3])
keys = export.register_keys(root / "docs/plans")
with output.open(newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
assert {(r["register"], r["row_key"]): r["cited_source"] for r in rows} == keys
assert len(rows) == len(keys)
assert all(r["evidence_class"] == export.evidence_class(r["register"], r["status"], r["tool_mode"])
           for r in rows)
assert all(r["status"] == "grounded" for r in rows)
assert any(r["evidence_class"] == "co_mention_only" for r in rows)
assert any(r["evidence_class"] == "clause_or_rule_evidence" for r in rows)
assert any(r["evidence_class"] == "scope_reference_only" for r in rows)
print("PASS actual complete export and unmodified raw-mode distinction", len(rows))
