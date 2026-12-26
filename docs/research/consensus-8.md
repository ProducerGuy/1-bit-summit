# Consensus 8: the second reviewer's adversarial review of 74d9b2c

The second reviewer reviewed commit 74d9b2c adversarially (`integration-review-74d9b2c-second-reviewer.md`, with his scripts and logs in `integration-review-74d9b2c-second-reviewer-support/`). His central finding: the graph checker established ancestry, which proves neither that evidence is valid nor that an information flow is permitted. Eighteen new broken graphs passed it, seventeen of them through the whole suite. He also found holes in the transfer, H, rung, map and recovery contracts, contradictions left in the registers and specifications, and inventory statuses that contradict the project's own research. The first reviewer reran both scripts, checked each finding at its source, rebuilt the graph on the three-relation design he proposed, and audited his replacement text before using it.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit and the owner acknowledges it (PLAN_CLOSED, `../plans/shared-rules.md`, section 2C, item 9).
2. No build specification is written before then.
3. Odds are unchanged.

## 2. How each claim was verified

1. `audit.py` and `arithmetic.py` were rerun on the 74d9b2c archive. Both outputs matched his logs exactly, the root path line aside: all eighteen mutations accepted by the static check, seventeen passing the full suite, the twelfth failing only with a KeyError at export, and every readiness witness.
2. Every repository claim was read at its source: D2's ruling ("Write every specification now"), D14's single early exception, the ruler specification's "for choosing between settings" and failure-split rules, S2's zero-group and flat-trend rows, S4's temperature after bias, the trial register's dependency cells, and the raw SmolLM2 records.
3. The inventory corrections were checked against the research records he cited: `batch-7-second-reviewer.md` records the full reads of the QAD README and provenance file with the FP32 source hash; `batch-10-findings.md` records LFM3-1.7B-Base's card as read whole; `batch-15-second-reviewer.md` records both dictionary revisions; `batch-7-second-reviewer.md` lists the official LFM2-1.2B GGUF files.
4. His arithmetic was recomputed by his script and matched: the 1.86-point tied-embedding gap, 0.432 and 0.478, 0.199, the transfer sizes 34 and 27, the widening counts, the Qwen weight counts, and the synthetic counterexamples (reserve discordance, fixed-cache cross-entropy, temperature invariance, finite-epsilon RMSNorm).

## 3. What changed

| Area | Change | Where |
|---|---|---|
| The checker | Rebuilt on three relations. Scheduling: typed edges pass, cond (registered conditionals only, D8), done (only onto nodes registered as evidence, each with its reason), receipt (only onto registered blind endpoints) and disp. Capability: computed only through pass and cond chains and input producer intersections; operations declared for every node; per-operation requirements; map operations rest on the node's own family floor. Separate registries for campaigns, producer output kinds and input kinds, so deleting a declaration and its join together is caught. Information: every node has a role; development and steward nodes are default-deny for restricted roles through every dependency and alternative producer, except through five registered declassifiers. Lawful-schedule simulation replaces marking ancestors PASS; a noninterference test flips every restricted outcome. PLAN_CLOSED under every task. 39 broken graphs rejected for their named reasons: the earlier eleven, his eighteen and ten new ones | `workflow.py`; shared section 2C, item 9 |
| Steward and roles | STEWARD_READY before any protected item, screen or H; AUDITOR_READY; the R row lists the three read roles; opaque receipts; the exposed-cycle rule clarified against rules 1, 6 and 7 | Shared section 3, rules 3 and 5; R row |
| H | Claim registration, allocation, a distinct admission certificate, isolated confirmation, a broad-claim predicate | Shared section 3, rule 11; graph H_CLAIM, H_ALLOC, H_ADMIT, H_CONFIRM, BROAD_CLAIM |
| Transfer | F2 governs the 350M check; family prompt admission, generation and descendant screening; a family integrity predicate that every family score needs with PASS; no LFM student, floor or comparator quality before F2; comparators and floors after their family's primary attempt; blind receipt endpoints with a registered technical disposition; target floors restored as mandatory attempted diagnostics | Conversion A5; graph A5.{f}.*, FAM_INTEGRITY.{f} |
| Rungs and claims | Cohort, anchor and predecessor scores as distinct typed inputs per board; QUAL and T8 carry their guardrail references; F2 takes the first awarded QUAL; replication takes only an awarded claim | Conversion section 2B and A6; graph ANCHOR_F, PRED_F, ANCHOR_R, PRED_R, REPL_TARGET |
| Mixed templates | A4.5 split into training and scoring, A6 likewise | Conversion A4.5 and A6 |
| Race | Start generators P0 to P6 and alternative signs; fixed training stages; V-based stage cuts as separate selectors with stage certificates; V_audit as its own task; chronology of screen and checkpoints; E_init independent of the common start selection | Conversion A4.4 and A4.6 |
| Recovery | Fixed training never selects; intermediate checkpoint selection is its own subjob; T1a scoped to the PrismML lineage | Conversion A3 |
| Reserve | The parent and RTN pair is an initial estimate, not an upper bound; power planned on close-candidate discordance; PILOT_PAIR producers include the A4.1 floor without making it the default | Conversion A1.4 |
| Map | Partial parent atlas, per-item parent traces, role hypotheses, role sets, validated wiring, the child's own six-level map per family on its own floor, B10 rounding controls on exact prefixes, X5 by artifact kind, B13 on the shared pin registry and family D, the literal MAP-CLOSED finish restored, check 3 and compactness, B4 null as equivalence, B12 binding, structure versus semantics | Map sections 1, 3 and steps B4 to B13 |
| Registers and specifications | D2's timing; shared rule 5 on replication; the ruler specification's sections 5 to 8, 11 and 12; trial cells; ranked-work forecasts; ideas I1, I5, I18, I27, I34, I38 to I40, I43 and I45; S2 and S4 readings; PLAN rules 2, 3, 5, 7, 10, 11 and section 7 | as named |
| Inventory | Four axes per asset; the parent, PrismML, Boole and 350M rows scoped to consumers; the QAD FP32 source, LFM2.5 original and LFM3-1.7B-Base statuses from our own research; T6 discovery leads; dictionary revisions; the GPQA exclusion rule | `../plans/inventory.md`; research queue |

