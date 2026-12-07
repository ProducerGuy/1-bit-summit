# Batch 12, first reviewer

Items: A, what is new since mid-November 2026; B, shortcuts that would save the project work; C, the reading backlog. Brief: `docs/research/batch-12-prompt.md`. Probabilities before reading: LFM2 30%, LFM3 30%, Qwen 90% 37%, Qwen 99% 3%.

## Not read in full

- **Papers read through the fetch tool.** Every arXiv paper below was read through the fetch tool's account of the page, not the page text; long pages were read in two parts. Figures were not seen. Where a page ran past what was read, the section says so.
- **BitState (arXiv 2612.01664).** The arXiv page was refused twice by the fetch service's shared cap on arXiv visits; read through alphaXiv's abstract page and a search excerpt only.
- **Triolet 1.7B's code** (gitlab.lisn.upsaclay.fr) and **optimizer, latent precision and KL temperature**: not on the card or in TECHNICAL.md; the code was not opened.
- **QATFactory**: `fake_quant.py`, `kd_loss.py` and the licence read whole; `q4_k.py`, `q4_k_gguf.py` and `generate_distill_dataset.py` fetched, not read line by line; the rest of the repository not opened.
- **llama.cpp `src/llama-quant.cpp`**, lines 900 to 3,130 (the target-size type allocator): not read. The strict format gives every matrix one type, so the allocator does not decide anything for the project.
- **Figures of S7, S9, S14, S15, S17, S22, S23, S24, S33, S34, S36, S44, S47 (figures 2 to 4), S52, S55, S61, S71, S74, S75, S135, S136, S137, S155, S169 and the ARB-LLM supplement's figure pages**: no route to the pixels of a figure that exists only on arXiv was found; unchanged from batch 11.
- **Quamba2's code beyond the convolution layer, S191 and S51 in full, the "Comprehensive Evaluation" study, LFM3's tokenizer file, per-tensor names and shapes in the model headers**: not read this batch.
- **New versions of cited papers**: the fetch tool serves cached abstract pages (the copy of S191's page is dated 7 October 2026), so a new version cannot be detected reliably that way. Only S75 (version 5, found in batch 11) and S191 (an EMNLP 2026 Industry Track version exists) are known to have changed.
- **Pipette**: the rows under 2 bits and Liquid AI's rows were read through the owner's browser (`pipette-quality-rows.md`); LFM2.5-1.2B's rows not yet.

## 1. Summary

- **A ternary LFM3-1.7B with a published recipe exists.** Triolet 1.7B (LISN, Universite Paris-Saclay and CNRS) converts LFM3-1.7B to ternary weights with one FP16 scale per 128, behind a fixed 128-column Hadamard, the tied embedding included in its engine file, by forward-KL distillation from the online LFM3 teacher over four stages and 18.4B tokens of the final stage. With reasoning on it averages 67.3 on nine benchmarks against LFM3's 78.0 (86.3%). Norms, short-convolution kernels and attention gates stay in floating point. The plan's statement that no LFM model trained to 1 bit or three levels was found (row 237) is out of date. Section 2A.
- **A ternary conversion study on Qwen3-1.7B measures the rotation and the scale layout.** RoleQ: with no rotation, ternary Qwen3-1.7B after rounding has WikiText-2 perplexity 1,245.9; a random Hadamard brings it to 119.8 and its full rotation recipe to 73.7; scale-only distillation then reaches 20.3. Scales placed per output unit for the matrices that read the residual stream and per input unit for those that write it beat one scale axis for all (136 against 222 and 305 before distillation), but only in a rotated basis, and the per-input scales are a multiply on activations at inference. Section 2B.
- **Exporting low-bit weights through BF16 can undo training.** A ternary code that crosses its threshold by less than half a BF16 step is rounded back at export; on Falcon-E-1B fine-tuned at a learning rate of 3.1e-6, 96% of code changes reverted and GSM8K fell from 58.8% to 0.8% at export. Sign codes sit at a threshold of zero, where floats are dense, so binary codes are mostly safe from this; BF16 latents still lose small updates to large weights. A census of deployed against trained codes belongs in the artifact check. Section 2C.
- **KL tracks accuracy near lossless and stops doing so at heavy compression.** SLQ: accuracy holds while KL stays under 0.01 and falls about linearly with KL near lossless; at aggressive compression the relation turns task-dependent. REAL-Q: at 4 bits on Qwen3-1.7B, KL ranks five methods exactly as ten-task accuracy does; on Qwen3-0.6B the lowest-KL method is third, by 0.1 point. TASA: at 7B to 8B, per-layer perplexity sensitivity is uncorrelated with math sensitivity (Kendall tau -0.08 and 0.02). Section 3E.
- **Shortcuts.** CAT-Q's ternary Qwen3-1.7B checkpoint (with a packed g128 GGUF) is public, a fourth low-bit model of the parent for the panel C154 names; its training code is still not out. QATFactory (Apache-2.0) is a trainer scaffold with a format registry and the KL and agreement diagnostics C154 discusses; it refuses a tied embedding as a target, which the strict format needs. No third-party thinking-off scores of a 1-bit Qwen3-1.7B on the ten benchmarks were found beyond PrismML's own cards. Section 3.
- **Probabilities after this batch**: LFM2 30%, LFM3 33%, Qwen 90% 37%, Qwen 99% 3%. Section 5.

## 2. Item A, new since mid-November 2026

### 2A. Triolet 1.7B, a ternary LFM3-1.7B

Sources: the model card (copy of 28 November 2026) and `TECHNICAL.md` in the model repository, both read through the fetch tool.

| | Triolet 1.7B |
|---|---|
| Parent | LiquidAI/LFM3-1.7B |
| Projections | trits, one FP16 scale per 128 weights; effective matrix (trits x scale) H D with H a normalized 128-column Hadamard and D fixed signs; the dense BF16 export has the rotations folded in |
| Tied embedding | ternary in the 354.5 MB engine file; BF16 in the GGUF and MLX exports; the engine keeps 80,000 of 128,000 vocabulary rows (0.2% of probability mass dropped) |
| Kept in floating point | norms, short-convolution kernels, attention gates |
| Scale rule | per group, keep the sign of weights above half the mean absolute latent; FP16 scale from the kept magnitudes (absmean or MSE) |
| Activations | int8 in the engine; simulated groupwise int8 in the last training stage |

Training, forward KL from teacher to student over the full vocabulary with the teacher run online:

| Stage | Data | Length |
|---|---|---|
| 1, from the BF16 weights (no rounded start) | ~154,538 prompts x 4 samples, teacher dialogues, FineWeb-Edu, FineWeb-2 French | 6,000 steps of 256 x 2,048 tokens, 16 H100 |
| 2 | ~1.2M more prompts (Tulu 3, NuminaMath, SmolTalk, WildChat) | checkpoint at step 5,000 of 512 x 2,048, 32 H100 |
| 3, on-policy | the student answers ~160,000 prompts and is matched to the teacher | 1,500 steps |
| 4, quantization-aware | full long reasoning traces, user turns weighted 0.1, 10% replay of earlier teacher conversations, 10% web text | 18,000 steps, 18.4B tokens, cosine from 1e-4, 16,384-token sequences, 572 H100 hours |

Scores, EvalScope and vLLM on BF16 weights, reasoning on, temperature 0.6, top-p 0.95, up to 32,768 generated tokens:

| Benchmark | Triolet | Ternary-Bonsai-2-2B | Ternary-Bonsai-1.7B | LFM3-1.7B BF16 | Triolet kept |
|---|---|---|---|---|---|
| IFEval | 92.1 | 87.4 | 73.0 | 94.6 | 97.4% |
| IFBench | 55.7 | 48.2 | 19.1 | 68.4 | 81.4% |
| Multi-IF, turn 1 | 88.1 | 82.8 | 64.6 | 91.7 | 96.1% |
| GSM8K | 90.1 | 81.7 | 65.3 | 93.5 | 96.4% |
| MATH-500 | 83.6 | 78.4 | 51.6 | 97.0 | 86.2% |
| MMLU-Redux | 70.3 | 67.9 | 53.7 | 79.8 | 88.1% |
| MuSR | 59.7 | 59.0 | 47.8 | 61.2 | 97.5% |
| GPQA Diamond | 38.9 | 36.9 | 30.3 | 61.1 | 63.7% |
| LiveCodeBench v6 | 27.4 | 18.3 | 9.1 | 54.9 | 49.9% |
| Mean of nine | 67.3 | 62.3 | 46.1 | 78.0 | 86.3% |

HumanEval+ (89.0 against 91.5) is excluded by the authors because fragments of seven reference solutions were found in training prompts; 27 MATH-500 problems were flagged by a number-masked search (82.7 without them).

What it shows for the project:
- LFM3-1.7B converts to three levels with the embedding included and keeps 86% of its average with reasoning on, by distillation alone, starting from the BF16 weights.
- The losses sit where the project's own damage table puts them: knowledge (GPQA Diamond 64%), long code (LiveCodeBench 50%, with 47% of traces running out of budget) and the hardest instruction following (IFBench 81%); short instruction following and grade-school math hold at 96% to 97%.
- Its exceptions (norms, convolution kernels, attention gates in floating point) are what the project's named track keeps; the strict track converts them too. It does not measure what converting the kernels and gates costs.
- Not binary, and not on the project's ruler (reasoning on, sampled).

### 2B. RoleQ, ternary conversion of Qwen3 with role-aligned scales

arXiv 2610.21808 (Knittel, Helbling, Pfister). Read through the fetch tool in two parts.

- Method: a rotation learned from the weights (s1, s2) and an online one (r4), GPTQ codes, then scale distillation: 400 steps, batch 8, learning rate 3e-3, KL to a cached teacher on 3,200 RedPajama windows of 512 tokens, only scales and norm gains trained.
- Placement: one scale per output unit for Q, K, V, gate and up; one per input unit for O and down, which is an elementwise multiply of the input activations at inference.

Qwen3-1.7B, WikiText-2 perplexity after rounding (random Hadamard r1), fp16 9.39:

| Layout | Ternary | INT2 g128 | INT3 | INT4 |
|---|---|---|---|---|
| Per output unit | 222.3 | 37.87 | 33.76 | 11.29 |
| Per input unit | 305.0 | 41.43 | 25.98 | 11.81 |
| By role | 136.2 | 31.79 | 11.87 | 9.90 |

Rotation, Qwen3-1.7B ternary (after rounding / after scale distillation): none 1,245.9 / 67.53; random Hadamard 119.8 / 23.70; full recipe 73.66 / 20.26. The calibration draw alone moved the 1.7B ternary body from 282.6 to 119.8. With roles, Qwen3-1.7B ternary reaches 59.30 on seven zero-shot tasks and 52.01 on MMLU, against 45.22 and 29.69 with per-output-unit scales.

For the project: the scale-only distillation from rounded codes is repair candidate 1's recipe, measured at ternary on the same parent; a rotation is worth an order of magnitude in perplexity before training at 1.7B; the scale-axis result bears on the group layout but needs a runtime multiply for the writer matrices and holds only in a rotated basis. Binary is not evaluated, nor any generation task.

### 2C. Exporting through BF16

arXiv 2610.07853 (Sahai, Raj, Srivastava; Ofbusiness; listed October 2026). Read through the fetch tool in two parts.

- Mechanism: absmean ternary, code nonzero when |w r| > 1/2. BF16's spacing near that threshold is 0.4% to 0.8% of it; a latent that crosses by less than half a step is rounded back by the cast, and products landing exactly on 1/2 round to zero.
- Released ternary files already disagree with their own latents re-rounded in FP32: Falcon-E-1B-Base 1.774% of codes, BitCPM-CANN-0.5B 1.672%, BitNet b1.58 2B4T 1.530%.
- Fine-tuning on GSM8K, 300 steps: Falcon-E-1B at learning rate 3.125e-6 scores 58.79% online and 0.78% after export, with 96.3% of code changes reverted; at 5e-4 the export is unaffected (0.6% reverted). BitCPM-CANN-0.5B: 36.13% to 0.39%. 91.2% of the reverted additions sat within a quarter of a BF16 step of the threshold.
- Remedies: write the trained codes directly, or nudge inputs so the unchanged tool emits them; both non-inferior. Training with BF16 latents leaves codes frozen; stochastic rounding or compensated (Kahan) writes match FP32.
- Scope: ternary only.

For the project: a sign code has its threshold at zero, where floating point is dense, so the cast does not flip signs except at exact zeros; the BF16-latent stagnation does apply to binary training, and FP16 rounding of trained scales is not studied. Two lines follow for the specifications: latents in FP32 or with compensated writes, and a census of the packed file's signs against the trained signs before any scoring (C141).

### 2D. Other new or missing work, each read

| Source | What it shows | For the project |
|---|---|---|
| Ternix, arXiv 2611.36480 (26 Nov 2026) | Ternary Qwen3.5-9B with group scales per row and source scales per input position shared across rows (a runtime multiply), all 427 text tensors incl. embedding, head, norms, convolutions and gates; 107 bits per 64 trits (1.67 bits) before scales, about 2.1 bits per weight by file size (2.53 GB against 19.31 GB); online full-vocabulary KL, 655M tokens; 76.9% of the teacher's mean on seven greedy tasks; source scales add 1.3 points and lower dev KL 0.356 to 0.339 | A measured value for column factors at ternary; the plan's H11 gets such factors free by absorption |
| SLQ, arXiv 2605.02404 (Helcig, Kurtic, Alistarh) | Accuracy kept while KL < 0.01; about linear in KL near lossless; non-linear and task-dependent at heavy compression; EAR = sum over tokens of min(p, q) = 1 - total variation, the agreement rate under optimal coupling | U3: a sharper agreement measure than top-1 agreement; KL's ranking evidence is near-lossless only |
| REAL-Q, arXiv 2609.00049 | 4-bit Qwen3-1.7B: KL 6.07e-2 to 120e-2 across five methods, ranked exactly as ten-task accuracy (54.64 down to 43.7); on 0.6B the lowest KL is third by 0.1 point | U3: agreement between KL and accuracy at 4 bits on the parent |
| TASA, arXiv 2607.00908 | At 7B to 8B, per-layer perplexity sensitivity against math sensitivity: Kendall tau -0.08 and 0.02; calibration on pure task text aligns activations best but scores below a mix with general text | U3, and the calibration-text rule |
| Compute-Optimal QAT, arXiv 2509.22935 (Apple) | From-scratch 86M to 2.2B: the best share of tokens spent in QAT grows with tokens per parameter byte, 38% to 70% at 1 bit; a wrong share costs most at 1 bit | Bears on from-scratch pipelines, not on converting a finished model |
| QATFactory, arXiv 2609.39223 (Together AI and others) | QAD and QA-RL framework (NVFP4, MXFP4, Q4_K); Qwen3-8B Q4_K: BF16 63.39, rounding 59.37, QAD 61.21; 32K-token sequences beat 4K by 1.9 points at equal tokens | Section 3B |
| PrismML llama.cpp fork, release of 25 November | pq1_0: the Q1_0 format at groups of 64 for tensors whose width is a multiple of 64 but not 128, chosen automatically | Every matrix of the three targets has widths divisible by 128; this is PrismML's answer to C139's short-width case (1.25 bits, no padding) |
| BiLoCo, arXiv 2610.32243 | NVFP4 residual plus rank-one sign corrections, each with a BF16 coefficient; Qwen3-4B smallest | Not in the strict format; changes nothing |
| Cloe, arXiv 2608.28809 | Ternary Qwen3.5-0.8B after 72.4M QAT tokens: 77% on ten log-probability tasks, GSM8K 2.0, MMLU at chance; an added RMSNorm before each ternary matmul | Changes nothing: tens of millions of tokens are far too few |
| Ternary Backpropagation (alphaXiv, 22 Nov 2026) | Counter-based ternary updates without master weights | Changes nothing |
| BitState, arXiv 2612.01664 (1 Dec 2026) | A finite-state model with every parameter binary, trained from scratch by STE up to 128 Mbit; code repository not opened | Changes nothing |
| Disaggregated Quantization, arXiv 2609.26333 | Qwen3 results only as family averages | Changes nothing |
| LFM3-1.7B-Klein (Banaxi-Tech) | Ternary QAT of LFM3, gated, no numbers | Not usable |

## 3. Item B, shortcuts

### 3A. Public low-bit models of the parent and of LFM3

| Model | Parent | Format | Public numbers | Use |
|---|---|---|---|---|
| PrismML 1-bit Bonsai 1.7B | Qwen3-1.7B | sign, FP16 per 128 | own cards (EvalScope, six tasks) | already in the plan |
| PrismML Ternary Bonsai 1.7B | Qwen3-1.7B | ternary, FP16 per 128 | own cards | already in the plan |
| Boole-1.7B | Qwen3-1.7B | 1-bit | own card, ten tasks | already in the plan |
| CAT-Q Qwen3-1.7B (IntelLabsChina/CAT-Q) | Qwen3-1.7B | ternary, g128, with a merged rank-64 low-rank refinement; packed q2_0 GGUF on PrismML's kernels | five log-probability tasks | a fourth model of the parent for C154's panel |
| Triolet 1.7B | LFM3-1.7B | ternary, FP16 per 128, Hadamard | nine generative tasks, reasoning on | the only low-bit LFM3 with a recipe; a reference for the LFM3 target |

No third-party score of a 1-bit or ternary Qwen3-1.7B on any of the ten benchmarks with reasoning off was found beyond PrismML's own cards. Searched: web search for each model name with the ten benchmarks, Hugging Face model and dataset pages, GitHub code search.

### 3B. Code and data

- **QATFactory** (Apache-2.0): `apply_fake_quant` swaps every target linear layer for a format's fake-quant class from a registry and enforces that only the quantized latents train; `kd_loss.py` gives forward KL at a temperature over supervised positions in FP32 and logs forward and reverse KL, entropies, top-1 agreement, top-k containment both ways and top-k Jaccard. To serve the project it needs a sign-and-scale format class and the removal of its guard against a tied embedding as a target. Teacher logits are computed online; there is no cache.
- **CAT-Q** (IntelChina-AI/BitTern, Apache-2.0): checkpoints, evaluation and packed export released; training code still "will be released separately". The Qwen3-1.7B configuration: 512 C4 samples, 60 epochs, sliding windows of four layers, Huber loss, learned scale, learned group mean (dropped at storage), learned threshold, merged rank-64 low-rank update.
- **Distillation text**: `kmoss/qwen3-1.7b-traces` holds Qwen3-1.7B reasoning rollouts on eight benchmarks, so its prompts are benchmark items and fail the project's separation rule. Triolet's prompt sources (Tulu 3, NuminaMath, SmolTalk, WildChat, FineWeb-Edu) are named but its generated answers are not released.
- **Announced code (research queue section 6)**: CAT-Q's training code, not released; ThinkBit (arXiv 2610.34886, version 1 of 27 October 2026), no code link and no repository found; BitDistill, no training code found in microsoft/BitNet. The PRISM article's code, on-policy distillation's code and the Sigma-Delta sampler's code were not rechecked.

### 3C. Answers to U3 from new work

The new evidence agrees with batch 11: divergence and agreement rank candidates near lossless (REAL-Q on Qwen3-1.7B at 4 bits; SLQ under KL 0.01) and lose their grip at heavy compression (SLQ) or between layers (TASA). None of it tests ranking among 1-bit candidates on generative benchmarks. EAR (agreement under optimal coupling) is the better-defined form of the agreement screen in C154.

## 4. Item C, the reading backlog

| Source | Status | What it adds |
|---|---|---|
| LFM3 technical report | Sections 3, 5 to 7 and appendices A and B read on 6 December (C155) | Parameter split matches the plan; reasons by default and leaves thinking-off less reliably on reasoning-heavy tasks; every text score is with reasoning on |
| Nemotron 3.5 Bolt appendix | Version 1 has no appendix | Introduction gives NVFP4 to all layers outside the experts; table 2 and section 5.1 give it to the recurrent projections only (batch-10 findings corrected) |
| Model file headers | Totals and storage type from the model host's reading of each header: LFM2-1.2B 1,170,340,608, LFM2-350M 354,483,968, LFM3-1.7B 1,728,801,536, all BF16 | Equal to the computed tables; names and shapes not read |
| LFM2-1.2B tokenizer | First 100,000 of 3,467,498 characters | Byte-level BPE, no byte fallback; its post-processor adds the start token and the template writes it too |
| LFM3-1.7B tokenizer | Not reachable (the file is stored outside the model host) | |
| Figures of the listed sources | Not seen | Unchanged from batch 11 |

## 5. Probabilities

| Goal | Before | After | Why |
|---|---|---|---|
| LFM2-1.2B within five points of the Qwen result | 30% | 30% | Nothing new on LFM2 itself |
| LFM3-1.7B within five points | 30% | 33% | Triolet keeps 86% of LFM3 at ternary with reasoning on, close to what PrismML's ternary 1.7B keeps of Qwen3-1.7B on its own suite (88%); its kernels and gates stayed in floating point and it is not binary |
| Qwen3-1.7B at 90% | 37% | 37% | The new ternary and 1-bit results sit at 86% to 88% with reasoning on or on log-probability tasks; nothing at 1 bit on the parent moved |
| Qwen3-1.7B at 99% | 3% | 3% | |

## 6. Proposed edits

- Row 237: replace "No LFM model trained or converted to 1 bit or three levels was found" with Triolet's result and exceptions (section 2A).
- C141 (artifact check): add a census of packed signs against trained signs, and FP32 or compensated latents in the training specification (section 2C).
- C154: add EAR as the agreement measure; add CAT-Q's ternary Qwen3-1.7B to the panel (sections 3A, 3C).
- H11: add Ternix's 1.3 points for source scales at ternary and RoleQ's role placement, both runtime multiplies in those papers and free by absorption under H11 (sections 2B, 2D).
- Repair candidates, candidate 1: RoleQ's scale-only distillation from rounded codes on Qwen3-1.7B (section 2B).
- Sources: Triolet 1.7B, RoleQ, the BF16 export paper, SLQ, REAL-Q, TASA, Ternix, QATFactory, Compute-Optimal QAT, PrismML's pq1_0 release.

## 7. Sources

- Triolet 1.7B: https://huggingface.co/Zual/Triolet-1.7B and `TECHNICAL.md` in the same repository
- RoleQ: https://arxiv.org/abs/2610.21808
- Lost in the BF16 Cast: https://arxiv.org/abs/2610.07853
- SLQ: https://arxiv.org/abs/2605.02404 ; code https://github.com/IST-DASLab/SLQ
- REAL-Q: https://arxiv.org/abs/2609.00049
- TASA: https://arxiv.org/abs/2607.00908 ; code https://github.com/WangFei-2019/TASA
- Ternix: https://arxiv.org/abs/2611.36480
- Compute-Optimal QAT: https://arxiv.org/abs/2509.22935
- QATFactory: https://arxiv.org/abs/2609.39223 ; https://github.com/QATFactory/QATFactory
- CAT-Q code and checkpoints: https://github.com/IntelChina-AI/BitTern ; https://huggingface.co/IntelLabsChina/CAT-Q
- PrismML llama.cpp fork release: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12220-41c86f7
- BiLoCo: https://arxiv.org/abs/2610.32243
- Cloe: https://arxiv.org/abs/2608.28809
- BitState: https://arxiv.org/abs/2612.01664
- Disaggregated Quantization: https://arxiv.org/abs/2609.26333
- Ternary Backpropagation: https://www.alphaxiv.org/abs/2611.ternary-backpropagation-language-model-finetuning
- ThinkBit: https://arxiv.org/abs/2610.34886
- LFM3-1.7B-Klein: https://huggingface.co/Banaxi-Tech/LFM3-1.7B-Klein
- Qwen3-1.7B traces: https://huggingface.co/datasets/kmoss/qwen3-1.7b-traces
