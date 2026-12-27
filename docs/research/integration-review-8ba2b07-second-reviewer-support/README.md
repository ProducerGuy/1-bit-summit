# Reproduction

Review input: exact archive 1-bit-summit-8ba2b07.zip supplied by owner, SHA-256 e60c22d8491ef705b8ca40ebf0828efb14410525ddf6a893e3d4d7f180bfb458. Extract into a scratch directory; use the root containing docs/plans/workflow.py as REPO. Do not use moving main. Python scripts use only static and synthetic planning checks. None loads or evaluates a model.

Run from this support directory:

```sh
python3 fresh_direct.py "$REPO"
python3 evidence_extra.py "$REPO"
python3 history_policy.py "$REPO"
python3 fresh_catalogue.py "$REPO"
python3 row_register.py "$REPO" > row_register.tsv
python3 schema_replay.py "$REPO"
python3 fresh_whole_suite.py "$REPO"
```

Baseline: run `python3 "$REPO/docs/plans/workflow.py" > workflow.log`, then `cmp workflow.log "$REPO/docs/plans/workflow_check.txt"`. The checker can write workflow.json; work on a disposable extract, not the archive. Mutated checkers run isolated temporary copies of the six plan files used by the CLI. W5/W6 use amended subject rows and regenerated crosswalk, W7 intentionally amends both key tables and regenerates the crosswalk, W8/W9 are schema defects. W10 is a direct catalogue check with both composite tables amended. The report separates a coordinated wrong amendment from a defect in the actual reviewed row. A direct check alone does not establish that the whole CLI accepts a mutant.

Replays included from the exact commit:
```sh
python3 reviewer_cases_v10.py "$REPO"
python3 first_reviewer_fresh_attacks_v10.py "$REPO"
python3 recipe_cases_v10.py "$REPO"
python3 fuzz_schedules_v10.py "$REPO" 7 1000
python3 fuzz_schedules_v10.py "$REPO" 23 1000
python3 whole_suite_mutants_v10_parallel.py "$REPO"
```

The last script changes only concurrency (8 workers vs 2); the previous all-mutant batch was interrupted before returning a completed result in this review. The script is supplied for reproducibility, not claimed as a completed run. Prior W4/W4b/J19/J19b/J20 schema cases were rerun to completion using schema_replay.py, plus W8/W9 on the new whole-suite script. The original replay cases, direct attacks, recipe cases and both fuzz runs completed. See report for exact final whole-suite completion.

The log files are actual output, not expected-output templates. W5-W7 test the entire unmodified built-in suite on each disposable mutated copy, including its other cases. A clean CLI result on a deliberately wrong declaration is a counterexample, while a static failure is the intended outcome. Reported failures of original current code are direct witnesses; no real model execution or production gate authorization is implied. If a subsequent repair refuses a formerly accepted fixture or fixes its dates/identity, compare the outcome with the specific expectation in Review_8ba2b07.md, not simply whether the old witness script exits.


## Erratum (consensus 20): interrupted_replay.txt

`interrupted_replay.txt` calls the interrupted replay "32+5". The replay is `whole_suite_mutants_v10_parallel.py` (its output is the zero-length `whole_suite_mutants_v10.log`), whose `mutants` table has 33 entries and `schema_cases` 5: 33+5.
