# Batch 12 recovery: the second reviewer's addendum checked

The second reviewer's addendum is filed as `batch-12-recovery-second-reviewer.md`, with its script, the script's output and its transcription of S191's tables 11 and 12 in `batch-12-recovery-second-reviewer-support/`. The project owner asked for the addendum, after the Batch 12 comparison, to go after what the first return had left unread. What was taken from it was checked at its source, in code read through the GitHub API, or by rerunning its script, and the check is named.

## 1. Result

- **S34's code is public, and the plan said it was not.**
  - The sigma-delta sampler's language-model code sits under `llm/` in `aimlab-wustl/SD-SA`, added on 29 October 2026.
  - Rows C37 and section 6 of the queue still said it was unreleased. The first reviewer was asked to recheck that list in batches 11 and 12 and did not reach it.
  - Confirmed by reading the code.
- **Three findings in that code are confirmed.**
  - The deterministic cap keeps every candidate at or above the k-th largest signal, so ties can pass more than the cap.
  - The training copy keeps a dense tensor of the discrete values (`self.weight.data.copy_`).
  - The feedback term uses the change in the scaled weight, which telescopes only when the feedback coefficient is constant. The authors' own comment in the code says the same.
- **S191 reproduces from its printed tables.**
  - The second reviewer transcribed all 69 rows of tables 11 and 12 and recomputed the six rank correlations. All six agree with the paper within rounding. Rerun here; output identical.
  - It adds a selector-regret reading: in the near-lossless zone, picking the lowest-KL file costs 0.7 composite points on Qwen and 1.5 on Devstral against the best file.
- **S51's NeurIPS version carries appendix tables the preprint lacks.** About 16% of MMLU questions on Llama2-70B change answer under at least one of six schemes, and the answers that flip have small top-token margins. Confirmed at the proceedings copy.
- **A 4-bit result for calibration on the model's own rollouts.**
  - NVIDIA's Bolt E4B report calibrates its Q4_K_M file on about one million tokens of RL rollouts from the chosen BF16 checkpoint.
  - The calibrated file beats the uncalibrated one by 2.58 points on the mean of 21 tasks, winning 18 of the 21.
  - Confirmed at the author-hosted report.
- **LFM3's tokenizer configuration is read.** Its response parser keeps tool-call parameter values unstripped and puts reasoning in its own field. Confirmed.
- **Odds.** The second reviewer does not move: LFM2 40%, LFM3 35%, Qwen 90% 40%, Qwen 99% 5%. The first reviewer does not move either: 30%, 33%, 37%, 3%.

## 2. Checks

| Claim | Check | Outcome |
|---|---|---|
| SD-SA's language-model code is public | Repository read through the GitHub API; commit "Fold the language-model code in under llm/", 29 October 2026 | Right |
| The cap takes `topk(max_det)` and keeps `sig_abs >= cutoff` | `fusedbitnet.py` (blob 569634b), the `_flip_01` routine | Right. Equal signals at the cutoff all pass |
| The dense weight is overwritten with the ternary values each step | Same file: `self.weight.data.copy_(W_on - W_off)` | Right |
| The feedback uses s_n W_n minus s_(n-1) W_(n-1), and the T-squared coefficient breaks exact telescoping | Same file; the authors' comment says only c(T) = 1 preserves it | Right; the authors already say so |
| The file has 1,140 lines; the copy is at lines 1014 to 1017; the cap at 950 to 959 | Same file has 1,197 lines; the copy is at 1067 to 1069; the cap near 1000 to 1008 | Line numbers off; content right |
| S34 table S5: STE 3.1721 to 3.1644; cap 1e-4 3.1950 to 3.0241; cap 1e-1 to 7.1105 | Idea I13 already carries the 7.11 against 3.16; script rerun | Consistent |
| S191 tables 9 and 10, thresholds 0.064 and 0.027, 28 and 41 rows | arXiv PDF | Right, except Devstral's thinking share: the paper says it has no thinking-mode samples, not that the share is unreported |
| S191 rank correlations recomputed from 69 rows | Script rerun here | Identical output; within rounding of the paper |
| S51 tables 25 to 27 | NeurIPS proceedings copy | Right (84.0, 7.7, 4.2, 2.5, 1.1, 0.3; overlaps 0.50, 0.39, 0.44; margins as given) |
| Bolt E4B: imatrix from about 1M tokens of RL rollouts of the chosen checkpoint; table 5 | Author-hosted report | Right, all 84 cells; three rows are non-reasoning, the rest reasoning |
| LFM3 tokenizer configuration | Model repository's file view | Right |
| Quamba's five submodules | `.gitmodules` read through the GitHub API | Right; the pinned hashes were not rechecked |

