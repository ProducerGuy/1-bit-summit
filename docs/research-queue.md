# Research queue

Every piece of reading and paper work the project still owes, what each helps, and what is already done. Every part names the trial, the decision or the goal it helps.

- Trials are named as in `trials.md`: S1 to S5 are scripts and forward passes on public files; M1 to M3 are model runs and M4 is a static fingerprint task.
- Checklist rows (C numbers) and sources (S numbers) are those of `../PLAN.md`.
- Both reviewers work each part separately, up to five parts to a batch.

## 1. When research is finished

- For the next five points: the steps of the closed plan run in the order `plans/shared-rules.md` and the track plans give; this queue tracks reading and paper work only.
- For the project: every part in sections 3 and 4 is marked done.
- A part is done when both reviewers have returned, the claims that matter are checked at source, the comparison is filed under `research/`, and the registers and the plan carry what was adopted.
- A new part may be added only with its checklist row and what it helps. Section 7 accounts for every open checklist row, so nothing sits outside this document.

## 2. Done

| Batch | Part | Checklist rows | What it helped | Record |
|---|---|---|---|---|
| 1 | Tool-calling data clean of BFCL | C105 | S1, M2 | `research/batch-1-findings.md`, `research/batch-1-comparison.md` |
| 1 | ScaleQ-1.58 and CAT-Q, which led to ThinkBit | C105, C62 in part | M2, M3 | The same |
| 1 | The public record on PrismML's method | C105, C100 in part | S2, M3, M4 | The same |
| 2 | Knowledge loss | C109, C62 in part | S4, M1 records, M3 settings | `research/batch-2-findings.md`, `research/batch-2-comparison.md` |
| 2 | Optimizers for discrete weights | C109, C37 | M3 settings, ideas I13 and I14 | The same |
| 2 | BitDistill, OneBit, BinaryLLM | C109, C5, C77 | M3 settings, idea I15, the starting-model decision | The same |
| 3 | Parts A, B and C of section 3 | C114, C7, C108, C34, C51 | S2, S4, M2, M3, ideas I12 to I18 | `research/batch-3-findings.md`, `research/batch-3-comparison.md` |
| 4 | Parts D, E and F of section 3 | C115, C102, C53, C57, C31 | S4, S5, M1 records, M2 and M3 settings, the ruler, ideas I19 and I20 | `research/batch-4-findings.md`, `research/batch-4-comparison.md` |

## 3. Reading for the next five points

Eleven parts in three batches: batches 3 and 4 as planned, and batch 5's five parts, of which part O was done in batch 8 by both reviewers. All are done except one reading of part I, PrismML's llama.cpp fork kernels (C6). Two new reading rows, C119 and C122, came out of batch 5. Within a batch the order does not matter. Batches are ordered so that what a specification already written depends on comes first.

