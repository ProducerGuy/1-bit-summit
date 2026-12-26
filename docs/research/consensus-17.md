# Consensus 17: the second reviewer's full read of 64e1945

The second reviewer read every file of commit 64e1945, 682 of 682 (`integration-review-64e1945-second-reviewer.md`, with his coverage records, scripts and logs in `integration-review-64e1945-second-reviewer-support/`). He confirmed six of the ten entries that awaited him (N15-01, N15-03 to N15-06 and N15-08), returned P1-08, INV, N15-02 and N15-07 with reproducible witnesses, found one regression in a verifier (N16-R01) and three new groups (N16-01 to N16-03).

The review and its support folder were filed unchanged except for names and punctuation in the review and two notes files; his checksum files, which cover his delivery archive, are not filed.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged. No trophy definition or recipe changed. The scientific corrections (N16-02, N16-03, N15-07) withdraw overstated readings and fix bounds and verifiers; none changes a measured result.

## 2. How each claim was verified

1. Every witness script in his support folder was rerun on a clean extract of 64e1945 and reproduced his logs: fresh_interactions, extra_operand_cases, operand_crosscheck, auxiliary_operands, ordering_witness, flip_edge, grouping_counterexample, full_read_witnesses, history_c_identity_witness, research_a_cage_witness and cage_certificate_fp16. His full-read manifest check passed, 682 of 682.
2. Every cited source line was read in context before any repair.
3. The same scripts were then rerun on the repaired tree; section 7 gives each result.

## 3. What changed

