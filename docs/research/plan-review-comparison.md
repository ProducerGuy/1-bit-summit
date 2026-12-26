# Plan review: comparison

The second reviewer reviewed the two execution plans and the shared rules at commit `1629d1a593161762ef58b2db1d8dfae08a4858fb` and returned two documents:

- `plan-review-second-reviewer.md`, the full counter-review, with `plan-review-second-reviewer-support/`;
- `plan-review-second-look.md`, a second pass that criticizes his own first review and adds an engineering route, with `plan-review-second-look-support/`.

This file records what the first reviewer checked, what was adopted into `../plans/`, what was not and why, the mistakes on both sides, and the odds after the review. A plan of the second reviewer's own is to follow and will be compared separately.

## 1. How the returns were checked

1. **His scripts.** Both were rerun on the same archive. Their outputs match his `checks.txt` files line for line. His `source_manifest.json` hashes match the archive that was sent to him, file by file.
2. **His claims.** Every claim about the plans below was checked against the files at the reviewed commit, and every number by a script of our own (`plan-review-comparison-support/checks.py`, output in `checks.txt`).
3. **His reading.** The brief asked him to read `PLAN.md`, `docs/trials.md`, `docs/research-queue.md` and `docs/ideas.md` in full. He labelled all four "read in part". Section 5B returns to this.

## 2. Verified and adopted

Each row was confirmed at the commit before it was adopted. "Where" names the file and step changed.

### 2A. Shared rules

| Finding | Verified at | Change |
|---|---|---|
| Older registers still carry instructions that conflict with the plans, and nothing says which wins | `ruler-spec.md` section 7 and `trials.md` M1 (the failure split aimed at training text); `ranked-work.md` section 1 (our conversion ranked a "science scoreboard"); `repair-candidates.md` section 2C (a start judged only within a budget of millions of tokens) | Shared rules, preamble: the three plan files are the authority; registers are evidence; the three known conflicts named as historical. A one-line status added to each of the three registers |
| The reserve is sized at 80% power while the owner's decision D3 recommends 90% | Shared rules section 3 against section 8, D3 item 4 | V sized at 10.5 d/δ² (about 2,630 items at d = 0.10, δ = 0.02), with the 80% figure kept beside it |
| D2 names steps that do not exist (A3.5 to A3.7) and calls the A2 diagnostics training | Shared rules, D2, against the step list of `../plans/conversion-track.md` | D2 now names A1.7's measured steps, A3.1 to A3.4, A4.3 to A4.7 and A5. Approval to write a specification is not approval to run it |
| D4 says the no-paid-API rule forces rule-only judging | Shared rules, D4 item 2 | Corrected: a local judge model is possible; rule-based extraction is the reviewers' ruling, a local judge only a secondary score |
| D1 blocks everything, including work that runs no model | Shared rules, D1 | D1 now blocks only work that runs a model |
| The single-step rule can hold up a ready step behind an unrelated one | Shared rules section 7, item 1, with map steps B10 to B12 in page order | Steps start when their dependencies pass, side by side where ready |
| Splits and screens are under-specified | Shared rules section 3 | V split into V_pilot and V_select with a query limit; D gains an effect-weight split; splits assigned by source document before chunking; the screen's coverage and its limits stated; X3 and X4 built from D only |
| No record a checker can reject before a run, and no fixed vocabulary for results | Shared rules section 2C | `run.json` before every job, rejected if any value is missing; six result states; a blocked step holds only its own branch |
| The X3 hand-off promises three views from a step that runs one | Shared rules section 5; `../plans/map-track.md` B4 work 6 | X3a (first view, B4) and X3b (three views, B11) |
| X4 waits on full closure; X5 merges the freeze and the score | Shared rules section 5 | X4 from a validated subset; X5 freeze first, scores after |

New owner decisions, each with options, evidence and a recommendation in shared rules section 8: D6 (how a rung is won), D7 (what replication means), D8 (if the stored head differs from the embedding).

### 2B. Conversion track

