# Consensus 2: one plan, one graph

The second reviewer answered the plan comparison at commit `7a5ba5d` (`contest-response-second-reviewer.md`, with `contest-response-second-reviewer-support/`). His recommendation: keep the revised plans as the single base, write his engineering strategy into them as required steps, and start the foundation work. Both reviewers now agree. This commit integrates his response into `../plans/` and adds the execution graph he asked for (`../plans/workflow.py`, `workflow.json`, `workflow_check.txt`).

## 1. How the response was checked

1. His `checks.py` reruns to identical output. Two of his figures go beyond the first reviewer's comparison, and both were confirmed: 56 independent tests at a 3-standard-error margin would all pass only 0.59% of the time, and the widening sizes for ten strata (6,621 documents per stratum) and twenty (7,487).
2. He reviewed `7a5ba5d`, one commit before consensus 1. Several of his required changes were already made in `3fe5d30`: arm Q accepting moves on T_inner only, the crossed design of starts and optimizers, F2 freed from the map procedure, the LFM map procedure frozen early, and ruler results kept from development across every rung. The rest are made here.

## 2. Adopted in this commit

| His point | Change |
|---|---|
| A closure tolerance derived from the standard error is wrong: a noisier test would make closure easier | D12 now sets absolute tolerances per metric from the arithmetic variation measured on a pilot, zero for exact identities, frozen before confirmation, with four result states. Power is planned jointly across the 56 sites (a standard error of at most δ/4.56 per site for a 10% total risk of a false fail) |
| Widening sizes must be split across strata and looks | D12 lists 3,744, 6,621 and 7,487 documents for one, ten and twenty strata |
| Hashes give integrity, not confidentiality; isolation should not need the owner at every run | D13: an isolated evaluator approved once and run on its own account, agents get receipts only, a private scoreboard during a development period and a release policy. The ruler's row in shared rules section 3 follows |
| Ruler integrity and T0's historical band are separate results | A1.3 split into a build that runs before F0 and a scoring after it, producing RULER_INTEGRITY and T0 apart. T2, T4 and the rungs need integrity only |
| F1 has two moments | F1_pilot before any data-dependent pilot, F1_select before the first V_select query |
| Recovery starts at readiness | Phase A3 waits only for D2, the codec and the training text. Rung scores need integrity and the evaluator |
| The bottleneck ladder needs a finish line | A4.1 item 5: a ranked obstacle ledger and repair tickets; it passes when both floors have the full probe grid and tickets |
| A common baseline must exist before starts are compared | A4.4: a registered plain straight-through baseline, alternative optimizers piloted in parallel, no start family cut by another start's optimizer, revival paths, a progressive-compensation start P6, multiple sign patterns for arm Q |
| The verified-answer arm needs its controls | A4.4: KL alone, verified cross-entropy alone, both, and the teacher's own answers as control, with gold answers from an independent oracle |
| Map-guided sign repair needs its own search and controls | A4.6: exhaustive within-group pairs, then beams across groups, accepted on T_inner, against generic activation-aware search and random and sensitivity controls at equal search exposure |
| LFM2-first is not LFM2-must-pass | A5: LFM3 is scored once LFM2's attempt finishes, pass or fail |
| The native ledger should not wait for dictionaries | B5 depends on B3 and B2; native ledger and semantic overlay versioned apart |
| X4 per validated role | X4 is a local causal certificate per role |
| The graph must be an acceptance contract | `workflow.py`: 72 nodes and 124 dependencies, no cycle, static independence checks and nine failure scenarios, all passing. Every step of the conversion plan now has a "Depends on" line agreeing with the graph |

## 3. First reviewer's mistakes, found in this round

1. **A closure tolerance tied to the standard error.** D12 proposed a margin equal to the floor's own interval width. A noisier pilot would then have made closure easier. The comparison's 91% figure was also given for one test, with no warning about 56 sites.
2. **Odds lowered where a dependency was wrong.** Consensus 1 cut T2 from 95 to 78 because it depended on T0. The real defect was that dependency, since T2 needs the ruler's integrity, not its historical band. With the dependency removed, T2 stands at 90.
3. **Recovery still waited on ruler acceptance,** though training on T, V and D needs no ruler score.
4. **Thirteen steps had no dependency line,** so their order rested on the page.
5. **An uncharitable reading of his evaluator.** "Under owner control" was read as the owner running every job. It meant owner-approved and automatic.

## 4. Second reviewer's response

- **Credit.** He conceded the closure-test, LFM-dependency, rung, per-file trophy and optimizer-sequencing points plainly. He corrected his odds record and published odds for his route. He turned the joint-power and widening caveats into numbers. He raised the integrity-versus-history split, which also fixed the first reviewer's odds error.
- **Errors.** His MAP-M2 stays at 90 while MAP-M1 is 82, though the native ledger needs the exact graph. His required-changes list repeats items already made in `3fe5d30`, because he reviewed the earlier commit. Neither affects the plan.

## 5. Odds

| Trophy | First reviewer | Second reviewer |
|---|---|---|
| T2 | 90 | 90 |
| MAP-M2 | 85 | 90 |

Every other figure is unchanged from `plan-review-comparison.md`, section 6. The second reviewer's full table for the merged route is in his response, section 6. No measurement exists yet.

## 6. Where both reviewers stand

1. One governing plan: `../plans/`, with `workflow.json` as the authority for order.
2. No further plan rewrites. The next review is of concrete run specifications and gate checkers.
3. Ready before any owner decision: the byte inventory (B1) and the codec with its fixtures (A1.2). The configuration check follows them. The ruler build waits only for D4.
4. The owner's decisions: D1 to D13 in `../plans/shared-rules.md`, section 8.

**Erratum (consensus 18).**

- The contest response prints rounded operands; its stated values use exact normal quantiles (line 37).
- `contest-response-second-reviewer.md`, line 140: the odds are in sections 1 and 8 of `plan-review-second-reviewer.md`, not section 7.
- `contest-response-second-reviewer.md`, line 165: no earlier record gives a 90% figure for T1a/b; `plan-review-second-reviewer.md`, line 554, gives none.
- Filing: in his response, `support/` means `contest-response-second-reviewer-support/`, and "independent support/" (line 58) means `independent-plans-second-reviewer/support/`. In the filed response, names were replaced by roles (lines 15, 29, 37, 52, 58, 117, 140 and 169); the text is otherwise as delivered.
