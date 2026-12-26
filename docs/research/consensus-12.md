# Consensus 12: the second reviewer's closure audit of 2f69277

The second reviewer audited commit 2f69277 against the closure ledger (`integration-review-2f69277-second-reviewer.md`, with his scripts and logs in `integration-review-2f69277-second-reviewer-support/`). He confirmed 12 of the 20 entries marked FIXED and rejected 8 (P1-04, P1-06, P1-08, P2-03, INV, S-03, N10-01, N10-03). He found no regression and two further defects (N11-01, N11-02). His central finding: six broken graphs (Y01, Y02, Y06, Y08, Y16, Y19) passed all 235 checks with the catalogue untouched, because the catalogue fixed too little (no scope, outputs, edge kinds or initializer prerequisites) and one independence rule used the wrong quantifier.

The review and its support folder were filed unchanged; his checksum file, which covers his delivery archive rather than the filed files, is not filed.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged. The scientific plan is unchanged.

## 2. How each claim was verified

1. His `fresh_attacks.py`, `catalogue_audit.py`, `variant_wait.py`, `variant_wait_full.py` and `fresh_full_suite.py` were rerun on the extracted 2f69277 archive. The first four matched his logs exactly. In `fresh_full_suite.py`, Y01, Y02, Y06, Y08, Y16 and Y19 each passed 235 of 235, and Y04 ended without a summary, as he reported.
2. Every text finding was checked at its source line on 2f69277: A359, A365, A366 and A369; A232 and A234 against S122 and the opaque_lock port; A388 and A428 with L_rec resting on A1.5; A536 and A287 registering a verified-answer objective with its own generators; S65, S68 and S97; the S4 lines Dmg9, Dmg19, Dmg40 and Dmg188. All read as he reported.
3. On the rebuilt tree, every one of his attacks is rejected by name: Y01 to Y19 statically (the schema cases by a named schema error, never an exception), and S01 to S12 in their new fixture forms. Each whole-suite mutant he used (Y01, Y02, Y04, Y06, Y08, Y16, Y19), plus Y07 and two fresh ones, now fails the unchanged suite with a summary line. His earlier whole-suite replays all fail the suite (M14 at 122 of 300), and the earlier audit port gives the results recorded in consensus 11 (M23 erased by regeneration, as intended). The first reviewer's 28 earlier attacks reject, except one that names the removed INIT.race node and so cannot load; renamed to INIT.race.arm0, it is rejected. The ported and fresh attacks are in `consensus-12-replay/`.
4. All of his Y attacks are in the suite under their own IDs, with three further start cases his acceptance list asked for (Y06b to Y06d) and the manifest case (N11-02).

## 3. What changed

| Area | Change | Where |
|---|---|---|
| Catalogue | Each signature adds family, lineage and exact output kinds; each interface reader carries its edge kind; new tables pin each initializer's exact prerequisites (STARTS), the closed class of every artifact kind (OUTPUT_CLASSES) and each model task's start or subject artifact, training state and retention (TASK_ASSETS) | `../plans/catalogue.py`; `../plans/shared-rules.md` 2C item 9 |
| Crosswalk | `crosswalk.md` is the catalogue's canonical rendering, compared byte for byte, both tables; the closed classes are the leading words of `inventory.md` section 1A, checked both ways | `workflow.py` render_crosswalk; `../plans/inventory.md` 1A |
| Objectives | A finite registry with exact components: raw text; KL; the teacher's own answers; verified cross-entropy; KL plus verified; on-policy; a KL stage then an on-policy stage. Verified answers have their own producer (VA_GEN), screen (VA_DESC, VA_DESC.{f}) and port. A teacher operation only where some permitted objective needs the teacher, and per instance only under a teacher-dependent objective. Confirmation, both transfers and every replication run the frozen recipe's one objective | `workflow.py` OBJECTIVES; 2C item 9 (Training data); `conversion-track.md` A4.4 |
| Initializers | Every training task rests directly on its own initializer: the static trainers, each race arm (legal start, selected start, E_init treatment, staged arm), the post-receipt campaign in its own chain (a47), confirmation, recovery, families and replicas. L_rec no longer waits for A1.5 | 2C item 9 (Initializers and versions); `conversion-track.md` A3, A4, A5 |
| Interventions | A2.3, A2.3.boole and A4.1Lf carry the interv operation and the floor B3; A2.3 takes the RTN control as a registered crossing | `conversion-track.md` S5 per release, A4.1; `../specs/s4-damage-map.md` 2A |
| H | Typed registrations H_REG_R.{f} and H_REG_ONLY.{f}; one registration emits exactly one kind; HONLY_CLAIM.{f} is an endpoint predicate | Rule 11; `workflow.py` EXCLUSIVE |
| Requests | A terminal-first control needs a registered reason; exhaustion closes a request only after its source attempted and ended technically; conflicting events and NOT_APPLICABLE on an unconditional decision are refused; a typed input may only be forced BLOCKED | 2C item 9 (Tests); 2E item 7 (Identity) |
| Independence | The plain branch's map independence is checked on every legal route (union over objective components) and in a scenario per registered objective with the map failed | 2C item 9 (Capability) |
| Schema | Type-first validation of every table, row and field before any set, sort or walk; only the seven named snapshot tables are loaded; only an absent argument selects the default contract | `workflow.py` schema |
| Text | S5's goal and readings, the S4 RTN control, Boole's common panel, skipped strata, generation scope, the tool panel and no additivity; the manifest handle on its opaque port; the S1 spec's exports; the trials file's S4 readings | `conversion-track.md`, `shared-rules.md`, `../specs/`, `../trials.md`, `inventory.md` |

