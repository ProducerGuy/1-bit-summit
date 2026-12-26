#!/usr/bin/env python3
"""Independent warm-cache type-alias regression; static and synthetic only."""
import hashlib
from pathlib import Path
import runpy
import sys
from types import MappingProxyType

plans = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "plans"
w = runpy.run_path(str(plans / "workflow.py"))["simulate"].__globals__
print("workflow SHA256", hashlib.sha256((plans / "workflow.py").read_bytes()).hexdigest())
w["simulate"]()
identity = w["graph_identity"](w["N"], w["CT"])
bad = 0
for table, transform in (("START_KINDS", frozenset), ("START_PRODUCERS", MappingProxyType)):
    old = w[table]
    try:
        w[table] = transform(old)
        errors = w["schema"](w["N"], w["DECL"], w["CT"])
        same = w["graph_identity"](w["N"], w["CT"]) == identity
        try:
            w["simulate"]()
            accepted = True
            outcome = "accepted"
        except ValueError as exc:
            accepted = False
            outcome = str(exc)
        ok = bool(errors) and not same and not accepted
        bad += not ok
        print("PASS" if ok else "FAIL", table, "same identity", same, "schema", errors[:1], "cached simulation", outcome)
    finally:
        w[table] = old
    assert w["graph_identity"](w["N"], w["CT"]) == identity
    assert w["simulate"]()
print("Failures:", bad)
sys.exit(bool(bad))
