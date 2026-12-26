# Batch 11: the two reviews compared

The first reviewer's findings are `batch-11-findings.md`. The second reviewer's document is filed as `batch-11-second-reviewer.md`, with its tables and scripts in `batch-11-second-reviewer-support/`. Its page crops of the workshop paper's figures are left out of the repository; they are images of a third party's paper. Each reviewer worked without sight of the other. What was taken from the second reviewer was checked at its source or by arithmetic first, and the check is named.

## 1. Result

- **The second reviewer found the LFM3 technical report, which the first reviewer missed.** arXiv 2612.00514, submitted 30 November 2026. Its section 12 trains LFM3-1.7B against Liquid AI's 4-bit format with forward KL on the full vocabulary, 20B tokens, peak learning rate 1e-5 decaying to 1e-7; its table 28 puts the distilled 4-bit file at 80.4 against 81.8 for the parent and 77.9 for plain rounding, thinking on. Confirmed at the source.
- **The second reviewer's development contract is better than the first reviewer's.** It decides between candidates on signed task correctness on a development suite of the project's own, keeps agreement and KL as screens, validates any cheaper measure on independent recipe families before it may rank, and checks it against a replica ruler of newly written items rather than the ten benchmarks. The first reviewer's proposal made agreement the decider and spent one read of the ten benchmarks on validation, which the second reviewer shows is incompatible with calling those benchmarks unread. Adopted for the project owner's ruling.
- **The second reviewer gives three short proofs the first reviewer did not**: token accuracy of student and parent differ by at most one minus their agreement; a near-tie example where the student closest to the parent in KL is wrong and a farther one is right; and the sequence bound by Pinsker's inequality, which is trivial for any realistic per-token KL. All three checked.
- **The first reviewer found five things in the plan's sources that the second did not**: the size-matched figure of the 1-bit to 4-bit comparison (S47), which does not show binary far behind; the misread 8.97% (S53); the revised paper behind row 321 (S75, now version 5, its quoted numbers gone); PrismML's two figures disagreeing with their tables; and the international patent publication's claims, which cover training-concurrent quantization to a single bit.
- **Both reviewers fixed the same attribution in row 313 independently**: the 26 and 42 times are Llama-3.2 1B and 3B, not Qwen.
- **Neither return meets the reading standard.** The second reviewer says so of its own. The first reviewer could not see the figures of 22 sources and lists them.
- **Odds.** LFM2-1.2B within five points of the Qwen result: 30% (first reviewer) and 40% (second). LFM3-1.7B: 30% and 35%. 90% on Qwen3-1.7B: 37% and 40%. 99%: 3% and 5%.

## 2. Depth of the second reviewer's read

| Item | What it did |
|---|---|
| Read in full | The workshop paper on distillation to 4 bits (all seven figures, against its tables); the quantized listing of LFM2-1.2B (both pages) |
| Read in part | The plan; S9, S35, S44, S45, S47 (figures 2 to 6), S71, S155, S169, S7; the distance-and-direction paper; Accuracy Is Not All You Need; the LFM3 report (section 12, table 28); llama.cpp's quantizer and converter at a pinned commit; tokenizer and configuration files; Pipette's documentation; Boole's cards |
| Not read | PrismML's whitepapers; the international patent publication; ARB-LLM's supplement; CEWT's quantizer; the model file headers; every source in its ledger 1G marked not read |
| Its own mathematics | Checked: the agreement bound, the KL counterexample (0.00081 against 0.514 nats), the Pinsker bound (sequence KL 2.56 nats gives a bound above 1), the paired sample sizes (831, 2,468, 1,921) and the union bound (9,502 items for 50 candidates at 0.02) |
| Odds | Stated before reading and left unchanged |

## 3. Where the two agree

| Point | First reviewer | Second reviewer |
|---|---|---|
| U3 measured ranking against next-token accuracy on held-out text, not against benchmarks | Section 3A | Section 2A |
| S177's KL evidence is four recipes on prompts drawn from the scored benchmarks, and the one recipe trained on KL wins it by construction | Section 3B | Section 2B |
| KL is not the decider while it is the training loss | Section 3C | Sections 2D, 2H |
| Near the parent, published measures stop ranking; far from it they rank | Section 3A | Section 2C |
| S177's figures agree with its tables | Section 2C | Section 1B |
| Row 313: the composition ratios are Llama-3.2 1B and 3B | Section 2C | Section 1C |
| S45's 18.7% is shown in a table, not only a figure | Section 2C | Section 1D |
| S47's 90/10 split is drawn for one 125M model | Section 2C | Section 1E |
| The unread set is scored by a script, looked at once per frozen claim, and retired after use | Section 3E | Section 2G |
| Pipette's quality rows are drawn by script and were not recovered | Section 4 | Section 3A |
| The quantized listing of LFM2-1.2B holds 44 entries and nothing below 4 bits; the one named ternary stores 5.28 bits per weight | Section 4 | Section 3F |

