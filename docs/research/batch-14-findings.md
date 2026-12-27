# Batch 14: first reviewer's findings

Brief: `batch-14-prompt.md`. Scripts and their output: `batch-14-findings-support/`.

## Not read in full

- **Item 1, every file.** Qwen3-1.7B's two matrices, the three safetensors headers, LFM3's `tokenizer.json`, the rollout dataset's prompts and Pipette's LFM2.5-1.2B rows.
  - Routes tried from this workspace's shell, all refused before reaching the host: huggingface.co, hf.co, the storage host `cas-bridge.xethub.hf.co`, modelscope.cn, hf-mirror.com, kaggle.com, gitee.com, ollama.com and its registry.
  - The fetch tool reads huggingface.co pages and the host's API. It refuses every download link because the link redirects to the storage host, and a `raw` link to a large file returns only its LFS pointer.
  - Pipette's rows fill in only in a browser.
  - What could be read without the bytes is in section 2.
- **Figures of the LFM3 and LFM2 reports, FPTQuant, ARB-LLM's supplement pages 16 to 18, and the figure backlog.** arXiv and the conference hosts are refused from the shell, and the fetch tool returns text only. Not read.
- **S191's appendix beyond its tables 3, 11 and 12, and its code.** No code repository was found by search.
- **The Bolt E4B companion's remaining sections and S34's proofs.** Not read in this batch.
- **QDA's code.** Read: the top-k KL estimator, the loop detector, the sanity suite, the hand-in rule and the judge keys, at `4f2e755`. The rest of the repository (recipe engine, methods, sandbox) was not read.
- **QAOPD's code.** Batch 13's reading stands: README, method documents, configurations, launch scripts, the patch's loss hunks and the EdgeRazor code it pins. Rewards, data builders and evaluation scripts were not read.
- **Quamba2's main files.** Not read beyond batch 13.
- **"Saying, Not Knowing" (arXiv 2610.04403).** Read through the fetch tool in two parts. Its table 1 came through only in part, and the released data was not opened.

## 1. Summary

- **On S191's own rows, KL orders candidates correctly once they differ by two composite points, outside the near-lossless zone. Below one point it is a coin toss everywhere.**
  - Outside the silent zone, pairs 2 to 5 points apart agree with score order 100% (Qwen, 17 pairs) and 98% (Devstral, 65 pairs).
  - Pairs 1 to 2 points apart agree 86% and 85%.
  - Pairs under 1 point apart agree 60% and 56%.
  - Section 3B.
- **Inside the silent zone, part of KL's failure is the benchmarks' own noise.**
  - Identical weights packed three ways score up to 1 point apart on Pipette's average; the pooled per-file standard deviation is 0.37 points.
  - At S191's silent-zone spreads (standard deviation 0.57 and 0.46), a perfect measure of true quality would agree with the observed scores only 66% to 88% of the time.
  - KL's 52% and 54% is below that ceiling. Every one of S191's 14 variants (mean, median, 90th and 99th percentile KL, three perplexities, top-1 agreement, long context, response KL) is flat there too, with absolute correlation at most 0.25.
  - **Erratum (consensus 16).** The 0.37-point pooled standard deviation is between packings of several ternary models on Pipette's different configuration, not repeated measurement of the same S191 artifact and evaluation. The 66% to 88% agreement is a sensitivity simulation that assumes independent Gaussian noise of that size; it is not a calibrated noise expectation, floor or ceiling for S191 or for the project's ruler, and it does not show that KL's failure in the silent zone is caused by noise. S191's observed near-zone rankings stand. Noise and any selector threshold are calibrated by paired repeated runs on the project's preregistered development panel.
  - Section 3C.
- **Displacement is not direction, now measured from a second side.**
  - A study of 802 compressed configurations finds total variation predicts flip rate almost one to one: the flip-to-TV ratio has median 1.05, and KL's conversion varies 4-fold.
  - Neither predicts accuracy. At the same divergence and flip rate, one pruning method lost 33.3 GSM8K points and another gained 4.8.
  - A cheap divergence can say how much moved, not whether it moved the right way.
  - Section 3D.
