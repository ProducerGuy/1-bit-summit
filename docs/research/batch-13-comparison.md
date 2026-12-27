# Batch 13: the two reviewers compared

The first reviewer's pass is `batch-13-findings.md`. The second reviewer's return is filed as `batch-13-second-reviewer.md`, with its scripts, their output and its copy of the S191 transcription in `batch-13-second-reviewer-support/`. Brief: `batch-13-prompt.md`. Everything taken from either return was checked at its source, in code at a named commit, or by rerunning the script, and the check is named.

## 1. Result

- **Both reviewers found released code the plan had listed as unreleased, and each missed one the other found.**
  - The on-policy distillation code (`MingZwhy/QAOPD`, idea I14) is public. Both found it.
  - QDA's library is public (`humanfia/qda`, Apache-2.0, first commit 20 November 2026). The second reviewer found it. The first reviewer recorded "no repository found", which was wrong.
- **Qwen3-1.7B's published checkpoint stores its output head as a separate matrix, though its configuration says the head is tied.** Only the first reviewer saw this.
  - The 622 MB second shard is exactly one 151,936 x 2,048 BF16 matrix, and the host's parameter total of 2,031,739,904 counts that matrix twice.
  - The second reviewer saw the same shard sizes and drew nothing from them.
  - LFM2-1.2B and LFM3-1.7B store one matrix each (section 3A).
- **The loader decides which matrix the parent uses.**
  - Transformers 4.x ties unconditionally, so the embedding serves as the head.
  - Current transformers ties only when the two stored matrices are equal.
  - llama.cpp uses the stored head.
  - Whether the two are equal is still one byte comparison, and it needs access to the model host.
- **KL does not separate close candidates in S191's own rows.** This is the second reviewer's new computation, rerun here.
  - Across all files, pairwise order agrees with the composite score 78% of the time (Qwen) and 86% (Devstral).
  - Inside the near-lossless zone, agreement falls to 52% and 54%, close to a coin toss.
- **The 76,800 teacher rollouts stay quarantined.** The dataset card applies no decontamination and keeps duplicate prompts. 14.29% of completions stop at the 8,192-token cap, and those capped completions are 34.0% of all completion tokens.
- **LFM3 now loads Hadamard-folded weights in stock llama.cpp.** This came out of checking the second reviewer's claim that LFM was missing from the allowlist.
  - That claim was true at its pinned commit (26 November 2026).
  - Pull request 33387, merged 30 November, adds LFM3 and its short-convolution projections. Triolet's ternary LFM3 file runs under it.
  - Neither reviewer reported this.
- **Odds.**
  - First reviewer: LFM2 30%, LFM3 33%, Qwen 90% 37%, Qwen 99% 3%.
  - Second reviewer: 40%, 35%, 40%, 5%.
  - Neither moved.

## 2. Checks on the second reviewer's claims

