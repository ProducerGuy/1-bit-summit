# Replay scripts for consensus 12

Static and synthetic only; no model is loaded. Run each with the repository path as its argument, from any directory.

- `first_reviewer_fresh_attacks_v7.py REPO`: the second reviewer's Y01 to Y19 and S01 to S12, ported to the new names and fixture forms (registered objectives, reasoned terminal controls, BLOCKED for a typed input), and the first reviewer's fresh attacks F01 to F26. Prints one line per case and the number of misses, which must be 0.
- `whole_suite_mutants_v7.py REPO`: each mutant (Y01, Y02, Y04, Y06, Y07, Y08, Y16, Y19, F01, F05) inserted into a temporary copy of the checker; the unchanged built-in suite must fail with a summary line, never pass and never crash.
- `fsm_v6_p7.py REPO OUTDIR` and `ffs_v6_p7.py REPO OUTDIR`: the earlier whole-suite replays of consensus 11, copying `inventory.md` beside the checker as well, since the suite now ties the asset classes to it.
