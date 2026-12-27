# Batch 14: the two reviewers compared

The first reviewer's pass is `batch-14-findings.md`, with scripts in `batch-14-findings-support/`. The second reviewer's return is filed as `batch-14-second-reviewer.md`, with its scripts, data and output in `batch-14-second-reviewer-support/`. Brief: `batch-14-prompt.md`. Every claim taken from either return was checked at its source, by rerunning the script, or by derivation; each check is named.

## 1. Result

- **Neither reviewer reached the model files' bytes.** The second reviewer's code environment could not resolve any of the hosts (Hugging Face, ModelScope, GitHub, Pipette). The first reviewer's shell is refused by its network filter. So these all remain unread from bytes:
  - Qwen3-1.7B's head compared with its embedding;
  - the three safetensors headers;
  - LFM3's `tokenizer.json`;
  - the rollout dataset's overlap with the ten benchmarks;
  - Pipette's LFM2.5-1.2B rows.
- **LFM3's llama.cpp tokenizer type is now corroborated (second reviewer).** llama.cpp's own conversion log for LFM3-Omni-2B, a sibling built on the same backbone, records:
  - pre-tokenizer `lfm2` on a `gpt2` model;
  - 128,000 tokens and 293,320 merges;
  - start, end and padding ids 124894, 124900 and 124893;
  - no automatic start or end token.

  Checked at the log. It is a sibling model's log, not the text model's tokenizer.
- **KL ranks close candidates poorly. Both returns measured it on S191's rows, in different ways that agree.**

  | Close pairs | Qwen | Devstral | Who |
  |---|---:|---:|---|
  | All pairs | 78% | 86% | both |
  | Gap under 2 points, anywhere | 70% | 67% | second |
  | Both within 2 points of the best file | 54% | 58% | second |
  | Inside the authors' silent zone | 52% | 54% | both |
  | Outside the silent zone, gap 2 to 5 points | 100% | 98% | first |
  | Outside the silent zone, gap 1 to 2 points | 86% | 85% | first |
  | Outside the silent zone, gap under 1 point | 60% | 56% | first |

  - KL separates files 2 or more points apart once they are past the near-lossless zone.
  - It does not separate the files competing for best, and it fails below 1 point everywhere.
- **The noise ceiling (first reviewer).** Identical weights in three packings score 0.37 points apart (pooled standard deviation) on Pipette. At S191's silent-zone spread, even a perfect quality measure would agree with the observed scores only 66% to 88% of the time. KL's 52% and 54% is below that, so its failure there is real.

  **Erratum (consensus 16).** The 0.37-point pooled standard deviation is between packings of several ternary models on Pipette's different configuration, not repeated measurement of the same S191 artifact and evaluation. The 66% to 88% agreement is a sensitivity simulation that assumes independent Gaussian noise of that size; it is not a calibrated noise expectation, floor or ceiling for S191 or for the project's ruler, and it does not show that KL's failure in the silent zone is caused by noise. S191's observed near-zone rankings stand. Noise and any selector threshold are calibrated by paired repeated runs on the project's preregistered development panel.
