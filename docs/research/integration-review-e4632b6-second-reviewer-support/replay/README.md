# Replay scripts for consensus 13

Static and synthetic only; no model is loaded. Run each with the repository path as its argument, from any directory.

- `first_reviewer_fresh_attacks_v8.py REPO`: the second reviewer's Y01 to Y19, S01 to S12 and E attacks on eb08246, in this round's fixture forms (approved objective profiles, named selections, recipe keys, BLOCKED for a request, receipt or typed input), and the first reviewer's fresh attacks F01 to F27 and G01 to G20. Prints one line per case and the number of misses, which must be 0.
- `whole_suite_mutants_v8.py REPO`: each mutant (Y01, Y02, Y04, Y06, Y07, Y08, Y16, Y19, F01, F05, E01, E02, E30, E31, G02, G04) inserted into a temporary copy of the checker; the unchanged built-in suite must fail with a summary line, never pass and never crash.
- The earlier whole-suite replays remain in `../consensus-12-replay/` (`fsm_v6_p7.py`, `ffs_v6_p7.py`); they copy `inventory.md` beside the checker.
- `old_audit_port_v7.py REPO`: the earlier audit port of consensus 11 with its request fixture blocked rather than forced to a task outcome, which the simulator now refuses. Its only acceptance is M23 under regeneration, as intended.


## Erratum (consensus 20): relative links in this copy

This file was filed as a byte copy of `consensus-13-replay/README.md` as it stood at 8ba2b07, before that file's consensus 18 erratum, and its relative links were written for that folder. From this `replay/` folder, line 7's `../consensus-12-replay/` resolves to nothing; the folder is `../../consensus-12-replay/`. The filing note in `consensus-14.md`, line 89, says these links "resolve from `docs/research/`"; they resolve from `docs/research/consensus-13-replay/`.


## Erratum (Repair 21 final archival pass): line 5

The original README's consensus 18 erratum (../../consensus-13-replay/README.md, line 9) also applies to this historical copy. F22 was replaced by E36 in v8: the copied first_reviewer_fresh_attacks_v8.py has E36 at line 139. Thus the list is F01 to F21, F23 to F27 and E36, not all F01 to F27.