- **KL computed the ordinary way can be badly wrong in half precision.**
  - With PyTorch's `F.kl_div` in FP16, KL to an 8-bit Qwen2.5-1.5B is off by -19% (GPTQ) and -4.4% (RTN), with 30% and 12% of tokens negative. 19 of 378 layer pairs are ranked in the wrong order, and up to 158 in BF16.
  - Computing from logits in FP32 is exact.
  - This bears on the project's ruler and on any KL used as a training loss.
  - Section 4D.
- **The answer for the project.**
  - Use KL computed from logits as a screen, to drop candidates more than about 2 points worse.
  - Choose among the survivors by paired final-answer correctness on a reserved development set, sized from the candidates' disagreement rate: about 1,000 items to resolve 2 points at a 10% disagreement rate, and 4,000 for 1 point.
  - Run a loop and cut-off check, as QDA's released code does.
  - Section 3E.
- **QDA's released code** computes KL over the parent's top 128 tokens plus one bucket for the rest, in FP32, a lower bound of the full KL. It flags looping answers by a periodic-suffix test and counts answers stopped at the token cap. Section 4B.
- **Odds unchanged:** LFM2 30%, LFM3 33%, Qwen 90% 37%, Qwen 99% 3%.

## 2. Item 1: the files the tests stand on

- **Qwen3-1.7B, head against embedding: not compared.** What is known (batch 13):
  - the index places `lm_head.weight` alone in the 622 MB second shard;
  - the host's parameter total (2,031,739,904) counts the 311M-value matrix twice;
  - a public bug report loads 311 tensors.
  - Current transformers ties the two only if they are equal, so its load warning is the cheapest equality test once the files are reachable.
- **Headers: not read from bytes.**
  - The host's API totals agree exactly with one stored matrix for LFM2-1.2B and LFM3-1.7B, and two for Qwen3-1.7B (batch 13).
  - Two third-party records: an LFM3 checkpoint of 286 tensors, and the per-head attention gate that closes LFM3's count (mlx-swift-lm pull request 750).
- **LFM3's `tokenizer.json`: not read.**
  - Known from second sources: 17,908,635 bytes, SHA-256 `7e226e34...c3701`, BPE with `ignore_merges` true, special ids 124894, 124900 and 124893. The vocabulary continues LFM2's merges.
  - **Which llama.cpp pre-tokenizer it gets.** llama.cpp has no LFM3 entry. Its LFM entries are LFM2.5-350M's and LFM2.5-8B-A1B's. The second was added by Liquid AI's own engineer for "a new extended tokenizer" (llama.cpp pull request 23826, 29 May 2026). Both map to the Llama-3 split rule with `ignore_merges`.
  - LFM3 converts in stock llama.cpp, so its tokenizer's hash must match one of these two. The extended one is the likely match, since LFM2.5-24B-A2B and LFM3 both moved to a 128,000-token vocabulary. That last step is inference, not read.
- **Rollout dataset overlap: not run.** The prompts are only on the model host.
- **Pipette's LFM2.5-1.2B rows: not read.** The page fills its rows only in a browser.

## 3. Item 2: choosing between close candidates

### 3A. Data sets with per-candidate values

| Data set | What is per candidate | Usable for close pairs here |
|---|---|---|
| S191 (Qwen3.6-35B-A3B, 28 files; Devstral-Small-2-24B, 41 files; 1.88 to 9.84 bits) | KL mean on wiki text and a composite of six or seven generative benchmarks, thinking off | Yes; transcription from batch 12's recovery, byte-identical to the copy rerun in batch 13 |
| S191 table 3 | 14 measure variants, correlation within the silent zone only | As published: all within plus or minus 0.25 |
| QDA (S206) | 36 checkpoints, KL and accuracy, figure 2(c) only | No: per-checkpoint values are not printed. The paper reports 82% pairwise agreement over 44 pairs, with pairs closer than 0.05 points dropped and no breakdown by gap |
| QDA's repository | KL and bits per weight for seven R1-Llama-8B files (`docs/assets/kl-bpw.csv`) | No accuracy beside them |
| ACBench (S218) | ERank and accuracy for four OPT sizes at 4 bits | Different parents, not a same-parent choice |
| "Saying, Not Knowing" (S219) | Perplexity penalty and rare-word definition loss for nine Q2 endpoints | Across parents only. Spearman 0.96 overall, but two builds with nearly equal perplexity penalties (+44.7% and +47.6%) lost 3.6% and 43.6% of definitions |
| The KL-tail study (S216) | Mean, median and tail KL | No accuracy |
| "Accuracy is Not Enough" (arXiv 2609.07664) | TVD and likelihood-scored accuracy, five models at five llama.cpp levels | Likelihood benchmarks only; no generative score |
| "Fitting Is Not Enough" (arXiv 2605.08894) | Perplexity and zero-shot accuracy at 2 bits and ternary | Its reverse perplexity is reported only as a figure; perplexity and accuracy order three close pairs differently |
| Pipette, identical weights in three packings | Four generative benchmarks, reasoning on | Yes, as a noise floor |