| Finding | Verified at | Change |
|---|---|---|
| **The ruler's failure split chooses training text.** This breaks the plan's own data rule | `../plans/conversion-track.md` A1.3, "What the result changes" (BFCL subset table, mathematics split, out-of-budget share), against shared rules section 3 ("never... chooses a setting") and the same plan's section 7, item 1 | A1.3 now chooses nothing. Text mix, probes and the value of on-policy training come from S4, D and V_pilot. The split is descriptive and sealed |
| The reserve's pilot is run on files scored on the ruler | A1.4, "Depends on" | Pilot on V_pilot and D with two fixed files |
| A1.3 passes when an acceptance check "fails with its cause found". Two published runs of the released model already differ by 6.2 retention points (70.2% and 76.4%), so the reference band of 70.2 ± 3.5 can fail for harness reasons | A1.3 Passes when; `ruler-spec.md` sections 3 and 5 | Integrity checks must pass; the two historical comparisons are never tuned toward. Golden scorer fixtures and a sealed code sandbox added. How the historical checks count toward T0 is the owner's decision D9 |
| Failed items sorted into causes ("the format cannot hold it") from outputs alone | A1.3 work 3 | Descriptive classes only |
| A1.5's acceptance trains, in a phase that trains nothing | A1.5 Passes when | Loss and gradient checked against full targets; training equivalence moves to the first approved pilot |
| The thinking-off check forbids every system message, though a tool template may need one | A1.1 work 4 | Pinned fixtures for every prompt type |
| T1 asks an unmodified upstream runtime to load a strict file, which a binary normalization gain may prevent | T1; A1.2 | T1a (round trip), T1b (fixtures), T1c (upstream runtime). T1 needs all three; science proceeds on the reference decoder if T1c fails |
| The codec contract leaves sign-bit order, rounding and overflow implicit | A1.2 work 1 | Stated: bit i mod 8 of byte floor(i/8), 1 positive; round to nearest even; overflow refused |
| "A true gain above five points" cannot be tested as written, and a rung can be credited for a gain never made | Section 2B item 3 | Rung test is D6; recommended: the lower one-sided 95% bound of retention at least the rung, with the gain over the predecessor as its own field. Repeated attempts spend a fixed error budget |
| T4's margin unit is unstated | T4 row | -1.4 raw points (about 2.4 retention points at a parent mean of 58.24) |
| The transfer run count is for the equivalence label only | Section 2C item 5 | Stated, with the not-worse figure: 27 runs at s = 4 against 34 |
| The paper check "first update at the teacher is not zero" would reject the cage, whose gradient is zero at the teacher by design. Batch 9 already found this | A4.4; `../../PLAN.md`, H20 | The check is now that a method moves off the parent once its constraint engages |
| One start for every arm risks losing a better start and optimizer pair. The 48% start figure is one seed on a 135M proxy | A4.2, A4.4; `../../PLAN.md` section 2M | Starts P0, P1, P2 and P4 become a factor of the race. Precision continuation written as G, H and I30 with a final strict stage |
| Single-flip sign search can stop where a pair of flips wins | A4.2 work 1 | Arm Q, coordinated discrete repair, with four controls. Verified: in his two-sign fixture each single flip raises the error from 0.897 to 7.268, and the pair lowers it to 0.0997, with the scale refitted to legal FP16 values each time |
| The race stages read as a ceiling | A4.4 stages | Checkpoints with an extension rule; a cut means "lost within this budget" |
| The race design is not published before the race; failures leave no trail | A4.4 | Full design published first; an unspecified arm is marked, never skipped; bottleneck tickets on every failed stage |
| The map-guided race cannot tell which part of F helped | A4.6 | E_shuffled and F_random added; common start chosen on V |
| T8's standard error is fixed at 0.21 | A4.7 | T8 tested as macro(student) - 0.99 × macro(parent); about 0.20 points at a parent mean of 58.24, computed from the measured mean. C124 informs and never vetoes |
| The LFM2-350M code check may feed recipe choices | A5 item 3 | Mechanical checks only; its quality figures are not read |
| T7 tests whether a fresh rerun lands inside the original interval | T7; A6 | D7. With five original runs and nothing changed, one fresh run lands inside about 58% of the time, the mean of five fresh runs about 83% (`plan-review-comparison-support/checks.txt`). Recommended: exact replay plus five fresh runs tested for equivalence |
| Smaller corrections | A2.1, A2.3, A2.4, A3.1 to A3.4, A4.1, A4.3, A4.5, stop rule 1, open items | S2's configuration check before lock F0; no arm dropped on a cosine or a swap alone; the re-tie formula's limits; the recovery labels; a loss limit for the Boole start written in advance; the covariance-solved floor written as a constrained problem with the fold arm; pilots never remove a route; a contradiction investigated rather than treated as a stop; open items closed only on evidence |

