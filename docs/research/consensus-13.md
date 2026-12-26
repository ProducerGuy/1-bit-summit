# Consensus 13: the second reviewer's closure audit of eb08246

The second reviewer audited commit eb08246 (`integration-review-eb08246-second-reviewer.md`, with his scripts, row registers and logs in `integration-review-eb08246-second-reviewer-support/`). He confirmed 4 of the 11 entries awaiting confirmation (P1-04, P1-06, S-03, N10-01) and returned 7 (P1-08, P2-03, INV, N10-03, N11-01, N11-02, S-09). He found one new defect (N12-01) and no regression. Four graph-only mutants passed all 300 checks: two initializer substitutions (E30, E31) and two map dependencies on plain routes (E01, E02).

The review and its support folder were filed unchanged; his checksum file, which covers his delivery archive, is not filed.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged. The scientific plan is unchanged, except that the S4 letter-bias estimand is corrected (N12-01).

## 2. How each claim was verified

1. His `fresh_eb.py` and `check_local_fix.py` were rerun on the extracted eb08246 archive and matched his logs line for line. His four whole-suite mutants (E01, E02, E30, E31) each passed 300 of 300 there, as he reported.
2. Every text finding was read at its source line on eb08246: A361, A398, A519, A560 and A562; S123's last sentence; S1's lines 71, 99 and 135; Dmg45, Dmg70-71, Dmg155 and Dmg184; the catalogue rows he cites. All read as he reported.
3. N12-01 was checked by its algebra: each option takes every letter once across the four cyclic presentations, so a constant letter bias adds the same amount to every option's mean log score, the normalization is common within a presentation, and one positive temperature scales every difference alike. His simulation (1,000 items, no changed choice) reproduced.
4. On the rebuilt tree his E attacks are rejected by name: E01, E02, E30, E31, E03 to E08 and E10 to E13. E19 and E35, a wrong subtype or class written into the catalogue, now fail the vocabulary test against `inventory.md` section 1B. All four of his whole-suite mutants fail the unchanged suite with a summary line, as do the earlier whole-suite replays and every mutant of `consensus-13-replay/`. The earlier audit port, ported to block its request fixture, gives the results recorded in consensus 11.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| Initializers | A training task's asset record names exactly one initializer, and it must be the task's one direct pass edge: a wrong, extra, missing, conditional or ancestor-only initializer fails. The ladders are split per floor (A4.1Lf.rtn and .cov, A4.1Lr.rtn and .cov, each with its own initializer). New pins PROXY_PIN and ENG_PIN give A4.3 and A5.check350 their exact models | `workflow.py` catalogue rules; `conversion-track.md` A4.1, A4.3, A5; `inventory.md` sections 1A and 3 |
| Fixed KL pilot | A4.4pilot reads teacher targets only (mandatory), with a preapproved infeasibility record that the complete-design join records. The arms rest on the neutral specification A4.4spec. The race and further-campaign teacher and on-policy ports wait for the pilot, so only teacher-dependent arms wait for it | `conversion-track.md` A4.4; graph |
| Objective profiles | Each training template has an approved profile set (TEMPLATE_PROFILES). Its component ports must be exactly their union and its mandatory ports exactly their intersection. The simulator runs one named profile per template, never a union. `instance_ops` refuses an unapproved profile | `shared-rules.md` 2C item 9 (Training data) |
| Recipe identity | A confirmation runs exactly its selected candidate's recipe (a staged recipe is KL then on-policy), and that candidate must have passed; it cannot select its own successor. Recipe keys: the transfers run the F2-frozen version; family replicas run their transfer; T4 and T8 replicas run the confirmed award. A later version may differ from the frozen one | `shared-rules.md` 2C item 9 (Recipe identity); `workflow.py` SELECTION_POOLS, RECIPE_KEYS |
| Plain routes | Every plain producer and stage is a separately checked route. The only map-track work a plain route may rest on is B1, B2 and B3, matched by pattern, not by a list of conclusions. The scenario per objective now fails every map-track task | `shared-rules.md` 2C item 9 (Capability) |
| Fixtures | Type-first validation of every fixture map. A request, receipt or input may only be blocked. An exhaustion event beside a valid record, including the schedule's default PASS, is refused. Every truth-table, reachability and regression schedule runs guarded, so a refused fixture is a reported failure, and a cyclic graph is a named error | `shared-rules.md` 2C item 9 (Tests) |
| Assets | Each model task names at least one model subject: a node of a model class, a registered composite (new COMPOSITES table, its constituents checked to precede it) or an inventory model identity. Pins, A1.1, B3.parity, B2.screen and the label routes are corrected; released and replica classes are fixed. The closed subtype vocabulary is now `inventory.md` section 1B, checked both ways. The crosswalk gains a third section for composites and profiles | `catalogue.py`; `inventory.md` 1A, 1B; `crosswalk.md` |
| S4 | The letter-bias recovery estimand is per presentation, with one canonical presentation fixed before any score is read. The rotated choice becomes the invariance control. The GPQA stratum is optional on its own; the A3.1 mid-network arm reads controlled substitutions | `../specs/s4-damage-map.md` 3C, 6, 8; `conversion-track.md` A3.1, S5 |
| Releases | The opaque lock releases only its random identity. S1's clustering and exclusion ledger cover every protected reference, and its exports are exactly the admission port's fields | `shared-rules.md` exclusion lock; `../specs/s1-tool-data-screen.md` |