### 3B. KL against score order on S191's rows, by gap

Script `s191_noise.py` and `s191_lossy.py`; output in `output.txt`.

| Cohort | Zone | Gap in composite points | Pairs | KL agrees with score order |
|---|---|---|---:|---:|
| Qwen | silent | under 0.5 | 50 | 58% |
| Qwen | silent | 0.5 to 1 | 48 | 38% |
| Qwen | silent | 1 to 2 | 30 | 63% |
| Devstral | silent | under 0.5 | 69 | 45% |
| Devstral | silent | 0.5 to 1 | 25 | 68% |
| Devstral | silent | 1 to 2 | 14 | 71% |
| Qwen | outside | under 1 | 15 | 60% |
| Qwen | outside | 1 to 2 | 14 | 86% |
| Qwen | outside | 2 to 5 | 17 | 100% |
| Devstral | outside | under 1 | 43 | 56% |
| Devstral | outside | 1 to 2 | 26 | 85% |
| Devstral | outside | 2 to 5 | 65 | 98% |

The silent zone holds almost no pairs more than 2 points apart: its whole range is 2.4 points (Qwen) and 2.1 (Devstral). A second definition of close, S191's quality-defined band (composite at least 99% of BF16: 18 Qwen and 22 Devstral files), could not be tested: the transcription marks only the KL-defined zone, and the composites are not stated relative to BF16 in it.

### 3C. How much of the silent zone is benchmark noise

- **The noise floor, from identical weights.**
  - PrismML's three ternary packings carry the same weights (S73).
  - On Pipette's four-benchmark average the per-model standard deviation across packings is 0.21 to 0.53, pooled 0.37 points (`packings_noise.py`).
- **The ceiling for any measure.** Suppose the observed composite is true quality plus per-file noise of 0.2 to 0.4 points.
  - At S191's observed silent-zone spreads, a measure that knew true quality exactly would agree with observed scores 75% to 88% (Qwen) and 66% to 85% (Devstral) of the time.
  - KL's 52% and 54% sits well under that, so KL does fail there and the failure is not only noise.
  - The ceiling also says that 100% agreement is not a fair target for close candidates scored on a few hundred items.

### 3D. What a cheap measure can guarantee

- **Volume, not direction.**
  - Total variation equals the minimum share of probability mass that must move, and flips follow it nearly one to one.
  - Across 802 configurations of 19 models and nine compression families, the flip-to-TV ratio has median 1.049, with 95% between 0.89 and 1.29.
  - KL's conversion to flips varies with how concentrated the divergence is, so KL misorders compressors by flip rate in about 11% of cross-setting pairs, against about 1% for TV (arXiv 2610.00694).
- **Neither measures direction.** A flip that turns a wrong answer right counts the same as one that turns a right answer wrong.
  - The same study's Gemma-3-4B example: magnitude pruning and Wanda at the same GSM8K divergence (0.10 nats) and nearly the same flip rate lost 33.3 and gained 4.8 accuracy points.
- **The bound is one-sided.** A small divergence bounds how much can change: total variation is at most the square root of KL over 2, summed over a generation. It cannot say which way. Two candidates both inside a small-divergence ball can still differ by the full width of that ball in accuracy, in either order.
- **So a cheap divergence is a screen, never a ranking of close candidates.** Only a measure of correctness against answers ranks them, with noise set by the number of items.

### 3E. The answer, and the reserved set's size

