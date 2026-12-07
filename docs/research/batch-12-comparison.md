# Batch 12: the two reviews compared

The first reviewer's findings are `batch-12-findings.md`. The second reviewer's document is filed as `batch-12-second-reviewer.md`; its links into this repository are rewritten as relative paths. Each reviewer worked without sight of the other. What was taken from the second reviewer was checked at its source or by arithmetic first, and the check is named.

## 1. Result

- **The first reviewer found a ternary LFM3-1.7B with a published recipe, which the second reviewer missed.** Triolet 1.7B converts LFM3-1.7B to three levels with an FP16 scale per 128, behind a fixed Hadamard, the embedding included in its engine file, by forward-KL distillation from the BF16 weights; it keeps 86.3% of LFM3's nine-task mean with reasoning on. It is the only low-bit LFM3 with a recipe and makes the plan's "no LFM model at 1 bit or three levels" out of date.
- **The second reviewer found four sources the first reviewer missed, each confirmed at source.**
  - QDA (arXiv 2611.23388, 17 November 2026): KL from the parent orders 82% of 44 checkpoint pairs as full evaluation does, layer error 73%.
  - Lightwave's SCTQ report (19 November 2026): a ternary Qwen3-30B-A3B that scores 91% on its development suite and 56% on held-out tasks.
  - A set of 76,800 non-thinking rollouts written in Qwen3-1.7B's template.
  - A study of how multiple-choice scoring rules change measured quantization effects.
- **The second reviewer saw figures the first reviewer could not.** It reports readings of all nine figures of S75 version 5, figures 2 to 4 of S47, and figures of S7, S9, S14, S15, S17, S74, S137, S155 and the LFM3 report. They are recorded as its readings; the first reviewer has no route to the pixels to confirm them.
- **The second reviewer's one correction to a source is wrong.** It says LFQ (S74) reverses the roles of reference and prediction in a worked example. The paper's two cases have different full-precision distributions, and its printed values are right. Section 6A.
- **The second reviewer corrects the plan once, rightly.** LFM3's table 28 was scored at top-p 1.0, not the report's usual 0.95. Confirmed.
- **Neither return meets the reading standard.** Both say so.
- **Odds.**
  - LFM2-1.2B: 30% (first reviewer) and 40% (second).
  - LFM3-1.7B: 33% and 35%.
  - 90% on Qwen3-1.7B: 37% and 40%.
  - 99%: 3% and 5%.

## 2. Depth of each read

| | First reviewer | Second reviewer |
|---|---|---|
| Route | Fetch tool's account of pages; code read through the GitHub API; no figures | Page images and text layers of PDFs; could not reach this repository's queue or a pinned copy of the plan |
| New sources read | 19, listed in its section 7 | Ten new or revised, plus release and dataset checks |
| Figures | None | 36 figures across 16 sources |
| Code | QATFactory's quantizer and loss, PrismML's fork release, BitTern's README | llama.cpp's quantizer and converters at an older revision (line ranges), Quamba's submodule list |

## 3. Where the two agree

- **Ternix.** Both read it the same way:
  - teacher mean 65.25, Ternix 50.16, 76.9% kept;
  - source scales lower development KL from 0.356 to 0.339 and add 1.3 points;
  - the input factor is a multiply at run time.
- **BitState** has no bearing on converting a pretrained transformer.
- **Ternary is not binary**, and no new result is a strict-format result.
- **CAT-Q's training code and QDA's code** are announced but not released.
- **Boole's and PrismML's scores** belong to their own harnesses and are not interchangeable.
- **The model file headers and LFM3's tokenizer file** remain unread by both.

## 4. What the second reviewer found that the first did not

### 4A. QDA, a measured test of KL as a ranking signal

Confirmed at arXiv 2611.23388:

- **Source.** Li, Zhao, Han, Zhu; submitted 17 November 2026.
- **Signals compared.** On 36 checkpoints of four reasoning models at three precisions, pairs whose accuracies differ by less than 0.05 points were dropped, leaving 44. KL from the parent on reference traces orders 82% of them as full evaluation does; layer-wise error orders 73%.
- **Cost.** One KL score takes 3 to 12 GPU-minutes against 23 to 86 GPU-hours for a full evaluation.
- **The parent's distribution is stored as its top 128 tokens plus one bucket for the rest.**
  - The bucket holds 0.015% to 0.048% of the probability.
  - On nine checkpoints the estimate is 0% to 0.4% below the full KL, and it can never exceed it.
  - The cache takes 0.47 to 1.09 GiB, against 0.21 to 0.56 TB for full distributions.
