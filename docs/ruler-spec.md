# Ruler specification

Step 4 of the earlier order of work (`research/plan-sections-1a-1b-2026-12-26.md`, from section 1B). This is the one measurement every model is scored on. A step on the ladder is counted here and nowhere else. No run was made to write it.

**Authority.** Sections 1 to 10 are the draft A1.3 rewrites (section 11). Until then the current policy is that of `plans/shared-rules.md` (decisions D3, D4, D6, D9 and D13) and `plans/conversion-track.md`, A1.3; where a passage below differs, those govern.

## 1. What the ruler is for

- It fixes our position on the ladder: retention of a converted model against its full-precision teacher, in steps of five points.
- It names the damage, not only its size: every failed item is sorted by the way it failed.
- It is the same for every model and every candidate. Nothing about it is tuned to a model.

Text loss, KL and token agreement are not part of the ruler. They are development measures, reported as results of their own (`../PLAN.md`, section 6B, rules 5 and 10).

## 2. Models scored

| Model | Role | Published value on this suite |
|---|---|---|
| Qwen3-1.7B, full precision | Teacher. The denominator of every retention figure | Average 58.24 |
| PrismML 1-bit Bonsai 1.7B, as released | The outside reference at our format, and the starting model of repair candidate 1 | Average 40.88, retention 70.2% |
| Any candidate | Scored only in its final stored form: one sign per weight and one FP16 scale per 128 weights, embedding and output matrix included | None |

Published values are from table 9 of PrismML's 1-bit 8B whitepaper, https://github.com/PrismML-Eng/Bonsai-demo.

## 3. Suite and settings

The suite is PrismML's ten benchmarks, run the way its whitepaper states (appendix B of the same file).

| Benchmark | Items | Output limit in tokens | Metric |
|---|---|---|---|
| MMLU-Redux | 57 subjects | 2,048 | Accuracy |
| GPQA Diamond | 198 | 8,192 | Mean accuracy over 10 sampled answers |
| MuSR | 756 | 2,048 | Accuracy |
| IFEval | 541 | 4,096 | Mean of strict prompt-level and strict instruction-level accuracy |
| IFBench | Not stated in the whitepaper | 4,096 | Same as IFEval |
| GSM8K | 1,319 | 2,048 | Exact match on the final number |
| MATH-500 | 500 | 8,192 | Exact match |
| HumanEval+ | 164 | 8,192 | Pass at first attempt, augmented tests, code executed in isolation |
| MBPP+ | 378 | 4,096 | Pass at first attempt, EvalPlus tests, code executed in isolation |
| BFCL v3 | 3,641 in the 13 single-turn subsets of the 17 | 4,096 | Mean over the 13 subsets, by syntax-tree match and execution |

Settings for every model:

- Thinking mode off.
- Greedy decoding. GPQA Diamond is the one exception: 10 sampled answers at temperature 0.6 and top-p 0.95.
- Seed 42.
- The model's own chat template, no added system prompt, no per-model prompt changes.
- BFCL v3 in prompting mode: tool definitions in the system prompt, calls returned as text, dotted function names kept as written.
- Thinking tags stripped before instruction-following checks.
- The suite average is the unweighted mean of the ten scores. Retention is the candidate's average divided by the teacher's average.

## 4. Scoring, and the one departure from PrismML

- PrismML extracts answers by rule and, where the rule fails, by a paid judge model (Gemini 2.5 Flash Lite). The project uses no paid model APIs.
- Our ruler extracts answers by rule only. An answer the rule cannot extract counts as wrong and is also counted in its own column, per benchmark and per model.
- Consequence: our absolute scores on MMLU-Redux, GPQA Diamond, GSM8K, MATH-500 and MuSR can sit below PrismML's. Retention is a ratio on one ruler, so all models are measured on identical settings; cancellation of the effect across harnesses is not assumed. Section 5 reports the comparison.
- Instruction following, tool calling and code are scored by rule in PrismML's own setup. No departure there.
- Known before the first run: an outside rerun of the released 1-bit model with the BFCL settings of section 3 scored 67.4 on BFCL where PrismML's table has 34.9, 74.3 on IFEval (mean of prompt-level and instruction-level accuracy) where the table has 63.0, 25.4 on GPQA Diamond where the table has 20.7, 16.9 on IFBench where the table has 13.8, and 36.0 on HumanEval+ where the table has 45.1; the other five benchmarks agree within 1.5 points. Its average was 44.97 against 40.88 (`research/batch-8-findings.md`, section 2E). Its retention, 76.4%, is over the outside run's own teacher score of 58.83; PrismML's 70.2% is over 58.24, and the outside average over 58.24 would be 77.2% (`research/batch-5-findings.md`, section 3E). The causes are not established. If our ruler repeats this, the comparison records a descriptive historical discrepancy on those five benchmarks; it is not a reference-retention acceptance failure or proof of an implementation defect under D9.

