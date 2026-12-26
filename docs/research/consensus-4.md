# Consensus 4: the review of every decision made by one reviewer alone

After consensus 3, the first reviewer made four commits without the second reviewer (47622c1, 1fdc23f, b00ea3d, 5d9cb08): the rulings of decisions D1 to D15, the implementation of the readiness corrections, a new inventory of external assets, pass tests for 18 steps, and a section on how an agent treats the plan. Consensus 3 had said no further plan review was needed. That was wrong: the parts written by one reviewer alone were the least checked part of the plan, and this review found defects in most of them.

The second reviewer reviewed the repository at commit 5d9cb08 (`decision-review-second-reviewer.md`, with its executable checks in `decision-review-second-reviewer-support/`). The first reviewer verified each claim at its source and adopted the review. This file records what was verified, what changed, where each reviewer was wrong, and what remains open.

## 1. Verdict

1. The combined scientific strategy stands. No further competing plan is warranted.
2. The three static foundation builds start now, in parallel: B1 (byte inventory), A1.2 (codec and fixtures) and A1.3build (synthetic ruler). Each begins with a build specification approved by both reviewers (`../plans/shared-rules.md`, section 2E).
3. No model job runs until the production gate exists and has passed its negative tests. `workflow.py` is a simulator of the graph, not the gate.
4. Scientific odds are unchanged: no model has been measured.

## 2. How each claim was verified

1. **The graph.** The second reviewer's `check_review.py` was rerun on the 5d9cb08 archive and reproduced every line of his `checks.txt`: eleven model-executing tasks with no run authorization among their ancestors (B3, A1.2c, A2.3pre, A1.3score, A1.5, A1.4, A2.3, A2.4, A4.1, A4.1Lf, B5native), A1.2c without D1, `ready()` accepting NOT_APPLICABLE on any pass edge and a FAIL on D8, the map race ready before any X4 or training text, and the arithmetic (2.926405 and 4.558580 standard errors per δ; 3,744, 6,621, 7,487 and 15,252 documents; 10.5074 and 2,627 for the reserve; the re-tie optimum 2.5 at cost 6; the covariance example 2.8 against 2, error 3.6 against 10).
2. **Line references.** Each was read at 5d9cb08: D2 still said each run needs its own approval while its ruling said campaigns; A1.3 item 4 measured the ruler correlation with no restriction; A1.6 item 3 kept the stale 0.50 standard error; A4.1 wrote floors with and without the fold, so D15 named no unique anchor; A4.1's pass test needed a score although A4.2 needs none; A3.1 said "signs unchanged" and used a ruler slope to move to A3.2; A4.4's pass test let every arm go unrun; A4.6's outcome named only arms E and F; S1, section 6 released low-recall prompts for scale-only training and chose text from the baseline failure split; PLAN row C165 cited section 8 for decisions in section 9 and listed only D1 to D13; the research queue still said the plans were with the second reviewer.
3. **The S5 hierarchy.** `batch-4-pair-search-comparison.md` already ordered S5: the two released Qwen children first, then the ternary reproduction, then the weaker pairs. The inventory had flattened them into one list run "unchanged" through S2's PrismML-specific acceptance.
4. **External assets.** Stored copies of the Hugging Face cards (October 2026) confirm that `precision-numerics/Boole-1.7B-GGUF` exists, that both Boole cards link to `PrecisionNumerics/boole-demo`, that the GGUF stores the embedding and output matrices separately, and that `prism-ml/Bonsai-1.7B-mlx-1bit` exists and stores twice the scale and a bias of minus the scale. The GitHub API still returns "not found" for the demo repository on 14 December 2026.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| D2, D3, D7, D8, D12, D13, D15 | The second reviewer's amended texts adopted as the joint rulings; D1, D5, D6, D9, D10, D11 and D14 gained his clarifications | `../plans/shared-rules.md`, section 9 |
| Authorization | Every model-executing task has a direct, scoped run authorization and checks D1; a static task needs none; ten campaign templates | Shared section 2C item 9; `../plans/workflow.py` |
| Readiness rules | "pass" accepts PASS only; a conditional decision edge alone accepts NOT_APPLICABLE; "done" accepts only a valid terminal outcome; a retry needs remaining budget | Shared section 2C item 9; `workflow.py` |
| Graph | B8 split into first campaign, role, site, confirmation and all-56; B7 into structural and semantic wiring; A3.3 into early and late; A4.4 into specification and pilot; A2.4's admission decision; X4_READY; X5 per file; RTN comparator; T6 per LFM target; B13 benchmark paths per family; MAP-CLOSED needs every level on one version | `workflow.py`: 127 nodes, 280 dependencies, 42 forbidden and 35 required dependencies, every model task authorized, 6 readiness tests, 18 scenarios |
| Day-0 bootstrap | Bootstrap manifest, build specifications, path configuration names, toolchain receipt, block states | Shared section 2E |
| Exposure | An exposed lineage never trains on R prompts and never claims R unseen | Shared section 3, rule 7 |
| Agent doctrine | An expected negative result is not an erroneous instruction; the report classifies each finding | Shared section 8 |
| Pass tests | All 18 new pass tests rewritten so a scientific result is never required for a task to finish, and a task finishing never awards a trophy | `../plans/conversion-track.md`, `../plans/map-track.md` |
| B1, A1.2, A1.3build | Every question a fresh agent would have asked, answered in the step | Map B1; conversion A1.2 items 6 and 7, A1.3 item 5 |
| Inventory | An admission registry with statuses; the four training sources QUARANTINED (OpenScienceReasoning-2 not admitted); S5 in three tiers; MLX packaging and Boole's GGUF added; the demo repository's status stated as found; llama.cpp pinned by commit; generated assets registered | `../plans/inventory.md` |
| Own data generators | Built in parallel so training never depends on an external set passing the screen | Conversion A1.5, items 8 and 9 |
| S1 | A frozen detection contract; no release of failed-screen prompts to any arm; thresholds as whole-source rejection triggers | `../specs/s1-tool-data-screen.md` |