| Claim | Check | Outcome |
|---|---|---|
| SD-SA's pair driver records model revision `4c799d7e` but loads without a revision | `run_mmfreelm_cpt_pair.py` at `7053850`: line 215 records it; lines 176 and 178 call `from_pretrained` with no revision | Right |
| Training skips 4,096 documents across all files; evaluation reads 256 blocks of 1,024 tokens from the first file; nothing checks the two are disjoint | Same file, `FineWebBlocks` and lines 204 to 209 | Right. Overlap needs documents averaging under 64 tokens, unlikely on FineWeb but never asserted |
| CLI defaults: 1,000 steps, length 1,024, batch 20, accumulation 26, learning rate 1e-5, warm-up 20, seed 42, temperature decay 0.5 | Same file, lines 53 to 78 | Right |
| The straight-through initialization uses one tensor-wide mean magnitude; exactly 144 SA layers or an error; head skipped | Same file, lines 108, 127 and 190 | Right |
| The driver has 260 lines | 274 lines at `7053850` | Line count off; the second reviewer read an unpinned branch |
| Q1_0 bytes: alternating signs give `003c` and sixteen `55`; all zeros give `0000` and sixteen `ff` | Script rerun; agrees with the block layout read in code | Right |
| The weight-error-optimal scale is the mean absolute value; with activation weights it becomes the weighted mean, and with a covariance (b^T H w)/(b^T H b) | Derivation checked | Right; a training-time choice with no stored cost |
| Output and tied embedding: explicit type if given, Q8_0 for Falcon or misaligned widths, Q6_K otherwise | `llama-quant.cpp` at `5f44d5c`, lines 579 to 600 | Right |
| Q1_0 has no fallback upstream; a misaligned width throws | Same file, `fallback_type_for` | Right |
| The PrismML fork shows no PQ1_0 fallback policy | Fork at `d22d403`, `llama-quant.cpp` line 434: `case GGML_TYPE_Q1_0: return_type = GGML_TYPE_PQ1_0` | Wrong. The fork falls back from Q1_0 to PQ1_0 |
| PQ1_0 is a 64-value block at 1.25 bits per weight | Fork header | Right |
| The converter's Hadamard allowlist holds Llama and Qwen families only; LFM is not in it | `base.py` at `0e4e925` (26 November) | Right at that commit; stale. Upstream added LFM3 on 30 November (pull request 33387) |
| QAOPD: 87.5% INT1.58 and 12.5% INT4 at 256-weight blocks, INT4 vocabulary; 0.875 x 1.58 + 0.125 x 4 = 1.8825 | README and EdgeRazor at `f48a299` | Right |
| QAOPD: Qwen3-4B at W1.88 goes from 17.36 to 64.59 on GSM8K | README line 46 | Right |
| QAOPD: INT8 activations and KV cache | `docs/OPD.md`: the KV cache stays at 16 bits during OPD; the `kv8` tag is left over from the QAD stage | Half right. Activations are INT8, the KV cache during OPD is 16-bit |
| QAOPD: code stage 300 steps for 1.7B | `docs/OPD.md`: two stages, 300 steps at 3e-6 then 300 at 1e-6 on unseen problems | Incomplete |
| QDA's repository is public | `humanfia/qda`: README links arXiv 2611.23388, Apache-2.0; eight commits, first "QDA 0.1.0" on 20 November 2026 | Right |
| Rollout card: 76,800 rows; Qwen3-4B-Instruct-2507 teacher; Qwen3-1.7B template, thinking off; temperature 0.7; 25,600 reused; token counts; 10,974 at the cap | Dataset card | Right. The card says no decontamination or filtering was applied |
| Cap fraction 14.2890625%; capped tokens 89,899,008, 34.0091% of completion tokens | Arithmetic rerun | Right |
| OpenCodeReasoning splits 567,850 and 167,405, total 735,255 | Arithmetic | Sums right; the split sizes were not rechecked at the card |
| S191 pairwise concordance and regret, four cohorts | Script rerun on the transcription, which is byte-identical to the copy pushed in batch 12's recovery | Identical output |
| ACBench table 2: 4-bit OPT ERank 15.462, 15.589, 13.898, 17.877 against accuracy 0.276, 0.332, 0.370, 0.360 | arXiv HTML v2 | Right. The figure 5 bar values are not in the text and were not checked |
| "Saying, Not Knowing": 27 artifacts, 13 families, 0.35B to 14B, Q2_K about 2.6 bits, 429 rare words | Paper summary | Right |
| KL counterexamples: KL 0.000200040 and 0.087176694; maximal coupling 1 minus total variation; Pinsker bound over a sequence | Arithmetic and derivation | Right |

## 3. What is new against the plan

### 3A. From the first reviewer

- **Tied matrices, settled where the files are reachable.**
  - The host's API totals, recomputed from each configuration, show LFM2-1.2B (1,170,340,608) and LFM3-1.7B (1,728,801,536) store one matrix, and Qwen3-1.7B (2,031,739,904) stores two.
  - LFM3's count closes exactly once a sigmoid gate per attention head is counted (2,048 x 16 per attention layer). The gate is described in the LFM3 port to MLX.
  - An accelerate bug report shows `Qwen/Qwen3-1.7B` loading 311 tensors with the "both are present" warning.
