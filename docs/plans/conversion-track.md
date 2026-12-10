# Track A: conversion plan

The plan for making Qwen3-1.7B work at strict 1 bit, then carrying the same formula to LFM2-1.2B and LFM3-1.7B. Read `shared-rules.md` first: its rules, data separation, hand-offs and owner decisions apply to every step here, and win where the two disagree.

Every step names the research it rests on. Row numbers (C) and source numbers (S) are those of `../../PLAN.md`. Ideas (I) are in `../ideas.md`, trials (S1 to S5, M1 to M4) in `../trials.md`, the ruler in `../ruler-spec.md`. Decisions the two reviewers settled are in `../research/rulings-1-comparison.md` and `../research/rulings-2-comparison.md`, section 9 of each.

## 1. The goal and the finish line

1. **Goal.** A frozen, repeatable formula takes Qwen3-1.7B to the strict format (one sign per weight, one non-negative FP16 scale per 128 weights along a row, 18 bytes a group, the tied embedding and every learned weight included) and keeps as much of the parent's score as the format can hold. The same formula, frozen on Qwen, is then applied to LFM2-1.2B and LFM3-1.7B.
2. **Finish line.**
   - 99% retention on the ruler, confirmed (trophy T8).
   - The frozen formula confirmed on both LFM targets (T5).
   - Both reproduced by a fresh agent from the repository alone (T7).
   - Every five-point step on the way is its own trophy and a candidate release.
3. **What is scored.**
   - The packed file, decoded by the project's reference decoder, which is tested on made-up inputs. Training-time weights are never scored.
   - A native kernel's score is a separate result.
   - Source: `../research/rulings-2-comparison.md`, section 9.

## 2. Trophies

A trophy is won only when its evidence file exists in the repository and was produced by a script (`../../PLAN.md`, section 5).

### 2A. The trophy table

Odds are judgments, not frequencies. The first column of odds is the first reviewer's latest figure, the second the second reviewer's (`../research/batch-15-comparison.md`, section 7). "Status board" marks a figure taken from `../../PLAN.md`, section 1A, where no newer figure exists.

| Trophy | Won when | Evidence | Depends on | Odds |
|---|---|---|---|---|
| T0, honest baseline | Three things on our ruler. (1) Two identical runs give identical per-item outputs. (2) Qwen3-1.7B, PrismML's 1-bit 1.7B and Boole-1.7B are each scored with every item recorded. (3) The ruler's acceptance checks pass (`../ruler-spec.md`, section 5). | `results/T0/` | A1.1 to A1.3 | 90% (status board) |
| T1, format parity | Our packer and decoder round-trip PrismML's released 1-bit file bit for bit. A file our code writes loads and generates in an unmodified upstream runtime. The byte fixtures pass (row C65). | `results/T1/` | A1.2 | 90% (status board) |
| T2, floor | The strict rounded file of the parent, with no training, is scored in two forms: sign with the group mean as scale, and sign with scales solved against input covariance. A measurement with no threshold. | `results/T2/` | A1.3, A4.1 | Certain once run |
| T3, recipe race | The candidates of step A4.4 are trained under identical data, budget and seeds, cut by rules written before each stage. A winner is chosen by the preregistered rule without reading the ruler. | `results/T3/`, `PREREGISTRATION.md` | A1.4 to A1.6, A4.2, A4.3 | Certain once run |
| T4, match the answer key | Our 1-bit Qwen3-1.7B converted from the parent is non-inferior to PrismML's released 1-bit 1.7B. The 95% interval of the paired difference on the ten-benchmark mean lies above -1.4 points, over at least five independent runs named in advance (`../../PLAN.md`, section 6B, rule 7; `../research/rulings-2-comparison.md`, section 9). | `results/T4/` | A4.4, A4.5 | 50% (status board) |
| Steps F75 to F95 | Each five-point step of retention from the parent: confirmed on every benchmark under the per-benchmark guardrail (section 2B). | `results/steps/formula/` | A4.5 onward | 90% retention: 37% and 40% |
| T6, frontier | A strict binary result PrismML has not published that beats its released 1-bit 1.7B, with a paired 95% interval that excludes zero, or the same on an LFM model against its best public low-bit build. | `results/T6/` | A4.5 | 45% (status board) |
| T8, north star | Strict binary Qwen3-1.7B keeps 99% of the parent on the ruler, established statistically and not only observed. | `results/T8/` | A4.7 | 3% and 5% |
| T5a, transfer to LFM2-1.2B | The recipe frozen on Qwen, unchanged, applied to LFM2-1.2B. Its difference in retention from Qwen's passes the transfer test (section 2C). | `results/T5/lfm2-1.2b/` | A5 | 30% and 40% |
| T5b, transfer to LFM3-1.7B | The same for LFM3-1.7B, under the same frozen version. | `results/T5/lfm3-1.7b/` | A5 | 33% and 35% |
| T7, replication | A fresh agent, given only the repository, reruns T4 and lands inside the reported interval. | `results/T7/` | T4 | 85% given T4 (status board) |
| Steps R75 to R95 (recovery board) | Five-point steps of a model trained from a released 1-bit file, scored and reported on their own board (section 4) | `results/steps/recovery/` | A3 | A first step: 78% for signs and scales, 55% for scales alone (`../ranked-work.md`, section 1) |