- **The second reviewer's caveats hold:**
  - the 44 pairs are not independent;
  - the traces are reasoning traces written by the models themselves;
  - the tail bound must be checked per candidate at 1 bit, where a student can move mass into the tail;
  - the code is promised, not released.
- **For the project:** the first measurement of KL against full evaluation across methods, with a storage route for the parent's distribution that fits the project's hardware. It does not test ranking among 1-bit recipes.

### 4B. Lightwave's SCTQ

Confirmed at the author's report, 19 November 2026.

- **Format.** Qwen3-30B-A3B's experts, about 95% of its parameters, are made ternary at 2.125 bits per weight including one 16-bit scale per 128. Attention, router, embedding and output head stay BF16.
- **Method.** A closest-fit start, then layer-by-layer reconstruction, then a whole-model pass matching the parent's next-token distribution on web text and the parent's own chat, tool and reasoning transcripts.
- **Against the CAT-Q recipe:**
  - BFCL non-live 0.7 to 88.7 (parent 89.8);
  - GPQA Diamond 0.0 to 45.8 (parent 60.6);
  - CAT-Q scores 0.0 on four of five held-out reasoning and long-context tasks.
- **Development against held-out.** The development score is 91%, but the held-out reasoning and long-context mean is 56% for both the first and the last checkpoint. Across those checkpoints, held-out GPQA rose from 61% to 76% while held-out GraphWalks fell from 57% to 37%.
- **For the project:** a recipe selected on a development suite kept 91% there and 56% on tasks it never saw. This is the case for the confirmation set in row C154, measured. It also shows that a published 1.58-bit recipe (CAT-Q) can score zero on reasoning it was not calibrated for.

### 4C. Non-thinking rollouts in Qwen3-1.7B's template

Confirmed at the dataset card, `YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking`:

- **Generation.** Qwen3-4B-Instruct-2507 as teacher, Qwen3-1.7B's tokenizer and template, thinking disabled, temperature 0.7.
- **Contents.**
  - 76,800 rows, 286M tokens, of which 264M are completion;
  - 14.3% of completions hit the 8,192-token cap;
  - prompts from NVIDIA's OpenMathReasoning, OpenScienceReasoning-2 and OpenCodeReasoning;
  - token IDs stored, no logits;
  - no single licence asserted, and no date on the card.
- **For the project:** a ready source of thinking-off prefixes in the parent's own format. It is not the parent's distribution, since the teacher is a larger model, and its prompts must be checked against the ten benchmarks' items before any use.
- **The other dataset it names** (`LH-Tech-AI/Qwen-3-1.7B-with-Reasoning-x500`) has 500 rows with reasoning traces from Qwen3-1.7B run through Ollama, and too little to matter.

### 4D. Measurement artifacts in quantized small models

Confirmed at arXiv 2611.32848 (Abbas, Zia, Windridge, 24 November 2026):

- **Setup.** Eight instruction-tuned models under 2B, at float16, LLM.int8() and NF4.
- **Scoring rules disagree.** Cloze and lettered multiple-choice scoring agree on quantization effects at rho 0.10, against a noise ceiling of about 0.77; 13 of 64 comparisons differ significantly.
- **Position bias.** SmolLM2-135M scores 97.5% on HaluEval with options in the released order, 0.5% reversed, and 47.6% under cloze.
- **For the project:** MMLU-Redux and GPQA Diamond are multiple-choice on the ruler. Option-order and parser fixtures on a diagnostic set belong in the ruler's check. The ruler itself is not redefined after the fact.

### 4E. LFM3's table 28 settings

- **What the report says.** The top rows of table 28 were scored "with thinking on, temperature 0.6, top-p 1.0, no top-k cutoff, no repetition penalty, and a 32,768-token context", on AMD MI325X. Confirmed at the report's text.
- **What the plan says.** Row 238 says every text score Liquid AI publishes for LFM3 uses top-p 0.95. That is the report's default in section 7.6; table 28 is an exception.