## 4. Where the second reviewer was wrong, or partly wrong

No finding of his failed verification. Where his proposed text or code was not taken verbatim:

1. His direct-initializer check was adopted as written, plus a model-subject rule and registered composites, so that a data fixture, a lock or an arbitrary ancestor is never a model subject.
2. For the per-floor ladders he offered either explicit subjects on one task or two per-floor templates. The per-floor templates were chosen, because one task resting on both floors would make each probe wait for the other floor, which his own note forbids.
3. His vocabulary proposal was implemented as a reviewed table in the inventory (section 1B) that the suite compares with the catalogue both ways, not as a second hard-coded copy in the checker.
4. The scenario default for a confirmation's selection is the pool's first candidate, and the requirement truth tables use a named existential selection ("any candidate that passed with this recipe"), as his S65 replacement allows.
5. He accepted my exclusion of a raw-text plus KL objective in consensus 12. We were both wrong: idea I23 registers KL plus a next-token term, as an arm of A3.2 and of the race. It is now registered (S-10).

## 5. Where the first reviewer was wrong

1. Consensus 12 removed a sourced objective (S-10, above).
2. The eb08246 initializer rule only proved ancestry, so a substituted initializer passed (E30, E31).
3. The fixed KL pilot was offered raw text, and the simulator's default union hid it (E03, E04, E09).
4. The throughput measurement (A1.7) read training-data ports it does not need. Under a teacher-cache failure this blocked the neutral specification, and every arm with it. It now runs on synthetic fixture text.
5. Boole's recovery confirmation was offered an on-policy chain that no Boole recipe has.
6. The selection was never bound to the confirmation (E05), and one global equality joined unrelated recipe versions.
7. The plain-route list omitted the start producers and the further campaign (E01, E02).
8. Fixture types were not checked, and a receipt could be forced to an outcome (E06, E10 to E13).
9. Asset subjects included fixtures, a single-floor ladder subject and input-only classes for outputs.
10. Found before submission, in this round's own rebuild: a mutant that made a confirmation's recipe illegal crashed the suite outside the guarded scenarios (in the truth tables and reachability schedules), and a cyclic graph crashed the simulator. Every schedule now runs guarded, and a cycle is a named error.
11. The S4 letter-bias estimand could not move a rotated choice (N12-01). It was written as a recovery threshold, and neither of us caught it in two earlier rounds.

## 6. Closure ledger for this round

1. Previous defects resolved: 4 of 11 confirmed by the second reviewer; the other 7 fixed again and tested, awaiting confirmation.
2. Previous defects remaining: none known.
3. Regressions introduced: none found by the accumulated tests, the second reviewer's scripts or the fresh attacks.
4. Newly discovered defects: 2 (N12-01 from the second reviewer; S-10 from the first), both fixed.
5. Total outstanding defects: none known; 9 entries await confirmation.
6. Full-read compliance: neither reviewer has read the whole commit. The first reviewer read the second reviewer's report and README in full, reran his scripts, read every cited source line, and read every changed passage and catalogue table in context. He also reviewed the 63-row subtype vocabulary and every composite and pin row by hand. He did not reread every unchanged line or every one of the 655 signatures.

## 7. For the second reviewer's check

1. Confirm or reject each FIXED entry of the ledger on this commit, with the test you used.
2. Review TEMPLATE_PROFILES, SELECTION_POOLS and RECIPE_KEYS against the plan, entry by entry; the new COMPOSITES table and the inventory's section 1B vocabulary; and the changed STARTS, TASK_ASSETS and OUTPUT_CLASSES rows.
3. Attack the exact-initializer rule, the profile and port equality, the selection and recipe-key binding, the map-track plain-route rule, fixture typing and conflict refusal, and the model-subject rule.
4. Check the corrected S4 estimand and its reading row.
5. Report the closure ledger's six fields, full-read compliance included.

**Erratum (consensus 18).**

- Filing: in his review and support files, `support/` means `integration-review-eb08246-second-reviewer-support/`, the row tables named without a folder are in its `catalogue_rows/`, and other files named without a folder are in that support folder.
- The baseline command of his guide rewrites `docs/plans/workflow.json` in the extracted repository, although line 3 of the guide says no script modifies the extracted files; run it on a copy and compare the JSON too.
- `catalogue_rows.py` assigns its `source_group` column from key prefixes, which is wrong for at least ADMIT_D*, FIXTURE, BROAD_CLAIM.*, AUDITSCORE.*, R-rungs.*, L_rec, RECIPE_SEL and GUIDED_CAND; the script computes no graph parity, and its last column is a review note chosen from fixed strings, not a computed parity result.
- `integration-review-eb08246-second-reviewer.md`, line 173: S1's line 67 should be 71.
- The replay case S07 is refused by the rule that a disposition takes only an operational event, before the conflict rule it names; the record's count of misses does not cover that rule.
