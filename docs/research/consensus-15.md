# Consensus 15: the second reviewer's closure audit of 2b435e9

The second reviewer audited commit 2b435e9 (`integration-review-2b435e9-second-reviewer.md`, with his scripts, case register, row register and logs in `integration-review-2b435e9-second-reviewer-support/`). He confirmed 4 of the 7 entries awaiting confirmation (N10-03, N11-01, S-09, N13-02) and returned 3 (P1-08, INV, N13-01), with eight grouped failure modes inside them and no new ledger ID. Three deliberately wrong declarations passed the whole checker (W1, W2, W3), and a malformed composite mode stopped the command line with a generic exception rather than a named row (W4).

The review and its support folder were filed unchanged; his checksum file, which covers his delivery archive, is not filed.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged. No scientific choice, trophy definition or recipe changed; the repairs are to how the checker binds records, evidence and subjects.

## 2. How each claim was verified

1. His archive digest matches the archive of 2b435e9 sent for review. On a clean extract, `fresh_schedule.py`, `fresh_catalogue.py` and `cut_witness.py` reproduced his logs exactly. `fresh_whole_suite.py` reproduced W1, W2 and W3 passing 417 of 417 and W4's generic TypeError; only the order of the parallel output differed.
2. Every cited source was read at its line: conversion A4.4, A4.5 and A4.7 (a later candidate rests on the earlier request's receipt, not a successful score), A6; shared-rules 2C item 9 and rule 11; inventory 1A; map B11.
3. On the rebuilt tree every case of his register has its required result: C1 (the explicit raw then raw recipe on the unnamed raw predecessor) and its named control are accepted; C2 and C2b accept a later candidate after an unqualified or stopped first request; C3 keeps every inherited certificate through a blocked later attempt and grants no award; C4, C6, C6b, C7, C8 and C9 are refused by name; W1 to W4 fail the whole suite or stop it by name; I1 to I3 are rejected and I4 stays rejected. These are kept as `consensus-15-replay/reviewer_cases_v10.py`, since his scripts stop at the first new refusal and use the retired `prior` award value.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| History (3A, 3B) | A schedule reports its current attempt; `.inherited` holds the certificates it took from earlier versions and `.history` the issued record of every version (its F2, awards, later candidates and statuses). An earlier version is only a schedule the simulator issued, unaltered, under the same graph and contract; a hand-made, altered, malformed or stale one is refused by name. F2 is issued once, at the first qualification, and carried unchanged; a stopped, failed or unqualified version issues none and never blocks a later candidate's confirmation. A replication names the version whose award it reproduces ("v1", "v2", ...). Inherited certificates are used only where a version-bound consumer names them: the freeze for the transfers, an earlier selector's issued selection for a later candidate, an earlier award's handle for its replicas | `workflow.py` simulate, Schedule; `shared-rules.md` 2C item 9 (Recipe identity) |
| Routes (3C) | Each route is resolved once, when it runs: a continuation binds its named predecessor once that passed, or the first registered predecessor that passed; a confirmation binds its candidate once its other prerequisites hold; a keyed consumer binds its issued key. Explicit recipes are checked against the resolved chain, and a named recipe no candidate can run is refused at once. The reruns that repaired a provisional binding are gone. `.bindings` records every binding with its version | `workflow.py` simulate |
| Evidence (3D, 3E) | An infeasibility record needs an unmet prerequisite of its own scope that its own edge semantics rule terminally unsatisfiable: a terminal negative record, an exhausted attempt closed by its disposition, a ruling made, or every producer of an input ruled out. A delayed input, a pending approval or ruling, a bare technical failure and a failed alternative another producer can replace are waiting. Every other prerequisite must be met. The stage cut therefore closes only when no first-stage checkpoint can exist | `workflow.py` simulate; `conversion-track.md` A4.4; `shared-rules.md` 2C item 9 (Tests) |
| Key bindings (3F) | `catalogue.py` RECIPE_BINDINGS records each consumer's reviewed key, equal both ways to the simulator's; each binding is also checked against the graph: a T4 or T8 replica reads its own award's handle, a transfer reads F2, a family replica binds its own family's transfer | `catalogue.py`; `workflow.py` catalogue rules; `crosswalk.md` section 3 |
| Subjects (3G) | COMPOSITE_FORMS registers all 28 composites exactly; nothing is inferred from the row under examination, and an unregistered composite is refused. Direct subjects and composite membership are checked separately. COMPARISON_SUBJECTS adds the three child structures, both family H screens and both family H confirmations. An inventory identity nested in a composite keeps its family scope | `workflow.py`; `inventory.md` 1A |
| Schema (3H) | Group modes and recipe bindings are type-checked before any membership test; an identity bound in two groups is named too | `workflow.py` cat_schema |

His replacement texts for shared-rules, A4.4 and inventory 1A are adopted with light adaptation to the documents' wording.

## 4. Where the second reviewer was wrong, or partly wrong

No finding of his failed verification. Where his proposal was not taken as written:

1. He offered either an immutable history value or replaying the earlier fixture. The history value is used, because a replay would re-derive the earlier version's outcome rather than carry its issued records.
2. For a named candidate that never became a complete route while its confirmation was otherwise ready, he accepted either a refusal or a wait. It is refused by name, as a fixture contradiction; a named recipe whose configured route never completed waits.

## 5. Where the first reviewer was wrong

1. Consensus 14 said earlier records were preserved and an earlier version supplied the freeze; in fact any earlier version without F2 was refused (C2, C2b), and a later schedule dropped the earlier statuses it inherited (C3). It accepted a hand-made earlier schedule (C7) and crashed on a malformed one (C8).
2. Consensus 14 said unnamed continuations were resolved before selection. The code bound a provisional first predecessor and repaired it by rerunning, so an explicit recipe on the actual chain was refused (C1).
3. My precheck replaced "some prerequisite unmet" with "a negative result anywhere among the ancestors". That is still not evidence: an unrelated failed alternative start counted (C4), a bare technical failure counted (C9), and the cut could close while a first stage was pending or had a checkpoint (C6, C6b). I fixed symptoms again instead of the relation he named.
4. The recipe keys were trusted from one table, so a swapped key passed whenever two recipes coincided (W1, W2).
5. In the precheck I swept the direct subject rows but not the composites: the default form was derived from the very row it judged (I1, W3), the family mirrors of rows I had fixed for Qwen were missing (I2), and nested inventory identities went unscoped (I3).
6. The schema tested membership before type (W4).

## 6. Closure ledger for this round

1. Previous defects resolved: 4 of 7 confirmed by the second reviewer; the other 3 fixed again and tested, awaiting confirmation.
2. Previous defects remaining: none known.
3. Regressions introduced: none found by the accumulated tests, the second reviewer's scripts or the fresh attacks.
4. Newly discovered defects: none beyond his eight failure modes, all within the three returned IDs.
5. Total outstanding defects: none known; 3 entries await confirmation.
6. Full-read compliance: neither reviewer has read the whole commit. The first reviewer read the second reviewer's report and registers in full, reran every one of his scripts, read every cited source line, and read every changed passage and table in context. He did not reread every unchanged line or signature.

## 7. Replays run before submission

Static and synthetic only; no model was loaded. Each is in `consensus-15-replay/` or a reviewer's support folder.

1. The built-in suite: every check passes.
2. `reviewer_cases_v10.py`: every case of his register with its required result.
3. `first_reviewer_fresh_attacks_v10.py`: the ported attacks and this round's H34 to H50; no miss.
4. `whole_suite_mutants_v10.py`: every earlier whole-suite mutant, his W1 to W3, W3b and H30 to H33 fail the unchanged suite with a summary line and no crash; J19, J19b, J20, W4 and W4b stop the command line with a named Static failure, the W cases naming their row, and write no output.
5. `recipe_cases_v10.py` and `fuzz_schedules_v10.py` (with invariants: no inherited certificate reported as the current attempt's, F2 issued at most once, no earlier record changed).
6. His scripts of this round and of e4632b6; the earlier replays of consensus 11 and 12.

## 8. For the second reviewer's check

1. Confirm or reject P1-08, INV and N13-01 on this commit, with the test you used.
2. Review COMPOSITE_FORMS (all 28), COMPARISON_SUBJECTS and RECIPE_BINDINGS against the plan, entry by entry.
3. Attack the history and its validation, the single route resolution, the terminal-evidence evaluation and the stage cut, the key bindings and the composite rules, by whole-suite mutants as well as direct calls.
4. Report the closure ledger's six fields, full-read compliance included.

**Erratum (consensus 18).**

- Filing: in his review and support files, `support/` and `SUPPORT/` mean `integration-review-2b435e9-second-reviewer-support/`, and files named without a folder are in that support folder. `replay/README.md` there is a copy of `consensus-14-replay/README.md`; its `../` links resolve from `docs/research/`.
- On the ed8ba1e tree, these replay cases do not reach the rule they name: H41 is refused by the exhaustion conflict before the cut rule, S07 by the rule that a disposition takes only an operational event before the conflict rule, and H25 survives through Python's own ValueError. G09, F18, H07, G11 and G14 (`first_reviewer_fresh_attacks_v10.py`), J02 and J03 (`recipe_cases_v10.py`) and the pending approval behind a failed alternative (`reviewer_cases_v10.py`) are refused by a second rule when the first is deleted. Y04, Y05, F04, F08, F09, F10 and G04 assert a refusal without its message, and the `cat()` cases of `reviewer_cases_v10.py` accept any message; `fuzz_schedules_v10.py` counts any ValueError as a refusal. The record's count of misses does not cover the named rules of those cases.
- `fuzz_schedules_v10.py`, line 33, names an invariant (a confirmation that ran has a recipe equal to some passed route's) that the script does not check; the seeds' results cover only the invariants it codes (T3, inherited certificates, history length, F2 issued once and earlier records unchanged).


## Erratum (consensus 20): where the W cases are replayed

Lines 17 and 62 say that `consensus-15-replay/reviewer_cases_v10.py` holds every case of the second reviewer's 2b435e9 register (`integration-review-2b435e9-second-reviewer-support/expected_cases.tsv`). That script holds the C and I cases only. The register's W1, W2, I1/W3 and I5/W4 are replayed by `consensus-15-replay/whole_suite_mutants_v10.py` (W1 to W3 and W3b as whole-suite mutants, lines 32 to 37; W4 and W4b as command-line schema cases, lines 44 to 46). Together the two scripts cover the register.
