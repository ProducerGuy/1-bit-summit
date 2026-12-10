# Two execution plans compared

After his review, the second reviewer wrote his own plans for both tracks, built backward from the trophies, and asked that they be challenged on strategy rather than reconciled. They are filed in `independent-plans-second-reviewer/`: a start page, a shared contract, a conversion plan, a full-map plan, and a dependency graph with checks under `support/`.

This file compares them with the first reviewer's plans as revised after the review (`../plans/`, from commit `284130d`). His were written against the earlier commit `1629d1a`, so some differences he draws no longer exist. The first reviewer wrote this comparison and also wrote the plans it is weighed against. Section 5 therefore gives his plan's strengths first and in full, and the choice of base plan is left to the owner.

## 1. How his package was checked

1. **Dependency graph.** His `build_workflow.py` regenerates `workflow.json` byte for byte: 40 nodes, 74 dependencies, no cycle.
2. **Design checks.** His `verify_design.py` reproduces `verification.txt` line for line.
3. **Sources.** His recorded hashes match `PLAN.md` at `1629d1a` and the archive he was sent.
4. **Numbers.** The trophy count of 87 is correct (10 named, 5 formula rungs, 5 recovery rungs, 11 map trophies, 56 sites). There are 8,128 sign pairs in a group of 128. His widening target needs 3,744 documents per stratum. All three are confirmed by `plan-contest-comparison-support/checks.py`.
5. **Reading.** He read `PLAN.md` by sections ("targeted reading") and did not reread the registers. For a plan built from the trophies this matters less than in a review. The plan still inherits two errors from it (section 4, items 3 and 4).

## 2. Where the two plans now agree

Most of the strategy in his plan is now in both plans. Much of it came from his own review:

- The ruler decides trophies only, and nothing learned from it reaches development.
- Starts compete in the race and are not fixed. Pairs of signs are searched together, with scales refitted.
- There is no training or compute ceiling. A failed stage produces a named problem with competing fixes, not a stop.
- The recovery board and the formula board share no parameters.
- The map is built on the exact native graph. Dictionaries are candidates inside it. Closure is driven by the largest unexplained causal effect.
- Zero removal and mean removal are both run. Joint closure is tested apart from single sites.
- The finish needs all six levels. X4 can be delivered from a validated subset before closure. LFM maps use the frozen procedure, not Qwen's coordinates.

## 3. What his plan does better

Each item is something the revised plans lack or do worse. Each is worth adopting whichever plan becomes the base.

