# Consensus 14: the second reviewer's closure audit of e4632b6

The second reviewer audited commit e4632b6 (`integration-review-e4632b6-second-reviewer.md`, with his scripts, row register and logs in `integration-review-e4632b6-second-reviewer-support/`). He confirmed 4 of the 9 entries awaiting confirmation (P2-03, N11-02, N12-01, S-10) and returned 5 (P1-08, INV, N10-03, N11-01, S-09). He found two new defects (N13-01, N13-02) and no regression. Two graph-only mutants passed all 340 checks (J16, J18), and two malformed declarations crashed the command line with a traceback (J19, J20).

The review and its support folder were filed unchanged; his checksum file, which covers his delivery archive, is not filed.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged. The scientific plan is unchanged, except that A3.1's label-only control is now dispatchable as the plan always required, and S4's letter-bias fit has a registered estimand.

## 2. How each claim was verified

1. His scripts `fresh_e463.py`, `map_route_case.py`, `race_disposition.py`, `catalogue_schema.py`, `whole_fresh.py` and `s4_check.py` were rerun on the extracted e4632b6 archive. Every log matched his line for line, apart from temporary directory names. J16 and J18 passed 340 of 340 there, J17 failed 8 checks, and J19 and J20 ended in a traceback with no summary, as he reported.
2. Every text finding was read at its source on e4632b6: conversion A1.4 item 2 (the pilot pair), A2.3 (per release: the parent, the released file and RTN), A3.1 item 2 and the trial M2 rows of `../trials.md` (the label-only control on the same data and settings as distillation), A3.4, A4.1 item 4 (restoration to the parent from each floor), A4.2 (P6 as a start generator), A4.4 (the published design and its infeasibility rule); S1 lines 109 and 135; shared rule 5; S4 line 70 and the reading row. All read as he reported.
3. His N13-02 point was checked by its arithmetic: from four equal logits the cross-entropy gradient for target letter A is (-0.75, 0.25, 0.25, 0.25) and for letter B (0.25, -0.75, 0.25, 0.25), so the fitted target decides the direction of the fit. His 10,000-item check of the rotation invariance reproduced with no changed rotated choice.
4. On the rebuilt tree every one of his cases has its intended result. J02, J03, J07, J08, J10, J23, J24 and J27 are refused; J04's free frozen value is no longer a fixture at all, and its intent (a frozen version with no earlier qualification) is refused through the earlier-schedule fixture. J01, J05, J09, J21, J22, J25 and J26 are accepted, J21 with T3 not awarded. J11 to J15 fail the catalogue rules by name. J16, J17 and J18 fail the unchanged suite with a summary line. J19 and J20 stop the command line with a named Static failure, exit status 1 and no output file written. His five malformed catalogue rows are each named by table and row.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| Recipes (3A1) | A training objective profile is one stage. A complete recipe is the ordered tuple of its stage profiles. Each continuation names its exact predecessor (CONTINUES: the race's later stage continues the first-stage arm or the raw arm; A3.2 continues A3.1, A3.3late continues A3.2, A3.4b continues A3.4), and its recipe is the predecessor's followed by its own stage. A continuation on a predecessor that did not pass is refused. The single objective name for a staged recipe is gone. The race's later stage may now be raw text (J01) | `workflow.py` OBJECTIVES, TEMPLATE_PROFILES, CONTINUES; `shared-rules.md` 2C item 9 (Training data, Recipe identity) |
| Selectors (3A2) | Each candidate is selected only by its own selector (SELECTORS: A4.4 for plain race arms, A4.6sel for map-guided arms, A4.7sel for later candidates, A3.sel per lineage). A confirmation needs that selector's passed record and the candidate's whole stage chain passed. An existential selection takes one complete eligible route, never another route's selector | `workflow.py` SELECTORS; `shared-rules.md` 2C item 9 (Recipe identity) |
| Versions (3A3) | The free frozen fixture is removed. A later version may not rewrite the records it takes from the earlier schedule (F2, its qualification, A4.7 and A4.7sel, and any award it reproduces). A schedule records its recipes and its F2, T4 and T8 keys. An earlier version is an earlier simulated schedule: only it can supply the F2-frozen recipe (its first qualified version, carried through any chain) or a later A4.7 candidate. The T4 and T8 replications are keyed independently on their own awards | `workflow.py` simulate (prior, awards); `shared-rules.md` 2C item 9 (Recipe identity, Tests) |
| Label-only control (3A4) | A3.1, A3.4 and both recovery confirmations carry the teacher-answer cross-entropy profile. His replacement for A3.1 item 2 is adopted, with one ruling: the control is eligible for its lineage's recovery selection | `conversion-track.md` A3.1 item 2 |
| Reduced design (3A5) | The raw-text arm is registered optional, by its infeasibility record. An infeasibility record needs its evidence: a training template's own profile data not admitted (or, for a continuation, no certified continuation), every other prerequisite met, and the absence resting on a recorded negative result; a pending approval or ruling, or an input merely not yet issued, is waiting, never infeasibility. Any other optional step needs the same kind of evidence. The stage cut closes by its own record when every first-stage arm ended validly with no checkpoint, so the design can still complete. T3 rests on the fixed KL pilot and both first-stage arms having passed, besides the audit and the cuts; RACE_COMPLETE keeps every element's record. P6 trains without the pilot | `workflow.py` OPTIONAL, simulate, T3; `conversion-track.md` A4.2 (P6), A4.4 |
| Plain routes (3B) | Every node that is neither map-track work nor in a reviewed map-guided list (MAP_GUIDED, 27 nodes) is a plain route, so a new task is plain until it is reviewed into the list. An entry of the list that rests on no map-track work is refused as stale, so a plain node cannot hide there | `workflow.py` MAP_GUIDED; `shared-rules.md` 2C item 9 (Capability and evidence) |
| Subjects (3C) | His exact replacement rows for A1.4, A2.3, A2.3pre, B4d, their Boole counterparts and both forward ladders, and the same correction where he did not list it: A2.4 and A2.4swap named configuration checks and the released-file structure tasks named preflights instead of the files. Every subject that is a graph node must emit a registered artifact or be a registered composite; the H author now emits its candidate panel (class H), the subject of each H screen. Composite groups are typed: all, one of, selected set or registry. CLAIM_CAND.qwen binds the parent and one of three candidates; SELECTED_SET binds only the plain compared arms; T6_REG is a registry. Inventory identities are scoped by family and purpose. An oracle table lists each comparison's required subjects | `catalogue.py`; `workflow.py` ASSET_MODELS, COMPARISON_SUBJECTS, COMPOSITE_FORMS; `inventory.md` 1A; `crosswalk.md` section 3 |
| Blocked scorer (3D) | A scorer forced only to wait is no outcome, so a terminal-first stop closes its live request (J26). A stop beside any scorer outcome stays a conflict | `workflow.py` simulate |
| Exclusions (3E) | His three replacement sentences, verbatim | `../specs/s1-tool-data-screen.md` 3C and 7; `shared-rules.md` rule 5 |
| Command line (3F) | The graph, declarations, contract and every catalogue table are schema-checked before anything is written or counted. A malformed catalogue row is named by table and row | `workflow.py` cat_schema and the command line |
| S4 fit (3G) | His gold-label regularized fit, adapted to the specification's wording, and the reading row's threshold defined as a prioritization rule | `../specs/s4-damage-map.md` 3C and section 6 |