### 2B. When a step counts

From the rulings (`../research/rulings-2-comparison.md`, section 9) and `../ruler-spec.md`, section 8. The guardrail margin is the owner's decision D3, item 2 (`shared-rules.md`, section 8).

1. **Same everything.** Same teacher, suite, settings and scoring. The candidate is in its final packed form.
2. **Five classes of result.** Descriptive gain; confirmed preservation step; trade-off shown; regression observed and unresolved; guardrail inconclusive. Only a confirmed step advances the ladder.
3. **What a confirmed step needs.**
   - A true gain above five points.
   - At least five independent runs, named in advance.
   - On every benchmark, the lower one-sided 95% bound of the mean change across runs is above minus 3 points. This holds against both the predecessor and the lineage anchor.
4. **Records published with the score.** The interval that treats items as a sample, and the lists of items gained and lost.
5. **Inference changes.** Any change at inference is declared, scored on teacher and student alike, and not counted as a conversion result.

### 2C. The transfer test

From `../research/rulings-2-comparison.md`, section 9.

1. **The quantity.** The difference in ten-benchmark retention, each family against its own parent, as a mean over runs.
2. **Three labels, all computed for every result.**
   - Not worse: the lower one-sided 95% bound is above -5.
   - Equivalent: the 90% interval lies inside ±5.
   - Better: the interval lies above +5.
3. **Both targets.** A claim for both LFM models needs both to pass.
4. **Floor for a first claim.** Qwen at 70% or above and the target at 65% or above, each with a one-sided bound. This is the owner's decision D3, item 3.
5. **Number of runs.**
   - For a spread s between runs, n = 2 × 3.29² × (1.56 s)² / 25 per family, never fewer than five. At s = 4 points that is 34 runs.
   - The number is fixed before confirmation, from a pilot.

## 3. What the research already established

Each line is a fact the steps below rely on. The line names where it is recorded.

1. **Where the released 1-bit model loses.**
   - MATH-500 and BFCL v3 carry 44% of the loss. MMLU-Redux carries another 14%.
   - Instruction following and short reasoning are nearly intact (`../damage-table.md`, section 3).
   - A five-point step is 29 summed points over the ten benchmarks.
2. **The released 1-bit model scores differently on different harnesses.**
   - Its retention is 70.2% on PrismML's harness and 76.4% on an outside rerun.
   - BFCL alone differs by 32 points between the two (`../../PLAN.md`, section 2C).
   - Our ruler fixes its own figure at T0.
3. **Rounding destroys a real model, and compensation saves it.**
   - Fitting each matrix on the student's own inputs, front to back, turns a collapsed model into a working one with no gradient step. That start is worth more than 76,800 tokens of training from plain rounding (`../../PLAN.md`, sections 2J, 2K and 2M).
4. **The tied matrix has a working order.**
   1. Fit it for its output role on the teacher's final states, each row against its original plus the mean row error.
   2. Convert the body from that binary lookup.
   3. Refit the final gain.

   Done this way, the embedding cost 1.9 points of accuracy against 11.7 for rounding (`../../PLAN.md`, section 2L; rule 10).
5. **Errors cancel only where parts are fitted to each other.**
   - Restoring one original part into a working student makes it worse.
   - So no block is kept in full precision as a rescue (`../../PLAN.md`, section 2M, U5).
6. **What training moves.**
   - Few signs move early in training, and the latent state behind the signs is a factor of its own.
   - Useful sign changes cannot be chosen in one pass. They have to be found in sequence (`../../PLAN.md`, section 2M).
7. **The text decides reasoning.**
   - An open ternary conversion that matched on perplexity scored 30 of 100 on GSM8K.
   - With the teacher's own mathematics and code answers as text it scored 69 (`../../PLAN.md`, section 2I).
8. **KL screens and does not rank close candidates.**
   - KL orders pairs 2 or more points apart correctly 98% to 100% of the time. Pairs both within 2 points of the best it orders only 54% to 58%.
   - Choice among close candidates is by paired correctness on the reserve (`../../PLAN.md`, row C154).
9. **The best published binary result at this size keeps 89% of a 1.5B model.**
   - That is the body only, with the embedding in full precision (`../../PLAN.md`, section 2I).
   - Counting arguments put 99% out of reach for a parent that holds more than about 1.22 independent bits per weight. Whether Qwen3-1.7B does is unknown (`../../PLAN.md`, U2 and row C124).