### 4F. Smaller additions, each checked

| Item | Check | Outcome |
|---|---|---|
| Ternix physical size: 2.53 GB against 19.31 GB is about 2.1 bits per weight overall; the 1.67 counts trits only | Arithmetic | Right |
| Ternix: a column factor that varies within a group of 128 cannot be stored under signs with one scale per group | Algebra | Right; the plan's H11 already gets such factors free by absorbing them in neighbouring weights, on 81.9% of Qwen3-1.7B's parameters |
| Ternix's LFM3-1.7B rows, means 37.11 (BF16), 35.72 (Q4_K_M), 37.43 (Q8_0) | The BF16 and Q4_K_M rows sum to their printed means | Consistent; the HTML table could not be fetched a second time |
| Boole-1.7B's harness: EvalScope 1.4.2, bfcl-eval 2025.10.27.1, BFCL's 13 single-turn subsets, GPQA sampled ten times | Matches the plan's C130 and batch 8 | Not new |
| Bonsai 2.5's coding and tool retention | Matches row 291 (S154) | Not new |
| llama.cpp issue 29058 | Read through the GitHub API | It asks upstream to support PrismML's ternary 27B types 142 and 143, which need a Hadamard on activations; nothing for the strict format |

## 5. What the first reviewer found that the second did not