## 4. Where the second reviewer was wrong, or partly wrong

No finding of his failed verification. Where his proposed text or code was not taken verbatim:

1. His J12 rewrites a composite in the old one-tuple shape, which the typed schema now names as malformed. The same intent, a released file's freeze reduced to the parent, is tested in the new shape and fails as a missing comparison subject.
2. He allowed a default selection for a single unambiguous schedule. The default is now the existential one: the first complete eligible route with its own selector and its own recipe. A fixed default candidate made scenarios silently confirm a route whose selector had failed while another route was valid.
3. For the plain routes he asked for every route to be checked. The list is inverted rather than lengthened: the reviewed list names the map-guided nodes, and everything else is plain by default, so a missing entry fails closed.
4. For A3.1 item 2 he left open whether the label-only control is eligible for selection or locked as control only. It is ruled eligible, because the recovery selection already chooses among every arm under its fixed rule, and excluding one arm by hand would need its own ruling. He may challenge this.
5. His F2 fixture text names "a named prior qualifying instance". It is implemented as an earlier simulated schedule, so the instance carries its own passed records rather than a name.

## 5. Where the first reviewer was wrong

1. Consensus 13 claimed recipe identity was enforced while a staged recipe could be confirmed as its last stage (J02, J03, J23), and a free string could stand for a frozen version (J04).
2. The selection was checked against a candidate pool, not the candidate's own selector (J07, J24).
3. A3.1's label-only control, required by the plan since 26 November 2026, had no profile (J05).
4. An optional pilot could be closed infeasible with its teacher targets admitted, and a reduced design awarded T3 (J08, J10, race_disposition). The raw-text arm, which the plan allows to close by its infeasibility rule, was not registered optional (J21).
5. The plain-route list still omitted A3.3early, A4.3, A4.4audit and T3 (J16 to J18). A list of plain routes was the wrong design; the default is now plain.
6. Comparison subjects named one convenient ancestor, and two composites stated alternatives as a conjunction.
7. The blocked-scorer stop was refused as a conflict (J26).
8. The command line wrote its output before checking the schema (J19, J20).
9. Found before submission, in this round's own attacks: an earlier version's own earlier version re-froze F2 at the intermediate version (H14); an unnamed existential recipe kept its default when the default could not run, so a verified-only recipe was never confirmed without teacher targets (F24 of the ported attacks); and the new earlier-schedule baseline ran unguarded, so a cyclic mutant crashed the suite without a summary (G02 of the whole-suite replay). All three are fixed and kept as tests.
10. Found after pushing 1abed10 and before handing it over, by probing it as the second reviewer would, so 1abed10 was never sent: a named later-stage candidate continuing from the raw arm was refused, because the selection was judged before the predecessor was resolved (K1); an arm, the pilot or a later stage could be closed infeasible while an authorization was pending or the design not yet frozen (K2 to K5), an optional step with nothing missing (K7), and an input merely not yet issued counted as evidence (K9); A2.4, A2.4swap and both released-file structure tasks named a configuration check or a preflight as their subject, and the H screens named the H author, which emitted nothing; the map-guided list accepted a plain node; a later version could rewrite the earlier records it takes over (K8); and, already present before this round, if every first-stage arm failed validly the cut never ran and the race could never complete. Tightening the evidence rule first refused the legitimate closure of the later stage when both first-stage arms failed; that exposed a fault in the ancestry walk, which cached an incomplete entry part-way round the race's checkpoint-version loop. The walk now completes every entry. Each case is a test in the suite, and a seeded fuzz of random fixtures finds no crash.

