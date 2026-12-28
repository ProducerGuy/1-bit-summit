# PLAN.md sections 1A and 1B: superseded parts, moved on 26 December 2026

A dated historical record, not an execution instruction, acceptance rule or open question. These parts of `../../PLAN.md`, sections 1A and 1B, were moved here verbatim on 26 December 2026. The current order of work is in `../plans/shared-rules.md` (section 2E and the hand-offs of section 5) and the phases of the track plans (`../plans/conversion-track.md`, section 5; `../plans/map-track.md`, section 5); the owner's decisions are in `../plans/shared-rules.md`, section 9; trophy odds and the two boards are in `../plans/conversion-track.md`, sections 2A and 4, and `../plans/map-track.md`, section 2; closure of planning is controlled by `../plans/closure-ledger.md`. Where this record and those documents differ, those documents govern.

## From section 1A

### Odds per goal

Judgment figures, uncalibrated until real Qwen results exist. The project is open, public research and sells nothing. Licensing is settled for it, by the owner's ruling of 25 November 2026: the Qwen and LFM licenses both permit research, conversion and publishing converted weights, and licensing is not tracked as an open item. Time and compute are not limits on this project: local machines and local models are available to it without end, by the owner's ruling of 24 November 2026. No figure here is capped by a training budget, and a goal that is missed is worked until it is met. What limits each goal is what is not yet known.

| Goal | Odds | What limits it | What would move it |
|---|---|---|---|
| Baseline harness and format parity (T0, T1) | 90% | Engineering only | C65, harness build |
| Match PrismML binary 1.7B (T4) | 50% | No recipe of ours proven on a language model, and no published recipe with benchmark scores for a 1-bit model at this size. Two released models exist with the tied matrix converted, PrismML's and Boole-1.7B, and neither states a method. Compute is not a limit. The tied embedding no longer stands apart as an unsolved piece (section 2L) Batch 8: on a 0.8B model an outside study measured each ingredient (training passes any one-shot conversion within 8 million tokens; only teacher-answered chat and multiple-choice text restore those skills), and movement like PrismML's is put at 0.3 to 1.7 billion tokens by arithmetic on its trainer (`docs/research/batch-8-findings.md`, sections 3C and 3F) After the batch 8 comparison: a second public run at this size, with a hard-label term and mathematics text, changed 0.034% of signs in 164 million tokens and stayed well below PrismML's ternary model (`docs/research/batch-8-comparison.md`, section 4A) Batch 9: two published ways start at the parent itself and move from the first step (a cap that closes on a fixed group norm, and a smooth map sharpened from zero), and NanoQuant's retraining of unconverted matrices is a stronger compensating start than any in this plan (`docs/research/batch-9-findings.md`, sections 2D and 3B). | C10, C55, staged race |
| Beat PrismML binary somewhere (T6) | 45% | Same | C58, C59, C76, C95 |
| Match PrismML ternary 1.7B, if the rung is added | 50% | An open reproduction of the ternary format on a 9B model matches the official model on perplexity and falls well short on math and code (section 2I) | Reference reproduction (rule 10), C56, C88 |
| 95% retention at about 2B, ternary | 20% | PrismML's own best is 96.7%; the open reproduction keeps 84% to 90% of GSM8K and under 80% of HumanEval at 9B | Same |
| 99% retention, binary, 1.7B (T8) | 4% | Best published binary at this size is 89%, body only. Three-level weights trained from scratch store a quarter of what the same model stores in 16 bits at full load and half to three quarters at light load, by one study on models up to 50M weights whose figures move with the scoring convention and whose 16-bit control also failed once; two levels are unmeasured; how loaded the teacher is, is unknown. No figure is moved on this until two levels are measured (`docs/research/batch-6-findings.md`, section 4D; `docs/research/batch-6-comparison.md`, section 6A) Batch 9: across every measured format a trained transformer stores at most about a quarter of its raw bits as knowledge, which puts this format near 0.28 bits per weight; 99% of a fully loaded parent cannot fit by counting; the parent's load is unknown. Reaching 90% is put at 38%: the points Boole is missing on the outside harness sit mostly in mathematics (`docs/research/batch-9-findings.md`, sections 4C and 4D). After the batch 9 comparison: a group of 128 has 31,743 times 2^128 distinct values, 1.1168 bits per weight; against a parent holding 2 independent bits per weight, 90% bit accuracy needs 1.062 bits per weight and fits, 99% needs 1.838 and does not, and 99% fits only for a parent at 1.22 bits per weight or less. The bound is on independent random bits and says nothing about a benchmark average (`docs/research/batch-9-comparison.md`, section 4E). | C124, C58 |
| Same recipe transfers to the LFM family (T5) | 33% | Untested architecture. One published 1-bit recipe spreads 17 points of retention between two 8B models of different families. LFM models lose 7% to 13% at plain 4 bits by their maker's figures. The tied embedding has never been converted on a model of this kind. For it: an equal-size target exists (LFM3-1.7B against Qwen3-1.7B), blocks of this shape convert at 85% to 87% in three published models, and the convolution block and LFM3's extra normalization give exact freedoms Qwen lacks (`docs/research/batch-7-findings.md`) | C63, C9, the owner's choice of target (section 10) |
| Independent replication (T7), given a match | 85% | Repository discipline | Section 7 |

