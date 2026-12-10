# Consensus 1: the execution plans

The second reviewer reviewed the revised plans at commit `284130d` (`revised-plan-review-second-reviewer.md`, with `revised-plan-review-second-reviewer-support/`). His verdict: approve them as the governing architecture, start the foundation work, and fix named defects before the work they affect, without authorizing autonomous training yet. The first reviewer verified every finding and adopted all of them. This file records where the two reviewers now stand together and what is left for the owner.

## 1. How the review was checked

1. His `checks.py` reruns to output identical to his `checks.txt`. His archive hash matches the archive he was sent.
2. Every line he cited was found at the commit: B1 waiting on D1; A1.3 not depending on F0; F2 including the map procedure of B13; B9 widening "on discovery data" against section 3F; arm Q accepting moves on held-out development text; the two-seed rule in B5.
3. He read the three plans and the review comparison in full and recorded what he read in part. That meets the standard this time.

## 2. Agreed and adopted

| Area | Change | Where |
|---|---|---|
| Ruler isolation | A freeze lets the scorer score a file and never gives a development agent the item results, before or after. Exposure is declared. An R-influenced recipe needs a fresh H panel for independent confirmation. The ruler is never enlarged. Separation kept by worktrees, a scorer context, an allowlist and a read manifest | `../plans/shared-rules.md`, section 3 |
| Gate checker | Schema and checker committed before the first job of each type, with nine negative fixtures; the reader refuses unlisted inputs; the screen run by a data-steward role that returns opaque IDs | Shared rules, sections 2C and 3 |
| Approvals | D2 gains a campaign-level option: the owner approves a frozen campaign and its branching rules once | Shared rules, D2 |
| Locks | F0, F1 and F2 written at three times, none waiting on a later one. F2 no longer includes the map procedure, so a plain recipe never waits for the map | `../plans/conversion-track.md`, A1.6 |
| Codec | Lossless import of the released file separate from the canonical strict writer; zero-scale sign bytes; every legal layout listed | A1.2 |
| Selection | V_audit, a third panel, measures selector regret; the query limit counts every branch | A1.4 |
| Sign repair | Arm Q accepts moves on T_inner, a disjoint part of T, never on D, V or H; D screens fixed checkpoints only | A4.4 |
| Starts | Starts and optimizers crossed from the first comparison; every start meets a latent and a discrete or compensating optimizer before any cut; a direct sign-and-scale fit added as start P5 | A4.4 |
| Map-guided race | A sign-level repair arm and an effect-targeted start, each with native-sensitivity, random, shuffled and equal-budget controls | A4.6 |
| T4 power | 90% power at a true difference of zero needs a standard error of at most 0.432 raw points under the two-sided interval | A4.5 |
| Transfer | Both targets frozen together at F2; each target's strict no-training floor scored after F2 | A5 |
| Byte inventory | Static byte work waits for nothing | `../plans/map-track.md`, B1 |
| Parity | Tolerances, instrumentation and precision written before the parity test; floor measured after parity | B3 |
| Ledger | Built on native terms first; every operation outside the 56 sites has an entry; the sum's order and replay error stated | B5 |
| Seeds | Seed agreement is stability evidence, not a requirement; a single-seed role counts with causal evidence | B5 |
| Closure test | Paired excess KL over the rounding control, with a margin fixed in advance (D12); output-null residuals never counted as explained; one inventory per site with six disjoint states; structural functions count as explanations of their operation | Section 3C |
| Widening | Discovery widening and confirmation widening separated; parameters frozen before confirmation; repeated looks spend an error budget | Section 3F, B9 |
| Parent paths | The parent's benchmark paths wait for the parent's pinned generations and an audit authorization, not for any conversion freeze | B10 |
| Damage gauge | Needs an intervention-validated parent inventory; two axes, mechanism and function | B11 |
| LFM procedure | Frozen early, independent of Qwen's semantic completion, in versions | B13 |
| Owner decisions | D11 (what MAP-1BIT certifies) and D12 (the map's thresholds) added | Shared rules, section 8 |

Four items from the second reviewer's own plans are adopted with them. Both reviewers recommended these in the last comparison:

- the bottleneck ladder (A4.1);
- the proposed starting settings, so no setting is put to the owner (A4.4);
- the verified-answer objective arm (A4.4);
- the early recovery lane, with Boole recorded in four states (Phase A3).

## 3. First reviewer's mistakes, found by this review

1. **Arm Q optimized against held-out text.** Accepting each sign move on the loss over held-out development text turns that text into training data. This was the most serious defect left in the plans.
2. **Sealing the ruler only until a freeze.** Across a ladder of rungs, a later cycle would adapt to the earlier cycle's ruler failures.
3. **Cross-track holds.** F2 waited on the map procedure freeze, and the parent's benchmark paths waited on a conversion freeze. The second would have let a conversion failure block the map's finish. The first reviewer had criticized the second reviewer's plan for holding LFM mapping on Qwen's finish, while his own plan held transfer on a map freeze.
4. **Incoherent odds.** T2 was given 95 against T0's 80, and MAP-M2 90 against MAP-FIRST's 85 and MAP-M1's 92, though each depends on the other. Corrected to T2 78 (97 given T0) and MAP-M2 85.
5. **The floor comparison ignored the candidate's uncertainty.** A point estimate against the floor's upper bound can pass a candidate worse than the true floor.
6. **Smaller.** B1 waited on D1 against D1's own text. B9 contradicted section 3F on widening. The lock order could form a cycle if written as one preregistration. Seed agreement was made a requirement.

## 4. Second reviewer's review

- **Credit.** He gave a full reading of every plan and a verdict per step, each with text that can be pasted in. He withdrew his S4 objection on the evidence. He found the arm Q leak, which neither reviewer had seen. He admitted his own odds were incoherent. He held to the owner's finish while proposing the thresholds that make it testable.
- **Errors.** None material found. He reviewed `284130d`, not `7a5ba5d`, so he did not address D9 and D10. His recommendations match the options both reviewers already favour there: T0's historical comparison as a diagnostic, and a parent-trained stand-in where no published dictionary fits.

## 5. Where the reviewers stand together

1. **The base.** The revised plans are the governing architecture, with the amendments above.
2. **Next review.** It is of concrete run specifications and rejecting gate checks, not another rewrite of the plans.
3. **Foundation work** that runs no model can start once the owner approves: the byte inventory (X0), the codec and its fixtures, S2's configuration check, the data and access contract, and the draft of lock F0.
4. **Trophies.** They stay fixed. Methods stay open to challenge.
5. **Odds.** No measurement exists, so the project-level judgments are unchanged.

## 6. The owner's decisions

1. Confirm the base plan.
2. D1 to D12 in `../plans/shared-rules.md`, section 8. New this round: D2's campaign option, D11 and D12.
3. Approve the foundation work of section 5, item 3.