## 5. Acceptance of the ruler

The ruler is accepted before any candidate is scored.

| Check | Passes when | If it fails |
|---|---|---|
| Repeatability | Two runs of the same model give identical outputs on every greedy benchmark. PrismML saw 2 to 5 points of drift on IFEval between identical reruns until it forced deterministic execution | The source of the drift is found and removed before anything else |
| Stored form | The released 1-bit model scored from its unpacked weights and from its packed file gives the same answers on a fixed sample | The loading path is wrong. No score from it is used |
| Teacher | Reported against 58.24 and table 9 as D9's descriptive historical comparison, never a band that accepts or rejects the ruler | A difference is investigated and written down; ruler integrity is decided by the core checks of A1.3 |
| Reference retention | The released 1-bit model's retention on our ruler, reported beside 70.2% under D9 | Same |

The earlier 3 and 3.5 point tolerances were about four and three standard errors of section 6 (3/0.7 and 3.5/1.2); under D9 they are reporting references, not acceptance bands.

The outcome of acceptance is the row the ladder is missing: our own baseline on our own suite.

Four kinds of score exist and are never mixed: the published figure; a reproduction of the published protocol on other hardware; a comparison on one frozen ruler of our own; a corrected modern harness. This ruler is the third. Two published runs of the released 1-bit model give 70.2% and 76.4% retention, each over its own run's teacher score (58.24 and 58.83): the two runs were set up separately, PrismML's own table and an outside rerun (`research/batch-8-findings.md`, section 2E, line 92), both state the same harness version, EvalScope 1.4.2, and PrismML's settings (`research/batch-5-findings.md`, lines 359 and 376; `research/batch-8-findings.md`, line 49), and the cause of the score difference is not established (`research/batch-8-findings.md`, section 2E, line 109), so a historical reference discrepancy may have a harness reason and is descriptive under D9, never a ruler acceptance failure. Independently preregistered parser, determinism, stored-form and integrity checks still apply; the discrepancy alone does not distinguish causes.

Settings written down before the first run, each of which changes a score: the harness version, pinned; thinking off through the chat template; greedy decoding; the judge mode set to rule only; for BFCL, native function calling off and function names kept as written; code run in an isolated container; answer and context limits per benchmark; the seed; the runtime and its version. Stock MLX from 0.32.5 and stock llama.cpp load the released 1-bit files. A score taken through stock MLX reads a file that stores 1.25 bits per weight and computes the same function as the 1.125 file wherever 2s is finite in FP16 (s at most 32,752), which the finite FP16 check of A2.1's decode of that packaging verifies (`plans/inventory.md`, section 3); that allowance is stated with the score.

## 6. What the ruler can resolve

Sampling error from the number of items alone, at the released 1-bit model's published scores. Item counts for MMLU-Redux (5,700) and IFBench (300) are assumptions, replaced before any scoring by the actual counts in the protected item manifest (RULER_ITEMS). BFCL v3 is the unweighted mean of 13 subsets of 16 to 1,053 items, so its error is set by the smallest subsets.

| Quantity | Standard error |
|---|---|
| MMLU-Redux score | 0.7 points |
| GSM8K score | 1.3 |
| BFCL v3 score | 1.7 |
| MuSR score | 1.8 |
| IFBench score | 2.0 |
| IFEval score | 2.1 |
| MATH-500 score | 2.1 |
| MBPP+ score | 2.5 |
| GPQA Diamond score | 2.9 |
| HumanEval+ score | 3.9 |
| Suite average of one model | 0.7 points |
| Retention of one model | 1.2 points of retention |
| Difference in retention between two models, scored as unrelated samples | 1.7 points of retention |