## 4. Where the first reviewer was wrong

1. Consensus 3 declared that no further plan review was needed, and then four commits of decisions went in unreviewed.
2. The graph claimed every model run checks its authorization; eleven did not, and the graph's own tests could not see it.
3. The S5 pairs were set against PrismML's historical fingerprint, which a different pair should not reproduce, and the research's own priority order was dropped.
4. Several new pass tests required scores the steps cannot have yet, or counted a task as finished only if every arm ran; some required work the step does not need.
5. The inventory called itself exact while no revision was pinned, let a differing download become the parent silently, called the demo repository "not found" as though that settled it, and called the HF1BitLLM entries "confirmed" from a search result.
6. D8 assumed two stored matrices mean a two-matrix teacher; D15 named no unique anchor; D7 dropped the cross-platform clause.

## 5. Where the second reviewer was wrong or partly so

1. **The date.** The inventory's 14 December 2026 is the date of the search, as the inventory records it. His underlying point, that the line overstated what a search result shows, was right and is fixed.
2. **The demo repository.** His indexed copy of its README could not be reproduced: the GitHub API returns "not found" today. Both model cards do link to it, so the entry now states both facts and leaves the current status to be checked on acquisition.
3. **When the owner downloads.** His text limited owner downloads to the next authorized stage. The owner has chosen to stage assets early while access is open. His own admission rule separates acquisition from admission, so early staging is kept: acquisition is the owner's choice, and only admission gates use.

## 6. Added by the first reviewer, for the second reviewer's check

1. **LFM benchmark paths before F2.** The LFM parents are scored only after lock F2, so the LFM maps' level 5 depended on conversion qualifying. The graph now has the evaluator produce each LFM parent's generations into the audit context, sealed from Track A on the same terms as the target maps, under a separate approval (AUDIT_AUTH_LFM), not yet given.
2. **Ten authorization templates** (reference parity, data generation, pilots, diagnostics, recovery, race, evaluation, map, transfer, replication).
3. **B8.role** as a predicate any site campaign can emit, so a failed first campaign blocks no role certificate.
4. **T6 per LFM target** as separate predicates, so the trophy table's LFM option has evidence of its own.

## 7. What the owner needs to know

1. One more model to stage: `prism-ml/Bonsai-1.7B-mlx-1bit` (S2 compares every packaging PrismML publishes).
2. `precision-numerics/Boole-1.7B-GGUF` may duplicate the GGUF already inside `precision-numerics/Boole-1.7B`; the agent compares hashes on first use.
3. Three of the four training-prompt sources may be staged into quarantine: OpenMathReasoning, OpenCodeReasoning, and a FineWeb-Edu sample once A1.5's specification names which. Staging is not admission; none is training text yet. OpenScienceReasoning-2 stays held.

**Erratum (consensus 18).** The decision review prints rounded operands; its stated values use exact normal quantiles (`decision-review-second-reviewer.md`, line 45).