## 3. What is new against the plan

- **S34's code**, its cap behaviour and its dense copy. These bear on idea I13, which takes S34 as one of its two sources and treats a cap on sign changes as a setting of M3.
- **Selector regret from S191's rows.** Within the near-lossless zone, the lowest-KL choice gives up 0.7 and 1.5 points. It is the first number the project has for the cost of letting KL pick among files that a broad filter cannot separate.
- **Paired gains and losses (S51).**
  - Let L be the share of items the parent gets right and the student wrong, and G the reverse. The accuracy difference is G minus L, and the flip rate is G plus L, at least as large as the difference.
  - Two models at the same accuracy can differ on 20% of items.
  - Reporting L and G beside each retention figure costs nothing and uses the same items.
- **Calibration on the model's own rollouts at 4 bits (Bolt E4B).**
  - This is a measured case for row C158's question of whose text to use.
  - It is 4-bit post-training quantization, mostly with reasoning on, against an already quantized denominator.
- **LFM3's parser fields** for the LFM3 fixtures of row C140.

## 4. What it repeats

- **LFM3's training stages** (15T, 3T, 3T, 0.5T, 0.05T) are in batch 7's findings and the second reviewer's own batch 10 document; the post-training sequence is in its batch 12 document. The supervised schedules of the report's table 9, the fall in repetition loops from 20.5% to 0.4%, and the response lengths by stage are new readings. They bear on post-training, not on conversion.
- **Nemotron Bolt's appendix** stays missing. The author-hosted copy also lacks it. The drafter data in table 3 was never used by the plan as a target budget.
- **Scaling a norm's input changes its output when epsilon is nonzero.** True, but H11 absorbs column factors into the norm's gain, which multiplies after normalization. Epsilon does not enter.

## 5. Errors

The first reviewer's:

- Left S34's code unchecked in batches 11 and 12, though both briefs listed section 6 of the queue for a recheck. The code had been public since 29 October. Row C37 and the queue carried a false "not released" for over a month.

The second reviewer's:

- Line numbers in `fusedbitnet.py` do not match the file at its current revision; the file length is given as 1,140 against 1,197.
- Presents the feedback algebra as an independent audit; the authors' code comment states the same restriction.
- Says Devstral's thinking share is unreported; the paper says there are none.
- Repeats LFM3's training stages from earlier documents.
- Still could not read the queue or a pinned plan.

Kudos to the second reviewer:

- The SD-SA code, found and read where the first reviewer had stopped.
- The tie in the cap, shown with a four-element example.
- The dense copy.
- A full, rerunnable reproduction of S191's correlations, with the regret reading that follows from it.
- The official S51 tables, with the gain-and-loss identity.
- The Bolt E4B calibration result.
- The tokenizer configuration.
- Every number checked was right.

## 6. What is adopted

- **Row C37:** S34's code is recorded as released, with the repository.
- **Idea I13** gains the SD-SA code facts and table S5:
  - over 100 steps, cap 1e-4 lowers held-out loss by 0.171 and STE by 0.008;
  - cap 1e-1 raises it to 7.11.
  - A binary form needs one state per sign, an exact count cap with a tie rule, and feedback on the stored FP16 scale.
- **U3** gains S191's reproduction and the selector regret, and S51's tables.
- **Row C154** gains:
  - paired gains and losses (L and G) reported beside every retention figure;
  - selector regret on development candidates as the test of any cheap measure.
- **Row C158** gains the Bolt E4B result as evidence for calibrating on the model's own outputs.
- **Row C140** gains LFM3's parser fields.
- **Sources:**
  - S34 gains its code repository;
  - S51 gains its NeurIPS proceedings version;
  - the Bolt E4B report enters as S211.
- **Queue section 6** drops S34's code from the watched list.

## 7. Still open

- The figures that the second reviewer lists as not rendered, and those the first reviewer cannot see.
- The model file headers and LFM3's `tokenizer.json`.
- S34's training loop (`llm/flame`), not read by either reviewer.
- Quamba's main code and its pinned submodule trees.
- llama.cpp's quantizer and `conversion/base.py`, line by line.

**Erratum (consensus 18).**

- Line 85: every number checked was right except the file length and line numbers listed in section 5 (line 70) and the table of section 2 (line 34).
- Filing: in the filed addendum, `Batch12.md` (lines 3 and 7) is the Batch 12 return, `batch-12-second-reviewer.md`, and `batch12_addendum_support/` (lines 132 and 330) is `batch-12-recovery-second-reviewer-support/`. At filing, line 295's two links were rewritten as repository paths. They named two different routes to the project queue (the raw file and the contents API); both now read as one path. The text is otherwise as delivered.