## 4. What the second reviewer found that the first did not

### 4A. The LFM3 technical report

Confirmed at arXiv 2612.00514: submitted 30 November 2026; LFM3-1.7B with 24 layers (13 short convolutions of width 7, 5 windowed and 6 global attention layers), width 2,048, feed-forward 7,680, vocabulary 128,000, tied embedding, which matches the plan's figures from batch 7. Section 12: student and teacher both start from the released checkpoint; every linear layer of the language model at 4 bits (Q4_0), the attention gates included; tied embedding at 6 bits (Q6_K); activations rounded to 8 bits; straight-through gradients; forward KL over the full vocabulary on the supervised tokens of the instruction mixture; 20B tokens; AdamW; peak 1e-5 to 1e-7. Table 28, thinking on, temperature 0.6:

| File | GB | GPQA Diamond | IFBench | IFStruct | MATH-500 | Mean |
|---|---|---|---|---|---|---|
| BF16 | 3.47 | 62.6 | 74.1 | 93.8 | 96.6 | 81.8 |
| Q8_0 | 1.85 | 62.9 | 73.1 | 93.9 | 95.6 | 81.4 |
| Q5_K_M | 1.26 | 61.0 | 73.5 | 93.6 | 95.3 | 80.9 |
| Q4_K_M | 1.10 | 60.6 | 71.7 | 90.4 | 94.2 | 79.2 |
| Q4_0, plain rounding | not released | 61.6 | 69.0 | 87.2 | 93.8 | 77.9 |
| Q4_0, distilled | 1.05 | 62.0 | 71.5 | 93.2 | 95.0 | 80.4 |

Distillation recovers (80.4 - 77.9) / (81.8 - 77.9) = 64% of the loss at 4 bits. The report also says thinking can be turned off by an empty reasoning block, which the model follows less consistently on reasoning-heavy tasks. It is the same recipe the workshop paper used on LFM2.5, now on the project's second target at its own size. It is not a 1-bit result, and the settings are not the ruler's.

### 4B. A development contract

The second reviewer separates five uses of a measure: detecting collapse, matching the parent, ranking points on one training path, ranking independent recipes, and establishing capability. Only the fourth decides recipes. Its contract:

- Four sets with hashes: training text; a development suite of the project's own (tasks in the ten benchmarks' formats, from separate sources and templates); a calibration and validation panel; and confirmation (the ten benchmarks and a sealed bank of new items).
- The decider between candidates is signed task correctness on the development suite, by task family, with the two-part split. Agreement, KL, answer margins and tails are logged on parent and student paths and screen out damaged candidates.
- A cheaper measure may rank close candidates only after it is fitted on some recipe families and tested once on others, with a gate written in advance (the second reviewer proposes pairwise concordance of at least 0.80 on pairs 2.5 retention points apart, with a lower bound above 0.65).
- The check against benchmark-like scores runs on a replica ruler of newly written items in the ten benchmarks' constructs. Reading the ten benchmarks themselves to validate the measure would consume them as unread.

The first reviewer's proposal (agreement decides; one validation read of the ten benchmarks on a fixed panel) is replaced by this. Its parts that survive: the panel includes the three public low-bit models of the same parent (PrismML's 1-bit and ternary 1.7B, Boole-1.7B), which no project selection produced; and the sizes in `scripts/b11_sizes.py`.

### 4C. Three proofs

- At every position, |1[student right] - 1[parent right]| is at most 1[student and parent disagree]. Averaging: token accuracy differs by at most one minus agreement. Agreement near one pins the student's token accuracy to the parent's; it says nothing about which is right when they differ.
- Three options, the first correct, parent (0.51, 0.48, 0.01). Student A (0.49, 0.50, 0.01) has KL 0.00081 nats and is wrong; student B (0.90, 0.09, 0.01) has KL 0.514 and is right. Recomputed.
- For any reward between 0 and 1, the difference in expected reward is at most the total variation between the two output distributions, which by Pinsker is at most the square root of half the sequence KL. At 0.01 nats per token over 256 tokens the bound exceeds 1, so it bounds nothing. Recomputed.