- **The reference matters (second reviewer, from S177's table already in the repository).**
  - In Liquid AI's four 350M arms, KL to the original teacher orders all 6 pairs correctly. KL to each arm's own pre-quantization source orders 3 of 6 and would pick an arm 7.8 points worse.
  - Change in weight error orders 1 of 6.
  - Every cheap measure the project uses must be computed against the original parent.
- **Reserved-set size: the second reviewer's formula is the right one.** At 80% power it needs N ≈ 7.85 d/δ². The first reviewer's 4f/d² amounts to 50% power and understates the size about two-fold. Choosing the best of 20 candidates with a distribution-free guarantee needs far more items (see 2C).
- **Odds unchanged in both returns:**
  - first reviewer: 30%, 33%, 37%, 3%;
  - second reviewer: 40%, 35%, 40%, 5%.

## 2. Checks on the second reviewer's claims

| Claim | Check | Outcome |
|---|---|---|
| S191 transcription | Byte-identical to the copy pushed in batch 12's recovery and rerun in batch 13 | Same data |
| S191 close-pair table (13 rows), QAD 350M (6 pairs), "Saying, Not Knowing" (8 endpoints) | `close_pairs.py` rerun in a separate folder; `pairwise_results.csv` identical after sorting | Reproduced exactly |
| K2P table B11, 96 parent-to-revision rows: agreement 60.94% at gaps of 2 points or less, 63.89% at 4 or less, 75.53% overall | `k2p_pairs.py` rerun; output identical | Reproduced. The transcription itself was not rechecked against the paper |
| QAD 350M arms: scores 32.46, 25.20, 28.30, 36.10; teacher KL 0.870, 1.276, 1.050, 0.506; own-source KL 0.870, 0.721, 0.619, 0.621 | Matches `batch-10-findings.md` and `batch-10-followup-second-reviewer.md` | Right |
| Counterexample: teacher (0.51, 0.49); A (0.49, 0.51) at KL 0.0008001; B (0.90, 0.10) at KL 0.489; A lower in KL but wrong under greedy decoding | Arithmetic | Right |
| Top-k KL with one tail bucket is a lower bound, by the log-sum inequality; no uniform upper bound from a small tail mass | Derivation | Right; matches QDA's code comment (`topk.py`) |
| Final-answer agreement differs from correctness by at most the teacher's error rate e, so an agreement margin above 2e orders two students | Derivation, given unique correct answers and correct parsing | Right, and conservative |
| Paired sample size N ≈ (1.96 + 0.8416)² (d − δ²)/δ² at 80% power | Derivation; table values (1,963 at d = 0.10, δ = 2 points) | Right |
| Best of K = 20 candidates within 1 point with 95% confidence by Hoeffding: 133,693 items | ceil(ln(800)/(2 × 0.005²)) = 133,693 | Right; distribution-free and deliberately conservative |
| S34: with the paper's own transfer functions, the shaped-to-unshaped noise ratio is (γp/γs)²(r/atan r − 1), with no surviving 1/H factor | `math_checks.py` rerun, output identical; integrals checked by hand | The algebra is right. The claim that the paper prints a 1/H factor was not checked against the typeset page |
| LFM3-Omni-2B conversion log | Read at the log | Right |
| QAOPD's math checkpoint scanner uses GSM8K and MATH-500 | Consistent with batch 13's reading (checkpoints chosen on the evaluation benchmarks) | Right; the project must not copy that selection path |
| QAOPD names its public verl and EdgeRazor commits as the closest matches to private baseline trees | Plausible from batch 13's reading of the repository; the document itself was not reopened | Recorded as the authors' stated caveat |
| QDA's package tree did not open, so no code check | The first reviewer read the KL estimator, loop detector, sanity suite and hand-in rule at `4f2e755` | Not wrong; incomplete |
| Bolt E4B figure 2 point labels and table 5 values | Not checked | Recorded as the second reviewer's reading |
| Rollout card numbers | Checked in batch 13 | Right |

## 3. What is new against the plan

### 3A. From the second reviewer

- **The LFM3 tokenizer type from a sibling's conversion log.**
- **Two definitions of "close":** a gap under d points, and both within d points of the best. The second is the one that matters for picking a winner, and KL is near chance there.
- **A statistical frame for selection.**
  - Within-cohort permutation tests that respect shared endpoints.
  - Pool regret kept apart from pair regret.
  - Unresolved pairs treated as ties, not as winners by proxy.
- **The QAD reference warning, made quantitative.**
- **The K2P close-edge analysis.** Agreement-guided revisions move test accuracy the right way on 61% of edges within 2 points.
- **Sample sizes with power, and a simultaneous bound for many candidates.**
- **Bounds:** the top-k KL lower bound, and the final-answer agreement bound.
- **S34's noise-shaping algebra.** If the printed 1/H factor is real, it does not follow from the paper's own equations.
- **Reusable tools:**
  - a byte-range safetensors and tensor reader that checks every offset and compares two tensors bit for bit, ready for when the host is reachable;
  - a lexical overlap screen for the rollout data, of exact matches, containment and character 5-grams, with its limits stated.
- **Closing proposals:**
  - audit the stored tensors and the loader before freezing the Qwen teacher;
  - a close-pair results table for every proxy study;
  - independently written reserve items, split into development and one-shot confirmation pools.

### 3B. From the first reviewer

- **KL agreement by gap outside the near-lossless zone,** and the noise ceiling from identical weights.
- **Divergence measures volume, not direction** (arXiv 2610.00694):
  - flips follow total variation one to one, median ratio 1.049;
  - KL misorders compressors by flip rate across settings in about 11% of pairs;
  - same divergence, opposite accuracy change.
- **KL computed with PyTorch's standard loss is wrong in half precision** (arXiv 2611.30835, v2 on 7 December):
  - -19.0% and -4.4% mean error on an 8-bit Qwen2.5-1.5B;
  - 30.2% and 12.3% of tokens negative;
  - layer rankings inverted;
  - a student that starts identical to its teacher drifts under the loss.
  - Computing from logits is exact.
- **QDA's code:** the top-128 KL estimator in FP32 from logits, the loop detector, the sanity suite and the hand-in rule.
- **Klein Ternary 1.7B,** a ternary LFM3, with a stated 80% of full-precision performance, unverified.
- **Earlier work not in the plan:** CompressionBench (17 of 79 local rankings reversed by model-level reward), "Fitting Is Not Enough", "Accuracy is Not Enough", SteerDistill.

## 4. Where each reviewer was wrong

### 4A. Second reviewer

- **It read a stale copy of the plan.** The raw file it fetched had no S191 onward, and it could not open batch 13's comparison. It says so, which is right, but every "statement reconciliation" in its section 3G rests on that stale copy.
- **The reading standard was not met again.** Every source is "read in part", most code audits are unpinned, and QDA's package code was not opened.
- **It missed the two most practical items of the window:** that the ordinary KL computation is wrong in half precision, and that flips follow total variation rather than KL.
- **It missed the identical-weight noise floor** that bounds every close-pair test.
- **It listed BitState as new December work.** It was already in the plan from batch 13. It says "read in part in earlier batch", so this is a labelling slip, not a false claim.
- **Good work:**
  - every script reruns to the same output;
  - the close-pair statistics are the most careful the project has;
  - the QAD reference reading and the convert-log find are both useful;
  - nothing in the return is fabricated, and unknowns are recorded as unknown rather than zero.

### 4B. First reviewer

- **The reserved-set table understated the size about two-fold.** 4f/d² resolves a difference at two standard errors with only 50% power. The project's table is now the second reviewer's.
- **It wrote that a second definition of "close" could not be tested from the transcription.** It could: "both within d of the best file" needs only the composites, and the second reviewer ran it.
- **It missed llama.cpp's LFM3-Omni conversion log**, which settles the tokenizer type better than the first reviewer's inference from the LFM2.5-8B-A1B commit.
- **It did not use S177's original-versus-own KL table**, though the table was in the repository since batch 10.

## 5. Odds

| Goal | First, before | After | Second, before | After |
|---|---:|---:|---:|---:|
| LFM2-1.2B within five points | 30% | 30% | 40% | 40% |
| LFM3-1.7B within five points | 33% | 33% | 35% | 35% |
| Qwen3-1.7B at 90% | 37% | 37% | 40% | 40% |
| Qwen3-1.7B at 99% | 3% | 3% | 5% | 5% |

Both batches change how candidates will be chosen, not how good the best candidate can be.

## 6. Edits made

- **C154 and U3:**
  - the close-pair table above, the noise ceiling and the volume-not-direction result;
  - the selection rule: KL against the original parent, computed from logits, as a screen; paired correctness on independently written reserve items to choose; unresolved pairs held as ties;
  - the reserve sized by N ≈ 7.85 d/δ² at 80% power, from a pilot's measured discordance;
  - QDA's loop and cut-off check beside it.
- **C140:**
  - every KL computed from logits in FP32, never with `F.kl_div` on half-precision probabilities;
  - LFM3's llama.cpp tokenizer type `lfm2`, corroborated by the sibling's log (128,000 tokens, 293,320 merges, no automatic start or end token).
- **C9:** headers and the tensor comparison still open; the second reviewer's byte-range reader is the tool once the host is reachable; the loader audit comes before the Qwen teacher is frozen.
- **C158:** still quarantined; the overlap screen is filed with its stated limits.
- **I13:** S34's noise-shaping algebra, pending a look at the typeset equations.
- **I14:** QAOPD's checkpoint scan reads GSM8K and MATH-500, so the project replaces that selection path; evaluation loads the packed file by hash, never the master weights.
- **CH5:** Klein Ternary 1.7B's stated 80% for a ternary LFM3, unverified.
- **Queue section 6:** all five items rechecked 8 December 2026, none released.
- **Sources:** arXiv 2610.00694, 2611.30835, 2611.06858, 2605.08894, 2609.07664, 2611.13410; Klein's posts; llama.cpp's LFM3-Omni-2B conversion log.
- **Closed:** C160. The Batch 14 ledger rows are marked returned.

**Erratum (consensus 18).**

- Line 115: BitState (arXiv 2612.01664) is in no operative file and is dated 1 December, inside the batch 14 window; the listing was correct.
- Line 125: the first reviewer called S191's 99%-of-BF16 band untestable, which is right, since the transcription has no BF16 row; the fault is that another definition of close was available.
- Line 57: 1,963 is from the simplified 7.849 d/δ²; with (d - δ²) it is 1,955.
- Line 25: "under 2 points" was computed as at most 2 points (`batch-14-second-reviewer-support/close_pairs.py`, line 44); strictly under 2 points the agreement is 69% and 67%.
- Filing: in the filed return, a link was rewritten as a repository path (line 13) and support paths were rewritten to `batch-14-second-reviewer-support/` (lines 49, 108 and 124); the text is otherwise as delivered.


## Erratum (consensus 20): lines 41 and 51

- Line 51: the S191 close-pair table has 14 rows, 7 filters for each of the 2 cohorts (`batch-14-second-reviewer.md`, lines 132 to 145; `batch-14-second-reviewer-support/pairwise_results.csv`, rows 2 to 15), not 13.
- Line 41: "see 2C" points nowhere; this record has no section 2C. The distribution-free figure is in section 2's table (line 58) and in the second reviewer's section 2H.


## Erratum (consensus 20): S191 gap bands outside the silent zone

Lines 29 and 30 copy the first reviewer's Qwen bands from `batch-14-findings.md`, section 3B, which binned pairs by floating-point gaps. On exact decimal gaps, three Qwen pairs whose gap is a whole number of points move up one band (`batch-14-findings.md`, consensus 20 erratum). Line 29's Qwen figure (gap 1 to 2 points) should be 85%, not 86%, and line 30's (gap under 1 point) 57%, not 60%. Line 28's 100% for gaps of 2 to 5 points stands, now on 19 pairs, and the Devstral column is unchanged.