- **Screen.**
  - KL from the parent, computed from logits in FP32 (section 4D), on held-out text in the parent's chat template with thinking off.
  - Report mean and 99th percentile.
  - Drop a candidate whose KL is well above the best. On S191's rows a two-point gap outside the near-lossless zone is ordered correctly 98% to 100% of the time.
- **Choose.**
  - Among the candidates that survive, use paired final-answer correctness on a reserved development set disjoint from the ten benchmarks and from the search set (K2P: agreement on a search set overstates test agreement in 22 of 24 runs).
  - Run alongside it a loop and cut-off count on long answers, as QDA's sanity suite does.
- **Size.** With paired items, the standard error of an accuracy difference is about the square root of f/N, where f is the share of items on which exactly one candidate is right. Resolving a difference d at two standard errors needs N = 4f/d²:

| Discordance f | d = 5 points | d = 2 points | d = 1 point |
|---|---:|---:|---:|
| 5% | 80 | 500 | 2,000 |
| 10% | 160 | 1,000 | 4,000 |
| 20% | 320 | 2,000 | 8,000 |

  K2P's own numbers fit this table: 80 reserved questions cost 1.08 points and 20 cost 3.11.
- **The cheapest test for the project's own candidates.** Score the first six to eight converted candidates on both the KL screen and a 1,000-item reserved set, then check two things:
  - whether KL orders the pairs more than 2 points apart, as S191 predicts;
  - whether the reserved set's order of close pairs matches the ruler's on the pairs the ruler can resolve.
- **Where the data sets differ from the project.**
  - S191's models are 24B and 35B, its files run from 1.88 to 9.84 bits, and its candidates come from different publishers' recipes.
  - The project's candidates are 1-bit conversions of a 1.7B model, all far from the parent and closer to each other in kind.
  - S191 ran thinking off; QDA's numbers come from reasoning models with thinking on.

## 4. Item 3: sources, code and new work

### 4A. Sources to be finished

| Source | Status | What it adds |
|---|---|---|
| LFM3 report figures | Not read: figure images unreachable | None this batch |
| LFM2 report figures | Not read, same reason | None |
| FPTQuant figures and code | Not read; no official code repository found by search | None |
| ARB-LLM supplement pages 16 to 18 | Not read, same reason | None |
| S191 appendix and code | Table 3's 14 variants read through the fetch tool; no code repository found | All 14 variants flat in the silent zone (section 3A) |
| Bolt E4B companion, remaining sections | Not read this batch | None |
| S34 proofs and supplement | Not read this batch | None |

### 4B. Code