- **Transformers' rule.**
  - On load, if both matrices are stored, current transformers (`tie_weights` at `ed2cd1f`) ties them only when they are equal, and otherwise keeps both and warns.
  - That warning is a free equality test on the first load.
  - The on-policy repository pins transformers 4.56.1 for training, so its students start from the embedding in both roles.
- **The released 1.88-bit Qwen3-1.7B trained one tied matrix.**
  - Upstream EdgeRazor re-ties after replacing modules.
  - On export it writes the head's 4-bit values into the shared tensor.
- **QAOPD's recipe in code.**
  - Math stage: the sampled-token log ratio is fed through the policy gradient as a reward, beside the verifier's reward, and the checkpoint is chosen on validation.
  - Code stage: a top-64 forward-KL target trained on directly, plus a GRPO pass-or-fail term, and the last checkpoint is reported.
  - The 4-bit rows are every eighth output row, a fixed position rather than an importance ranking.
  - The QAD loss is BitDistiller's confidence-weighted KL.
  - An accidental duplicate run measured same-setting noise at plus or minus 3.3 GSM8K points.
- **llama.cpp's Q1_0 arithmetic.** On CPU, activations are rounded to 8 bits per 32 values before the dot product; on Metal they stay in floating point. A tied embedding becomes Q6_K unless an output type is forced.
- **SD-SA's tuning guide contradicts its paper on the cap.** The guide recommends transferring flips per layer per step. Its configurations pin temperature decay 0.5 where its text says 5.0. The noise-shaping feedback waits 1% of the run, because residue injected at the start stays in the accumulator for the rest of it.
- **Quamba's embedding and head were quantized by different methods.** The batch 10 claim (a 4-bit embedding costs about four points, a 4-bit head nothing) compares two quantizers, not two roles.
- **Cheap-measure literature for U3.**
  - Proxy metrics (2605.18607): cross-entropy on web text ranks at 0.36, the best single proxy at 0.54.
  - Mean against median cross-entropy (2605.24667): the two agree on 96% of pairs for ordinary training and 36% for KL-distilled students.
  - GRACE: validation forward KL reaches Spearman 0.44.
  - K2P: final-answer agreement picks the best of close candidates in 23 of 24 archives. 80 reserved questions cost 1.08 points and 20 cost 3.11, and search-set agreement overstates test agreement in 22 of 24 runs.
  - KL-tail study (2610.20826): damage shows in the 99th percentile, not the median.
- **LFM3's tokenizer from second sources.**
  - BPE with `ignore_merges` true.
  - Digest `7e226e34...` confirmed against downloaded bytes by a third project.
  - Special ids 124894, 124900 and 124893.
  - The vocabulary continues LFM2's merges.

### 3B. From the second reviewer

- **A selector's discrimination, measured where it matters.**
  - S191's rows give 52% and 54% pairwise agreement between KL order and score order inside the near-lossless zone.
  - The 78% and 86% across all files come mostly from pairs that include collapsed files.
  - This is the first number the project has for KL among close candidates rather than across a ladder.
- **No guarantee in the limit.**
  - A two-outcome example has the closer-in-KL candidate scoring worse: KL 0.0002 at 0.49 correct against KL 0.087 at 0.70.
  - Pinsker's bound summed over 1,000 tokens is vacuous at a mean of 0.002 nats a token.
  - KL can screen but cannot certify retention.
- **The rollout dataset, quarantined.** A third of the completion tokens sit in capped completions, and there is no decontamination. An overlap script (exact containment and 5-gram coverage) is filed as a starting point, not a result.
- **The SD-SA driver's two loading gaps.** The declared revision is not passed to the loaders. The held-out text is separated by document count while the evaluation reads by block count.
- **A Q1_0 conformance fixture and the scale derivation.**
  - The all-zero group's sign bits are free and should be canonicalized.
  - The activation-weighted scale is a training-time option with no stored cost.