- A five-point step is 2.9 standard errors of the difference before pairing. Both models answer the same questions, so the paired comparison is tighter than this.
- The whole suite resolves a step. A single small benchmark does not: a 5-point move on HumanEval+ alone is inside its noise.
- A three-benchmark screen (MATH-500, BFCL v3, GSM8K) has a standard error of 4.3 summed points on a difference. Candidate 1 aims at 29 summed points, most of them on these three. These are historical precision estimates, kept as provenance. The ten-benchmark ruler, this subset included, is never a recipe or hyperparameter screen: training and stage selection use the registered T_inner and V panels in their exact roles (`plans/conversion-track.md`, A4.4 and A4.6; `../PLAN.md`, section 6B). A step is only ever counted on the full suite, by D3 and D6.

## 7. Records kept for every scored model

- Every prompt's raw output, the extracted answer, right or wrong, and whether the output hit its limit.
- Against the teacher and against the previous step: the list of items gained and the list of items lost, per benchmark.
- The failure split below, kept in restricted storage, never in the public or development repository.
- The semantic item hash, the rendered native prompt hash and the token IDs, stored separately: equal token sequences cannot show that two models with different tokenizers were asked the same question, so the semantic item hash establishes that.

| Benchmark | Each failed item is sorted into one of |
|---|---|
| MATH-500, GSM8K | Correct answer never appears; correct answer appears and is not the final answer; output cut at the limit; answer not extractable |
| BFCL v3 | No call where one was required; a call where none was required; wrong function; right function with wrong or malformed arguments; output not parseable as a call. Reported for each of the 13 subsets |
| HumanEval+, MBPP+ | Does not parse; fails at run; runs and returns wrong results; cut at the limit |
| MMLU-Redux, GPQA Diamond, MuSR | Wrong choice; no choice extractable. Reported per subject for MMLU-Redux |
| IFEval, IFBench | Which constraint types failed |

What the split is for: it is descriptive, restricted evidence. Calculation, answer-selection and parsing errors can be told apart by observation, but a causal attribution (to committing rather than computing, for example) needs an independently admitted and preregistered intervention. No R category reweights training, selects candidates, reopens an arm or creates D, T or V prompts.

## 8. When a step counts

- Same teacher, same suite, same settings, same scoring, candidate in its final stored form.
- The current typed tests and their evidence joins award the rung: D3 and D6 (a threshold with both guardrails against the lineage anchor and the predecessor, `plans/conversion-track.md`, section 2B), not necessarily five points over the last observed score. No other acceptance margin is imported from this draft.
- The gained and lost item lists and the failure split remain in the restricted score record. No item-level or protected aggregate release occurs except under the owner's registered release and exposure policy.
- Any change at inference (a decoding penalty, a bias, a transform) is declared with the score and is not counted as a conversion result.
- A decoding change is scored on the teacher and the student alike, and retention is the ratio under the same decoding.
- The suite's allowances (answer budget, retries a harness permits) are written down before the first run. A tolerant allowance can hide damage: in one agent benchmark a gap of 1.3 points at ten allowed failures was 16.7 at two.
- The category guardrail and its test are fixed by D3 and D5 (`plans/shared-rules.md`, section 9).

## 9. Data hygiene for any training proof