## 6. Closure ledger for this round

1. Previous defects resolved: 4 of 9 confirmed by the second reviewer; the other 5 fixed again and tested, awaiting confirmation.
2. Previous defects remaining: none known.
3. Regressions introduced: none found by the accumulated tests, the second reviewer's scripts or the fresh attacks.
4. Newly discovered defects: 2 (N13-01 and N13-02 from the second reviewer), both fixed.
5. Total outstanding defects: none known; 7 entries await confirmation.
6. Full-read compliance: neither reviewer has read the whole commit. The first reviewer read the second reviewer's report in full, reran every one of his scripts, read every cited source line, and read every changed passage and table in context. He did not reread every unchanged line or every one of the 655 signatures.

## 7. Replays run before submission

Static and synthetic only; no model was loaded. Each is in `consensus-14-replay/` or the second reviewer's support folder.

1. The built-in suite: every check passes.
2. `first_reviewer_fresh_attacks_v9.py`: the ported Y, S, E, F and G attacks and this round's H01 to H25; no miss.
3. `whole_suite_mutants_v9.py`: each of the earlier whole-suite mutants, his J16 to J18 and five new ones (H19, H20, H26 to H29) fails the unchanged suite with a summary line and no crash; J19, J19b and J20 stop the command line with a named Static failure and write no output.
4. `recipe_cases_v9.py`: his schedule cases J01 to J27, translated to the ordered-recipe fixtures, each with its intended result.
5. `fuzz_schedules_v9.py`: seeded random fixtures (forced outcomes, unavailability, selections, profiles, predecessors, earlier versions and awards); every refusal is a named ValueError, and T3 is never awarded without the pilot and both first-stage arms.
6. His six scripts on the rebuilt tree; the earlier whole-suite replays of consensus 12; the audit port of consensus 11.

## 8. For the second reviewer's check

1. Confirm or reject each FIXED entry of the ledger on this commit, with the test you used.
2. Review SELECTORS, CONTINUES, RECIPE_KEYS, MAP_GUIDED, COMPARISON_SUBJECTS, COMPOSITE_FORMS and ASSET_MODELS against the plan, entry by entry, and the changed TASK_ASSETS and COMPOSITES rows.
3. Attack the ordered recipes, the selector binding, the earlier-schedule fixture, the evidence rule for infeasibility records, the default-plain route rule, the typed composites and the command line's schema stop.
4. Check the S4 fit text and the A3.1, A4.4 and S1 replacements.
5. Report the closure ledger's six fields, full-read compliance included.

**Erratum (consensus 18).**

- Filing: in his review and support files, `support/` means `integration-review-e4632b6-second-reviewer-support/`, and files named without a folder are in that support folder. `replay/README.md` there is a copy of `consensus-13-replay/README.md` as it stood before this erratum; its `../` links resolve from `docs/research/`.
- Line 18: J06 is accepted (`consensus-14-replay/recipe_cases_v9.py`, line 22).
- The replay case S07 is refused by the rule that a disposition takes only an operational event, before the conflict rule it names; `fuzz_schedules_v9.py` counts any ValueError as a refusal, Python's own included. The record's counts do not cover those rules.
- `fuzz_schedules_v9.py`, line 33, names an invariant (a confirmation that ran has a recipe equal to some passed route's) that the script does not check; the seeds' results cover only the invariant it codes (T3 never awarded without the pilot and both first-stage arms).


## Erratum (consensus 20): a later edit to the filed support folder

Line 5 ("The review and its support folder were filed unchanged") was true when filed: the copy in 8ba2b07 equals the delivered package. `integration-review-e4632b6-second-reviewer-support/catalogue.diff` was edited later, in the consensus 18 commit (now 6340180): lines 1 and 2 lost their file modification timestamps (date, time and offset). The history rewrite carried the edited bytes into every earlier commit. No record noted the edit, so the delivered checksum file no longer matches this file. The same commit's privacy edits also changed `integration-review-d47cbc8-second-reviewer-support/` and `integration-review-bfb09c9-second-reviewer-support/` files (`consensus-9.md` and `consensus-11.md`, consensus 20 errata).

## Erratum (consensus 23): line 74, the count of new mutants

Line 74 says "five new ones" and names six: H19, H20 and H26 to H29. `consensus-14-replay/whole_suite_mutants_v9.py` lines 26 to 31 define those six, and none of them appears in an earlier script, so all six are new. The results stand.
