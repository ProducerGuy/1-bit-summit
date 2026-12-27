"""P8 review evidence export; consumes the existing tool's result, not a new grounding oracle.

Usage: python3 -I -B export_grounding_evidence.py ROOT OUTPUT.tsv
The existing ground_register.py is run on ROOT. Every reported row is reconciled
against the current register identity and cited source. Evidence labels are
derived solely from the returned mode, never assigned to individual rows.
Non-grounded rows remain in the export and cause a nonzero exit.
No model, no repository mutation, no claim of human semantic review.
"""
import argparse
import csv
from collections import Counter
from pathlib import Path
import subprocess
import sys
import tempfile

HEADER = ("register", "row_key", "cited_source", "status", "reported_source",
          "tool_mode", "evidence_class", "evidence_line", "evidence_excerpt")


def evidence_class(register, status, mode):
    """Evidence strength class, deliberately independent of acceptance status."""
    if status not in {"grounded", "patchable", "ungrounded"}:
        raise ValueError("unregistered grounding status: " + status)
    if status == "ungrounded":
        if mode != "none":
            raise ValueError("an unsupported row cannot carry positive evidence")
        return "no_grounding"
    if register == "scopes":
        if mode not in {"names", "own step"}:
            raise ValueError("a scope row has a non-scope evidence mode: " + mode)
        return "scope_reference_only"
    if register not in {"dependencies", "operands"}:
        raise ValueError("unregistered register: " + register)
    if mode == "clause-undirected":
        return "co_mention_only"
    if mode in {"clause", "depends", "blocks"} or (
        mode.partition(":")[0] in {"class", "list", "claim"} and
        bool(mode.partition(":")[2])
    ):
        return "clause_or_rule_evidence"
    raise ValueError("unregistered grounding mode: " + mode)


def register_keys(plans):
    keys = {}
    for register, fields in (
        ("dependencies", ("consumer", "prerequisite", "relation")),
        ("operands", ("consumer", "operand")), ("scopes", ("node",))
    ):
        with (plans / ("reviewed-" + register + ".tsv")).open(newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                key = (register, "|".join(row[x] for x in fields))
                if key in keys:
                    raise ValueError("duplicate reviewed row identity: " + str(key))
                keys[key] = row["source"]
    return keys


def classified_rows(log_path, keys):
    result, seen = [], set()
    for line in log_path.read_text().splitlines():
        row = line.split("\t")
        if len(row) != 8:
            raise ValueError("unexpected grounding-tool row shape")
        register, key, cited, status, reported, mode, loc, excerpt = row
        identity = register, key
        if identity in seen or keys.get(identity) != cited:
            raise ValueError("duplicate, unknown or misanchored tool row: " + str(identity))
        seen.add(identity)
        if status == "grounded" and reported != cited:
            raise ValueError("grounded row does not report its cited source: " + str(identity))
        if status == "patchable" and (reported in {"-", cited, ""}):
            raise ValueError("patchable row lacks a different proposed source: " + str(identity))
        if status == "ungrounded" and reported != "-":
            raise ValueError("unsupported row claims a reported source: " + str(identity))
        result.append((register, key, cited, status, reported, mode,
                       evidence_class(register, status, mode), loc, excerpt))
    if seen != set(keys):
        raise ValueError("grounding output is incomplete: %d missing rows" % len(set(keys)-seen))
    return result


def export(root, output):
    root = root.resolve()
    tool = root / "docs/research/consensus-20-replay/ground_register.py"
    keys = register_keys(root / "docs/plans")
    with tempfile.TemporaryDirectory() as temp:
        raw = Path(temp) / "grounding.log"
        subprocess.run([sys.executable, "-I", "-B", str(tool), str(root),
                        "--out", str(raw)], check=True, capture_output=True)
        result = classified_rows(raw, keys)
    with output.open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(result)
    for (status, cls), count in sorted(Counter((r[3], r[6]) for r in result).items()):
        print(status, cls, count)
    print("TOTAL", len(result))
    return 0 if all(r[3] == "grounded" for r in result) else 2


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("root", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    sys.exit(export(a.root, a.output))
