# Consensus 9: the second reviewer's adversarial review of d47cbc8

The second reviewer reviewed commit d47cbc8 adversarially (`integration-review-d47cbc8-second-reviewer.md`, with his scripts and logs in `integration-review-d47cbc8-second-reviewer-support/`). His central finding: the three-relation design was right, but its implementation checked the graph against registries filled by the same declarations, with silent defaults, an open role set and unrestricted declassifiers, so 27 of his 28 broken graphs passed the static check and 20 passed the whole suite. He also found baseline defects that need no mutation: a blocked LFM2 scorer held LFM3's score forever, a failed qualification still let a Qwen file stand in for an LFM child, family-map discovery sat in the development role, and the qualification rule carried a parent guardrail the rulings never set. The first reviewer reran both scripts, checked each finding at its source, rebuilt the checker on a separately reviewed contract, ported every mutation of this and earlier rounds, and audited his replacement text before using it.

The review was filed with three name-safety edits (a repository link removed, a reviewer's product name replaced by "the first reviewer", one dash replaced); his checksum file is not filed, since the filed text differs from the hashed copy by those edits.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit and the owner acknowledges it (PLAN_CLOSED, `../plans/shared-rules.md`, section 2C, item 9).
2. No build specification is written before then.
3. Odds are unchanged.

## 2. How each claim was verified

1. `audit.py` and `arithmetic.py` were rerun on the extracted d47cbc8 archive. Both outputs matched his logs exactly.
2. C4 was checked at its source, `rulings-2-comparison.md`, section 9A: D3 item 2 and D5 set the 3-point guardrail against the predecessor and the lineage anchor, and D14 adds no reference. The parent guardrail in conversion section 2B was the first reviewer's invention. Its arithmetic was rechecked: if every benchmark is at least its parent minus 3 points, retention is at least 100 × (1 − 3/58.24) = 94.85%, not 70%.
3. Each baseline schedule he reported (C1, C5, C6, H5, H9) was reproduced on the d47cbc8 graph before the rebuild.
4. All 28 of his mutations were ported to the rebuilt checker by name (R01 to R28), with the earlier rounds' 35 (E01 to E35) and 20 new ones (N01 to N20). Each is run twice: as submitted, and with every generated contract table regenerated from the broken graph, where the named hand-written rule must still reject it. All 83 pass both runs.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| The contract | `contract.py` is a separate obligation catalogue the graph is checked against entry by entry, with no defaults: per-node role, scope, operations, campaign, outputs and floor; typed inputs; an exact policy per non-pass edge; declassifier and receipt contracts; hand-written role set, flow matrix, operation rules, data-consumption rules, role pins, floors, optional dispositions, crossings, version chains and capability lists. Its hash is recorded in `contract.sha256` | `../plans/contract.py`; shared 2C item 9 |
| Requests and receipts | Each A4.5 cohort and each family's primary transfer is a request with a restricted disposition: scientific evidence, or an explicit operational disposition when the scorer is blocked or fails; the receipt reads only that disposition and has one fixed status-free schema. LFM3's score, each family's comparators and floor, and A4.7 consume receipts only | Shared 2C item 9; conversion A4.5, A4.7, A5; graph REQ, DISP, RECEIPT |
| Information flow | A closed role set with a source-to-recipient matrix that is itself checked; the protected manifest, exclusion lock and screens in a steward-private role with opaque public receipts; every admission is a declassifier with listed recipients and fields; protected operations pinned to their roles; the R row says agents receive only the status-free envelope | Shared 2C item 9, section 3 rows; contract FLOW, DECLASSIFY, OP_ROLE, NODE_ROLE_PIN |
| Family map | Family map work in its own LFM2 and LFM3 contexts; only structural facts cross to the frozen adapter; no semantic family result reaches Track A until both first transfer requests have terminal dispositions | Conversion A5 item 1; map B13 item 6 |
| QUAL | Back to the rulings: retention bound at 70% with D3 item 2 and D5 guardrails against the formula anchor and predecessor; parent contrasts reported, never a guardrail without a new owner ruling; an unscorable anchor leaves QUAL and its rungs open with no substitute. The rounding and covariance floors are scored separately, and the covariance score alone is the anchor | Conversion 2B and A4.1; D14; D15 |
| Family scope | Strict-file inputs, archives, atlases, parent paths, B11, child maps, H and replication instantiated per family; edges across families or lineages rejected unless registered | Shared 2C item 9; map B10, B11; graph scope rule |
| Replication and archives | A replication target per awarded claim and family; replay and fresh replication as distinct jobs with their own scores and T7a and T7b per claim; every scored strict floor and cohort member emits an archive; a parent archive feeds B10parent; a sealed audit-only score path for unscored files; released files get their own typed input and child map | Conversion A6; map B10, B11 |
| H | Per family, with the restricted claim registration in the adjudicator's context, family integrity, and the broad claim joining the R evidence of the same cohort | Shared section 3, rule 11 |
| Admissions | Distinct typed certificates per family, split and purpose; generated targets only from their batch's descendant screen; on-policy batches as a registered generate, score, screen, admit, train sequence | Shared section 3, rule 5; conversion A3.3 |
| Race and reserve | A frozen design inventory and a complete-design join for T3; the reserve audit in its own context, once; a fresh panel and selection lock for A4.7; regret estimated only on the comparable candidate set | Conversion A1.4, A4.4, A4.7 |
| Recovery | Candidates and checkpoints typed by lineage and stage; each later stage takes only its own lineage's selected certificate; anchors, predecessors, selection and confirmation per lineage | Conversion A3 |
| Map | B4 split into a per-site basis step and measurement; closed site universes and complete-set joins; native wiring as a static certificate with separately measured coverage; mixed stages declared by operation; the joint-power illustration; the convolution row and I44 reworded | Map section 4 item 6, B4, B7, B8, B13; ideas |
| Optional steps | Proxy pilots, forward ladder, start P1, a later race stage, the first parent measurement, labels and semantic wiring are attempted or closed as UNAVAILABLE, and hold nothing | Shared 2C item 9; contract OPTIONAL |
| Registers and specifications | Historical cells marked non-operational where they conflict with the plans; the ruler's teacher rule; disposable logs alone expire; S4's cosine and width rows | Ideas, trials, ranked-work, ruler specification, S1 to S4 |
| Inventory | The asset-class schema must be exhaustive before planning closes; artifact classes kept distinct | Inventory head |

The checker now reports three results separately: static conformance plus rules; 3 readiness rules and 40 lawful-schedule scenarios, with a noninterference test across pass, fail, technical failure and never-run; and a synthetic instance harness for identity joins, complete sets, version chains and receipts. 146 checks pass. It is still not the production gate.

## 4. Where the second reviewer was wrong, or partly wrong

No error was found in his findings, his mutations or his arithmetic. Where his replacement text was not adopted word for word:

1. **T8's guardrails.** His QUAL paragraph said T8 uses "its explicitly ruled guardrails" without naming them. The plan now says T8 uses the same D3 item 2 guardrails against its anchor and predecessor, which is what D3 and the trophy row state. Confirm.
2. **Declassifier ports.** He proposed a typed port graph that never declassifies a whole node. The rebuild keeps declassifiers as nodes, each with an exact contract of sources, recipients and released fields. Whether that is enough, or ports are needed, is for his review.
3. **Noninterference scope.** He asked for traces varying artifact ID, content field and timing. The repository checker models statuses only; those variations are placed in the production gate's negative tests (shared 2C item 9). Confirm that split.
4. **T7's scope.** He asked whether T7 covers T6 or a rung. It covers the awards D7 and A6 name (T4, T8, T5a, T5b), unchanged.

## 5. Where the first reviewer was wrong

1. **An invented guardrail.** Consensus 8 added a parent guardrail to QUAL and called it D3 and D6. It was in no ruling, and it would have demanded about 95% retention where the owner chose 70%.
2. **A scenario that missed its own claim.** The test named "LFM3 goes on" checked LFM3's conversion, not its score, and the technical-failure test forced a scorer whose prerequisites already passed. The promised path never existed.
3. **Registries called independent that were not.** The campaign and operation registries were filled by the same call as the edges, and missing operation rules and floors defaulted silently (to Qwen's floor for an LFM child).
4. **An open protected manifest.** The protected item manifest and exclusion lock sat in an open role, declassifiers were unrestricted, and the noninterference test flipped only pass and fail.
5. **Lost family scope.** With qualification failed, an LFM child map still passed on a Qwen file.
6. **Found while building this round.** The new rules caught defects the old checker had let through: five Qwen scorers did not rest on lock F0; three packing jobs (A4.4pilot, A4.7 and the replications) did not rest on the codec; the LFM replications lacked their family's pinned teacher; and A4.7's selection fed back into RECIPE_SEL through the receipt without being a registered version chain. Each is fixed. The contract's own first draft claimed review by both reviewers before he had seen it; it now states that his entry-by-entry review is pending.

## 6. For the second reviewer's check

1. `contract.py`, entry by entry: its generated tables (nodes, inputs, edge policies, declassifier recipients) and its hand-written rules. Planning cannot close until he has reviewed it.
2. The two-run mutation method and the 83 mutations; fresh negative cases, including ones that edit the contract's hand-written rules.
3. The receipt and disposition design, the role set and flow matrix, and items 1 to 3 of section 4.
4. The replacement text listed in section 3.
5. One known open gap: the inventory's asset-class schema is not yet exhaustive (inventory head, M4). It must be before planning closes.

**Erratum (consensus 18).** Line 16: the guardrail row is in section 9 of `rulings-2-comparison.md` (the table row at line 206); section 9A is in `rulings-2-second-reviewer.md`.


## Erratum (consensus 20): the earlier mutations ported, and later edits to the filed support files

- Line 18: the d47cbc8 checker ran 39 earlier mutations (the first reviewer's eleven, the second reviewer's eighteen and ten new ones; that commit's `docs/plans/workflow.py`, lines 987 to 1066, as `consensus-8.md`, line 22, says). E01 to E35 do not port all of them. E01 to E25 and E27 to E35 carry 34 of them, under the same or reworded names; E26 (a child using the parent's floor across families) is new. Five earlier mutations have no E case: "receipt from a trophy", "the original Boole score anchors the projected lineage", "a packer and its X2 registration removed together", "cond on an unconditional decision" and "disp used outside a receipt endpoint". Attacks on the same rules are among the second reviewer's own d47cbc8 cases ported as R28, R15 (the same attack under the same name), R26, R23 and R25. "All 83 pass both runs" holds for the 83 cases run; it does not show that every earlier mutation was carried over unchanged.
- Line 5 concerns the review text. The support files `integration-review-d47cbc8-second-reviewer-support/audit.txt` and `prior_api_replay.txt` were filed as delivered, byte for byte. They were edited later, in the consensus 18 commit (now 6340180): absolute scratch paths were shortened in `audit.txt` line 1 and `prior_api_replay.txt` lines 1, 95 and 98. The history rewrite carried the edited bytes into every earlier commit. No record noted the edit, so the delivered checksum file no longer matches these two files.