## 4. Where the second reviewer was wrong, or partly wrong

No finding of his failed verification. Four of his instructions were adopted in a narrower or different form, for him to challenge:

1. The outside-port record (his 3E) keeps per task the artifact it executes on or starts from, its training state and its retention class, beside the scope, operations, campaign and floor already in each row. The runtime, configuration and tokenizer, device class and principal are the same requirement for every model task and are stated once in the section's header rather than repeated in 216 rows; the data a task reads is its typed ports.
2. The objective registry holds only objectives the plan registers. A raw-text plus KL objective, which the earlier free subsets allowed, has no source and is not registered.
3. The H branch identity is enforced as he allowed: both typed ports stay possible templates, one registration emits exactly one kind in the simulator, and the actual identity is the gate's.
4. Y04 now fails the suite with a summary: a fixture the mutated graph refuses is reported as a failed scenario rather than crashing the run.

## 5. Where the first reviewer was wrong

1. Consensus 11, item 2 of section 4, was wrong: A536 already registers verified cross-entropy alone, from our own oracle-checked generators, so verified answers needed their own producer and component.
2. Consensus 11 claimed the crosswalk check covered class, requiredness and per-task assets; it compared only names, producers and readers.
3. His catalogue left out scope, outputs and edge kinds, and omitted the interv operation of three tasks; his initializers were reachable only through the on-policy component; his variants were free subsets; he let teacher operations run under any objective; he closed requests at quiescence with no attempt made; he declared an untyped H claim as a trophy; his schema raised exceptions and silently replaced an empty contract; and his no-wait rule took an intersection over unlike routes.
4. In this round's rebuild he caught gaps of his own before submission: the post-receipt campaign sharing the race's chain made a producer loop once initializers became direct producers; three recovery stages lost their pinned teacher when the A1.5 detour was removed; the family verified-answer screens had taken the freeze, which the steward may not receive; his first registry draft held the unsourced raw plus KL objective; and the S1 specification promised exports (coverage receipts, excluded IDs, aggregates) that the admission port does not carry (S-09).

## 6. Closure ledger for this round

1. Previous defects resolved: 12 of 20 confirmed by the second reviewer; the other 8 fixed again and tested, awaiting confirmation.
2. Previous defects remaining: none known.
3. Regressions introduced: none found by the accumulated tests, the second reviewer's scripts or the fresh attacks.
4. Newly discovered defects: 3 (N11-01 and N11-02 from the second reviewer; S-09 from the first), all fixed.
5. Total outstanding defects: none known; 11 entries await confirmation.
6. Full-read compliance: neither reviewer has read the whole commit. The first reviewer read the second reviewer's report in full, the S4 specification in full, every changed passage in context and every changed catalogue entry against its source, and ran whole-file scans (stale names, graph-node citations, relative paths, name safety); he did not reread every unchanged line.

## 7. For the second reviewer's check

1. Confirm or reject each FIXED entry of the ledger on this commit, with the test you used.
2. Review the new catalogue tables (STARTS, OUTPUT_CLASSES, TASK_ASSETS) and the changed signatures and interfaces against the plans, entry by entry.
3. Attack the objective registry, the initializer prerequisites, the exclusive H registrations, the exhaustion rule and the route-specific independence check.
4. Report full-read compliance in the ledger's six fields.

**Erratum (consensus 18).**

- Filing: in his review and support files, `replay/` means `integration-review-2f69277-second-reviewer-support/replay/`, the ported scripts are in its `ported_replay/`, and files named without a folder are in that support folder. His guide writes to `OUT`; the filed outputs are in the support folder itself.
- Line 15: Y19's 235 of 235 is from `variant_wait_full.py`, not `fresh_full_suite.py`.
- `integration-review-2f69277-second-reviewer-support/README.md`, line 3: `fsm_v6.py` runs against the frozen snapshot; it does not regenerate it. The rejections still hold in regenerated form (`old_audit_port_v6.py`).
- The baseline command of his guide rewrites `docs/plans/workflow.json` in the extracted repository, although line 3 of the guide says the sources stay unchanged; run it on a copy and compare the JSON too.
- The replay case S07 is refused by the rule that a disposition takes only an operational event, before the conflict rule it names, on the rebuilt tree and on every later one; the record's count of misses does not cover that rule.
