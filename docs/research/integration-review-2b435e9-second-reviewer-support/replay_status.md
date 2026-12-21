# Replay accounting, exact local archive 2b435e9

Supplied whole-suite corpus: 28/28 unique cases observed, 0 bad by the supplied runner predicate. 0 not yet independently observed. There are 25 graph/registry mutants and 3 schema cases. A split completion invocation and separate schema replay used the same source runner and case bodies, not a new checker. Duplicate results count once.

The original and split-run logs are included; if any are incomplete, only the rows logged below count. The independent new whole-suite W1-W4 cases are separate. A source-code mutation rejected by the checker is an expected successful test, not a passed broken graph.

| Case | Type | Result | Log(s) |
|---|---|---|---|
| Y19 | mutants | OK | whole_suite_mutants_v9.log |
| Y01 | mutants | OK | whole_suite_mutants_v9.log |
| Y02 | mutants | OK | whole_suite_mutants_v9.log |
| Y04 | mutants | OK | whole_suite_mutants_v9.log |
| Y06 | mutants | OK | whole_suite_mutants_v9.log |
| Y08 | mutants | OK | whole_suite_mutants_v9.log |
| Y16 | mutants | OK | whole_suite_mutants_v9.log |
| Y07 | mutants | OK | whole_suite_mutants_v9.log |
| F01 | mutants | OK | whole_suite_mutants_v9.log |
| F05 | mutants | OK | whole_suite_mutants_v9.log |
| E01 | mutants | OK | whole_suite_mutants_v9.log |
| E02 | mutants | OK | whole_suite_mutants_v9.log |
| E30 | mutants | OK | whole_suite_mutants_v9.log |
| E31 | mutants | OK | whole_suite_mutants_v9.log |
| G02 | mutants | OK | whole_suite_mutants_v9.log |
| G04 | mutants | OK | whole_suite_mutants_v9.log |
| J16 | mutants | OK | whole_suite_mutants_v9.log |
| J17 | mutants | OK / OK | whole_suite_mutants_v9.log, whole_suite_completion.log |
| J18 | mutants | OK / OK | whole_suite_mutants_v9.log, whole_suite_completion.log |
| H19 | mutants | OK / OK | whole_suite_mutants_v9.log, whole_suite_completion.log |
| H20 | mutants | OK | whole_suite_completion.log |
| H26 | mutants | OK | whole_suite_completion.log |
| H27 | mutants | OK | whole_suite_completion.log |
| H28 | mutants | OK | whole_suite_completion.log |
| H29 | mutants | OK | whole_suite_completion.log |
| J19 | schema_cases | OK / OK | whole_suite_completion.log, schema_replay_only.log |
| J20 | schema_cases | OK / OK | whole_suite_completion.log, schema_replay_only.log |
| J19b | schema_cases | OK / OK | whole_suite_completion.log, schema_replay_only.log |

Other executed checks:

- Baseline: 417/417; cmp exit 0; workflow.log and the committed workflow_check.txt have the same SHA-256 (3225a93ccfffb47505ceee56c89a679e6049bf7e20a3c3c8c5798a67e3077d98).
- first_reviewer_fresh_attacks_v9: 0 misses.
- recipe_cases_v9: no BAD line.
- fuzz_schedules_v9 seed 7: 361 accepted, 639 refused, 0 crashes; seed 23: 370 accepted, 630 refused, 0 crashes.
- Prior direct catalogue, route, disposition and S4 checks run; old fresh_e463.py has obsolete fixture arguments and ends at newly rejected bare unavailability. Its actual log is retained, not counted as a clean replay.
- Fresh W1-W4 CLI runs: W1/W2/W3 exit 0 with 417/417, W4 exit 1 with no JSON but generic error. Fresh C and I cases in their logs, including the cut witness. No model jobs.
- Consensus 11 and 12 separate historical replay scripts were not rerun as standalone corpora in this round. The supplied v9 cumulative tests include ported earlier cases; separate older-source outputs are not independently certified.