| Batch | Part | Checklist rows | What is read | What it helps | Status |
|---|---|---|---|---|---|
| 3 | A. Fingerprint sources | C7, C108 | The outside reproduction study in full with its fingerprint scripts (S19). Three sources surfaced by the second reviewer: a second fingerprint analysis, a second discussion thread on the 27B model page, the released 1.7B's config files | S2: whether the published 2.257 scale figure is a storage convention read as a scale, and the breakdowns already computed by others. S4's coordinate check. M4. Idea I8 | Done. `research/batch-3-findings.md`, `research/batch-3-comparison.md` |
| 3 | B. Reasoning recovery from self-generated text | C34 | "Right On Q" (S29) and DiscQuant (S28), with code. The third paper of the row (S30) was read in batch 2 | M2 and M3: what training text returns mathematics and code. Idea I14. DiscQuant: M4 and our own conversion | Done. `research/batch-3-findings.md`, `research/batch-3-comparison.md` |
| 3 | C. Faster sign training | C51 | WinQ (S46) with code: whether its reset and noise steps apply at 1 bit with group scales | M3: its optimizer settings and the form of the budget on sign changes (idea I13) | Done. `research/batch-3-findings.md`, `research/batch-3-comparison.md` |
| 4 | D. The decisions paper | C102 | The last 78 thousand characters of S75. S74 and S76 are read in whole | M1: the failure split. S4: how its outcomes are read. Idea I7 | Done. `research/batch-4-findings.md`, `research/batch-4-comparison.md` |
| 4 | E. Published low-bit training recipes | C53, C57 | ParetoQ (S47) to the end with its result tables and code; QuEST with code | M3: schedule, estimator and token budget. M2: the token ladder | Done. `research/batch-4-findings.md`, `research/batch-4-comparison.md` |
| 4 | F. Scale-only precedent and exact symmetries | C31 | EfficientQAT (S21), whose second stage trains scales alone; FPTQuant (S22); exact gauges (S23); STBLLM (S24); with code | M2: the nearest published precedent for training scales alone. S3 and idea I1: which reorderings and rescalings are exact. M3 | Done. `research/batch-4-findings.md`, `research/batch-4-comparison.md` |
| 5 | G. Leftovers of batches 1 and 2 | C62, C112 | ScaleQ-1.58 and CAT-Q in full with code; YAQA; LR-QAT; the body of the JointQ paper; the PRISM article on recall under quantization | M2 and M3: training text and reconstruction settings. Idea I2. S4 and idea I16 | Done by both reviewers. `research/batch-5-findings.md`, `research/batch-5-comparison.md`. The PRISM article in full: `research/batch-5-prism-comparison.md` |
| 5 | N. A reference pair for the fingerprint | C116 | A public full-precision parent and its 1-bit child trained by a known recipe, not behind an access form: mirrors of ParetoQ's files, or another released pair | S5 and idea I20: how PrismML's fingerprint is read, and the total for the budget on sign changes | Done. `research/batch-4-pair-search-comparison.md` |
| 5 | O. Precision Numerics' releases in full | C118 | Both Boole model cards, its blog posts, the runtime repository, its llama.cpp fork, the 32B preview: any statement of method, data or budget | M1's third model, S5, the starting-model decision | Done in batch 8 by both reviewers: `research/batch-8-findings.md`, `research/batch-8-comparison.md`. No method is stated anywhere in them |
| 5 | H. The outside forensics project in full | C100, C56 | Whitepaper, forensic archive, failure register, experiments, the three gate reports, the paper draft, the scripts behind its Qwen3-1.7B ladder, its newer discussion thread; token count, batch size and step count of each 1.7B run | M3: the learning-rate schedule, where it conflicts with "Linger and Lose" (C111). M4. S2 | Done. `research/batch-5-findings.md`, `research/batch-5-comparison.md` |
| 5 | I. Facts the runs stand on | C3, C4, C6, C8 | The Qwen3-1.7B model card; PrismML's MLX fork and 1-bit kernels; which upstream MLX and mlx-lm versions load the 1-bit files; the evaluation harness on Apple Silicon | M1: the ruler's harness and settings. S2 and S4: reading and loading the released files | Done for C3, C4 and C8 and for C6's first-run stock runtime scope: `research/batch-5-findings.md`, `research/batch-5-comparison.md`. Open: PrismML's llama.cpp fork, read in part with its kernels not opened (C6) |

## 3A. Batches 8 to 15, in the order agreed on 25 and 27 November and 6 and 8 December 2026

Each batch has three parts and is worked by both reviewers independently. Each part names the open problem, challenge or unknown it serves (`../PLAN.md`, section 1A).