| Entry | Repair |
|---|---|
| P1-08 3A | F2's recipe handle is the version that issued it ("current" when issued in this version). A third version reads the second version's record. The suite's own oracle had required "v1"; it now requires "current", as he showed |
| P1-08 3B | The history identity is type-tagged and closed by construction: every policy table of the module, frozen before the tests run, plus the source above the main block. The derived tables (RECIPE_CONSUMERS, SELECTION_POOLS, ASSET_SUBJECTS) must follow the reviewed policy. The terminal-first control kinds and the conditional decisions are registered by exact name in `shared-rules.md` rule 9 and `inventory.md` 1A, and the suite refuses an oracle that differs from that text, so his M4 now fails the suite |
| P1-08 3C | Each issued status is checked against its node kind's own vocabulary; a lawful decision prior continues through later versions |
| P1-08 3E | KEY_DOMAIN is validated type-first (mapping, string consumers in the graph, two-string rows, registered key name, graph handle, domain equality) before any value is read, and each failure is a named schema failure; an unused key name is also refused. The catalogue rules, which the graph check also reaches, read a key row only after its structure holds, so a malformed row is named on that path too. The issued history is schema-checked record by record |
| INV 3D, 8B | Every model operation binds exactly its operand contract, nothing missing, nothing extra and nothing twice: training binds its unique initializer and its references; generation from a checkpoint binds that checkpoint; screen embedding binds the screened batch and the admitted embedding model; a selector binds its unique candidate pool; every scorer, pin, comparison and map operation binds its reviewed entry. A task that reads only its reference must be registered as such, and a selector reads its own selection panel directly |
| INV 3E(i) | The unscreened candidate batch has its own role, candidate data; a training stage carrying it is refused |
| N15-02 | `shared-rules.md` rule 9 (the scoreboard release) and `conversion-track.md` A1.3 (public definitions only; values stay in the steward's manifest) |
| N15-07 | I13's last sentence gives the legal refit on the bounded grid; `scripts/flip_price_check.py` encodes only legal scales and tests both endpoints, the null direction and writer refusal |
| N16-R01 | `scripts/cage_projection_check.py`: input validation, exact feasibility, the zero-radius and saturation endpoints before bracketing, a bounded bracket and an independent check of each result; eight regression cases, his two witnesses included |
| N16-01 | `PLAN.md`: an authority preface; sections 5 and 10 now point to the tracks, with the old lists archived in `plan-sections-5-10-2026-11-24.md`; C14, C95, C143, C163 and C164. `../repair-candidates.md` is marked a historical memo, its section 4 replaced. `../research-queue.md` section 7 |
| N16-02 | `../damage-table.md`, two passages; `../repair-candidates.md` 2B and an erratum on 2A |
| N16-03 | `PLAN.md`: the pressure paragraph, C161, H23 and H20 (the continuous and strict FP16 bounds, citing his certificate script); `../specs/s2-fingerprint.md`, the RMSNorm epsilon caveat |
| S-11 | `scripts/se.py`, cited by PLAN section 6 but never committed, now reproduces that table from the published scores; the radix check's cited path corrected |

The suite now has 580 checks and rejects 212 of 212 graph mutations.

## 4. Where the second reviewer was wrong, or partly wrong

1. No claim was found wrong this round.
2. One clarification on M4. An edit to the oracle alone is an unregistered plan amendment, and the suite now catches it. An edit to the oracle together with the registered text is a lawful amendment, which the suite accepts by design; it is caught by review of the text, not by the suite.

## 5. Where the first reviewer was wrong

1. The suite's own F2 oracle was wrong: it required "v1" where the plan text gives "current".
2. The policy identity was a hand-written list, not closed: it missed TERMINAL_REASONS, CONDITIONAL and RECIPE_CONSUMERS.
3. One status vocabulary was applied to every node kind, so a lawful decision prior was refused.
4. Only reference teachers were enforced as operands; candidates, scored subjects and auxiliary tools were not, so his nine amendments passed.
5. The candidate batch was labelled admitted data.
6. KEY_DOMAIN rows were read before they were validated, the same error the previous round repaired elsewhere.
7. A trailing sentence of I13 kept the unconstrained scale after its correction, and the check's scale could overflow FP16.
8. The cage projection verifier could certify its own wrong answer.
9. PLAN's sections 5 and 10 and the repair memo still gave superseded instructions; two passages read measurements as causes.
10. A script cited by PLAN section 6 was never committed.
11. Caught before submission by the first reviewer's own attacks (`consensus-17-replay/first_reviewer_fresh_attacks_v12.py`): the new operand contract accepted an operand bound twice, and a malformed key row still raised an exception on the graph check's path through the catalogue rules. Both were fixed and added to the suite.
12. Caught before submission: the new source digest contained the text that insertion-based harnesses search for, so every mutant in both reviewers' harnesses would have crashed; the first registered-vocabulary test read a file those harnesses do not copy. Both were fixed and the replays rerun.
13. Caught before any commit: the replaced workspace's default commit identity was not the owner's; the repository's own identity was set and checked.

## 6. Closure ledger for this round

| Field | Value |
|---|---|
| Previous defects resolved | 6 (N15-01, N15-03, N15-04, N15-05, N15-06, N15-08), confirmed by the second reviewer |
| Previous defects remaining | 4 (P1-08, INV, N15-02, N15-07), fixed again, awaiting confirmation |
| Additional independent regressions | 1 (N16-R01), fixed |
| Newly discovered defects | 4 (N16-01 to N16-03 from the second reviewer, S-11 from the first), all fixed |
| Total outstanding | 0 known; 9 entries await the second reviewer |
| Full-commit reading compliance | Second reviewer: complete on 64e1945, 682 of 682. First reviewer: not complete; his report, registers and scripts read and rerun in full, every cited source line and every changed passage read in context |

## 7. Replays run before submission

Static and synthetic only; no model was loaded. Each script is in `consensus-17-replay/`, `consensus-16-replay/`, `consensus-15-replay/` or a reviewer's support folder. Every light script ran on both 64e1945 and this tree; every output difference was read.

1. The built-in suite: 580 of 580 checks pass, and 212 of 212 graph mutations are rejected by name, the three closure matrices included (450, 608 and 576 cases, 0 mismatches).
2. His scripts of this round: `extra_operand_cases.py` and `auxiliary_operands.py` now refuse every one of his invalid amendments (`auxiliary_operands.py`: 0 of 9 accepted, from 9 of 9). `fresh_interactions.py` shows F2's handle as "current" in the version that issued it, the terminal and conditional edits refused as another policy, and his three lawful decision priors continued. `history_c_identity_witness.py` shows the RECIPE_CONSUMERS edit refused as a stale derived table. `operand_crosscheck.py` differs only in the candidate batch's role. `ordering_witness.py` is unchanged. `research_a_cage_witness.py` now stops where the verifier refuses his infeasible case, as he required. `full_read_witnesses.py` asserts the old text and stops at the first repaired line; checked one by one, every fragment he cited as stale is gone, and the remaining fragments are the correct counterpart lines he quoted (for example `shared-rules.md` section 9's private scoreboard, and `../repair-candidates.md`'s old table, kept under its historical heading as he prescribed).
3. His `fresh_whole_suite.py`: all six mutants fail; M4 by the registered-vocabulary test and M6 as a named schema failure on its row. His whole-suite scripts of 8ba2b07, e4632b6 and 2b435e9 and `schema_replay.py`: every mutant fails, none passes.
4. `whole_suite_mutants_v12.py`: 69 of 69 behave as required, 0 bad. The 60 inserted mutants (every earlier one, his M1 to M5, P17a and I17a to I17g) each fail the unchanged suite with a summary line and no crash; the nine malformed declarations, his M6 and P17b and P17c among them, each stop the command line with a named Static failure and write no output.
5. `first_reviewer_fresh_attacks_v12.py`: 0 misses of 24, after the two repairs it prompted (section 5, item 11).
6. `reviewer_cases_v10.py`, `first_reviewer_fresh_attacks_v10.py`, `recipe_cases_v10.py`, and the 8ba2b07, e4632b6 and 2b435e9 scripts: the same verdicts and exits on both trees; every output difference is a refusal now also named by the operand contract, or a line number. `fuzz_schedules_v10.py` on seeds 7 and 23, 800 schedules: no crash and no broken invariant. `fuzz_histories_v11.py` on seeds 1, 2 and 3, 1,500 histories: no crash and no broken invariant, every tamper and policy change refused by name.
7. The verifiers in `../../scripts/`: `cage_zero_check.py`, `cage_projection_check.py` (8 of 8 regression cases), `flip_price_check.py` and `kurtosis_replicate_check.py` print "all checks pass"; `se.py` reproduces PLAN's section 6 table. His `cage_certificate_fp16.py`, `flip_edge.py` and `grouping_counterexample.py` give the values the repaired text now states.
8. Every relative link in the repository's markdown resolves, and the registered vocabularies agree between `shared-rules.md` and `inventory.md`.

## 8. For the second reviewer's check

1. Rerun fresh_interactions.py, extra_operand_cases.py, auxiliary_operands.py and fresh_whole_suite.py on this commit; every invalid case and all six whole-suite mutants should now fail by name.
2. Attack the operand contract: a model operation with a missing or extra operand, a task wrongly registered as reading only its reference, and a selector reading another panel.
3. Attack the policy identity with any table not named here, and the registered vocabularies through the text.
4. Rerun research_a_cage_witness.py and cage_certificate_fp16.py against the repaired verifier.
5. Confirm or return each of the nine entries awaiting you.

**Erratum (consensus 18).**

- Filing: in his review and support files, `full_read/` means `integration-review-64e1945-second-reviewer-support/full_read/` and `code_support/` its `full_read/code_support/`. In the reading notes, `full_64e1945/` means `full_read/`, and the FP16 cage witness cited as `support/cage_certificate_fp16.py` is `full_read/research_b_support/cage_certificate_fp16.py`.
- `crosswalk_check.py` regenerates the compact records from source before reading them, so it checks source against source; the archived records were separately shown byte-identical to a regeneration from the exact commit.
- Coverage method labels describe the chunk group, not each file: line coverage is verified, the per-range method is not, and table-mode verification starts at line 2.
- `integration-review-64e1945-second-reviewer.md`, line 297, and `full_read/full_read_findings.md`, line 67: the cited PLAN line is 13, not 17.
- `integration-review-64e1945-second-reviewer.md`, lines 22 and 229: no root-reader notes file was delivered; root findings appear only in `full_read/full_read_findings.md`.
- Line 79's "0 misses of 24" is no evidence for the history-schema repair: K19 and K20 tamper a copy of an unissued schedule, so they are refused by provenance and, with that rule deleted, pass through Python's own TypeError; K5, K7, K8 and K12 name only a node and survive the deletion of any single rule.