1. **An oracle ladder before the race (his A05).** On legal parent-derived files, relax one constraint at a time, compare against size-matched random restorations, and run both directions. Candidate repairs are ranked by what a legal repair can recover, not by what an FP16 oracle recovers. The revised plans diagnose only released files (S4 and the block swap) and go to the race without localizing the parent-derived damage.
2. **Starting settings an agent can run.** It gives development grids: learning rates 1e-6 to 3e-5, latent magnitudes 0.1 to 10 times a group reference, AdamW settings, objective weights, and a beam and candidate set for the sign search that grows on failure. The revised plans leave these to specifications not yet written. His rule, that the owner never adjudicates a hyperparameter, removes a whole class of questions.
3. **A verified-label objective arm.** KL to the parent plus cross-entropy on independently verified answers, scored separately on items the teacher gets right and wrong. Our plans distil the teacher only.
4. **The exact ledger from native terms.** Matrix outputs are split by input coordinate, SwiGLU by neuron, and attention by source position and head. This earns MAP-M2 before any dictionary is accepted. Our B5 still builds M2 on dictionaries.
5. **Trophy discipline.** Where a trophy as written might be unreachable for reasons outside the science, he left the definition to the owner (T0's historical band, MAP-FIRST without a published dictionary). The first reviewer had rewritten both definitions himself in commit `284130d`. That was a mistake, and both are now the owner's decisions D9 and D10.
6. **Concrete validation and widening thresholds** for the owner to approve. A role is validated when, across at least two context strata, its predicted direction holds in at least 90% of eligible cases (lower bound), with dose response and matched nulls. Widening targets a prevalence of 0.1% at a detection rate of 0.8: 3,744 documents per stratum. Our plans leave these thresholds to B8's specification.
7. **The recovery lane starts early,** as soon as the codec, data and ruler fixtures exist. It does not wait for S4. Boole is recorded in four states: its maker's figure, our ruler as released, projected into the format, and recovered.

## 4. Where his plan is weaker

1. **The closure test cannot be passed as proposed.** His check 2 passes a site only when the one-sided 95% upper bound of the excess KL over rounding is at most zero, with no margin. If removing the residual truly changes nothing, that bound falls at or below zero 5% of the time. The test demands that the stripped model beat its own rounding. He named this exact error for T8 in his review. Every MAP-L trophy and MAP-CLOSED rests on it, which helps explain his 1% for the finish. A margin fixed in advance fixes it, set from the floor's own spread. At a true excess of zero, a margin of 3 standard errors passes 91% of the time and 4 passes 99% (`plan-contest-comparison-support/checks.txt`). The revised plans are not clean here either. They compare the candidate's point estimate with the floor's upper bound, which ignores the candidate's own uncertainty. Both need the paired form with a fixed margin.
2. **The LFM maps wait for the Qwen finish.** In his graph, B12-freeze depends on B09, the joint closure of Qwen. So no LFM mapping beyond structural preparation starts until an event both reviewers put at 1% to 6%. The revised plans freeze the map procedure before Track A's lock F2 and map each LFM parent from then on.
3. **He contradicts his own review twice.**
   - Each formula rung needs both an absolute threshold and a five-point gain. His review recommended separate fields, and the owner is to rule on it (D6).
   - MAP-1BIT is earned only with the full six-level finish for that file. The trophy says a damage audit and role classification, and his own odds of 60% assumed that. Raising a trophy's bar needs the owner, the same discipline he applied to T0.
4. **The start, the optimizer and the objective run in a chain.** His graph runs A06 (starts), then A07 (optimizers), then A08 (objectives). A06 compares starts "at matched total training exposure", which needs an optimizer A07 has not chosen. His text says not to confound start and optimizer, and A09 crosses them; the graph orders them serially. An agent would have to ask which optimizer trains the starts.
5. **The owner runs every scoring.** His evaluator is "an isolated process under owner control". With the owner mostly on a phone, every ruler score, every confirmation and every audit waits for him. The revised plans seal ruler outputs by rule and hash, and agents never read them before freeze. His version is stronger and leaves no reliance on agent discipline. The cost is owner time. That is a choice for the owner (section 6).
6. **Clarity for an agent.** The plans are dense paragraphs without a uniform "passes when" per step. Some points stay open, such as "owner adjudicates awarding several rung trophies" and which optimizer trains the starts. The owner's standard is that an agent must not need to ask.
7. **Numbering collides.** His D6 and D7 differ from the D6 and D7 in `../plans/shared-rules.md`. His D6 (sealed lane, T1, T7) is covered by the T1 split and D7 there. His D7 (map thresholds) would become a new decision.
8. **No odds.** The package gives no probability per trophy for its own route.

## 5. Neutral choices

1. **A second language.** He builds the codec and byte inventory in Rust, beside a Python oracle. Two independent implementations cross-check each other, at the cost of a second toolchain for a fresh agent. Either is sound.
2. **Task packets and a `summit` command.** His per-task JSON with a declared entry point, and a command-line tool for every action, is a heavier form of the revised plans' `run.json`. It helps a fresh agent and costs building.

## 6. Recommendation and the owner's choices

The first reviewer recommends the revised plans at `284130d` as the base, with every item of section 3 adopted and the closure margin of section 4, item 1, fixed in both tracks. The reasons:

- Every step has the same fields, including a test for when it passes.
- Most of his strategy is already in them.
- His plan's two structural defects are the closure test and the LFM maps waiting on the Qwen finish.

The case for his plan as the base: it was written from the trophies backward rather than revised. Its oracle ladder and starting settings make the first months of conversion more concrete than ours.

Owner's choices:

1. **The base plan.** The revised plans with his section 3 items added, or his plans with the corrections of section 4.
2. **Scoring isolation.** Sealed by rule and hash, run by the agents; or an isolated evaluator the owner runs.
3. **Decisions D1 to D10** in `../plans/shared-rules.md`, section 8, plus the map thresholds (his D7, with a margin added to the closure test).

Neither plan changes the odds: no new measurement exists. The figures stand as recorded in `plan-review-comparison.md`, section 6.