## 4. Two boards, kept apart

1. **Recovery board.** Models trained from a released 1-bit file: PrismML's, or Boole-1.7B once projected into the format.
   - These are the cheapest steps and the best odds (`../ranked-work.md`).
   - A recipe that starts from a released file is a recovery recipe. It cannot convert a parent that has no such file, so it cannot carry to LFM.
2. **Formula board.** Models converted from the parent. Only this board earns T2 to T8 and T5.
3. **Lineage on every result.** Every result carries the starting file's hash, format, ancestor, and its score before and after on the same ruler (`../trials.md`, section 4).
4. **Four references, never mixed** (`../ruler-spec.md`, section 11):
   - PrismML's published figure;
   - its released file on this ruler;
   - the best released model verified in the format;
   - the project's own conversion from the parent.

## 5. Phases and steps

Each step lists the following:

| Field | Meaning |
|---|---|
| Goal | What the step is for |
| Rests on | The research behind it |
| Inputs | Files and results it needs |
| Work | The outcome required, not commands |
| Outputs | Files it writes |
| Passes when | The acceptance check |
| What the result changes | What each outcome decides |
| Depends on | Steps, hand-offs or owner decisions that must come first |

Steps in one phase run in the order given unless marked independent.

### Phase A1. Foundations: nothing is trained, and no candidate is scored

#### A1.1 Receive and check the parent

- **Goal:** one teacher, fixed by hash, loaded the way every later step loads it.
- **Rests on:** rows C9 and C92; `shared-rules.md`, section 4.
- **Inputs:** hand-offs X0 and X1 from Track B.
- **Work:**
  1. Check X0's manifest against the files on disk.
  2. Record which head the loader uses: stored head or tied embedding.
  3. Confirm that the tokenizer and chat template hashes match the manifest.
  4. Confirm that the thinking-off template inserts no system message.
- **Outputs:** `results/A1/parent-check.json`.
- **Passes when:** every hash matches, and the head question has one recorded answer.
- **What the result changes:** if the stored head differs from the embedding, the teacher is defined by the loader named in X0, and the strict converter refuses a stored head that is not the embedding (row C139, batch 13). The tied matrix is then fitted from the head the teacher actually uses. The choice is recorded in the preregistration.
- **Depends on:** X0, X1.

#### A1.2 The format contract and the codec

- **Goal:** a packer and reference decoder that write and read only strict files.
- **Rests on:** row C139 (the contract), row C65 (acceptance tests), trophy T1, `../trials.md` section 4 (round-trip fixtures), batch 13 (the PQ1_0 fallback and stock `llama-quantize` behaviour).
- **Inputs:** PrismML's released 1-bit 1.7B file; synthetic tensors.
- **Work:**
  1. Write the contract as code.
     - A scale is a non-negative finite FP16 number. Zero is allowed. Each value has one stored form. A group is 18 bytes.
     - Groups run along a row of 128.
     - A stored head equal to the embedding is written once. One that is not equal is refused.
     - A width that is not a multiple of 128 stops the conversion. There is no fallback to PQ1_0 or a higher-bit type.
     - Normalization gains are under the binary rule in the strict track. The named track keeps gains in 16 bits at 1.126 bits per weight.
     - Bits per weight are printed over the parent's count and over the count left after any fold.
  2. Build the fixtures:
     - all-positive and all-negative groups;
     - single-bit changes;
     - zero groups;
     - alternating signs, written as `003c` and sixteen `55`;
     - all zeros, written as `0000` and sixteen `ff` with canonical free sign bits;
     - negative zero;
     - ties at the scale's rounding;
     - subnormal and overflow scales;
     - padding at row ends;
     - the sign given to zero;
     - tied aliases;
     - tensor count on load;
     - cached decoding against a dense reference;
     - file bytes against the declared rate.
  3. Round-trip PrismML's released file bit for bit.
  4. Write a file and load it in an unmodified upstream runtime.
- **Outputs:** the codec under `scripts/codec/`, its tests, `results/T1/`.
- **Passes when:** every fixture passes, the round trip is bit-identical, and the upstream runtime generates from our file.
- **What the result changes:** T1 is won. A failure stops every later step that writes a file.
- **Depends on:** nothing but public files. The LFM layout for tensors with no row of 128 waits on the owner's decision D3, item 1. Qwen's own vectors all divide by 128: its query and key gains are 128 long and its other gains 2,048 long, so each is one or more whole rows under the rule settled between the reviewers.

#### A1.3 Rewrite the ruler, accept it, win T0

- **Goal:** the one measurement every model is scored on, accepted before any candidate is scored. Our own baseline is the ladder's missing row.
- **Rests on:**
  - `../ruler-spec.md`. Its sections 1 to 10 are a draft to be rewritten to the rulings.
  - Row C140, with every addition from batches 10 to 14.
  - Trial M1.
  - The rulings of rounds 1 and 2.
