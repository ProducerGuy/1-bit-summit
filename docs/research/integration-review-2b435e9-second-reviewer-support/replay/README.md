# Replay scripts for consensus 14

Static and synthetic only; no model is loaded. Run each with the repository path as its argument, from any directory.

- `first_reviewer_fresh_attacks_v9.py REPO`: the attacks of `../consensus-13-replay/first_reviewer_fresh_attacks_v8.py`, ported to this round's fixtures (a recipe as an ordered tuple of stage profiles, an earlier version as an earlier simulated schedule, typed composite groups), and the first reviewer's fresh attacks H01 to H25 on the ordered recipes, the selector binding, the earlier-schedule fixture, the evidence rule for infeasibility records, the default-plain route rule and the typed composites. Prints one line per case and the number of misses, which must be 0.
- `whole_suite_mutants_v9.py REPO`: each mutant inserted into a temporary copy of the checker, with the snapshot regenerated: the earlier whole-suite mutants, the second reviewer's J16 to J18, and H19, H20 and H26 to H29. The unchanged built-in suite must fail with a summary line and no crash. Then J19, J19b and J20, malformed declarations, must stop the command line with a named Static failure, exit status 1 and no `workflow.json` written. Prints the number of bad results, which must be 0.
- `fuzz_schedules_v9.py REPO SEED COUNT`: seeded random fixtures; prints the refusal reasons, the numbers accepted and refused, and crashes, which must be 0.
- `recipe_cases_v9.py REPO`: the second reviewer's schedule cases J01 to J10 and J21 to J27, translated to this round's fixtures, each printed with its intended result ("ok") or not ("BAD").
- The second reviewer's own scripts are in `../integration-review-e4632b6-second-reviewer-support/`; `fresh_e463.py` still passes the removed `frozen` fixture in J04 and J25, which now raises a TypeError by design, and its last block forces the pilot UNAVAILABLE with its teacher targets admitted, which is now refused (J10); the translations are in `recipe_cases_v9.py`.


## Erratum (consensus 20): relative links in this copy

This file was filed as a byte copy of `consensus-14-replay/README.md`, and its relative links were written for that folder. From this `replay/` folder, line 5's `../consensus-13-replay/first_reviewer_fresh_attacks_v8.py` and line 9's `../integration-review-e4632b6-second-reviewer-support/` resolve to nothing; the files are `../../consensus-13-replay/first_reviewer_fresh_attacks_v8.py` and `../../integration-review-e4632b6-second-reviewer-support/`. The filing note in `consensus-15.md`, line 77, says these links "resolve from `docs/research/`"; they resolve from `docs/research/consensus-14-replay/`.