Three locks are added to the preregistration (A1.6): F0 before any counted score, F1 before any candidate is chosen, F2 before either LFM target is scored.

### 2C. Map track

| Finding | Verified at | Change |
|---|---|---|
| **The finish omits level 5.** B9 is called "the finish line" and MAP-CLOSED has no benchmark-path condition, while the owner's ruling requires all six levels | `../plans/map-track.md` B9 goal; MAP-CLOSED row; `../../PLAN.md` section 1B | B9 is joint closure, one condition. MAP-CLOSED needs B9 and B10 on the parent |
| Check 2 uses mean removal only, so an unnamed constant offset passes | Section 3C | Zero and mean removal both run; a constant is explained only when named with its own evidence; unlabelled and failed parts count in the residual; the joint test stated as not implied by single sites |
| The intervention tolerance is in logit units for every kind of output | Section 3E | Per-unit tolerances; equivalence bounds for near-zero predictions; separate tests for necessity, sufficiency, scaling, patching, redundancy and joint effects; wider controls |
| The widening bound assumes perfect detection and one role | Section 3F | n ≥ ln(0.05/m) / ln(1 - pq): 998, 1,996 and 8,132 documents in his three cases, confirmed |
| Size ignores encoder and decoder parameters; role equality is not transitive | Section 3D | Full description length; complete-link clustering with lineage; a label must say more than its index |
| Long context is capped at 512 tokens | B2 work 4 | Its own length bins and cache fixtures |
| MAP-FIRST passes a site that no dictionary covers | B4 Passes when | All 56 sites measured; an uncovered site gets a parent-trained dictionary, reported apart; whether it counts is the owner's decision D10 |
| The native factor graph is the last fallback, though B3 already builds it | B5 work 2 | The native graph is the skeleton; semantic bases are overlays; the next basis follows the named failure |
| One-to-one matching across seeds | B5 work 3 | Many-to-many beside it; unmatched parts stay unresolved |
| Closing a site has no discovery method and no first target | B8 | A residual-driven loop per site, and a first-site campaign on one tractable and one hard site |
| B12 can wait behind B10 | B12 Depends on | Runs from any validated subset |
| B10 compares a residual "share" with a KL floor | B10 work 2 | Joint residual removal on the same prefixes, KL against the floor |
| The damage gauge has no positive controls or precedence | B11 | Synthetic removal controls, many-to-many matching, "lost" only with a powered absence test |
| LFM site counts unstated | B13 | 32 for LFM2-1.2B, 48 for LFM3-1.7B, from the files |
| Smaller corrections | MAP-M0, B6, B7, B8 item 4, stop rules 1 and 5 | Totals read from headers and never forced; the labeller pinned with thresholds fixed first; factorized edges that enumerate structural zeros; hypotheses, not certain causes; contradictions investigated; raw entry counts allowed as engineering facts |

## 3. Arithmetic checked

All by `plan-review-comparison-support/checks.py`:

| Quantity | His figure | Check |
|---|---|---|
| Reserve factor, 80% and 90% power | 7.85, 10.5 | 7.849, 10.507 |
| Items at d = 0.10, δ = 0.02 | 1,963 and 2,627 | Same |
| One fresh run inside the original 95% interval, n = 5 | 57.6% | 0.576. Mean of five fresh runs: 0.834 (ours) |
| Transfer runs at s = 4 | 34 equivalence, 27 not-worse | Same |
| T8 standard error at parity | 0.199 | Same |
| T4 margin in retention points | 2.404 | 2.40 |
| Widening documents | 998, 1,996, 8,132 | Same |
| LFM sites | 32, 48 | Same, from `../../PLAN.md` (LFM3: 13 convolution, 6 global and 5 window attention) |
| Qwen strict payload | 241,955,856 bytes | Same |

## 4. Not adopted, or adopted in part

1. **An isolated scoring process the agents cannot read, and ten protocol files with schemas before any work.** The goal is right: nothing from the ruler reaches a choice. The plans now reach it with less: per-item results are sealed until freeze, `run.json` is rejected if any value is missing, and three locks are hashed. Full isolation would need operating-system permissions on the owner's machines and is not enforceable by a rule in a document. The benchmarks are public in any case, so the protection that matters is that no choice reads results.
2. **"A constant residual may carry all the answer signal."** A residual that is constant over D carries no input-dependent signal on D. The real gap is that an unnamed constant passed unexamined. The naming rule closes it.
3. **Whether the owner must choose between a finite-domain finish and a universal one.** The owner's ruling already answers this: the input set widens until new inputs stop revealing new roles, and behaviour outside it stays on the open list. The finish is stated on that domain, with the widening bound printed. No new decision is needed.
4. **The dependency cycle B10 → B11 → B12 → A4.6 → X5 → B10.** The written dependencies never contained it: B12 depended on B8. It arose only from page order under the single-step rule. Adopted as a fix to the rule and to B12, not as a defect in the dependencies.
5. **S4 on D items only.** S4 already uses no ruler item (`../specs/s4-damage-map.md`, section 2B). No change needed. A full read of the specifications would have shown this.

## 5. Mistakes

### 5A. First reviewer

1. **The ruler's results were wired into training choices.** A1.3 let the failure split choose the text mix, and A1.4 sized the reserve from files scored on the ruler. Both broke the data rule written in the same set of files and the plan's own "never reads the ruler to choose anything". This was the most serious defect in the plans: it would have fitted the recipe to the test.
2. **The finish line contradicted the owner's ruling.** The owner said all six levels. B9 was titled "the finish line" and MAP-CLOSED had no level 5 condition. That ruling was recorded two days earlier and still not carried through.
3. **Owner decisions written from a stale draft.** D2 named steps that do not exist. D4 stated a false reason. D3 and the reserve size disagreed on power. These were decisions put to the owner, which makes the errors worse.
4. **A paper check that contradicted our own research.** "First update at the teacher is not zero" would reject the cage, which batch 9 had shown moves only once its cap binds.
5. **Tests that cannot be run as written.** "A true gain above five points"; a tolerance in logit units for probabilities and validity; a widening bound that assumes perfect detection; a T7 rule a faithful replication fails four times in ten.
6. **Smaller defects.** Mean-only residual removal; long context capped at 512 tokens; a MAP-FIRST pass that a site with no dictionary would meet; B12 behind B10; a training check inside the no-training phase.

### 5B. Second reviewer

1. **Partial reading, again, against an explicit brief.** The brief required four registers in full. All four were read in part, and the second look used "targeted rereading". He labelled this honestly, but the brief left no room for it, and this is the same failure recorded after batch 15. It cost something here: he proposed moving S4 to D items without knowing S4 already excludes the ruler.
2. **Weight on mechanisms that do not need it.** The isolated scorer and the ten protocol files add owner work and machinery where sealed outputs and a rejecting checker reach the same protection (section 4, item 1).
3. **An overstated counterexample.** The constant-residual argument (section 4, item 2).
4. **A cycle attributed to the dependencies** that came from page order (section 4, item 4). He did call it a "conditional interpretation".
5. **His own first review anchored on our structure**, which he states himself in the second look. The second look is the better document.

### 5C. Credit