- **Inputs:** the parent from A1.1; the codec from A1.2; PrismML's 1-bit 1.7B; Boole-1.7B (as a comparator outside the format, since its second set of tied-matrix scales is outside the format); a pinned harness that can score a local server with rule-only answer extraction (row C4).
- **Work:**
  1. Rewrite the ruler to the rulings. That covers:
     - full BFCL v3 as the primary tool score, with the 13-subset single-turn score as a bridge;
     - chance values fixed before scoring;
     - the near-chance flag;
     - one policy for reasoning-mode breaks, fixed in advance, with template fixtures hashed;
     - scoring one sample at a time, since batched greedy decoding matched the serial run on 17 of 30 completions;
     - the runtime and its activation arithmetic named (llama.cpp's CPU path rounds activations to 8 bits per 32 values for Q1_0, while Metal keeps them in floating point);
     - one pinned revision passed to every loader and tokenizer;
     - code run in isolation;
     - the records of `../ruler-spec.md`, section 7, including the failure split.
  2. Run the acceptance checks of `../ruler-spec.md`, section 5: repeatability, stored form, teacher, reference retention.
  3. Score the three models with every item recorded.
     - Mark which answers ran out of budget, which loop, and which multiple-choice items gave no usable answer.
     - Sort every failed item into one of three: the format cannot hold it, training did not find it, or a useful state is read out wrong.
     - Report BFCL per subset.
  4. Measure the question-level correlation between PrismML's two released 1.7B models, so that the run count can be fixed (row C55).
- **Outputs:** the rewritten ruler specification; `results/T0/` with manifests, per-item outputs, the failure split and the table.
- **Passes when:** every acceptance check passes, or fails with its cause found and written down as section 5 of the ruler requires.
- **What the result changes:**
  - It fixes where "the next five points" starts on both boards.
  - The BFCL subset table decides whether tool text leans toward refusals, calls or format.
  - The mathematics split decides between text that teaches computing and text that teaches committing to an answer.
  - The share of answers that run out of budget or loop sets the value of on-policy training (I14).
- **Depends on:** A1.1, A1.2.

#### A1.4 The reserve set and the development measure

- **Goal:** a way to choose among candidates that never reads the ruler.
- **Rests on:** row C154 in full; U3; `../research/batch-14-comparison.md`.
- **Inputs:** none from the ruler. Items are written independently, in the ten benchmarks' formats.
- **Work:**
  1. Write the reserve V in the ten formats from separate sources.
  2. Run a pilot to measure discordance d between two candidates, then size V at N = 7.85 d/δ² for the resolution δ wanted.
  3. Build the screen:
     - KL from logits against the original parent, as mean, median and 99th percentile;
     - top-token agreement;
     - the expected agreement under optimal coupling (one minus total variation);
     - the parent's distribution stored as its top 128 tokens plus one tail bucket, checked per candidate against full KL;
     - the loop and cut-off check from the released QDA selector.
  4. Write the selection rule: the screen removes candidates. Paired correctness on V chooses among the rest. Pairs V cannot separate are ties.
  5. Write the selector-regret test: the points given up by picking the screen's best against the best on outcome.
- **Outputs:** V with its manifest and hash; `scripts/select/`; the rule in the preregistration.
- **Passes when:** V is screened against the ten benchmarks (restatements included), sized from a pilot, and hashed. The screen runs on a pair of known files and reports regret.
- **What the result changes:** every later choice between candidates uses it.
- **Depends on:** independent of A1.2 and A1.3. The pilot needs two scored files, which A1.3 provides.

#### A1.5 Training text and teacher targets

- **Goal:** clean text, and teacher targets stored the way training needs them.
- **Rests on:**
  - S1 and its specification;
  - `../ruler-spec.md`, section 9;
  - rule 11 (four kinds of text) and rule 12 (the teacher cache);
  - rows C64 and C158;
  - ideas I3, I9 and I18;
  - the rulings (text rendered in the ruler's mode).
- **Inputs:** public prompt sets; the parent.
- **Work:**
  1. Run S1, the cleanliness screen of tool-calling sources against the pinned BFCL v3 files.
  2. Build prompt quotas across mathematics, code, science, instructions, tool calls and knowledge, fixed before training.
  3. Have the parent answer them with thinking off, in each answer format the suite uses.
  4. Log the source of every prompt by benchmark family.
  5. Build the four text kinds for rule 11: generic, balanced task families, teacher-generated, and student-generated (made later, per candidate).
  6. Store targets as 32 to 50 token ids sampled from the teacher's distribution per position, with full distributions for a small verification set.
  7. Keep the rollout dataset S205 quarantined unless it passes the overlap screen.
- **Outputs:** T with manifests; `results/A1/s1/`; the teacher cache and its verification set.
- **Passes when:**
  - The restatement screen runs clean.
  - Every prompt's source is logged.
  - Training on sampled targets tracks training on full targets on the verification set.
- **What the result changes:** the text every training run uses.
- **Depends on:** A1.1. S1 is independent.

#### A1.6 Preregistration and records

- **Goal:** every choice that could flatter a result fixed before any result exists.
- **Rests on:** rows C14, C149, C150 and C142; section 6B of the plan; the rulings.
- **Work:** write `PREREGISTRATION.md`. It holds:
  1. the primary metric (the ten-benchmark mean);
  2. the T4 margin of 1.4 and its derivation;
  3. the question-pool enlargement list for when the paired standard error exceeds 0.50;
  4. the selection rule of A1.4;
  5. the stage cut rules of A4.4;
  6. the run counts and how they are fixed from measured spread;
  7. the scoreboard rule (every attempt kept in a ledger that is never rewritten; a confirmed claim only from a rule fixed in advance and a fresh run);
  8. the reliability record (how often the frozen recipe gives a valid packed file, with every failed run and its kind);
  9. the text of the transfer rule (C142), written before any LFM score is seen.
- **Outputs:** `PREREGISTRATION.md`, the attempt ledger and the reliability record.
- **Passes when:** both reviewers have checked it against the rulings and the owner's decisions D3 and D4 are recorded in it.
- **Depends on:** D3, D4.

#### A1.7 Training memory and throughput

- **Goal:** the cost of one training step of Qwen3-1.7B with latent weights, measured, so that runs are specified on facts.
- **Rests on:** row C10; `../trials.md`, section 4.
- **Work:**
  1. Measure peak memory and tokens per second for full latent-weight training of the 1.7B model on the training machine, with latents in FP32 or compensated writes (exported BF16 latents reverted 96% of a ternary fine-tune's code changes, S198).
  2. Measure the same with one block's gradients in memory at a time (H10).
- **Outputs:** `results/A1/c10.json`.
- **Passes when:** both figures are measured on the machine named in D1.
- **Depends on:** D1.

### Phase A2. Diagnostics on released files: forward passes and weights only

The four scripts below run in any order; none trains. S4 runs together with Track B's first measurement (`map-track.md`, step B4), so the damage map and the map's damage audit read the same items in one pass.

#### A2.1 S2, fingerprint of the released file

- **Rests on:** `../specs/s2-fingerprint.md`; rows C76, C90 and C92; ideas I8 and I21.
- **Outputs:** `results/S2/`.
- **What the result changes:**
  - If scale growth is concentrated in the matrices that write into the residual stream, the 2.26 figure is a by-product.
  - Growth everywhere means the scales carry part of the recipe.
  - A configuration difference found here (context length, position scaling, 151,669 against 151,936 vocabulary rows) is fixed in the ruler before scoring.

#### A2.2 S3, grouping ceiling

- **Rests on:** `../specs/s3-grouping-ceiling.md`; rows C50 and C67; idea I1.
- **Outputs:** `results/S3/`.
- **What the result changes:** a sorted-grouping gain inside the 0.2% to 2.9% measured on other models closes I1 for the body. A clearly larger gain opens a model-level check of I1.

#### A2.3 S4, paired damage map, merged with the map's first damage measurement

- **Rests on:** `../specs/s4-damage-map.md` with every addition in `../trials.md` (by matrix class, the opening-line probe, the answer-format probe, the recall, copying and composition probe, the margin-survival table); ideas I12, I15, I16 and I19.
- **Outputs:** `results/S4/`, and the map's damage audit on the same items (X3).
- **What the result changes:**
  - Mostly narrow misses: scale training is expected to return knowledge.
  - Parting in the first layers: knowledge waits for sign training.
  - Layers that agree in direction: hidden-state matching enters as an arm. Layers that do not: it is dropped.
  - Answers that change with arithmetic width: the runtime setting is fixed in the ruler.
  - Call damage placed mid-network: scale training gains an arm on those blocks.
- **Depends on:** the coordinate check that opens S2.

#### A2.4 S5 and the block swap

- **Rests on:** S5 in `../trials.md`; rows C59 and C116; ideas I12, I17, I20 and I21.
- **Work:**
  1. Run S2's script unchanged on Boole-1.7B, the independent ternary reproduction, and the weaker open pairs.
  2. Re-tie Boole's two scale sets by the rule fixed in advance: the single scale is (h_in u + h_out v)/(h_in + h_out), at a cost of h_in h_out/(h_in + h_out)(u - v)².
  3. Run the block swap of C59: a parent block placed in the binary network, and the reverse.
- **Outputs:** `results/S5/`, `results/C59/`.
- **What the result changes:** where Boole's movement and scales differ from PrismML's is where its lead lies, and whether Boole projected into the format is an admissible recovery start.

### Phase A3. Recovery board: training from a released file

Steps A3.1 to A3.4 run only after the owner approves writing their specifications (D2), the ruler is accepted (A1.3), and S4's result is read (A2.3). Each specification is written in full before its run and reviewed by both reviewers. Row C111 is settled on paper inside these specifications: the learning-rate schedule, the form of the budget on sign changes, the handling of the tied matrix's two roles, whether the scale is its own parameter, and the backward rule.

#### A3.1 Scales and gains, three drafts and a control

- **Rests on:** trial M2 as split by round 1 of the rulings (scales alone with gains frozen; gains alone; both); row C141; the label-only control added on 27 November 2026; ideas I4, I9 and I17; rank 2 of `../ranked-work.md` (55%).
- **Work:**
  1. Train scales alone with gains frozen, gains alone, and both, from PrismML's released file, against the teacher's targets on the text of A1.5, on a ladder of token budgets.
  2. Run the label-only control in the exact format.
  3. Add an arm on the tied matrix's scales, its roles handled separately, if S4's exchange returns lost items.
  4. Add an arm on mid-network scales if S4 places the call damage there.
- **Acceptance checks:** signs unchanged by checksum; scales rounded to FP16 and stored before scoring; bit count unchanged; the packed file's signs counted against the trained signs before any scoring.
- **What the result changes:** five points earns step R75. A rising slope short of five says to spend more tokens. A flat slope sends the work to A3.2.

#### A3.2 Signs and scales

- **Rests on:** trial M3, with every setting its row lists and the sources in `../research/batch-2-comparison.md`; ideas I13, I15, I22, I23 and I32; rank 1 of `../ranked-work.md` (78%).
- **Work:** train signs and scales from the best file of A3.1. The specification fixes:
  - the estimator, with arms compared at an equal rate of sign changes;
  - scales as a computed value times a learned factor starting at 1, or as their own parameter (I32);
  - the latent magnitudes and their rule at an exact zero;
  - the budget on sign changes with scales re-fitted (I13);
  - the tied matrix's two roles (I12);
  - the schedule.

  Arms: hidden-state matching (I15), a final-hidden-state term, the start from parent and child together (I22), and a next-token term (I23). Record movement at every checkpoint (share of signs changed, scale ratio, change by size of parent weight). Scores at checkpoints come from the packed file, with a fixed closed-book knowledge probe.
- **What the result changes:** each confirmed five points is a recovery step.

#### A3.3 On-policy stage

- **Rests on:** idea I14 (50% that it adds at least a third of a step); H19; S29 and S30.
- **Work:** after A3.2, the student generates its own answers and the teacher scores its tokens, on prompts disjoint from every benchmark, beside a fixed-corpus control at equal tokens.
- **What the result changes:** if it helps, it enters the formula board's recipe as a stage (A4.4).

#### A3.4 Boole projected into the format, as a second start

- **Rests on:** rulings round 1 (models outside the format are allowed as initializers, never as in-format results until projected and audited); A2.4.
- **Work:** if A2.4's re-tied file loses little, repeat A3.1 and A3.2 from it, as a separate lineage.

### Phase A4. Formula board: conversion from the parent

#### A4.1 The strict rounded file and T2

- **Rests on:** rulings round 2 (for each parent, a strict rounded file with no training is made and scored); trophy T2; S33.
- **Work:**
  1. Write two strict files from the parent with no training: sign with the group mean as scale, and sign with scales solved jointly against input covariance.
  2. Score both on the ruler.
  3. Measure, on D's development split, KL from logits against the floor from X1.
- **Outputs:** `results/T2/`.
- **What the result changes:** it is the starting line of every conversion and a test of the harness.

#### A4.2 The compensating start on Qwen

- **Rests on:**
  - sections 2K, 2L and 2M of the plan;
  - rule 10's fixed order;
  - rows C84 and C85;
  - S72 (propagation strength).
- **Work:** build the start every binary candidate uses unless its own method forbids it.
  1. Fit the tied matrix for its output role on the teacher's final states, each row against its original plus the mean row error. Run the sign search until fewer than 1% of signs change in a pass.
  2. Convert the body front to back from that binary lookup, each matrix fitted on the student's own inputs.
  3. Refit the final normalization gain against the teacher's logits with the per-position vocabulary mean removed.

  Rows C97 and C98 settle two choices first, on the small decoder (A4.3): propagation strength (0, 1/2, 1) and sign-search convergence.
- **Outputs:** the start file, packed, with `results/A4/start/`.
- **Passes when:** the start is scored on D's development split and on the screen, against T2's two files.
- **What the result changes:** the start every candidate of A4.4 trains from. On the 135M decoder the same start kept 48% of accuracy with no gradient step, against 10% for rounding.

#### A4.3 Small-decoder pilots

- **Goal:** settle the open choices that rows C89, C93, C96, C97, C98 and C99 leave, on SmolLM2-135M, before the 1.7B race spends real budget. The questions do not change with size; the cost does.
- **Rests on:** those rows; section 2M of the plan.
- **Work:**
  1. Rotation inside the loop, as the runtime applies it.
  2. A scale-only control from the compensating start.
  3. Three seeds per arm, for the seed spread.
  4. The flip-cost latent magnitude as a third latent arm.
  5. Selection of signs in sequence in small steps, without latents.
  6. The tied matrix with a smaller epsilon and its own learning rate.
  7. Propagation strength.
  8. Sign-search convergence.
  9. The last block fitted to the teacher's logits through the binary output matrix.
- **Outputs:** `results/A4/pilots/`.
- **What the result changes:**
  - Each pilot either fixes a setting of A4.4 or adds an arm to it. The specification of A4.4 cites which.
  - A pilot result on 135M never decides a 1.7B claim. It decides what the race tries first.

#### A4.4 The staged race (T3)

- **Rests on:**
  - hypothesis H2 and its candidates;
  - rules 10 and 11;
  - row C144 and idea I34 (the fold);
  - the rulings: a transform newly required at inference is a separate track, and the fold is not the default;
  - rows C17 and C141;
  - ideas I24, I30, I31, I32 and I43.
- **Arms.** Each runs from the A4.2 start unless its method forbids it:
  - A, straight-through training with the teacher;
  - C, the OneBit start;
  - F, block-wise conversion with error feedback, with and without the on-policy stage;
  - G, the shrinking cage, closed by a fixed group norm (I24);
  - H, the vertex penalty as a first stage;
  - straight-through training with the scale as its own parameter (I32);
  - the blended forward weight (I30);
  - letting unconverted matrices absorb each conversion (I31);
  - the strict arm without the fold and the strict arm with it, both run, since the formula freezes one.

  The progressive squeeze (B) and migrate-then-snap (E) run if the pilots or the paper checks keep them. Rotation inside the loop (D) needs a transform at inference, so it runs in its own named track beside the strict one, scored separately (H3, C17).
- **Before any optimizer of our own runs,** two checks on paper:
  1. its first update at the teacher is not zero;
  2. its end point is exactly representable in the format.
- **Stages.**
  1. Cheap starts are screened at 250 thousand to 1 million tokens.
  2. Arms are compared at cumulative checkpoints of 100 thousand, 1 million, 10 million and 100 million processed tokens, on the fully packed model.
  3. The field is cut at each stage by a rule written before the stage starts. A candidate is not cut for a slow start alone: its curve's slope counts.
  4. No candidate is cut on KL alone. A cut needs a loss on both KL and top-token agreement larger than the spread between seeds.
- **Factors crossed in the first stages:**
  - the four kinds of text;
  - the hidden-state term, on and off;
  - the latent state, declared and controlled: restored magnitudes by default, constant magnitudes and flip-cost magnitudes as controls.
- **Logged for every run:** unique tokens, processed tokens and trainable parameters, kept apart; the four cost ledgers of `../trials.md`, section 4.
- **The winner** is chosen by the preregistered rule using the screen and V, never the ruler.
- **Outputs:** `results/T3/`.

#### A4.5 Scale the winner, confirm T4, climb

- **Rests on:** section 6B of the plan; the rulings; trophies T4 and T6.
- **Work:**
  1. Train the winner fresh, at least five times with runs named in advance, at the budget the race curves point to. Packing and scoring follow the scoreboard rule.
  2. Test T4 against PrismML's released file at margin 1.4.
  3. From there, each further five points is attempted as its own development cycle: a change chosen on V, trained fresh, confirmed on the ruler under section 2B.
- **Outputs:** `results/T4/`, `results/steps/formula/`.

#### A4.6 The map-guided race

- **Rests on:** row C164; `../research/batch-15-comparison.md`, sections 2 and 3; `../research/batch-15-second-reviewer.md`, sections 2C and 2D; ideas I44 and I45; CircuitTier (S246), where plain weight magnitude did as well as the interpretability signals and a matched random control was essential.
- **Arms:**
  - A: KL to the original teacher.
  - B: A plus native activation error.
  - C: A plus activation-aware sensitivity, including the weighted scale s* = max(0, bᵀHw / bᵀHb) with neighbouring FP16 values tested (I45).
  - D: A plus matched random feature directions.
  - E: A plus a map-weighted feature loss, with weights from logit influence on the project's own items.
  - F: E plus intervention targets.
- **Common to all arms:** same parent bytes, codec, corpus, exposures, schedule, seed protocol and validation. The strict codec holds in every arm: no FP16 islands and no runtime modules.
- **Work:** run the arms from the winner of A4.4 as the common baseline. The three-view damage audit (X3) is a secondary measure.
- **What the result changes:** E or F beating D and C under the step rule makes the map part of the formula. Otherwise the map stays a diagnostic.
- **Depends on:** X4 from Track B; A4.4.

#### A4.7 Toward 95% and 99%

- **Rests on:** U2; row C124 (the capacity measurement); idea I14; T8.
- **Work:**
  1. Each step continues as in A4.5.
  2. Before any claim of 99%, the capacity measurement of C124 is specified with both reviewers' requirements. It runs only with the owner's approval. It says whether two-level weights can hold 99% of this parent's stored load.
  3. T8 needs a paired standard error near 0.21 points, which is measured, not assumed (`../../PLAN.md`, section 6B, rule 7).

### Phase A5. Transfer to LFM

- **Rests on:** rows C142, C143, C63, C18 and C19; hypotheses H4 and H5; CH5; the rulings of round 2 on transfer, near-chance benchmarks, LFM3's reasoning mode and diagnostic arms; `../research/batch-7-findings.md` and `../research/batch-10-findings.md`.
- **Order:**
  1. **Freeze.** Before either LFM model is scored, hash the whole recipe with its numbers, and the procedure for every setting computed from the target. Exposure is counted in documents, with bytes and each model's own tokens reported. Name the transfer as "the same numbers" or "the same adaptive algorithm".
  2. **Pin the targets.** Pin LFM2-1.2B and LFM3-1.7B by the procedure of `shared-rules.md`, section 4. Measure the LFM3 parent's mode-break rate per benchmark with reasoning off before any comparison.
  3. **Code check.** Run the frozen recipe on LFM2-350M to check that the code runs. If its curves shape a choice, that is recorded as LFM-informed.
  4. **First target.** Score LFM2-1.2B on the ruler with the frozen recipe, using its own chat template and call syntax, chance values and near-chance flags. Apply the transfer test of section 2C.
  5. **Second target.** Score LFM3-1.7B under the same frozen version. It is never scored under a version that LFM2's result has caused to be changed.
  6. **Kernels and gains.** The strict arm groups kernels across 128 channels for each tap (D3, item 1). Gains in 16 bits is the named track, and a kernel in 16 bits is its own labelled arm.
  7. **On a shortfall.** First check the format, the code, the optimization and the ruler. Then run the twelve diagnostic arms listed in advance (`../research/rulings-2-second-reviewer.md`, section 10B), each with a random relaxation of as many weights as control. A failed frozen transfer stays as the primary record. A changed formula is a new version, confirmed on a target whose scores it has not seen.
- **Outputs:** `results/T5/`.

### Phase A6. Replication and release

1. **T7.** A fresh agent, given only the repository and no conversation history, reruns T4 and lands inside the reported interval.
2. **Releases** follow section 5A of the plan:
   - A release is frozen and pinned by hash.
   - Improvement ships as the next release, scored on the same ruler and compared by the paired test.
   - Each five-point step is a candidate release.
3. **The write-up** (row C24): hypotheses, protocol, every result including failures, code and manifests.

## 6. Stop rules

1. **Missing input.** A step stops and reports when its acceptance check fails, when an input is missing or does not match its manifest, or when a result contradicts a fact in section 3.
2. **No ruler, no score.** No score from an unaccepted ruler is used.
3. **No training without a specification.** No training run starts without its written specification reviewed by both reviewers.
4. **Seeds.** No run is added, dropped or repeated because of its score.
5. **Broken format.** A file that fails the codec's checks is not scored.
6. **Map defect.** If the map track reports that a Track A result rests on a defect (a wrong hook, a wrong tap order, a template fault), the result is held until the defect is resolved.

## 7. What this agent never does

1. **The ruler.** It never reads the ruler to choose anything, and never trains or calibrates on a benchmark item or its restatement.
2. **Exemptions.** It never keeps a tensor in higher precision in a strict file, adds a runtime module, or counts an inference change as a conversion result.
3. **Reporting.** It never reports a training-time weight score as a file score, and never reports an observed gain as a confirmed step.
4. **The map.** It never edits Track B's outputs or dictionaries.
5. **Public actions and credentials.** It never pushes, publishes or touches credentials (`shared-rules.md`, section 2).

## 8. Open items this plan carries, and where each closes

| Item | Closes in |
|---|---|
| Head against embedding bytes (C9) | X0, A1.1 |
| Format contract (C139), codec tests (C65) | A1.2 |
| Ruler rewrite (C140), per-benchmark test (C143), scoreboard (C149), reliability record (C150) | A1.3, A1.6 |
| Development measure (C154), U3 | A1.4 |
| Training text (C158), teacher cache (C64) | A1.5 |
| Memory and throughput (C10) | A1.7 |
| Weights audits (C76, C90, C92), block swap (C59) | A2 |
| Settings for sign training (C111), draft specifications (C141) | A3, A4 |
| Open work on the small decoder (C89, C93, C96 to C99) | A4.3 |
| The fold (C144), rotation (C17) | A4.4 |
| Map-guided race (C164) | A4.6 |
| Capacity (C124) | A4.7 |
| Transfer (C142, C63, C18, C19) | A5 |