### 4D. Smaller additions, each checked

- **Pipette's export holds performance only.** Its documentation: "Exports contain performance results only. Quality evaluation scores are not included." The first reviewer had written that the quality rows sat behind the export's form.
- **S45 has three classes.** Survived above 0.9 correlation, degraded from 0.5 to 0.9, damaged below 0.5. All of Gemma's 18.743% at 7 bits are degraded, none damaged.
- **llama.cpp's converter** forces one-dimensional tensors and normalization weights to 32 bits, forces the token embedding and output matrix to 16 bits for its ternary file types, and falls back to 16 bits when a tensor fails to quantize. Confirmed in `conversion/base.py` on master. A file's type name does not say what it stores.
- **Boole-32B-A2.5B-Preview** exists: pruned mixture of experts, routed experts at 1, 2 or 4 bits averaging 1.8. Confirmed on its card. The second reviewer did not report the card's own comparison: Unsloth's UD-IQ1_M file of the same parent scores higher than Boole on all six benchmarks shown.
- **S47's figures 2 to 4**: no binary curve in the split figure; the weight-change figure measures L1 displacement, not the share of signs that flip.
- **S169's speed figure** is a theoretical ceiling, not a measured speed; its entropy figure moves with a rescaling of the weights.
- **S9's two scale vectors** form an outer product, which is not one scale per 128 weights of a row unless folded into neighbouring operations.
- **S35** has no figures; its accumulated-error ratio of 9.56 is perplexity 114.25 against the teacher's 11.951.
- **The workshop paper** at 230M: plain 4-bit rounding scores 26.20 on GPQA Diamond against 25.05 for the parent, and distillation 24.95. A near-chance benchmark can move either way.

## 5. What the first reviewer found that the second did not

Each is in `batch-11-findings.md` with its source.

- PrismML's whitepapers read from the files the second reviewer could not reach; two plotted points about 1.1 below their tables in both papers (section 2A).
- S47's size-against-accuracy figure measured by script: at matched size binary trails ternary and 2-bit by at most 2.2 points and leads 4-bit throughout (section 2C).
- S53's 8.97% is a lead over BitNet b1.58 2B4T, not the calibration effect (section 2C).
- S75 is at version 5; the plan's half-the-refusals, the medians and the 18 to 33 points are no longer in it (section 2C).
- S76's figures from the author's site repository: penalizing the highest-KL tokens repairs as many errors as the word list (section 2E); its gain shrinks to under one point above 1.5B.
- S24's only numbers contradict its own text (section 2C).
- S21's comparison computed from tables 1 and 11; S19's and S73's figure data; the research documents' three figure readings confirmed (sections 2B, 2D).
- The international patent publication: 207 claims, among them training-concurrent quantization from a pretrained model to a single bit through bimodal concentration (claims 37, 67 to 69); the US publication claims only pruning (section 4).
- ARB-LLM's supplement: with signs re-chosen, the residual falls exactly as the scale grows (section 4).
- CEWT's quantizer and projection read (section 4).
- The parameter counts of LFM2-1.2B and LFM2-350M reproduced from their configurations to the published total and file size (section 4).
- LFM3's chat template: thinking off ends the prompt with an empty reasoning block; Liquid AI's documentation warns that the model may still reason (section 4).
- Nemotron 3.5 Bolt's distillation loss is a weighted Jaccard distance (section 4).
- A study of tool calls at 4 bits on Qwen3-1.7B: required calls missed 17.3% of the time against 6.0% (section 3A).

## 6. Disagreements, held open

| Question | First reviewer | Second reviewer | Where it is settled |
|---|---|---|---|
| The deciding development number | Agreement, before this comparison; the second reviewer's contract after it | Signed task correctness on a development suite; agreement and KL as screens | The project owner, row C154 |
| Odds for LFM2-1.2B | 30% | 40% | A run |
| Odds for LFM3-1.7B | 30% | 35% | A run |
| Odds for 90% on Qwen3-1.7B | 37% | 40% | A run |
| Odds for 99% | 3% | 5% | A run |