- **QDA (`humanfia/qda`, `4f2e755`, 7 December 2026).**
  - **KL estimator (`qda_kl/topk.py`).** Exact over the parent's top 128 tokens, with the rest of the vocabulary as one bucket on each side. Computed in FP32 from log-softmax of logits, with the outside mass as a log-sum-exp rather than one minus a sum. A lower bound of full KL, equal when k covers the vocabulary. A slow full-vocabulary path is kept for tests.
  - **Loop detector (`qda_kl/gencheck.py`, `is_loop`).** It inspects the last 2,048 tokens of answers at least 256 tokens long. It flags a periodic suffix covering at least half that window, with at least 4 repeats, a period up to 512 tokens, and at most 2% of tokens off the pattern.
  - **Sanity suite (`qda_kl/eval/sanity.py`).** Cut rate (answers stopped at the token cap, default 16,384 so the parent's own answers are not cut), loop rate, and a constraint pass rate on its shipped instruction prompts. The parent and the candidate are compared on the same prompts and seeds. It runs with thinking off by setting.
  - **Hand-in rule.** The first valid entry of the agent's latest ranked list, else an earlier list's, else the plain-GPTQ candidate. A reading above KL 1.0 is refused.
- **Announced code, rechecked 8 December 2026.**
  - **ThinkBit:** no repository found.
  - **CAT-Q's training code:** `IntelChina-AI/BitTern` unchanged since 18 August 2026, with checkpoints and export only.
  - **BitDistill:** the paper points to `microsoft/BitNet`, whose last commit (27 July 2026) holds no distillation code; a code search for "distill" finds one unrelated document.
  - **BinaryLLM:** no repository found.
  - **The PRISM article's code:** not found; searches return unrelated works of the same name.

### 4C. Earlier work not in the plan

| Work | Date | What it shows | Bears on |
|---|---|---|---|
| "How Divergence Becomes Decision Flips in Compressed Language Models" (arXiv 2610.00694) | October 2026 | Flips follow total variation one to one; KL needs a per-setting constant; neither predicts accuracy (section 3D) | U3, C154 |
| CompressionBench (arXiv 2611.06858) | November 2026 | Across 79 matched comparisons from 26 agent runs, model-level reward reverses 17 local rankings | U3: local error measures misorder candidates |
| "Fitting Is Not Enough" (arXiv 2605.08894) | May 2026 | Reverse perplexity for 2-bit and ternary models; ternary QAT on self-trained 0.4B to 1.7B models; perplexity and accuracy order close pairs differently | U3 |
| "Accuracy is Not Enough" (arXiv 2609.07664) | September 2026 | TVD and JSD against BF16 for llama.cpp levels; likelihood benchmarks only | U3, weak |
| SteerDistill (arXiv 2611.13410) | November 2026 | Quantizing agents by closed-loop teacher steering; not read beyond its reference list | I14, to read |

### 4D. New since 1 December 2026

| Item | Date | What it shows | Bears on |
|---|---|---|---|
| "The KL Divergence Is Never Negative, Except in PyTorch" (arXiv 2611.30835), PDF dated 24 November, v2 on 7 December; code `xi-xiaoran/stablekl` | 7 December 2026 (v2) | In FP16 on Qwen2.5-1.5B against an 8-bit copy, `F.kl_div` errs -19.0% (GPTQ) and -4.4% (RTN) in mean KL with 30.2% and 12.3% negative tokens. 19 of 378 layer pairs are inverted in FP16, up to 158 in BF16. Mean reduction can report exactly zero. A student that starts identical to its teacher drifts under the official loss: 47.2% top-1 disagreement at learning rate 1e-2 in FP32, 97.4% in FP16. Computing from logits is exact in every case | The ruler's KL (C140), any KL loss in training (M3, I14), C154 |
| PrismML Ternary Bonsai 2.5 27B | 24 November 2026, reported into December | Ternary Qwen3.8-27B for agents; SWE-bench Verified 75.6 against 80.6 for the parent | P3; not small |
| Klein Ternary 1.7B (Banaxi-Tech), from LFM3-1.7B | Posts about 20 and 17 days before 8 December | Ternary self-distillation of LFM3-1.7B; the authors state about 80% of FP16 performance, with no benchmark named; a Klein Binary 1.7B is announced aiming at 70% to 75%; weights gated | U6: the first stated low-bit LFM3 number, unverified |
| Qwen4-35B-A3B open weights | 3 December 2026 | New Qwen generation; no small model yet | Nothing now |
| The quantization survey (S217) | 3 December 2026 | Read in batch 13 | Nothing new |

Searched: arXiv listings and general web search for 1-bit, binary, ternary, quantization-aware training, distillation and quantized-model evaluation, December 2026; PrismML, Liquid AI, llama.cpp and Qwen release news, 1 to 8 December 2026.

## 5. Probabilities

| Goal | Before | After | Reason |
|---|---:|---:|---|
| LFM2-1.2B within five points of Qwen | 30% | 30% | Nothing scored |
| LFM3-1.7B within five points | 33% | 33% | Klein's 80% claim for ternary LFM3 is unverified; upstream Hadamard support for LFM3 was already counted |
| Qwen3-1.7B at 90% | 37% | 37% | The selection result changes how candidates are chosen, not how good the best can be |
| Qwen3-1.7B at 99% | 3% | 3% | Same |

## 6. Proposed edits

- **C154 and U3:**
  - KL agreement by gap on S191's rows: 98% to 100% at 2 to 5 points outside the near-lossless zone, 85% to 86% at 1 to 2, 56% to 60% under 1;
  - the identical-weight noise floor of 0.37 points and the ceiling it sets;
  - flips follow TV, not direction;
  - the screen-then-choose rule with the reserved-set size table.
- **C140:** compute every KL from logits in FP32 with the outside mass as a log-sum-exp (QDA's estimator is one implementation); never `F.kl_div` on half-precision probabilities.
- **M3's specification and idea I14:** any KL training loss computed from logits; a student initialized as a copy of its teacher must show zero initial loss and gradient as a fixture.
- **C154:** QDA's loop detector and cut-rate check as the long-answer guard, thinking off.
- **C9 and C140:** LFM3's likely llama.cpp pre-tokenizer entry, recorded as inference until the tokenizer is read.
- **CH5 or U6:** Klein Ternary 1.7B's stated 80% for ternary LFM3, unverified.
- **Queue section 6:** all five items rechecked 8 December 2026, none released.
- **Sources:** arXiv 2610.00694, 2611.30835, 2611.06858, 2605.08894, 2609.07664, 2611.13410; Klein's posts.

## 7. Sources

- S191: https://arxiv.org/abs/2606.19558 ; transcription in `batch-13-second-reviewer-support/s191_prior_transcription.csv`
- Pipette rows: `pipette-quality-rows.md`
- QDA paper: https://arxiv.org/abs/2611.23388 ; code: https://github.com/humanfia/qda (commit `4f2e755`)
- How divergence becomes decision flips: https://arxiv.org/abs/2610.00694
- The KL divergence is never negative, except in PyTorch: https://arxiv.org/abs/2611.30835 ; code: https://github.com/xi-xiaoran/stablekl
- CompressionBench: https://arxiv.org/abs/2611.06858
- Fitting is not enough: https://arxiv.org/abs/2605.08894 ; code: https://github.com/xuyuzhuang11/FINE
- Accuracy is not enough: https://arxiv.org/abs/2609.07664
- SteerDistill: https://arxiv.org/abs/2611.13410
- Saying, not knowing: https://arxiv.org/abs/2610.04403 ; data: https://github.com/NietzscheDostoevsky/snk-release
- ACBench: https://arxiv.org/abs/2505.19433
- K2P: https://arxiv.org/abs/2609.38898
- llama.cpp pull request 23826: https://github.com/ggml-org/llama.cpp/pull/23826
- Klein posts: https://huggingface.co/organizations/BananaMind-Model-Previewers/activity/all
- Ternary Bonsai 2.5: https://9to5mac.com/2026/11/24/prismmls-bonsai-2-5-brings-better-coding-and-tool-use-to-on-device-ai/
- CAT-Q code: https://github.com/IntelChina-AI/BitTern ; BitNet: https://github.com/microsoft/BitNet

## 8. Routes still open

- The model host allowed for this workspace's shell: Qwen3-1.7B's byte comparison, the three headers, LFM3's tokenizer and the rollout dataset's overlap.
- A browser for Pipette's LFM2.5-1.2B rows.
- A route to figure images on arXiv for the reports' figures.


## Erratum (consensus 20): S191 gap bands outside the silent zone

`batch-14-findings-support/s191_lossy.py` bins each pair by `100*(float(a) - float(b))` into half-open bands, and binary rounding moves three Qwen pairs whose exact gap is a whole number of points into the band below: the two pairs at composites 0.705 and 0.685 (exact gap 2 points) fall into the 1-to-2 band, and the pair at 0.695 and 0.685 (exact gap 1 point) into the under-1 band. The same rule on exact decimal gaps gives these figures, which replace those at lines 23 to 25, in the Qwen rows of the table at lines 97 to 99, and at line 215:

- Outside the silent zone, pairs 2 to 5 points apart agree with score order 100% (Qwen, 19 pairs) and 98% (Devstral, 65 pairs).
- Pairs 1 to 2 points apart agree 85% (Qwen, 11 of 13) and 85% (Devstral, 22 of 26).
- Pairs under 1 point apart agree 57% (Qwen, 8 of 14) and 56% (Devstral, 24 of 43).
- Line 215 should read: 98% to 100% at 2 to 5 points outside the near-lossless zone, 85% at 1 to 2, 56% to 57% under 1.

The Devstral rows and the silent-zone rows of `s191_noise.py`, which bins the same way, are unchanged under exact gaps. `output.txt` stays the archived scripts' own output. The conclusions of line 22 stand: KL orders pairs 2 or more points apart outside the near-lossless zone and is a coin toss below 1 point. The same correction applies to `batch-14-comparison.md`, lines 29 and 30.