- No test item of the ten benchmarks enters training or calibration data, in its original words or restated.
- A screen for restated test items runs before training. The public record has two warnings: one project retracted its 1.7B results twice after scoring on training text, and another found its training traces restating at least 6 of 50 test problems.
- Training prompts come from training splits and separate sets. BFCL v3 has no training split, so tool-calling prompts must come from a different function-calling set, screened the same way.
- Teacher distillation targets use the frozen same-family effective teacher unless a separately approved track changes the objective. Independently verified answer text and admitted raw-text objectives are separately labelled arms, each with its permitted source, verification, target and admission contract. In the one published comparison, at 1.58 bits on Qwen3-4B, text written by a much stronger model scored 31.80 on MATH-500 where the model's own text scored 58.40 (arXiv 2608.01078, table 4); it motivates an arm, not a blanket prohibition.
- The source of every training prompt is logged by benchmark family. One outside repair gained 3 to 5 points on the two benchmarks whose training splits fed it and nothing on the third. Movement on benchmarks that supplied no text is reported as its own sensitivity result and, where a broad claim needs it, as an H claim; the rung and guardrail predicates are those of D3 and D6, with no further hidden gate.
- Settings are fixed before the full suite is scored. Choosing a setting on the suite and reporting the same suite is not a step.

## 10. Running constraints

- Runs on the project owner's hardware. No paid model APIs.
- Code is executed in isolation from the rest of the machine.
- Disposable diagnostic logs written during runs prune themselves within three days; registered evidence, manifests and per-item records follow the evidence-retention policy (`plans/shared-rules.md`, section 2A, rule 5).
- Nothing from the machine (paths, account names, hostnames) enters results, code or commit messages.
- Runs are carried out by a lower-cost agent from this specification, on a local task branch.

## 11. Decisions, settled between the two reviewers

By the project owner's ruling of 26 November 2026 the open decisions were handed to the two reviewers. Each ruled alone and the rulings were compared: `research/rulings-1-comparison.md`. The owner may overrule any of them. Sections 1 to 10 of this document are a draft written before these rulings and are to be rewritten to them (plan row C140) before any model is scored.

| Decision | Ruling |
|---|---|
| A step that raises the average while a benchmark falls | Three classes of result: an observed gain; a confirmed step; a result that trades one benchmark for another, which is kept on record and does not advance the ladder. Margins per benchmark are fixed before any score. Losses are also checked against the frozen reference so they cannot pile up. The per-benchmark test is now fixed by D3 and D6 (`plans/shared-rules.md`) |
| Starting points | Any: a released file, the parent, a disclosed initializer. Recovery from a released file and conversion from the parent are separate claims, and every result carries its lineage |
| Rotation | A transform newly required at inference is a separate track. A change folded away exactly offline stays in the original track |
| A second set of scales for the tied matrix | Outside the format |
| Models outside the format | Allowed as comparators and as initializers. Never an in-format result until projected into the format and audited |
| What progress is measured against | Four references kept apart: PrismML's published figure; its released file measured on this ruler; the best released model verified in the format; the project's own conversion from the parent |
| Tool calling | Full BFCL v3 with its multi-turn part is the primary score, under a frozen rule for control items, state reset, multi-turn execution and task aggregation. The 13-subset single-turn score of the outside harness is reported separately as a bridge and never averaged into the primary score; PrismML's own protocol is reported too if it is recovered |
| Normalization gains | Every learned weight under the binary rule is the strict target. Matrices in the format with gains in 16 bits is a separately named track, reported at its true rate, which was about 1.126 bits per weight in the historical approximation and is recomputed for the actual layout |

## 12. Gaps

- PrismML's exact dataset revisions and its two harness patches are named in the whitepaper and not published with it. How far this matters is reported as D9's descriptive historical comparison; it never accepts or invalidates a new score.
- IFBench's item count must be read from the dataset. Two BFCL subsets have 16 and 18 items and each carries one thirteenth of the BFCL score.
- The suite is scored with thinking off. A thinking-mode suite would measure different damage and is not part of this ruler.
- The standard errors of section 6 are from item counts alone, under a simplified dependence model, and are illustrative. Counted inference uses the paired cluster and run estimator: BFCL clustered by task and session, repeated GPQA option orders by question (ten shuffles of one question are not ten questions), IFEval constraints by prompt. One GPQA option-order and decoding policy is recorded before any scoring. Thinking-off implementation and the scoring of unexpected reasoning, truncation and parser failures are frozen before any result; no difficult response is discarded and no template changes after results. Reproducibility follows D7, the historical band follows D9, and a new R score is never invalidated because a different historical harness gave another number; the installed ruler version, scoring code and isolation settings are part of the claim's identity.