- **A header reader** that requests exactly the safetensors header by byte range, checks offsets and saves the bytes with provenance. It is ready for when the model host is reachable.
- **Leads.**
  - ACBench (ICML 2025): top-k ranking correlation tracks agentic tasks better than perplexity in its figure 5.
  - "Saying, Not Knowing" (2610.04403): matched perplexity hides rare-word loss, with LFM2.5-1.2B among its models.
  - Both were read in part.

### 3C. Found while checking

- **LFM3 Hadamard folding in stock llama.cpp** (pull request 33387, 30 November 2026).
  - Adds LFM3 and its `shortconv.in_proj` and `shortconv.out_proj` to the foldable set. The depthwise convolution kernel stays excluded.
  - Triolet's ternary Q2_0 file with folded weights matches its own BF16 weights at mean KL 5.3e-5.
  - The pull request names three gaps that affect every Hadamard architecture:
    - saving a model drops the `prism.hadamard` keys;
    - merging LoRA deltas uses the unrotated basis;
    - draft models that borrow the folded embedding or head skip the rotation.
- **QDA's selector in code.**
  - KL on held-out prompts the agent never sees.
  - A long-generation check for cut-off answers and loops, "which KL on fixed text misses".
  - A size budget.
  - It is the released form of the closed-loop selection S206 describes. Its agent backend needs a coding-agent sign-in, not a paid API.
- **The source register lists the on-policy paper twice** (S30 and S86).

## 4. Where each reviewer was wrong

### 4A. Second reviewer

- **The PrismML fork does fall back from Q1_0 to PQ1_0.** Line 434 of its `llama-quant.cpp` maps Q1_0 to PQ1_0 for widths that are not a multiple of 128. The return said the fork showed no such policy. The advice to fail closed rather than accept the fallback stands.
- **It missed Qwen3-1.7B's separate head.** It listed the 622 MB shard and said the index maps names, not shapes. The file size alone settles it: one 151,936 x 2,048 BF16 matrix is 622,329,856 bytes.
- **The Hadamard allowlist reading is stale.** It was right at the commit it pinned, but the converter on 8 December includes LFM3. Pinning a commit is right; a pin from 12 days earlier should have been checked against the head before concluding "LFM is not in that inspected allowlist".
- **QAOPD details:**
  - the KV cache during OPD is 16-bit, not 8;
  - the 1.7B code stage is two stages of 300 steps;
  - it did not reach the tied-matrix handling, the loss composition or the positional 4-bit rows.
- **No reading of the cheap-measure literature the plan did not already hold.** The proxy-metrics paper, GRACE, K2P and the KL-tail study were all reachable. Its U3 contribution is computation and argument on rows the project already had, which was well done, but U3 asked for evidence too.
- **Good work:**
  - The near-zone concordance computation is the most useful new number in this batch for U3.
  - The SD-SA loading gaps are real and specific.
  - The rollout quarantine is argued from the card's own numbers.
  - The counterexamples are exact.
  - Every check that reruns here reproduces.

### 4B. First reviewer

- **QDA's code: wrong.** The first reviewer recorded "no repository found; a news page asserts a release without a link". The repository was public with the paper linked from its README. This is the third time a watched item was found already released by the other reviewer (S34 in batch 12, QAOPD and QDA now).
- **It read `base.py` at 5f44d5c for the Hadamard metadata and did not record that LFM3 is on the allowlist.** That is the line that matters for LFM3.
- **It missed SD-SA's driver.** It read the sampler, the layer, the guide and the hooks, but not the pair driver's loading and split code, where both gaps sit.
- **It missed the rollout card's numbers.** C158 already carried the 14.3% capped share. The token share (34%) and the card's explicit "no decontamination" were not read.
- **It did not compute anything new from S191's rows**, though the transcription was in the repository since batch 12's recovery.