- **Triolet 1.7B**: the ternary LFM3-1.7B with its recipe and nine-task scores (first reviewer's section 2A).
- **RoleQ**: ternary Qwen3-1.7B with role-aligned scales.
  - WikiText-2 perplexity 1,245.9 with no rotation and 119.8 with a random Hadamard, before training.
  - 20.3 after scale-only distillation from rounded codes.
- **The BF16 export paper**: ternary code changes reverted at export, GSM8K from 58.8% to 0.8% on one fine-tune. The remedy is a census of deployed against trained codes, with FP32 or compensated latents.
- **SLQ, REAL-Q and TASA on U3.**
  - SLQ: KL tracks accuracy near lossless, below 0.01, and not at heavy compression; it defines the agreement rate EAR.
  - REAL-Q: at 4 bits on Qwen3-1.7B, KL ranks five methods as accuracy does.
  - TASA: at 7B to 8B, perplexity sensitivity and math sensitivity are uncorrelated layer by layer.
- **CAT-Q's ternary Qwen3-1.7B checkpoint**, a fourth low-bit model of the parent, with a packed g128 file.
- **QATFactory's trainer and diagnostics**, and **PrismML's pq1_0 release** for widths that are not multiples of 128.
- **Compute-optimal QAT**: at 1 bit, the best share of training spent in QAT is 38% to 70% of tokens; this applies from scratch only.

## 6. Disagreements and errors

### 6A. LFQ's worked example (S74)

The second reviewer writes that LFQ's cross-entropy for case (ii), −0.9 ln 0.6 − 0.1 ln 0.4, reverses reference and prediction. It recomputes the case as if both cases shared the parent distribution (0.6, 0.4). The paper's case (ii) has parent (0.9, 0.1) and student (0.6, 0.4) (section 2), so the printed 0.55 is correct, and so is 0.75 for case (i).

The example does have a weakness, and it is a different one. Recomputed here:

| Case | Parent | Student | Squared error | Cross-entropy | Parent entropy | KL |
|---|---|---|---|---|---|---|
| (i) | (0.6, 0.4) | (0.4, 0.6) | 0.08 | 0.754 | 0.673 | 0.081 |
| (ii) | (0.9, 0.1) | (0.6, 0.4) | 0.18 | 0.551 | 0.325 | 0.226 |

Cross-entropy is lower for case (ii) only because that parent has lower entropy. KL, which has the same gradient for a fixed parent, ranks case (i), the case with the flipped top token, as closer. The example therefore shows nothing about cross-entropy against top-token preservation. What both reviewers take from it for U3 still holds: neither KL nor cross-entropy guarantees the top token.

### 6B. Errors

The first reviewer's:

- Missed QDA, Lightwave's report, the non-thinking rollouts and the measurement-artifacts study. All four are within the search window, and QDA bears directly on U3.
- Gave Ternix about 1.67 bits per weight. That figure counts trits only; scales take the file to about 2.1. Corrected in its findings.
- Proposed idea I34 as the home for Ternix's source scales. The plan's H11 is the home: the factors are free there by absorption. Corrected in its findings.
- Called BitState abstract-only and left its code unopened. The repository the second reviewer names was not found under that owner and name through the GitHub API.
- The plan's register carries Boole's preview twice: S159, and S194 added in batch 11.
- Row 238 stated a single decoding setting for every LFM3 score; table 28 is at top-p 1.0.

The second reviewer's:

- **The S74 "correction" is false (section 6A).** Had it been adopted, the plan would carry an error attributed to the paper.
- **Ternix CPU MMLU transcribed as 56.36.** The printed CPU mean of 49.93 requires 58.36, and 58.36 is what the first reviewer read.
- **Measurement artifacts quoted as rho 0.13 and 14 of 64.** The paper gives 0.10 and 13 of 64.
- **Presented as new five things the project already holds:**
  - S24's table 13 against its text (plan H13, batch 11);
  - S47's figure 4 measuring L1 displacement, not flips (row 295);
  - LFM3's table 28 (its own batch 11 find);
  - the Hessian-weighted group-scale refit, already in the project's scripts and pointed out to it after its batch 11 addendum;
  - column factors made free through exact transforms (H11, with the 81.9% count).
- **Missed** Triolet, RoleQ, the BF16 export paper, SLQ, REAL-Q, TASA, CAT-Q's checkpoints, QATFactory and PrismML's pq1_0 release.
- **Dated llama.cpp issue 29058 to 17 November** without showing the date. The issue's text cites the files as of 17 September.
- **Could not reach the queue or a pinned plan.** Its crosswalk is against an older served copy, and section 6 of the queue went unchecked.

Kudos to the second reviewer:

- QDA, found and read with its caveats right.
- Lightwave's development and held-out split, which is the best evidence yet for the project's confirmation set.
- The rollouts set, with its truncation count.
- The measurement-artifacts study.
- The table 28 settings.
- The figures, seen where the first reviewer has no route.
- Its physical-size arithmetic for Ternix.

## 7. What is adopted

- **Row 237:** "no LFM model at 1 bit or three levels" is replaced by Triolet's result and exceptions.
- **Row 238:** table 28's settings are stated as an exception.
- **U3** gains QDA, SLQ, REAL-Q, TASA and the LFQ example as recomputed in section 6A.
- **C154** gains:
  - EAR as the agreement screen;
  - QDA's top-128 cache as the storage route for the parent's distribution;
  - CAT-Q's ternary Qwen3-1.7B in the panel;
  - Lightwave's 91% against 56% as the measured reason for the confirmation set;
  - option-order and parser fixtures for the two multiple-choice benchmarks.
- **C141** gains a census of packed signs against trained signs before any scoring, and FP32 or compensated latents.
- **H11** gains Ternix's measured value for column factors at ternary.
- **Repair candidate 1** gains RoleQ's scale-only distillation from rounded codes on Qwen3-1.7B.
- **A new research row (C158)** for teacher-text candidates: the rollouts set, checked against the ten benchmarks' items, its licence chain and its truncation.
- **Sources S196 to S210** enter; S194 is marked as the same document as S159.
- **The second reviewer's figure readings stay in its document as its readings.** None of them changes a plan row.

## 8. Odds after the comparison

| | First reviewer | Second reviewer |
|---|---|---|
| LFM2-1.2B within five points of the Qwen result | 30% | 40% |
| LFM3-1.7B within five points | 33% | 35% |
| 90% on Qwen3-1.7B, strict format | 37% | 40% |
| 99% | 3% | 5% |

The first reviewer does not move after the comparison. QDA and Lightwave bear on how candidates are chosen, not on what a 1-bit Qwen3-1.7B can keep.

## 9. Still open

- The figures the first reviewer cannot see; the second reviewer's readings are not confirmed.
- The model file headers (row C9) and LFM3's tokenizer file.
- Section 6 of the queue: the PRISM article's code, on-policy distillation's code, the Sigma-Delta sampler's code.
- QDA's and CAT-Q's code, when released.
- Ternix's table I, read once each by the two reviewers through different routes.
