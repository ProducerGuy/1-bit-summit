# Replay scripts for consensus 15

Static and synthetic only; no model is loaded. Run each with the repository path as its argument, from any directory.

- `reviewer_cases_v10.py REPO`: every case of the second reviewer's 2b435e9 register (`../integration-review-2b435e9-second-reviewer-support/expected_cases.tsv`), translated to this round's fixtures: an earlier version is a schedule the simulator issued, and an earlier award is named by its version (v1, v2, ...). Prints "ok" or "BAD" per case and the number bad, which must be 0.
- `first_reviewer_fresh_attacks_v10.py REPO`: the attacks of `../consensus-14-replay/first_reviewer_fresh_attacks_v9.py`, ported to the version-named awards, and this round's H34 to H50 on the history and its validation, the single route resolution, terminal evidence, the stage cut, the key bindings and the composites. Prints the number of misses, which must be 0.
- `whole_suite_mutants_v10.py REPO`: each mutant inserted into a temporary copy of the checker with the snapshot regenerated: the earlier mutants, the second reviewer's W1 to W3, and W3b and H30 to H33. The unchanged built-in suite must fail with a summary line and no crash. Then J19, J19b, J20, W4 and W4b, malformed declarations, must stop the command line with a named Static failure (W4 and W4b naming their table and row), exit status 1 and no `workflow.json` written. Prints the number bad, which must be 0.
- `recipe_cases_v10.py REPO`: the second reviewer's e4632b6 schedule cases J01 to J27 in this round's fixture forms.
- `fuzz_schedules_v10.py REPO SEED COUNT`: seeded random fixtures, earlier versions and awards included; prints the refusal reasons and the numbers accepted, refused and crashed (0), and any broken invariant (an inherited certificate reported as the current attempt's, F2 issued twice, an earlier record changed, T3 without the pilot and both first-stage arms).
- The second reviewer's own scripts are in his support folders. Those of 2b435e9 (`fresh_schedule.py`, `cut_witness.py`) stop at the first case that is now refused, since they do not catch the refusal, and C3 uses the retired `prior` award value; their translations are in `reviewer_cases_v10.py`.


## Erratum (consensus 20): line 5

`reviewer_cases_v10.py` replays the C and I cases of the second reviewer's 2b435e9 register, not every case. Its W1 to W3 are whole-suite mutants and W4 a command-line schema case, all replayed by `whole_suite_mutants_v10.py` (lines 32 to 46).

## Erratum (consensus 22): line 8

`recipe_cases_v10.py` holds the second reviewer's cases J01 to J10 and J21 to J27, not J01 to J27, as its own docstring and the consensus 14 replay README state.
