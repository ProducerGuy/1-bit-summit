# Reproduce this review

Use the original 0d7387d archive, not a later commit. The archive SHA-256 and full commit are in the review. No model files or model code need be executed.

From a directory containing the extracted repository and this review package, set R and S to their absolute paths (S is the support directory of this package).

    python3 "$R/docs/plans/workflow.py" > /tmp/0d7387d-baseline.txt
    cmp /tmp/0d7387d-baseline.txt "$S/baseline.txt"
    python3 "$S/audit.py" "$R" > /tmp/0d7387d-audit.txt
    diff -u "$S/audit.txt" /tmp/0d7387d-audit.txt
    python3 "$S/arithmetic.py" "$R" > /tmp/0d7387d-arithmetic.txt
    diff -u "$S/arithmetic.txt" /tmp/0d7387d-arithmetic.txt
    mkdir -p /tmp/0d7387d-reproduced
    python3 "$S/catalogue.py" "$R" /tmp/0d7387d-reproduced
    python3 "$S/full_suite_mutations.py" "$R" /tmp/0d7387d-reproduced > /tmp/0d7387d-full-suite-summary.txt
    diff -u "$S/full_suite_summary.txt" /tmp/0d7387d-full-suite-summary.txt

The mutation script imports the plan checker; it never invokes a model. The full suite script mutates temporary copies and removes them on exit. In case of differences, record interpreter version and exact source hashes first; do not reinterpret a failed check as a pass. All original logs are retained. The baseline checker regenerates workflow.json in its own directory. The generated ledger is a review aid, not independently validated policy. The three changed-passage text files are retained for reading context. 
