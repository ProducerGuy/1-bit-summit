# Reproduce the bfb09c9 audit

Use Python 3 and the supplied unchanged repository at bfb09c9. No model is loaded, trained or evaluated. All commands below are run from the directory containing this reproduction guide, which is the support folder in the delivered archive. Replace REPO with the absolute path to the extracted repository directory, not the ZIP itself.

```sh
REPO=/absolute/path/to/1-bit-summit-bfb09c9
mkdir -p reproduced
python3 "$REPO/docs/plans/workflow.py" > reproduced/baseline.txt
cmp reproduced/baseline.txt "$REPO/docs/plans/workflow_check.txt"
python3 prior_0d7387d/arithmetic.py "$REPO" > reproduced/old_arithmetic.txt
cmp reproduced/old_arithmetic.txt old_arithmetic.txt
python3 old_audit_port.py "$REPO" > reproduced/old_audit_port.txt
python3 catalogue_port.py "$REPO" reproduced
python3 prior_0d7387d/full_suite_mutations.py "$REPO" reproduced > reproduced/old_full_suite_mutations.txt
python3 fresh_attacks.py "$REPO" > reproduced/fresh_attacks.txt
python3 supplemental.py "$REPO" > reproduced/supplemental.txt
python3 fresh_full_suite.py "$REPO" reproduced > reproduced/fresh_full_suite.txt
```

The unported audit and catalogue in prior_0d7387d/ are retained to show the exact old scripts. Their original API calls return errors on the new repository; see old_audit.txt, old_catalogue.txt and old_replay_status.txt. Use their ported versions for the complete tests. The old full-suite wrapper returns its own exit status 0 even though each intentionally broken checker exits 1.

Expected: baseline 190/190, seven old full-suite mutants nonzero, X03/X05/X14 full suites 190/190 (defects), X01 189/190. All mutants run against isolated copies or in-memory graph structures, not the supplied repository. Catalogue results compare the regenerated tables, not prove semantic correctness. Some Python set-print order and absolute traceback paths can differ across machines; compare findings, counts and exit codes, not unordered text repr. No script is an implementation of the proposed production gate. The main Markdown report has all requested ledger decisions and exact replacement contracts.