The second reviewer's starting odds for the two transfers (40% and 35%) are higher than the 38% and 30% it gave at the end of batch 10. Its document gives no reason for the change.

## 7. Errors

The first reviewer's:

- Missed the LFM3 technical report, published six days before this comparison, though LFM3 is a named target and the first reviewer fetched Liquid AI's documentation.
- Wrote that Pipette's quality rows sat behind its export form. The export holds performance only. Corrected in its findings.
- Wrote that only Boole-1.7B was public. Boole-32B-A2.5B-Preview is on the same organization page. Corrected in its findings.
- Proposed adding LFM2's deprecation to the plan; the plan has carried it since batch 7. Removed from its findings.
- Described S45's 18.7% as degraded without the paper's third class. Corrected in its findings.
- Made agreement the decider and spent a read of the ten benchmarks on validation. Replaced by the second reviewer's contract.
- Looked at no figure of S44, S169, S7, S155 or S9, all of which the second reviewer inspected.

The second reviewer's:

- Returned with the reading standard unmet, as in batch 10.
- Marked as not obtainable four sources that public routes serve: PrismML's whitepapers (raw files on GitHub), the international patent publication (Google Patents), ARB-LLM's supplement (the ICLR proceedings), and CEWT's quantizer (raw GitHub).
- Saw that S75's versions disagree and drew no conclusion; the current version has dropped the numbers the plan quotes.
- Reported Boole's preview scores without the card's own better 1-bit baseline beside them.
- Its section 3H again asks someone else to fetch its sources.
- Its S44 paragraph in section 1D is superseded by its own section 1H.

Kudos to the second reviewer: the LFM3 report and its table, found the week it appeared; the development contract and the replica ruler, which resolve a contradiction in the first reviewer's design; the three proofs; the export's limit; the three classes of S45; the converter's forced types. Every number it gave that was checked was right.

## 8. What is adopted

- U3 is restated: measured against next-token accuracy, not against benchmarks; ranking against the ruler is open.
- Rule 5 keeps its decider until the project owner rules on the second reviewer's contract (row C154). Its S45 sentence is made exact.
- The LFM3 report enters as a source (S190), with section 12 and table 28 as the 4-bit control for the second target.
- The distance-and-direction paper (S191), the activation-quantiser study (S192), the tool-call study (S193), Boole's preview (S194) and the two reusable-holdout papers (S195) enter as sources.
- The international patent publication is added to S37's entry, with its claims.
- Rows 290 to 292 (S47), 295 (S53), 313 (S71), 321 (S75), 322 (S76), H13 (S24) and the retention table note are corrected as in the first reviewer's section 6.
- The converter's forced types go to the format contract's conformance check (row C139).
- Row C9 (model file headers) gains the second reviewer's ranged reader, `batch-11-second-reviewer-support/read_safetensors_header.py`, to be run on the project owner's machine.
- Batch 7's reading of Liquid AI's speed figure is replaced by the exact values from its tables, 48.54 and 42.04.

## 9. Odds after the comparison

| | First reviewer | Second reviewer |
|---|---|---|
| LFM2-1.2B within five points of the Qwen result | 30% | 40% |
| LFM3-1.7B within five points | 30% | 35% |
| 90% on Qwen3-1.7B, strict format | 37% | 40% |
| 99% | 3% | 5% |

The first reviewer does not move after the comparison. The LFM3 report is a 4-bit result, and the plan already assumed distillation works at 4 bits.

## 10. Still open

- The figures of 22 sources the first reviewer could not see, listed at the top of its findings, and those in the second reviewer's ledger 1G.
- Pipette's quality rows: a rendered page in a browser, its network responses saved.
- The model file headers, row C9.
- The rest of the LFM3 report: sections 3, 5 to 7 and its figures.
- The appendix of the Nemotron paper, which its published version does not carry.
- Which number decides development, row C154.

**Erratum (consensus 18).**

- Line 128: S9's figures were not inspected by either reviewer in batch 11; the second reviewer read S9 in part (`batch-11-second-reviewer.md`, lines 164 and 208).
- Filing: in the filed return, names were replaced by roles (line 536), repository links were rewritten as repository paths (lines 13, 170 and 262) and support paths were rewritten to `batch-11-second-reviewer-support/` (lines 58, 262, 494 and 498); the text is otherwise as delivered.