1. **The firewall finding.** Catching that A1.3 and A1.4 route the ruler into development is the most valuable single result of the review.
2. **The six-level catch** and the finish moved after B10.
3. **The two-sign fixture.** A small, exact counterexample that turns a vague worry about sign search into an arm with controls.
4. **The replication arithmetic** for T7, and the stale-register catches in `repair-candidates.md` and `ranked-work.md`.
5. **Reproducibility.** Both scripts rerun to identical output, and the manifest proves which bytes he read.
6. **Odds handled honestly.** He froze his before odds against the trophy list before opening the plans, as the corrected brief asked, and kept project-level and trophy-level odds apart.

## 6. Odds after the review

Judgments, not frequencies. Unconditional unless marked. The second reviewer's are from section 8 of his review; he did not change them in the second look.

| Trophy | First reviewer | Second reviewer |
|---|---|---|
| T0 | 80 | 72 |
| T1 (all three parts) | 40 | 38 |
| T2 | 90 | 90 |
| T3 | 85 | 72 |
| T4 | 50 | 58 |
| F75 | 55 | 53 |
| F90 | 33 | 27 |
| F95 | 12 | 11 |
| T6 | 45 | 42 |
| T8 | 3 | 3 |
| T5a (LFM2) | 18 | 24 |
| T5b (LFM3) | 20 | 20 |
| T7 | 80 given T4 | 32 |
| R75 | 78 | 76 |
| R90 | 30 | 30 |
| MAP-M0 | 99 | 98 |
| MAP-M1 | 92 | 82 |
| MAP-FIRST | 85 | 56 |
| MAP-GAUGE | 80 | 74 |
| MAP-M2 | 85 | 90 |
| First closed site | 35 | 24 (MLP), 14 (attention), each site |
| MAP-WIRING | 60 | 48 |
| MAP-M4 | 10 | 3 |
| MAP-CLOSED | 6 | 1 |
| MAP-1BIT, per file | 75 | 60 |

Where they differ most:

- **MAP-FIRST, 85 against 56.** His figure rests on doubt that public dictionaries fit every site. The plan trains a dictionary on the parent wherever none fits; if the owner accepts it under D10, the trophy no longer depends on public coverage.
- **MAP-CLOSED, 6 against 1.** Both figures fell. The stronger tests now in section 3 (zero removal of unnamed parts, detection-adjusted widening, per-unit tolerances) are harder to pass than the ones they replace.
- **T4, 50 against 58.** He is more optimistic on matching the released file from the parent. Neither figure rests on a run.

Project-level judgments, unchanged by this review: transfer within five points given a qualifying Qwen recipe, first reviewer 30% and 33%, second reviewer 40% and 35%; Qwen at 90% by some training, 37% and 40%; at 99%, 3% and 5%.

## 7. What is open

1. **The owner's decisions D1 to D10** in `../plans/shared-rules.md`, section 8. Both reviewers recommend the same option on D6 and D7.
2. **The second reviewer's own plan**, compared when it arrives.

**Erratum (consensus 18).**

- Section 6, "Unconditional unless marked", does not hold for every figure: the second reviewer's R-rung and MAP-1BIT figures are conditional (`plan-review-second-reviewer.md`, lines 9, 549 and 581), and his MAP-M2 90% mixes conditional estimates (`revised-plan-review-second-reviewer.md`, line 292). Section 6 does not hold T1a/b's 90% (`contest-response-second-reviewer.md`, line 165) or the MAP-LFM figures (`plan-review-second-reviewer.md`, line 582).
- `plan-review-second-reviewer-support/checks.py` writes `source_manifest.json` rather than comparing it with the filed one.
- Filing: in the filed review, a commit link was rewritten as a commit hash (line 115) and a support path was rewritten (line 628). Line 167's table head was reworded from the graph's term for a source step; the meaning is unchanged. In the filed second look, the companion file name was rewritten (line 5), a commit link was rewritten as a commit hash (line 15) and support paths were rewritten (lines 72 and 159). The text is otherwise as delivered.