Errata to the table above, noted when it was moved:

- The odds are not the operative ones. `../plans/conversion-track.md`, section 2A, gives T0 80% and 72%, T1 40% and 38% (T1a and T1b alone 90%), T4 50% and 58%, T6 45% and 42%, T8 3% and 3%, T5a 18% and 24%, T5b 20% and 20%, and T7 80% given T4, or 40% and 32% unconditionally (each pair is the first reviewer's figure, then the second reviewer's).
- The row for 99% retention cites `batch-6-comparison.md`, section 6A, which withdrew the move to 4% and put the figure at 5% (lines 125, 143 and 165); batch 9 put it at 4% (`batch-9-findings.md`, line 32) and batch 11 at 3% (`batch-11-findings.md`, lines 28 and 173). In the same row, 1.22 bits per weight should be 1.21 (1.1168/0.91921 = 1.215; 1.22 uses the 1.125 budget).
- The two ternary rows are superseded by decision D4 (`../plans/shared-rules.md`, section 9): no ternary rung and no ternary goal; a ternary file is scored only as a labelled comparator where row C55 needs it.
- The row for transfer to the LFM family names "the owner's choice of target (section 10)"; the targets are fixed as LFM2-1.2B and LFM3-1.7B (`../plans/shared-rules.md`, section 1; D3 item 3). Its "85% to 87% in three published models" holds for two papers (four models: Ternary Mamba 1.3B, Bi-Mamba 780M, 1.3B and 2.7B); DF-SSM keeps 69% on one task with an 8-bit embedding (`batch-7-findings.md`, section 3D).

### Work queue

In this workspace, in order:

1. C81: build the forward pass and tokenizer for SmolLM2-135M from its GGUF file, confirm its perplexity, then run on it: body and interface attribution, the conversion ladder of `real_whole.py` scored by KL, top-token agreement and next-token accuracy, and the check of whether cheap measures rank conversions the way accuracy does.
1B. C79: on the real model, add to the compensating conversion a real downstream measure (the package's own tagging head on final states), a second pass over the layers, the ordered rotation, and a ternary version, and repeat on more seeds and text.
1A. C75: column factors in function space, threshold shifts and the vertex penalty on real rows.
1C. C97, C98, C99: propagation strength, convergence of the sign search, and the output role absorbed by the last block, on SmolLM2.
1E. C96: the open parts of training from the all-binary start.
1D. C89: rotation inside the training loop, a scale-only control and more seeds on SmolLM2, with the training code of section 2M.
2. C77 and the rest of C5: source checks of the tied-embedding handling in llama.cpp, S53's teacher scores, BinaryLLM and BitDistill.
3. C56, C7, C6: token counts in S20, ThakiCloud's scripts, PrismML's forks.
4. C62, C51, C52, C57: the located papers and code not yet read in full.
5. C26, C27, C34, C42, C47: older theory reads, patent equation images, prior art.

Tabled by the project owner until the research on problems, challenges and unknowns has gone as far as it can here: the repository, Mac runs and agent prompts. The items that need them stay in section 9: C10, C28, C49, C55, C58, C59, C60, C65, C67, C69, C76.

### Needed from the project owner

Nothing blocks the current research. The owner's decisions are recorded in `docs/plans/shared-rules.md`, section 9. One limit to know about: this workspace refuses to install a training library, so training here runs on hand-written numpy code on two processor cores (section 2M). Runs past a few hundred thousand tokens on a 135M model belong on the Mac.

## From section 1B

**Two scoreboards.** Neither substitutes for the other.

| Scoreboard | What advances it |
|---|---|
| Product | Every verified step of five points of retained capability |
| Science | Every mechanism that explains or repairs a measured loss and survives independent replication |

**Order of work.** Documentation comes before tests.

1. Damage table from published scores: retention per benchmark of the released 1-bit and ternary models at each size, from PrismML's own tables (S1 to S5) and model cards. It says which abilities carry the loss at our size. No run is needed.
2. Full reads, made independently by two reviewers and then compared: the three papers on what quantization breaks and how the last block is fitted (S74 to S76), the outside forensics project (C100), BitDistill, OneBit and BinaryLLM (C5), and the reproduction study (C7).
3. Ranked repair candidates: for each one the loss it targets, the published evidence, the expected points, a probability, the cost, the named gaps, and the single test that would prove it.
4. Ruler specification: the tasks, the scoring, the noise, and the smallest step the suite can resolve.
5. Proof tests, only for candidates the document ranks, each run by a low-cost agent from a written specification.

A test runs only when the document states which milestone it moves, what each outcome changes, and why reading cannot answer it.

## Erratum (Repair 25): line 14, the parent starts

The dated row for matching PrismML binary says the two published starts at the parent move from the first step. The `batch-9-findings.md` Repair 25 erratum qualifies the claim: exact parent parity under pure deterministic teacher KL yields zero loss gradient; a cage stays unchanged until an imposed constraint actually engages, and a stationary smooth map or unchanged schedule need not move a weight. These candidate schedules permit movement, not a universal first-update guarantee. Historical text and odds stand; A4.4's actual constraint-engagement, parent parity and deployed-motion checks govern, not this dated table.