## 5. Odds

| Goal | First reviewer, before | After | Second reviewer, before | After |
|---|---:|---:|---:|---:|
| LFM2-1.2B within five points | 30% | 30% | 40% | 40% |
| LFM3-1.7B within five points | 33% | 33% | 35% | 35% |
| Qwen3-1.7B at 90% | 37% | 37% | 40% | 40% |
| Qwen3-1.7B at 99% | 3% | 3% | 5% | 5% |

Nothing in this batch is a scored strict conversion. Upstream support for LFM3 Hadamard folding removes a runtime obstacle for LFM3 but is not evidence of retention. The near-zone KL result lowers trust in cheap selection, not the attainable ceiling.

## 6. Edits made

- **C9:**
  - the parameter totals and stored-matrix counts;
  - Qwen3-1.7B's separate head;
  - the byte comparison before any parent is scored;
  - the transformers version named in the ruler;
  - the header reader.
- **C6:** the Q1_0 to PQ1_0 fallback in the fork; LFM3 on the upstream Hadamard allowlist with its three named gaps.
- **C37:** SD-SA's pair-driver gaps and the feedback warm-up.
- **C65 and C139:**
  - the Q1_0 conformance fixture and zero canonicalization;
  - a strict converter that drops a stored head equal to the embedding and refuses one that differs;
  - fail closed rather than fall back to PQ1_0.
- **C140:** the runtime and its activation arithmetic named; output type forced to Q1_0; pinned revisions passed to every loader.
- **C154:**
  - near-zone concordance;
  - the measured noise floor;
  - the K2P reserved-set rule;
  - QDA's long-generation check as a guard beside KL;
  - the counterexamples.
- **C158:** quarantined, with the capped-token share and the card's statement of no decontamination.
- **U3:** the same evidence, briefly.
- **Ideas I13 and I14:** settings from SD-SA's guide and QAOPD's code; the activation-weighted scale in I13.
- **CH5:** batch 10's Quamba2 claim qualified: the embedding and head were quantized by different methods.
- **Queue section 6:** QAOPD and QDA removed; the rest rechecked on 8 December 2026.
- **Sources:**
  - new entries for the cheap-measure papers, ACBench, "Saying, Not Knowing", transformers' tie rule and llama.cpp pull request 33387;
  - code links added to S30 and S206;
  - S86 marked as the same as S30.
- **C159 closed;** the ledger rows for Batch 13 marked returned.

**Erratum (consensus 18).**

- Line 83: table S5 is a 0.13B run of 100 steps (`batch-2-findings.md`, line 101), not 370M; the guide's pilot is 370M and 20 steps. The two do not rank caps on the same model, so they do not contradict each other (also `batch-13-findings.md`, lines 31, 32, 76 to 78 and 279).
- Line 155: this is the second time (S34, then QDA); both reviewers found QAOPD (line 8).
- Line 145 is too broad: the second reviewer's return did read cheap-measure work the plan did not hold (ACBench and "Saying, Not Knowing", lines 113 to 116 and 199). What it missed are the four papers named there: the proxy-metrics paper, GRACE, K2P and the KL-tail study.
- Filing: in the filed return, links were rewritten as repository paths (lines 11 and 284) and support paths were rewritten to `batch-13-second-reviewer-support/` (lines 101, 147, 161, 219 and 318); the text is otherwise as delivered.


## Erratum (consensus 20): the header reader is not ready for use

Line 112 calls the second reviewer's header reader (`batch-13-second-reviewer-support/read_header.py`) ready for when the model host is reachable, and line 179 lists it among the edits to C9. The reader is unsafe for adoption without repair: it accepts boolean and float offsets, non-string and non-object metadata and unknown fields, and an unknown dtype or a missing field ends in an unnamed exception (`batch-13-second-reviewer.md`, consensus 20 erratum). The reference is `../../scripts/tools/strict_safetensors_header.py`.
