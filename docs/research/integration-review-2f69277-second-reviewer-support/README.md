# Reproduce the 2f69277 audit

Extract the unchanged 1-bit-summit-2f69277.zip. Set REPO to that exact extracted directory, OUT to an empty output directory, and execute from this support directory. All commands operate on Python declarations, synthetic fixtures, or existing JSON numbers; no model is run. Whole-suite scripts write temporary copies of the checker, contract, catalogue and crosswalk and regenerate only the mutable snapshot. Original sources remain unchanged.

```sh
mkdir -p "$OUT/replay"
python3 "$REPO/docs/plans/workflow.py" > "$OUT/baseline.txt"
cmp "$OUT/baseline.txt" "$REPO/docs/plans/workflow_check.txt"
python3 ported_replay/old_audit_port_v6.py "$REPO" > "$OUT/old_audit_port_v6.txt"
python3 ported_replay/first_reviewer_fresh_attacks.py "$REPO/docs/plans/workflow.py" > "$OUT/first_reviewer_fresh_attacks.txt"
python3 ported_replay/fsm_v6.py "$REPO" "$OUT/replay" > "$OUT/fsm_v6.txt"
python3 ported_replay/ffs_v6.py "$REPO" "$OUT/replay" > "$OUT/ffs_v6.txt"
python3 ported_replay/arithmetic.py "$REPO" > "$OUT/arithmetic.txt"
python3 fresh_attacks.py "$REPO" > "$OUT/fresh_attacks.txt"
python3 catalogue_audit.py "$REPO" > "$OUT/catalogue_audit.txt"
python3 fresh_full_suite.py "$REPO" "$OUT" > "$OUT/fresh_full_suite.txt"
python3 variant_wait.py "$REPO" > "$OUT/variant_wait.txt"
python3 variant_wait_full.py "$REPO" "$OUT" > "$OUT/variant_wait_full.txt"
```

Set ordering and temporary directory paths in traceback output may vary. Baseline stdout comparison is byte-for-byte. A whole-suite mutant exit code 1 with named failed checks is distinct from an uncaught exception. C01–04 evaluate the exact crosswalk parsing predicate, not the entire checker. The shipped tests are not altered. None of the scripts writes to the source graph on disk.
