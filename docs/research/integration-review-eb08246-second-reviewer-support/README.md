# Reproduce the review of eb08246

Use the supplied archive whose ZIP comment is eb0824664ed54af7dde431addbac2398cadd9d7a. All scripts use only Python's standard library and the repository's static checker. No model is loaded or evaluated. No script modifies the supplied archive or its extracted files other than normal Python bytecode caching; full-suite mutations use temporary copies.

From this support directory, set REPO to the extracted commit's absolute path and PREV to the separately supplied predecessor 2f69277 if comparing catalogue row changes.

```sh
python3 "$REPO/docs/plans/workflow.py" > baseline_rerun.txt
cmp baseline_rerun.txt "$REPO/docs/plans/workflow_check.txt"
python3 fresh_eb.py "$REPO"
python3 check_local_fix.py "$REPO"
python3 full_mutants_eb.py "$REPO" rerun_mutants
python3 full_init_mutants_eb.py "$REPO" rerun_mutants
python3 catalogue_rows.py "$REPO" "$PREV" rerun_tables
python3 shipped_replay/first_reviewer_fresh_attacks_v7.py "$REPO"
python3 shipped_replay/whole_suite_mutants_v7.py "$REPO"
mkdir -p rerun_replay
python3 shipped_replay/fsm_v6_p7.py "$REPO" rerun_replay
python3 shipped_replay/ffs_v6_p7.py "$REPO" rerun_replay
```

Expected new results: E01, E02, E30 and E31 succeed erroneously on the shipped checker (300/300). The local proposed exact-initializer relation rejects both wrong direct initializers plus missing and extra initializers. Regexes or mechanical row comparison do not certify full semantic reading. Full-read limits are in the report.