| Batch | Part | Checklist rows | What is read or worked | Serves | Status |
|---|---|---|---|---|---|
| 8 | A. A second 1-bit model of the same parent | C118 | Everything Precision Numerics has published on its Boole models: model pages and files, posts, code, forks | U4, P3; the first benchmark run and the choice of starting model | Done by both reviewers and compared (`research/batch-8-comparison.md`). Brief: `research/batch-8-prompt.md` |
| 8 | B. The outside study of PrismML's 1.7B files | C119 | The whole repository with code: research log, replication plan, the low-bit training reports on a small Qwen, any 1.7B run | U4, P3; the fingerprint run and the sign-and-scale run | Done by both reviewers and compared. Left over: the trainer of the independent 1.7B run (C133) |
| 8 | C. What may be missing under 2 bits | C122 | The public survey of methods under 2 bits; an independent audit of the Bonsai 2.5 report; the two post-training methods behind its comparison files; the packed low-bit types in upstream runtimes | P3, U2 | Done by both reviewers and compared. Left for a later read: RaBiT with code (C132), LBLLM at source, the later appendices of PV-Tuning |
| 9 | A. Constraint and relaxation methods, and two paper checks | C125 | BinaryRelax, ProxQuant and ASkewSGD in full; for each method of ours, whether its first step moves the model and whether its end point fits the format; PV-Tuning and the quantized-endpoint paper added | P3 | Done by both reviewers and compared: `research/batch-9-findings.md`, `research/batch-9-comparison.md`. The batch follow-up is recorded in C136, including its explicit primary-file and figure limitations; C41 stays open for notebook verification |
| 9 | B. Factorization and rotation papers not finished | C125 | LittleBit-2, the TWLA method, the structured Kashin paper, PBBQ, the rest of AF1, the factorization notebooks, with code; RaBiT and NanoQuant with code, carried over from batch 8 (C132) | P3, U2, U4 | Done by both reviewers and compared: `research/batch-9-findings.md`, `research/batch-9-comparison.md`. The batch follow-up is recorded in C136, including its explicit primary-file and figure limitations; C41 stays open for notebook verification |
| 9 | C. What two-level weights can store | C125, C124 | The capacity papers and their appendices; the theory behind the 99% goal; the design of the capacity measurement | U2, CH3 | Done by both reviewers and compared: `research/batch-9-findings.md`, `research/batch-9-comparison.md`. The batch follow-up is recorded in C136, including its explicit primary-file and figure limitations; C41 stays open for notebook verification |
| 10 | A. LFM3 in depth | new | Everything public on LFM3, which has no technical report; Liquid AI's 4-bit-adapted weights as a control | U6 | Done by both reviewers and compared: `research/batch-10-findings.md`, `research/batch-10-comparison.md`. The second review did not meet the reading standard; the first review read its open sources, except those in section 10 of the comparison |
| 10 | B. The transfer rule in writing | new | What "nothing changes but shapes" means; the format's exceptions; the equivalence test; ideas I24 to I29 and I34 worked through | U6, CH5 | Done by both reviewers and compared: `research/batch-10-findings.md`, `research/batch-10-comparison.md`. The second review did not meet the reading standard; the first review read its open sources, except those in section 10 of the comparison |
| 10 | C. Sources read in part in batches 6 and 7 | new | Every source either reviewer read in part, figures included | P3, U6 | Done by both reviewers and compared: `research/batch-10-findings.md`, `research/batch-10-comparison.md`. The second review did not meet the reading standard; the first review read its open sources, except those in section 10 of the comparison |
| 11 | A. Figures in the sources the plan rests on | C153 | Every figure carrying a measured result in the sources the plan cites most, read off its axes; every plan statement that rests on a figure or on a description of one, checked | U2, U4, P3 | Returned by both and compared (`research/batch-11-comparison.md`) |
| 11 | B. What development reads | C153, C142, C149 | Published tests of cheap measures against downstream benchmarks; the project's own measurements and S177 tested; the development measure, its text and its validation; the contents and use of the unread set | U3, CH3 | Returned by both and compared (`research/batch-11-comparison.md`) |
| 11 | C. Sources known and not yet read | C153 | Pipette's result rows; the WO publication; ARB-LLM's supplement; the Nemotron Bolt appendix; Quamba2's code; llama.cpp and CEWT leftovers; LFM tokenizer files and headers; the LFM2-1.2B quantized listing; Liquid AI's documentation; Precision Numerics' announced models | U4, U6 | Returned by both and compared (`research/batch-11-comparison.md`) |
| 12 | A. What is new since mid-November 2026 | C157 | Everything published from 15 November 2026 on 1-bit, ternary and sub-2-bit language models, small-model quantization-aware training and distillation, low-bit releases, runtime support and quantized-model evaluation; earlier work missing from the source list; new versions of cited papers | U2, U4, U6, P3 | Done by both reviewers and compared: `research/batch-12-findings.md`, `research/batch-12-second-reviewer.md`, `research/batch-12-comparison.md` |
| 12 | B. Shortcuts | C157, C134 | Published thinking-off scores of 1-bit and ternary Qwen3-1.7B builds on the ten benchmarks; released 1-bit training code, data and teacher outputs, section 6 rechecked; distillation datasets from small Qwen and LFM models; multi-benchmark evaluation tools; unread tests of cheap measures against benchmarks | U3, U4, P3 | Done by both reviewers and compared: `research/batch-12-findings.md`, `research/batch-12-second-reviewer.md`, `research/batch-12-comparison.md` |
| 12 | C. The reading backlog | C157 | The figures not yet seen (S7, S9, S14, S15, S17, S22, S23, S24, S33, S34, S36, S44, S47, S52, S55, S61, S71, S74, S75, S135, S136, S137, S155, S169); ARB-LLM's supplement figures; llama.cpp's quantizer and converters; Quamba2's code; the LFM2 and LFM3 reports' figures; S191 and S51 in full; the Comprehensive Evaluation study; the Nemotron Bolt appendix; LFM3's tokenizer and the model file headers | U3, U6, P3 | Done by both reviewers and compared: `research/batch-12-findings.md`, `research/batch-12-second-reviewer.md`, `research/batch-12-comparison.md` |
| 13 | A. Code | C159, C37, C112 | SD-SA's language-model code whole; Quamba2's code with its pinned submodules; llama.cpp's quantizer, converters and Q1_0 code, and PrismML's fork; every item of section 6 checked for release | M3 settings, idea I13, S2, the format and graph contract (C139); U3, U6, P3 | Returned 8 December 2026 (`research/batch-13-comparison.md`) |
| 13 | B. Files and part-read sources | C159, C9, C140, C155, C156, C158 | Safetensors headers of the three models; LFM3's tokenizer.json; the rollout dataset checked against the ten benchmarks' items with its licence chain; Pipette's LFM2.5-1.2B rows; the LFM2 and LFM3 reports, FPTQuant, ARB-LLM's supplement, S191, the Bolt E4B companion, S34's proofs, and the figures not yet seen | S1, S2, the ruler's fixtures, the training-text rule; U2, U6, P3 | Returned 8 December 2026 (`research/batch-13-comparison.md`) |
| 13 | C. A cheap measure for choosing recipes | C159, C154 | Every further test of whether a cheap measure ranks heavily compressed models as generative benchmarks do; new work from 1 December 2026 | U3, P3, the development measure | Returned 8 December 2026 (`research/batch-13-comparison.md`) |
| 14 | A. The files the tests stand on | C160, C9, C140, C156, C158 | Qwen3-1.7B's stored head compared byte for byte with its embedding; the safetensors headers of Qwen3-1.7B, LFM2-1.2B and LFM3-1.7B; LFM3's tokenizer.json and the pre-tokenizer llama.cpp assigns it; the rollout dataset's prompts checked against the ten benchmarks with its licence chain; Pipette's LFM2.5-1.2B rows | S1, S2, the ruler's parent, the training-text rule; U6, P3 | Returned 8 December 2026 (`research/batch-14-comparison.md`) |
| 14 | B. Choosing between close candidates | C160, C154 | Every public data set with per-file cheap-measure values beside generative scores; each measure compared on close pairs only, with agreement, regret and intervals; what any cheap measure can guarantee; the reserved question set's size | U3, the development measure | Returned 8 December 2026 (`research/batch-14-comparison.md`) |
| 14 | C. Part-read sources, code and new work | C160, C155, C37, I13, I14 | The LFM3 and LFM2 reports' figures, FPTQuant, ARB-LLM's supplement, S191's appendix and code, the Bolt E4B companion, S34's proofs and code; Quamba2, QAOPD and QDA code whole; section 6 rechecked; new work since 1 December 2026 | U3, U6, P3; M3 settings | Returned 8 December 2026 (`research/batch-14-comparison.md`) |
| 15 | A. What a complete map takes | C162, C161 | Every method that decomposes a model's computation into interpretable parts, with code; coverage, unexplained remainder and how it is measured; tools existing for Qwen3-1.7B; whether a zero remainder is reachable; a design for the complete map | The full map; U2, U3, P3 | Returned 8 December 2026 (`research/batch-15-comparison.md`) |
| 15 | B. Map-guided conversion | C162, C161, C154 | Studies tracking features and circuits through quantization, pruning, distillation and fine-tuning; methods that use interpretability to guide compression; comparing maps across a model and its 1-bit version | The full map, M3 settings; U2, U3, P3 | Returned 8 December 2026 (`research/batch-15-comparison.md`) |
| 15 | C. Mapping the LFM hybrids, and new work | C162, C161 | Interpretability of convolutional, state-space and hybrid models; whether a map transfers across architectures; new work since 8 December 2026 | The full map on LFM2 and LFM3; U6, P3 | Returned 8 December 2026 (`research/batch-15-comparison.md`) |
| Plan review | The two-track execution plans, reviewed and countered | C165 | `plans/shared-rules.md`, `plans/conversion-track.md`, `plans/map-track.md`, against the plan, the registers and the rulings | Every step of both tracks; the owner's decisions D1 to D13 | Returned and compared 10 December 2026 (`research/plan-review-comparison.md`, `research/plan-contest-comparison.md`). Done: one governing plan with its execution graph (`research/consensus-1.md`, `research/consensus-2.md`); decisions D1 to D13 ruled by both reviewers on the owner's delegation |