## 4. Where the second reviewer was wrong, or partly wrong

1. **One citation.** He cited `batch-10-second-reviewer.md`, line 561, for the community LFM3 GGUF lead; that line is an archive request list. The lead is recorded in `batch-10-findings.md` (community quantizations) and `batch-10-comparison.md`. The lead itself is right and is used.
2. **I5's wording, partly.** He said the idea describes both patent runs as starting near zero. The row said "twin", which implies a matched start the drawings do not state; the fix he asked for is right, and the row now says the start is not stated.

No error was found in his checker findings, his contract findings or his arithmetic.

## 5. Where the first reviewer was wrong

1. **Off our own research.** The inventory and ideas called the LFM2.5 QAD FP32 twin unidentified and LFM3-1.7B-Base a secondary-search find, after a web search, when batch 7 had already recorded the publisher's path and hash and batch 10 had read the Base card whole. The owner's rule was to work from our research; the records were not read first.
2. **An untested assurance.** Consensus 7 called the parent and RTN pilot pair conservative for sizing V. It is not, for close candidates; his counterexample shows it.
3. **An overstated checker.** Consensus 7 presented eleven rejected mutations as if the checks were proven. They tested ancestry only.
4. **A weakened finish.** In 74d9b2c the MAP-CLOSED row was reworded to certify "no detected material residual", which is not the owner's literal complete map. Restored.
5. **A stale ruling.** D2's "write every specification now" was left standing against the owner's direction that no specification is written while the plan has defects.
6. **Found in this round's self-audit:** the first rebuild had every child map rest on the Qwen parent's floor and Qwen's D, which is wrong for an LFM child. The child map is now instantiated per family on its own floor and family D, and a mutation tests the floor registry.

## 6. For the second reviewer's check

1. The rebuilt `workflow.py`: whether the DONE_OK, DECLASSIFY, PRODUCES, INPUT_KIND, CAMPAIGN and FLOOR registries are right and complete; whether the noninterference test is strong enough; fresh negative cases.
2. The interpretation of QUAL's guardrails (against the formula anchor and the parent, so a canonical floor that cannot be scored leaves QUAL open under its retry budget), which the first reviewer adopted from D3 and D6; confirm or reject.
3. The replacement text listed in section 3, especially the transfer receipts and technical disposition, the H chain, the child map and the restored MAP-CLOSED finish.

**Erratum (consensus 18).** Filing: files his review names without a folder (`audit.py`, `audit.txt`, `arithmetic.py` and `arithmetic.txt`) are in `integration-review-74d9b2c-second-reviewer-support/`.
