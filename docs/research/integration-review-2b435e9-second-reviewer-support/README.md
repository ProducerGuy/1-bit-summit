# Reproduce this independent review

Extract the owner-supplied ZIP for commit 2b435e99ad8289bb1905d1c7dbcbf343e9710828, not a branch. Set REPO to its absolute extracted root and SUPPORT to this support directory. The source archive SHA-256 is d1d3b33a3fe45e63e94470a0c5bf1f120652f8dae0f9a5bbbc3ecc1ad4b36e45.

Run all commands in a scratch environment; no model weights, evaluation, training, credentials or outside downloads are required. The whole-suite scripts use temporary copies of the planning checker. The baseline CLI may regenerate its own static workflow.json; the archived source ZIP is untouched.

```sh
python3 -I -B "$REPO/docs/plans/workflow.py" > baseline.log
cmp baseline.log "$REPO/docs/plans/workflow_check.txt"
python3 -I -B "$SUPPORT/fresh_schedule.py" "$REPO"
python3 -I -B "$SUPPORT/fresh_catalogue.py" "$REPO"
python3 -I -B "$SUPPORT/fresh_whole_suite.py" "$REPO"
python3 -I -B "$SUPPORT/row_register.py" "$REPO" > row_register.tsv
python3 -I -B "$SUPPORT/replay_s4_check.py"
python3 -I -B "$SUPPORT/replay_catalogue_schema.py" "$REPO"
python3 -I -B "$SUPPORT/replay_map_route_case.py" "$REPO"
python3 -I -B "$SUPPORT/replay_race_disposition.py" "$REPO"
python3 -I -B "$SUPPORT/replay/first_reviewer_fresh_attacks_v9.py" "$REPO"
python3 -I -B "$SUPPORT/replay/recipe_cases_v9.py" "$REPO"
python3 -I -B "$SUPPORT/replay/fuzz_schedules_v9.py" "$REPO" 7 1000
python3 -I -B "$SUPPORT/replay/fuzz_schedules_v9.py" "$REPO" 23 1000
python3 -I -B "$SUPPORT/replay/whole_suite_mutants_v9.py" "$REPO"
```

The last command runs the independently repeated original cumulative mutant corpus; see replay_status.md for exact observations. `whole_suite_completion.py` and `schema_replay_only.py`, if included, are the split-run orchestration derived from that original script. The original single-command replay above is the portable version. The unchanged previous `replay_fresh_e463.py` is supplied together with its actual partial log, but the old `frozen` argument and bare unavailability fixture no longer exist as legal inputs. The newly adapted `recipe_cases_v9.py` tests their intended semantics.

`expected_cases.tsv` is the acceptance/rejection register for the newly found defects. `row_register.tsv` contains the 149 reviewed declaration entries. The log files report what happened, not what should happen; a deliberately broken graph passing the checker is an audit finding, not success. The review has not edited the project source or certified the production gate.


## Erratum (consensus 20): package_replay_status.py

`package_replay_status.py`, which wrote `replay_status.md`, is not listed here. It reads the three replay logs from `audit_2b435e9/` and copies them into `deliver_2b435e9/support/`, folders relative to the working directory that belonged to the reviewer's workspace and are not filed, so run from this folder it stops at its first file read. Rebuilt in a scratch directory (the three filed logs in `audit_2b435e9/`, a copy of this folder as `deliver_2b435e9/support/`), it regenerates `replay_status.md` byte for byte: 28 of 28 cases, 0 bad, none missing. The usage lines of `whole_suite_completion.py` and `schema_replay_only.py` name `whole_suite_mutants_v9.py` instead of themselves.