Not in a batch: C111 is to be settled on paper inside the A3 specifications (`plans/conversion-track.md`, phase A3 and A3.2); S4's result adds a later arm and gates nothing; the model file headers are a run (C9).

## 4. Open, for later goals

These do not change which trial runs first. They stay open until their goal is taken up.

| Batch | Part | Checklist rows | What is read | What it helps | Status |
|---|---|---|---|---|---|
| 6 | J. Mirror-descent theory | C26, C27, C43 | S14, S17, S18 and the matrix mirror-descent paper; S15, S16 and the noise-shaping follow-ups; S38 and its results at 1 bit | Our own conversion formula. Idea I5 (the Caltech potential at 1 bit). The implementation row C42 follows it | Done by both reviewers. `research/batch-6-findings.md`, `research/batch-6-second-reviewer.md`, `research/batch-6-comparison.md` |
| 6 | K. Compensation and factorization | C38, C41 | Noda's cross-layer compensation (S35); double binary factorization (S36) with code | Our own conversion formula. M4 | Done by both reviewers for S35 (C38) and for S36's paper and fine-tuning script: `research/batch-6-findings.md`, `research/batch-6-second-reviewer.md`, `research/batch-6-comparison.md`. Open: S36's full primary implementation reading, not independently established despite the later batch 9 report (C41) |
| 6 | L. Structure of the damage, and prior art for one hypothesis | C52, C47, C46 | S44 and S45; clipping schedules, box-constrained and proximal quantization training, arXiv 2609.32659; any measurement of bits stored per parameter in binary or ternary transformers | The science scoreboard. Hypothesis H20. How S4's results are read | Done by both reviewers. `research/batch-6-findings.md`, `research/batch-6-second-reviewer.md`, `research/batch-6-comparison.md` |
| 7 | M. LFM2 | C11, C18 | Any published low-bit LFM2 work; the checkpoint chosen and pinned, its license | The LFM2 goal. The scripts C9 and C63 follow it | Done by both reviewers for the published low-bit work and the licence: `research/batch-7-findings.md`, `research/batch-7-second-reviewer.md`, `research/batch-7-comparison.md`. Three items: the target and its licence; low-bit LFM2 and models built like it; carrying a recipe from Qwen to LFM2. Brief: `research/batch-7-prompt.md`. Open: the pin (C18); the two records pin different LFM2 revisions, and the pins are fixed at staging (the targets by `plans/shared-rules.md`, section 4, and `plans/conversion-track.md`, A5, item 2; LFM2-350M by `plans/inventory.md`, ENG_PIN) |

## 5. Paper work that is not reading

| Item | Checklist row | Depends on | What it helps | Status |
|---|---|---|---|---|
| Settle the learning-rate schedule, the form of the budget on sign changes, the handling of the tied matrix's two roles, whether the scale is its own parameter or the mean magnitude of the latents, and the backward rule | C111 | Parts C, E and H (S4 adds a later arm; it is not a prerequisite) | A3 specifications (phase A3 and A3.2) | Open |
| Specifications of the plan steps that replaced M2, M3 and M4: A3.1, A3.2, A3.3, A4.4 and the registered fingerprint task (`trials.md`, authority table) | C107 | PLAN_CLOSED (D2); no ruler or S4 result is a prerequisite | The runs themselves | Not started, by the project owner's ruling |
| Identify the assets the adversarial audit found missing: the immutable revision of the LFM2.5 QAD FP32 source file whose path and expected hash batch 7 recorded, the staged headers of LFM3-1.7B-Base (its card was read in batch 10), each family's T6 comparator registry built from the recorded discovery leads, the QDA loop and cut-off check's code and version, and any public fingerprint code S2 and S5 would reuse | C165 | Web search and the owner's staging | Ideas I27, I39 and I40; T6 for both LFM families; A1.4; S2 and S5 | Open. Candidates are recorded in `plans/inventory.md`, sections 3 and 8 |

## 6. Watched, not readable yet

Code announced and not released. Each is checked again when its part comes up. All rechecked 8 December 2026; QAOPD and QDA were found released and left this list. Rechecked again in batch 14: none of the five released.

| What | Would help |
|---|---|
| ThinkBit's training code | M2, M3 |
| The PRISM article's code, probes and per-item results. The address the article gives returns not found | S4's probe of recall, copying and composition |
| CAT-Q's training code | M3 |
| BitDistill's and BinaryLLM's training code | M3 |

## 7. Every open checklist row, accounted for

`../PLAN.md` has 68 rows marked open.

| Kind | Rows | Where they are tracked |
|---|---|---|
| Reading and paper work, 19 rows | C6, C18, C41, C111, C134, C139, C140, C141, C142, C143, C144, C149, C150, C154, C155, C156, C158, C161, C165 | Sections 3, 4 and 5 of this document; C6 remains open for the PrismML fork kernels and C41 for the two compression notebooks; C155, C156 and C158 stay open for the model host's files and Pipette's rows; the full map (C161) was researched in batch 15 and its runs are C163 and C164; the execution plans (C165) stay open until PLAN_CLOSED; the current joint position and every open defect are in `plans/closure-ledger.md` and the latest consensus record it names |
| Scripts and runs, 34 rows | C9, C10, C28, C29, C32, C33, C42, C49, C50, C55, C58, C59, C60, C63, C64, C65, C67, C69, C75, C76, C79, C89, C90, C92, C93, C95, C96, C97, C98, C99, C110, C124, C163, C164 | `trials.md` for those with a trial (C76, C90 and C92 are S2; C67 and C50 are S3 in part; C110 is S4); the plan for the rest |
| Registers, kept current | C106, C107, C113 | `ideas.md`; `trials.md` and `specs/`; this document |
| Milestones, 12 rows | C12 to C17, C19 to C24 | The plan's ladder |
