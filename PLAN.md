# 1 Bit Summit: research plan

Status date: 2026-11-23

## 1. Purpose

Find a repeatable formula that moves a pretrained language model into 1-bit weights (and ternary as a second operating point) while keeping near the precision of the original, on any device class. The formula is proven first on a model where a published answer exists, then on a Liquid AI LFM2 model, where no published answer exists.

A result counts only if a different person or agent, holding nothing but the repository, can reproduce it and reach the same verdict.

## 1A. Status board

This section is the single place where odds, open problems, the work queue and what is needed from the project owner are tracked. It is updated in the same edit as any result that changes it. Checklist items (C numbers) are in section 9 and decisions in section 10.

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

### Problems, challenges and unknowns

| Id | Item | State | Tracked by |
|---|---|---|---|
| P1 | No result on Qwen or LFM2 weights | Open. Real-weights results exist on RoBERTa-base (section 2J). A real pretrained causal decoder of Qwen's architecture family, SmolLM2-135M, is now in this workspace (C81) | C28, C58, C59, C67, C69, C76 |
| P2 | Toy evidence is mostly single linear rows | Reduced: real rows and a nonlinear network now tested | C75 |
| P3 | No recipe of ours leads | Open. On a real decoder the compensating start followed by straight-through training leads plain straight-through training at every token count tested (section 2M). Not yet compared with rotation inside the loop Batch 8: no public method under 2 bits read so far gives a 1-bit model at this size with reasoning scores without training. The best training-free 1-bit result with a basis change keeps 68% of GSM8K at 32B (S155) Batch 9, on paper (`docs/research/batch-9-findings.md`, section 2): straight-through training from a released model moves only scales for hundreds to thousands of steps unless the latent magnitudes are chosen; the cage ends exactly in the format only with a fixed-norm closing and needs a trained radius; a sign budget is straight-through training with a cap on crossings and never leaves the format; scale-only training is the exact first stage; no proof read covers any of them as used here. | Rule 10, C79 |
| P4 | Target includes the tied embedding, 18% of the model | Solved on the real decoder to within about one point of accuracy (section 2L). Without training: tied matrix fitted for its output role first, body converted from it, final gain refitted, 14.4% accuracy and KL 2.54 against 16.2% and 2.76 with the embedding in full precision; rounding gave 4.5%. With training of every matrix, the tied one in both roles, the all-binary model reaches 20.8% at 230 thousand tokens against 22.0% for the model whose embedding is untouched. The lookup role costs nothing. Still to do: a model with Qwen's vocabulary size | C58, C77, C96 |
| CH1 | Compute: published binary budgets are 13 to 30 billion processed tokens | Closed as a limit, by the owner's ruling of 24 November 2026: time and compute are not limits on this project. Published binary budgets of 13 to 30 billion processed tokens stay as a planning fact. Teacher-cache design fixed: sampled token ids, with full distributions on a small verification set (rule 12) | C10, C56, C64 |
| CH2 | Size of the race | Reduced: staged, with a reference reproduction first | Rules 10, 11 |
| CH3 | Proof for 99% | Rule fixed (rule 7): seed spread and question noise are separate, and the seed count comes from the seed spread. One input, the seed spread of a real trained conversion, can only be measured on real runs | C55, rule 7 |
| CH4 | Rotation against free column factors | Closed: ordered construction, tested on real rows | C70 |
| CH5 | Attributing a failed LFM2 transfer | Designed on paper, open until run. Batch 7: seven arms that put a shortfall down to the convolution blocks, the embedding, post-training, the design generation, the data or the tuning, and an equivalence test with a five-point margin (`docs/research/batch-7-findings.md`, section 4G; `docs/research/batch-7-comparison.md`, section 4C) Batch 10 (first review): five arms, each with its price in what may then be claimed (`docs/research/batch-10-findings.md`, section 3E). Quamba2 measures a 4-bit embedding costing 4 points at 130M and 370M and nothing at 2.7B, which adds weight to the tied-matrix arm Second review adds an arm with kernels and gains both relaxed, to test whether the single arms add up; an arm for LFM3's head-gate matrices alone; a control for each arm that relaxes as many weights chosen at random; and the caution that arms after the fact do not prove a single cause Rulings, round 2: the failed frozen transfer stays the primary record. Before capacity is blamed, the format, the code, the optimization and the ruler are checked. Twelve arms are listed in advance (`docs/research/rulings-2-second-reviewer.md`, section 10B), kernels and gains as a two-by-two, each with a random relaxation of as many weights as control. Retraining with a tensor relaxed and restoring it inside a trained model are different experiments. The arm with separate short scales for LFM2's query and key gains tests training only: it holds the same functions as the pooled group. | H4, C63 |
| CH6 | Pending Caltech patent | Open. A legal question | Section 2H |
| U1 | Real column spread and spectral decay | Answered on two real models (sections 2J, 2M): spectral slope near -1, body column spread 0.07 to 0.24, free column factors worth 0.2% to 2.9% of weight error. Qwen and LFM2 themselves remain | C28, C67 |
| U2 | Binary past 89% | Open. First curve on a real decoder (section 2M): 48% retention with no training, 65% after 230 thousand tokens, still rising; plain rounding reaches 33% at 77 thousand. The latent state trained from is a factor of its own: 0.06% of signs, all on weights the teacher holds near zero, carry most of the early gain, and they cannot be chosen in one pass. Published binary budgets are four orders of magnitude more tokens per weight Batch 8: a claim of 1.03 bits near the 16-bit model (S156) leaves about 4 bits per weight of group index out of its count and is not a 1-bit result A second released 1-bit model of this parent equals or passes PrismML's ternary model on HumanEval+, MBPP+ and MATH-500 by its maker's run (`docs/research/batch-8-findings.md`, section 2E) Batch 9 (`docs/research/batch-9-findings.md`, section 4): trained to saturation, 1 bit kept 86% of easy tasks at 8B with the embedding in full precision; from scratch, two levels are behind three at a billion weights and the authors place the meeting point above 10B (S169); a theorem that pure two-value networks are not universal does not cover full-precision group scales (S170); sign solutions of one neuron are isolated and training finds rare connected ones (S171). After the batch 9 comparison: from scratch, two levels keep 90%, 88% and 86% of a 16-bit twin's easy-task average at 99M, 560M and 1.1B and sit at chance on MMLU at every size (S169, task tables); 16-bit transformers hold 0.5 to 1 bits per weight of random strings shown by a Zipf law (S176). | Staged race |
| U3 | Whether KL ranks recipes as benchmarks do | Open against benchmarks. Measured against next-token accuracy on held-out text: top-token agreement ranks as that accuracy does in every set tested (0.97 to 1.00); KL fails in one trained family (0.65) and on one close pair (sections 2K, 2L, 2M). Those sets are points along training paths on a 135M decoder, not independent recipes; agreement bounds the gap in token accuracy by construction, and near the parent no published measure ranks (S191). Batch 11: both reviewers' development contracts are in row C154. No candidate is cut on KL alone (rule 5). Benchmarks themselves remain Batch 12: across 44 pairs of 36 checkpoints of four reasoning models, KL from the parent on reference traces orders 82% of pairs as full evaluation does and layer error 73% (S206); at 4 bits on Qwen3-1.7B KL ranks five methods as ten-task accuracy does (S200); accuracy holds while KL stays under 0.01 and the relation turns task-dependent at heavy compression (S199); per-layer perplexity and math sensitivity are uncorrelated at 7B to 8B (S201). LFQ's worked example (S74) compares cross-entropy across two different parent distributions; KL ranks its top-token-flipping case closer (0.081 against 0.226), so neither KL nor cross-entropy guarantees the top token (`docs/research/batch-12-comparison.md`, section 6A). None of it ranks 1-bit recipes on generative benchmarks. Batch 12 recovery: S191's 69 printed rows reproduce its six rank correlations within rounding; inside its near-lossless zone the lowest-KL file gives up 0.7 composite points (Qwen) and 1.5 (Devstral) against the best file. S51's NeurIPS appendix: on Llama2-70B, 16% of MMLU questions change answer under at least one of six schemes, and the questions that flip have small top-token margins (`docs/research/batch-12-recovery-comparison.md`). | Rule 5 |
| U4 | How PrismML gets there | PrismML states no method anywhere: five whitepapers here, and an outside sweep of its documents and repositories in September 2026 found the same (S73). The mechanism family is public: the Caltech application and its theory papers (section 2B). Public forensics separate two generations. First-generation weights, which include the 1-bit 1.7B model, have no rotation, about 28% of signs changed and group scales about 2.26 times naive, a fingerprint the reproduction study reads as error-compensated rounding without retraining (S19). Second-generation ternary weights are rotated with scales near naive, and their last 8% of codes are trained (S73). Mirror-descent maps were run about fifteen times on Qwen3-1.7B by that project and all failed. What stays open is a level, not a mechanism: ordinary training in the rotated basis reaches 64% by perplexity ratio on WikiText in public hands at 1.7B, against 85% to 88% benchmark retention in PrismML's tables, on different rulers Batches 3 and 5 exhausted the public record; what remains is the fingerprint run S2 and reading rows C118 and C119 A sixth whitepaper (Bonsai 2.5 27B, November 2026) states no method; it shows that retraining on an unchanged format raised agentic coding from 63% to 90% of the 16-bit score Batch 8: Boole states no method either; its scales are trained parameters where PrismML's follow one rule. In PrismML's 1-bit file the body signs equal the parent's on 70.0% to 76.1% of weights by matrix kind (71.62% overall, the same figure as S19 by an independent audit), and on only 55% to 58% of the weights its ternary sibling set to zero: the small weights were re-chosen and the large ones kept. A random displacement large enough to explain the sign changes raises magnitudes by 14% to 29%, against stored scales 2.0 and 2.26 times the parent's, so most of the scale growth is along existing signs (`docs/research/batch-8-findings.md`, sections 3E and 3F). The released files hold 151,669 vocabulary rows, confirmed in code that loads them Batch 8 comparison: Boole's author is first author of a one-shot binary factorization method and a co-author of a binary training method with released code (S161, S162); the latter trains signs from a shared full-precision weight with learned scales, a hidden-state term and the Muon optimizer, at 2 and 3 bits. Two independent public runs of ordinary straight-through training (a 0.8B and a 1.7B model) changed 0.03% to 0.04% of signs outright where PrismML's ternary 1.7B changed 2.9% and its 1-bit body 28%. Whether PrismML's tied matrix was frozen or returned to its start cannot be told from files Batch 9: Boole's stored scales can be negative and are used through an absolute value, so they are free trained numbers and not group means; RaBiT's and NanoQuant's code match Boole's storage in nothing else (`docs/research/batch-9-findings.md`, section 3C). After the batch 9 comparison: the published RaBiT paper trains Boole's own parent, Qwen3-1.7B, at 2 bits and keeps 60.38 of 64.21 on easy tasks, with no settings given for Qwen3. That Boole's signed scales mean free trained scales is held as evidence, not proof (`docs/research/batch-9-comparison.md`, sections 4G and 6). | C7, C90, C100 |
| U5 | Whether errors across layers cancel or compound | Closed. They compound to collapse under independent conversion and cancel only where parts are fitted to each other: two real models here including trained students (section 2M), an outside reviewer's small decoders, the open ternary pipeline on Qwen3.5-9B (section 2I), and a published study on Qwen3-0.6B, 1.7B and 4B in which the combined effect of quantization moves is 26 to 42 times what their separate effects predict (S71). C49 stays as a harness check on Qwen, not as an open question | C49 |
| U6 | Whether a Qwen recipe carries to LFM2 | Open. Proxy: the same procedure works unchanged on two architectures, and the damage sits in feed-forward matrices with gated products, the kind LFM2 is mostly made of (section 2M). LFM2 weights are not reachable from this workspace Batch 7: an equal-size target exists (LFM3-1.7B against Qwen3-1.7B); blocks of this shape convert at 85% to 87% in three published models; one published 1-bit recipe spreads 17 points between families; LFM2-1.2B sits at chance on two of the ten benchmarks. Odds 33%. Reading cannot settle it further; a run does Batch 10 (first review): a transfer rule in three lists, a tensor table for LFM2 and LFM3 with the bits each choice costs, a chance-corrected test and five attribution arms are written (`docs/research/batch-10-findings.md`, section 3). The nearest published trainer changed settings between families (RaBiT); no source read applies one trained recipe unchanged to two families. LFM2's block is Qwen3's block plus the convolution operator; LFM3 adds normalizations after sublayers, head gates and a 7-tap kernel. Odds by the first reviewer: LFM2-1.2B 30%, LFM3-1.7B 30% Batch 10, second review compared (`docs/research/batch-10-comparison.md`): the two reviews agree on the graph, the counts and the algebra. Taken from the second: a floor on the Qwen result below which a transfer means nothing, the exposure unit and the top-k cut as settings to fix on Qwen, and a direct measurement that LFM3 rounded to 1 bit with no training collapses (S189). Odds by the second reviewer: LFM2-1.2B 38%, LFM3-1.7B 30% Rulings, round 2: how the question will be answered is settled on paper. A transfer is stated at the level Qwen reached; the first claim needs Qwen at 70% or above and the target at 65% or above (proposed, for the owner's word); a recipe that starts from a released 1-bit file is a recovery recipe and does not carry to a family with no such file (`docs/research/rulings-2-comparison.md`, section 9). | C63 |

### Closure plan

What counts as done in this workspace for each item, before any work on Qwen itself. Sixteen items: two are closed, nine are worked through here on real models, two get a proxy answer here, three cannot be answered here.

| Id | Done here when | Today |
|---|---|---|
| CH4 | Closed | Closed |
| U1 | Spectra and column spread measured on a real causal decoder as well as RoBERTa | Done (section 2M) |
| U5 | Conversion ladder and block swap run on a real causal decoder, scored on next-token prediction | Closed |
| P4 | Cost of converting the tied embedding measured on a real causal decoder, and the rotated tied form tested against it; a training-free tied form that beats rounding with a binary body, or a measured statement that only training closes it | Done: output-role-first order with common-mode shift and gain refit, 14.4% against 4.5% rounded and 16.2% with the embedding untouched; trained curve measured (section 2L) |
| U3 | Cheap measures checked against next-token accuracy across at least six conversions of a real decoder | Done: nine conversions, one close pair, 20 trained checkpoints (sections 2K, 2L, 2M). Rule 5 changed accordingly |
| P2 | Every toy claim the plan still relies on has been re-run on real weights or removed | Partly |
| CH3 | Paired disagreement measured between converted models and teacher, and the evidence rule for 99% fixed from it | Rule fixed (rule 7). Disagreement measured on broken models (0.20 to 0.25); seed spread needs trained students |
| P3 | Conversions and short training runs ranked on a real decoder, with one named starting recipe and one named fallback | Starting recipe named: compensating start, then straight-through training. Fallback: plain straight-through training. Rotation inside the loop and more seeds still to run (C89) |
| U2 | Retention against training tokens measured on a real decoder from the best start and from plain rounding | Done to 230 thousand tokens (section 2M). One seed, one learning rate per start |
| CH1 | Teacher-cache design fixed and tested; tokens needed per point of retention measured on a real decoder | Design fixed (rule 12), tested on an outside reviewer's small decoders and in the published study (S61). Tokens per point of retention to run |
| CH2 | Candidates that lose on the real decoder are cut, leaving a short list | Short list for the first stage: plain straight-through training as control, rotation inside the training loop, the student-input compensating start followed by straight-through training. The vertex penalty enters only as a start for the same training. The shrinking cage is last in line. The frozen-hidden-state tied-embedding fit is cut (section 2L) |
| CH5, U6 | Proxy: the identical procedure run unchanged on RoBERTa and SmolLM2, two different architectures. The real answer needs LFM2 weights | Proxy done: same ladder and same sign-flip counts on both (section 2K); damage located by kind and compared with LFM2's composition (section 2M) |
| P1 | Not answerable here: needs Qwen and LFM2 weights | Narrowed by two real models |
| U4 | The public record read in full (C7, C100), then the fingerprints nobody has computed taken from the released weights by script | Reading open; sign audit defined |
| CH6 | Not answerable here: legal review | Recorded |

The research phase in this workspace is finished when the ten worked-through items and the proxy pair show "done" in this table and the open reads in section 9 are complete. What then remains is exactly P1, U4, CH6 and the LFM2 answer.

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

Nothing blocks the current research. The six decisions in section 10 wait until the tabled work resumes. One limit to know about: this workspace refuses to install a training library, so training here runs on hand-written numpy code on two processor cores (section 2M). Runs past a few hundred thousand tokens on a 135M model belong on the Mac.

## 1B. Milestones and order of work

**Milestones.** Progress on the product is counted in steps of five percentage points of measured benchmark retention at fixed 1-bit precision, on one model and one evaluation suite. The north star is 99%.

| Step | Status |
|---|---|
| 70.2%, PrismML's published 1-bit 1.7B on its own ten-benchmark suite | Outside reference, not our measurement |
| Our own baseline on our suite | Not yet measured |
| 75%, 80%, 85%, 90%, 95% | Targets |
| 99% | North star |

Each step records four things: what improved (which previously failed tasks now pass), why (which change to the conversion caused it), what it cost (training tokens, compute, inference overhead, stored bits), and what newly broke. A higher average does not hide a regression. For each step the recipe, weights, evaluation results and failed alternatives are kept.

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

## 2. What is established

Every row below was read at the source. Numbers are copied from the source, not recalled.

### 2A. The target format

| Fact | Source |
|---|---|
| Binary weight: `w = s_g * (2b - 1)`, `b` in {0,1}, one FP16 scale `s_g` per group of 128 weights, 1.125 bits per weight | S1 section 4.1 |
| Ternary weight: `w = s_g * t`, `t` in {-1,0,+1}, same group scale, about 1.71 bits per weight | S2 section 2.1 |
| Applied to embeddings, attention projections, MLP projections and LM head. Normalization parameters and scales stay in higher precision | S1 section 4.1 |
| MLX packing stores scale `2*s_g` and bias `-s_g` per group, which costs 1.25 bits per weight | S1 section 4.1 |
| Bonsai 2 rotates each layer input: `f(x) = W(Rx)`, `R = (1/sqrt(n)) * H_n * S`, `H_n` Walsh-Hadamard, `S` a fixed diagonal of plus or minus 1. Block width 512 at 2B and 4B, 4096 at 9B, 1024 at 27B | S4 section 2.4, S5 section 2 |
| Bonsai 2 27B keeps these tensors in full precision: `conv1d.weight`, `in_proj_a`, `in_proj_b`, `A_log`, `dt_bias`, all norm weights. Together 0.0976% of the language model. The earlier 27B release ternarized them | S4 section 2.2, table 2 |
| 1-bit kernels are merged in upstream llama.cpp. The repository README states the 1-bit and Hadamard changes have merged in upstream MLX | S6 |

### 2B. How PrismML gets there

| Fact | Source |
|---|---|
| The method is described as proprietary Caltech intellectual property | S1 section 3, S3 section 1 |
| It starts from an off-the-shelf pretrained model and moves it into binary or ternary form. It is not from-scratch pretraining | S3 section 2.3 |
| The models are described as "shaped to tolerate" discretization noise | S3 section 4.4 |
| None of the five whitepapers states a loss, a dataset, a token count, or a training procedure | S1 to S5, full text search |
| PrismML describes the method as architecture-agnostic and lists hybrid and non-transformer backbones as future work | S1 section 7 |
| A Caltech patent application by Hassibi, Lale and Naucler, priority date January 24, 2025, describes training-concurrent pruning and one-bit quantization by mirror descent. Lale's public profile lists PrismML and Caltech. The whitepapers do not say this is the Bonsai method | S37, S39 |
| The application's claims start from a pretrained network. Independent claim 1 recites pruning; one-bit quantization is in the description | S37 claims 1 to 20 |
| Its training loop stores the dual variable (the gradient of the potential), updates it with the loss gradient or an Adam-family variant, and recovers weights through the inverse map. A regularized form adds one auxiliary variable per training sample and a parameter that trades training loss against the potential | S37 equations 5 to 15 |
| Its potentials for one-bit weights: a q-norm with large q (10 is the worked example), and a "rigid cage", the infinity norm plus a small ridge term, whose inverse map sends the largest dual coordinates to one shared magnitude. As printed in the official publication, that inverse map has two slips against the algebra (largest for smallest count, and a missing division by the ridge constant); the corrected rule is checked in `scripts/cage_inverse_check.py`. A group that is already a scale `s` times signs is reproduced exactly by the dual start `(e*s + 1/n)` times each sign, for ridge constant `e` and group size `n`; dual values whose absolute values add to one or less map to all-zero weights | S37 equations 18 to 20, 26 to 28 |
| It adds a kurtosis loss per layer that penalizes spread in weight magnitudes, weighted by a small constant, named one way in equation 30 and another in the sentence after equation 31. The printed gradient, equation 31, is not the exact gradient of equation 29; the error shrinks as one over the layer's size (`scripts/kurtosis_grad_check.py`) | S37 equations 29 to 31 |
| It gives a joint pruning and quantization potential, `max(|w|^(1+e), b*|w|^q)` per weight, which is sparse below a threshold and large-q above it. Where the two branches meet the slope jumps, so every dual value in an interval lands on one exact magnitude, set by `b`; below that interval, with `e` small, a weight is near zero (`docs/research/batch-10-followup-comparison.md`, section 3C) | S37 equations 23 to 25 |
| Its figures 7A and 7B show one named matrix of a language model, `model.layers.9.self_attn.v_proj.weight`, about 10 million weights, trained two ways: "1 week-trained AdamW", one hump at zero, and "4 days-trained SMD", two narrow peaks at plus and minus 0.029. The text says 0.3; the drawing's axis says 0.03. Read from the page images, rounding the second matrix to a sign and one scale loses 2.2% of its weight energy against 36.6% for the first; its magnitudes spread 15% around their mean; its shared magnitude is 1.21 times the first matrix's mean magnitude. The captions describe two trainings, not one model before and after. No model name, dataset, token count, learning rate or score is given (`docs/research/batch-10-figures-comparison.md`, section 2) | S37 figures 7A and 7B, official publication |
| Its figures 6A and 6B are the 1-norm and power-10 panels of the 2019 paper's ResNet-18 experiment, labelled the other way round from the text. Its figure 10 is a drawing from a different application. It has 15 drawing sheets | S37 drawing sheets 9, 10 and 15; S14 |
| It contains no mention of ternary levels, rotations, Hadamard transforms, distillation or per-group scales | S37, full text |
| An outside forensics project on the second-generation 27B ternary model: rounding the rotated base reproduces 92% of the released codes against 33% by chance; replacing all 402 ternary tensors with that rounding raises perplexity from 18.6 to 23,606; error-feedback rounding with real Hessians moves the codes away from the released ones. It concludes that the remaining 8% of codes is trained weight movement | S73 README |
| Its ledger of about 50 ternary runs on Qwen3-1.7B, scored as student over teacher perplexity: rotation inside the training loop is essential (71% to 90% against 34% without, on its small corpus); a managed learning-rate decay is needed, without it the run peaks and diverges; distillation from the teacher is in every winning run and was never switched off; a higher learning rate, learnable scales, gating by magnitude and re-projection add nothing; every mirror-descent map it tried, one-well and two-well, rotated or not, ends between 7 and 206 times teacher perplexity | S73 recipe ledger |
| Its results depend on the text: 86% to 90% on one megabyte of Shakespeare, and on WikiText 63.6% for 1.7B at 17,000 steps and 51.9% for 0.6B, rising with model size | S73 retention report |
| Its reading of the generations: the first (1.7B, 4B, 8B) has no rotation, a zero share of 0.36 to 0.41 in the projections, and on the ternary 1.7B 12.7% of nonzero signs changed with scales 1.96 times naive; the second is rotated, with scales near naive and a uniform zero share of 0.328. It states that the mirror-descent idea entered the public discussion from a forum commenter, not from PrismML | S73 recipe ledger |
| No PrismML staff member has posted in the community thread on that work | S20 |
| The second-generation models are ternary only. The 1-bit format is described as the earlier format and not a second-generation packing. Their smallest packing stores 28 bytes per 128 weights, 1.75 bits per weight | S66 |
| The rotation the runtime applies is now in upstream llama.cpp and is exact: a stored weight is `W*D*H`, with `D` one vector of plus and minus ones per input width, shared by every matrix of that width, and `H` the normalized Sylvester Hadamard matrix in blocks of one power-of-two size. The graph multiplies the input of each such matrix by `D`, then `H`. The token embedding is stored rotated and the rotation is undone after lookup. A tied model stores one rotated table that serves both roles. The loader accepts this only for the Llama and Qwen architecture families | S67 |
| A third-party audit of the official second-generation 9B ternary file: 202 ternary matrices including embedding and output matrix, 8.95 billion weights, 32.76% zeros, and 96.65% of all groups of 128 hold exactly 42 zeros, none more. All scales are positive, median 0.0142, 1st and 99th percentiles 0.0086 and 0.0235. Not verified here on the weights | S65 |
| For Gaussian weights the ternary code with the least weight error has 45.9% zeros (relative squared error 0.190); one third zeros costs 0.207. An open conversion by error-feedback rounding lands at 45.5% zeros. PrismML's codes are therefore not the least-weight-error codes | computed here; S65 |
| First-generation ternary files do not show the fixed share: zeros are 39.9%, 37.7%, 38.3% and 29.7% at 1.7B, 4B, 8B and 27B | S68 |
| PrismML's CPU kernels quantize activations to 8 bits, so its outputs differ slightly from the same weights in full precision arithmetic: 99.2% same top token over 2,040 positions | S65 |
| The public fingerprint of the 1-bit 1.7B model (71.62% sign agreement, scale ratio 2.257 over 196 matrices) excludes embeddings and normalization tensors, skips matrices whose shapes differ, weights sign agreement by element count, and reports the scale ratio as the median over matrices of each matrix's median of group scale over the base group's mean magnitude | `scripts/bonsai_repro.py` and `results.json` in S19's repository, read here |
| The released 1-bit 1.7B file is configured with a 32,768-token context and YaRN position scaling, factor 4 over an original 8,192, where the Qwen base has none. An outside reviewer also reports 151,669 vocabulary rows against the base's 151,936, not checked here. Both have to be handled before the two checkpoints are compared tensor by tensor or by output distribution | GGUF metadata as listed publicly; outside note of November 22 |

### 2C. The answer key (Qwen3-1.7B)

PrismML released binary and ternary weights for this exact base model, and published scores for all three versions on one harness.

| Model | Size | 6-benchmark average | 10-benchmark average |
|---|---|---|---|
| Qwen3 1.7B FP16 | 3.44 GB | 66.57 | 58.24 |
| Ternary Bonsai 1.7B | 0.37 GB | 58.47 | 49.58 |
| 1-bit Bonsai 1.7B | 0.24 GB | 49.60 | 40.88 |
| LFM2 1.2B FP16 | 2.34 GB | 46.73 | 41.08 |

Source: S1 tables 6 and 9, S2 tables 7 and 10.

An outside rerun of the released 1-bit 1.7B on the same ten benchmarks gives 44.97 where table 9 gives 40.88 (S107). Task by task, six benchmarks agree within 1.5 points; BFCL reads 67.4 against 34.9, IFEval 74.3 against 63.0, HumanEval+ 36.0 against 45.1 (`docs/research/batch-8-findings.md`, section 2E). How BFCL is run moves the summed score by more than one five-point step.

Retention computed from those rows (released score divided by FP16 score):

| Model | 6-benchmark | 10-benchmark |
|---|---|---|
| 1-bit Bonsai 1.7B | 74.5% | 70.2% |
| Ternary Bonsai 1.7B | 87.8% | 85.1% |
| 1-bit Bonsai 4B | 81.3% | not computed |
| 1-bit Bonsai 8B | 88.9% | not computed |

PrismML's own figures in both whitepapers, and the ternary paper's highlights, carry a second set for two models, read by pixel: ternary 1.7B 57.4 (86.2%) and 1-bit 4B 61.5 (79.7% to 79.9%). The table values above recompute from the per-task columns (`docs/research/batch-11-findings.md`, section 2A).

Qwen3-1.7B is Apache 2.0 licensed, 28 layers, 1.7B parameters (1.4B non-embedding), per third-party summaries of its model card (S11). The model card itself is to be read directly under checklist item C3.

### 2D. PrismML's evaluation settings for those numbers

| Setting | Value | Source |
|---|---|---|
| Harness | EvalScope 1.4.2 on vLLM 0.15.1, NVIDIA H100 | S1 appendix B.7 |
| Decoding | Greedy, temperature 0, top-p 1.0, thinking disabled, seed 42 | S1 appendix B.3 |
| 6-benchmark suite | MMLU-Redux, MuSR, GSM8K, HumanEval+, IFEval, BFCL v3 | S1 section 5 |
| 10-benchmark suite | The six above plus GPQA Diamond, MATH-500, MBPP+, IFBench | S1 appendix B.2 |
| Scoring | Rule-based first. Knowledge and math fall back to an LLM judge (Gemini 2.5 Flash Lite) only when the rule parser fails | S1 appendix B.5 |
| Determinism | Without forced determinism, IFEval moved 2 to 5 points between identical reruns | S1 appendix B.4 |

### 2E. Public conversion recipes

| Recipe | What it does | Reported result | Source |
|---|---|---|---|
| BitNet b1.58 | Ternary weights, trained from scratch | 2B parameters on 4 trillion tokens | S7 |
| BitDistill | Pretrained model to ternary: SubLN normalization, continued pretraining on 10B tokens, then logit and attention distillation per task | Matches FP16 on the tasks tested, task-specific models | S8 |
| OneBit | Pretrained to 1-bit: sign matrix plus two FP16 vectors per layer, distilled from the original with logit and hidden-state losses | About 81% retention | S9 |
| BinaryLLM | Pretrained to 1-bit by squeezing weights toward the sign function with `tanh(t*x)/tanh(t)` on an exponential schedule, with a learned scale | Beats OneBit at 7B. States that direct sign binarization destroys pretrained weights | S10 |

### 2F. LFM2 structure

The LFM2 convolution block is a `d to 3d` linear projection, two multiplicative gates, a depthwise convolution with kernel size 3, and a `d to d` linear projection. The rest of the model uses RMSNorm, RoPE grouped-query attention and SwiGLU. LFM2 itself was trained with knowledge distillation using a top-32 decoupled logit objective (S12).

Reading those equations, the two linear projections hold about `4*d^2` weights per block and the depthwise kernel about `3*d`. That is a derivation from the equations, to be confirmed by counting parameters in the real checkpoint under checklist item C9.

| Fact | Source |
|---|---|
| LFM2-350M: 16 blocks, width 1024, feed-forward width 4608, 16 heads over 8 key and value groups, 6 attention blocks and 10 convolution blocks, kernel 3, vocabulary 65,536, RMSNorm before each sublayer, normalization on queries and keys, RoPE. 700M and 1.2B: same 16 blocks at widths 1536 and 2048. 2.6B: 30 blocks, 8 of them attention | S12 |
| Pretrained on 10 trillion tokens at context 4,096 plus 1 trillion at 32,768, distilled from an internal LFM1-7B teacher with the top 32 teacher logits per token | S12 |
| In llama.cpp the convolution block is `in_proj` (width to three times width), a per-channel 3-tap kernel, and `out_proj` (width to width); the feed-forward part is SwiGLU in every block; the output matrix falls back to the token embedding when the file has none | S69 |
| Weight shares of LFM2-350M from those shapes: feed-forward 63.9%, convolution projections 11.8%, attention 5.3%, token embedding 18.9%, total 354.4M with the embedding counted once. SmolLM2-135M for comparison: 59.2%, none, 19.7%, 21.0%. Every LFM2 width is a multiple of 128 | computed here from S12 |
| LFM2 is not among the architectures for which upstream llama.cpp applies the runtime rotation. The 1-bit tensor type itself is not tied to an architecture | S67 |
| Since LFM2, Liquid AI has released LFM2.5 (January 2026: the same architecture, 28 trillion tokens) and LFM3 (27 October 2026), and marks the LFM2 text models as deprecated in favor of LFM3-1.7B. LFM3-1.7B: 1,728,801,536 weights by computation, 24 blocks (13 gated convolution, 6 global attention, 5 attention with a 256-token window), width 2,048, feed-forward 7,680, 16 heads of 128 over 4 key and value groups, kernel 7, normalization before and after every sublayer, a sigmoid gate per attention head, partial rotary positions, vocabulary 128,000, tied embedding, context 262,144, 22 trillion tokens. Shares: feed-forward 65.5%, attention 6.7%, convolution projections 12.6%, embedding 15.2% | `docs/research/batch-7-findings.md`, sections 2A to 2C |
| Parameter tables computed from the released configuration files and module definitions equal the published totals exactly for LFM2-350M (354,483,968), 700M (742,489,344), 1.2B (1,170,340,608) and 2.6B (2,569,272,320). Every matrix dimension is a multiple of 128; depthwise kernels and normalization gains, 0.02% of weights, cannot be grouped | `lfm_counts.py`; `docs/research/batch-7-findings.md`, section 2C |
| Liquid AI distils its models into 4 bits and reports 96.5% to 97.4% of the 16-bit benchmark average kept; plain 4-bit rounding keeps 87% to 93% by the same figures. Its lowest-bit LFM3 build quantizes the feed-forward matrices only | `docs/research/batch-7-findings.md`, section 3 |
| Triolet 1.7B, November 2026: LFM3-1.7B converted to three levels with one FP16 scale per 128 behind a fixed 128-column Hadamard, the tied embedding three-level in its engine file (BF16 in its GGUF exports); norms, short-convolution kernels and attention gates kept in floating point. Forward KL from the online BF16 teacher in four stages starting from the BF16 weights, the last 18.4B tokens of long reasoning traces. With reasoning on it keeps 86.3% of LFM3's nine-task mean (67.3 against 78.0): 96% to 97% on IFEval, GSM8K and MuSR, 81% on IFBench, 64% on GPQA Diamond, 50% on LiveCodeBench. Not binary, not on the ruler, and it does not measure what converting the kernels and gates costs (`docs/research/batch-12-findings.md`, section 2A) | S196 |
| LFM3-1.7B's post-training: two supervised phases (1.31T and 437B tokens), 620 steps of reinforcement learning over 11 domains each with its own verifier, distillation on its own outputs from six specialist teachers, then agentic reinforcement learning. Every text score Liquid AI publishes for it is with reasoning on; the report's default is temperature 0.6 and top-p 0.95 through vLLM in BF16 (BFCL V4 greedy), and its quantization table 28 uses temperature 0.6, top-p 1.0, no top-k, a 32,768-token context, on AMD MI325X; its mean answer on AIME 2025 runs about 20,000 tokens. Its vision sibling loses 9.3 points on average with reasoning off (71.4 to 62.1) | S190, sections 6 and 7, tables 9 to 12, 34 and 46 |
| Bonsai, Qwen and LFM2 weights are hosted where this workspace cannot reach; no copy was found on the package index or in GitHub releases | searched here |

### 2G. Public results on real weights near this size

These come from different models, data and metrics, so they order the approaches and do not compare precisely.

| Approach | Model and format | Perplexity against full precision | Source |
|---|---|---|---|
| Layer-local reconstruction, no training | Qwen2.5-1.5B, 1.125-bit group binary | about 1,400 times | S35 |
| Logit distillation, post-training | same | 14.09 times | S35 |
| Cross-layer error compensation, post-training | same | 9.56 times | S35 |
| Rotation plus error compensation, no training | Qwen3-1.7B, 1.125-bit | 2.1 times on the calibration passage, collapse on held-out text | S19, S20 |
| Straight-through training with distillation | a 1.7B model, ternary | 2.09 times | S20 |
| The same with rotation inside the loop and learning-rate decay | same | 1.14 times | S20 |
| PrismML released binary | Qwen3-1.7B, 1.125-bit | 0.97 times on one fixed passage | S19 |

The ordering is consistent: methods confined to one layer fail at this size, methods that account for other layers help, and only training closes most of the gap.

### 2H. Floors and conventions

Each limit on 1-bit conversion is sorted by kind. A floor is a proven or measured bound that the design sits on. A convention is a habit of the field that evidence shows is not a law.

Floors:

| Floor | Statement | Consequence for the design | Source |
|---|---|---|---|
| Stored information | A model at 1.125 bits per weight cannot hold more than 1.125 bits per weight. GPT-style transformers were measured to hold 3.5 to 4 bits per parameter, about 3.6 | A source model filled to that level holds about 3.2 times what its 1-bit version can, so some stored detail must go. The measurement is of memorized arbitrary data and is described by its authors as a lower bound on capacity; it sets no numerical limit on benchmark retention, which depends on how much of the measured behavior is reusable computation. Per stored bit the ceiling favors 1-bit: FP16 spends 16 bits to hold about 3.6 | S40 |
| Reaching the ceiling | A single binary neuron stores about 0.833 random patterns per weight; a continuous one stores 2 | Binary units can use about 83% of their one bit. Whether a binary transformer trained by any recipe gets near its ceiling is not known (C46) | S41, S42 |
| Weight fidelity | No code at `R` bits per weight reproduces Gaussian weights with relative error below `2^-R`: 0.50 at 1 bit, 0.46 at 1.125. Sign with one scale gives 0.60 | Staying close to the original weights is ruled out at this rate. Only staying close to the original function is open | S43, section 4B |
| Flat inputs | If a layer's inputs use every direction equally, its output error equals its weight error for every choice of signs | Conversion depends on the input spectrum falling off, layer by layer (C28) | section 4B |

Conventions:

| Convention | Evidence it is not a law |
|---|---|
| Conversion means rounding the trained weights | The released 1-bit weights differ in sign from their source on about 28% of entries (S19) |
| A layer is judged by how well it reproduces its own output | Layer-local reconstruction gives about 1,400 times the perplexity (S35). PrismML's ternary codes fit local statistics worse than plain rounding and work (S20) |
| Latent weights with a straight-through estimator are the training method | The cap path of section 4B uses exact gradients and beat it in 9 of 9 toy runs. A sampling method is reported to beat it on language models up to 2.7B (S34) |
| Converting random subsets of weights during training is a neutral intermediate step | Its expected objective carries a term that rewards rounding and can rank a worse binary row above a better one (section 4B, `exp_maskrank.py`) |
| A bimodal weight histogram shows the method is working | Magnitude pressure produces a perfectly bimodal histogram and the original signs (section 4B) |
| The student trains on a fixed corpus | Training on the student's own trajectories is reported at plus 10.26 points at 2 bits (S29) |
| Every layer gets the same bit rate | Published sub-1-bit and structured results vary it (S24, S31) |
| The network's given parameterization is the one to convert | Exact function-preserving transforms exist and are used at 4 bits (S22, S23) |
| One-bit models must be pretrained from scratch | BitNet trained from scratch on 4T tokens (S7). PrismML converts pretrained models (S3) |

Outside engineering: PrismML states no method for Bonsai (2B). S37 is a pending application. Its published independent claims recite training-concurrent pruning, and one-bit quantization appears in its description. Its bearing on any use of mirror-descent candidates beyond research is a legal question, not an engineering one, and each candidate's mathematics and published prior art are recorded so that question can be answered. The LFM Open License limits commercial use (2F).

### 2I. Published results that set the odds

| Fact | Source |
|---|---|
| Ternary Bonsai 2 on Qwen3.5 keeps 96.7% of its baseline's suite average at 2B (61.81 against 63.95), 94.6% at 4B and 95.1% at 9B, at about a ninth of the size. Knowledge and reasoning is the weakest category at 2B, 82.9% | S5 tables 6 and 7 |
| Ternary Bonsai 2.5 27B, November 2026: the same format and size as Bonsai 2 27B, retrained for agent and tool work. Share of the 16-bit score kept: agentic coding 89.6% (62.6% for Bonsai 2), tool calling 99.4% (86.2%), general capability over 16 benchmarks 97.4% (96.7%). No method stated. One attempt per task at temperature 1.0; its summary and its table average different benchmark sets | `docs/research/bonsai-2-5-whitepaper-notes.md` |
| An independent ternary conversion of a 1.7B model with the rotation inside the training loop and learning-rate decay reached a held-out perplexity 1.137 times the teacher's. The 87.9% quoted for it is the reciprocal of that ratio, not benchmark retention; no benchmark score is published for it. Its best checkpoint is reported at 16,000 steps of one 512-token window each, about 8.2M processed tokens (to be confirmed at source, C56). That best was picked over many evaluations on the same held-out regions that also triggered its learning-rate decay, and the authors mark all such best values as selected on validation, not a final test; the next evaluation, at 17,000 steps, read 1.183. Two earlier figures from the same work, 1.103 and 1.219, were withdrawn as leaks: the first scored windows it trained on, the second excluded windows of 512 tokens while scoring windows of 2,048, so the excluded and scored ranges did not overlap; its clean straight-through baseline is 2.09 | S20, S73 (`docs/FAILURES.md`, F11; `docs/EXPERIMENTS.md`; `docs/RETENTION-VS-SCALE.md`) |
| In Meta's unified comparison of 1-bit, 1.58-bit, 2-bit, 3-bit and 4-bit training, the text says binary gives up significant accuracy and ternary, 2-bit and 3-bit lead the size against accuracy frontier. Its own size-against-accuracy figure, measured at matched size, puts binary within 0.9 to 2.2 points of ternary and 2-bit on MobileLLM and level with them on LLaMA, and ahead of 4-bit on both (`docs/research/batch-11-findings.md`, section 2C) | S47 |
| The same study starts from pretrained weights, finds the best split is about 90% of the budget in full precision and 10% in low-bit training (drawn for MobileLLM-125M alone, with no binary curve), and finds 1-bit, 1.58-bit and 2-bit saturate near 30B fine-tuning tokens against 10B for 3 and 4 bits (a caption claim; the model sizes are not named) | S47 |
| Its text reports weights moving by about 40% at lower bit widths against 10 to 20% at 3 and 4 bits, and calls the low-bit regime reconstruction, not compensation. Its figure measures L1 displacement, not the share of signs that flip | S47 |
| Meta's released 1.5B models score, on an eight-task average, 62.7 in BF16, 55.9 at 1 bit, 60.5 at 1.58 bits and 61.8 at 2 bits: 89.2%, 96.5% and 98.6% retention. At 1B the 1-bit model keeps 86.6%, at 600M 86.4%. Which tensors those models leave in full precision is confirmed under C57 | S54 |
| A post-training method ternarizes Qwen3-1.7B through Qwen3-8B with 512 calibration samples, about 1M tokens, by learning group scales and thresholds through a softened ternary function | S52 |
| A follow-up finds the calibration text decides reasoning quality at 1.58 bits: for Qwen3-4B with 4M calibration tokens, the five-task mean is near zero with web text, 17.43% with domain question and answer pairs, 20.06% with a larger model's reasoning traces and 45.60% with the model's own. The ternary 4B then leads BitNet b1.58 2B4T by 8.97 points on four math and coding tasks | S53 |
| In Qwen3-1.7B the tied embedding and output matrix is 311.2M of about 1.72B parameters, 18.1%. A model with a binary body and that matrix in 16 bits stores about 3.8 bits per weight, not 1.125 | computed from the published architecture (S11) |
| OneBit stores a sign matrix plus one FP16 value per whole row and one per whole column, about 1.007 bits per weight on a 4096 by 4096 layer, and adds a parameter-free normalization after every converted layer. It converts only the seven projections in each block; the embedding and output matrices stay in full precision and the output matrix is frozen | S9 paper equation 3; `bitnet.py`, `build_start_ckpt.py`, `modeling_bitllama.py` in S57 |
| OneBit's start point is the sign of each weight times a rank-1 fit of the absolute weights by non-negative matrix factorization. The original magnitudes are discarded: every latent weight starts at plus or minus 0.01, and both vectors are then trained | `build_start_ckpt.py` in S57 |
| OneBit trains on about 132 thousand sequences generated by the teacher itself, up to 2,048 tokens each, for 50 epochs: at most 270M unique and 13.5B processed tokens. LLaMA-7B took about 7 days on eight A100-80GB. Loss is KL to teacher logits plus mean squared error between normalized hidden states at every layer; no language-modeling loss | S9 section 4; `llama_7b.sh`, `kd.py` in S57 |
| OneBit keeps 80.1% to 84.2% of full precision average zero-shot accuracy across OPT-1.3B to LLaMA2-13B, with perplexity 1.7 to 1.8 times full precision. On LLaMA-7B the hidden-state term lifts average accuracy from 45.50 to 51.33, and an attention-matching term makes training diverge | S9 tables 2 and 6 |
| OneBit's authors state that the principles behind good 1-bit parameters are not understood, which is why the transfer needs costly distillation | S9 appendix B |
| ParetoQ's code keeps the output head as an ordinary full precision layer and the token embedding in full precision, and gives each output row one learned scale. Its 89.2% binary result at 1.5B is therefore for a binary body only | `models/modeling_llama_quant.py`, `models/utils_quant.py` in S54 |
| Reported by an outside reviewer on three small causal decoders it trained (three blocks, pre-normalization, grouped-query attention, SwiGLU, tied embedding, 573 thousand weights), with its raw result files now in this workspace, from which the embedding figure recomputes, and its training runs not repeated here: converting the tied embedding alone raised KL more than converting the whole body (0.617 against 0.385); straight-through recovery on 76,800 tokens took next-token accuracy from 61% to 97% of the teacher's with only 77% top-token agreement; restoring any one original block into the trained binary student made KL worse in 9 of 9 cases; and lower KL did not always mean higher accuracy across five recovery configurations | outside note of November 22 on plan version 12 |
| Storing only the teacher's top-k probabilities trains the student toward a rescaled, over-confident distribution: the logit gradient becomes (kept mass) times p minus t. Top-12 targets give loss 2.87 and calibration error 4.7% against 2.75 and 0.7% for full distributions. Drawing 50 tokens from the teacher's distribution, about 12 distinct ids per position, gives 2.75 and 0.8%, with a gradient 4 degrees from the full one against 58 degrees for top-12. Training throughput is 1.7 to 2.6 times that of full-distribution distillation on students of 300M and 3B, trained from scratch on 10B to 100B tokens on H100 nodes; none of that is binary conversion. For Qwen's vocabulary, 32 sampled ids need 128 bytes per position against 304 kilobytes for a full FP16 distribution | S61 |
| In models that tie the embedding to the output matrix, the shared matrix is shaped mainly by the output role: it aligns with the output matrix of a comparable untied model more than with that model's input embedding (0.719 against 0.525 after a linear map, OLMo-1B), output-side gradients are about 70% of the gradient on it early in training, and the first layers of tied models are less compatible with the output space. Qwen3-4B is among the tied models studied. Single training runs; scaling up the input gradient gave no consistent gain | S60 |
| An open pipeline (OpenBonsai) writes PrismML's second-generation ternary format from Qwen3.5-9B on one RTX 5090: the same signed Hadamard rotation, error-feedback rounding layer by layer on the inputs of the already converted layers, output matrix and embedding rounded the same way, then training of the group scales only, codes frozen, on 4.2M tokens against the teacher's top 64 probabilities plus one bucket. WikiText loss: full precision 2.42, official ternary 3.19, rotation plus rounding 8.94, error-feedback rounding 3.32, with ternary output matrix 3.38, with ternary embedding 3.48, after scale training 2.89. WikiText is partly in-domain for it | S65 |
| The same model keeps perplexity and loses reasoning: GSM8K 30 of 100 and HumanEval 6 of 50 against 77 and 45 for the official ternary model and 77 and 44 for full precision. Calibrating and distilling on the teacher's own answers to math and code prompts raises these to 69 and 19, and more code to 65 and 34. The data, not the optimizer, moved reasoning. The 34 was picked from four runs scored on the same 50 problems, and its training prompts include reworded versions of at least six of them; on the 114 HumanEval problems that played no part in the choice it passes 62 against 45 for the previous model, about half the gain seen on the 50 | S65 |
| Letting codes change by block-wise straight-through training before the scale training lowered loss before it (3.69 to 3.40) and left reasoning within noise after it. It flipped 0.05% to 0.94% of codes per layer and no signs | S65 |
| Refitting scales to the original weights after error-feedback rounding made the model much worse (loss 5.15 against 3.32): the codes are deliberately wrong in weight space | S65 |
| Round-to-nearest sensitivity on Qwen3.5-9B, one part at a time: feed-forward gate and up 3.08, down 2.64, attention projections 2.49 to 2.51, against 2.42 unrounded; the first 8 layers 7.70 against 3.05 for the last 8 | S65 |
| Its embedding metric: an embedding row reaches the network only through the first block's normalization, so its rounding error is weighted by the square of that normalization's gain | S65 |
| It does not convert a tied embedding: models that share one table keep it in 16 bits. On Qwen3-8B, untied, it keeps 80% of GSM8K and 54% of HumanEval where PrismML's first-generation ternary 8B keeps 99% and 95% | S65 |
| On one set of 97 quantization changes, the loss gradient at the current weights gets the direction right 68 times and the gradient at the midpoint of the change 96 times. On Llama-3.2 1B and 3B at 3 bits (3.375 with their metadata), the combined effect of many changes differs from the sum of their separate effects by 25.9 and 41.7 times the summed error of the separate estimates, and on the 3B model every selector tested, applying 132 to 149 individually favorable changes, made held-out loss worse. On Qwen3 at 2.5 bits per weight, the direction of a change depends on which other changes are made. No 1-bit weights are studied | S71 |
| The same study, appendices: refitting the levels with the codes fixed lowers held-out loss on Qwen3-4B (in 197 of 255 subsets), while re-selecting the codes raises it (2 of 255); current-state gradients get the sign of a code re-selection right 2.75% of the time against 99.6% at the midpoint | S71 |
| OpenBonsai's code, read in full for the stages that produced its results: its rounding fits each matrix on the converted prefix's input against the original matrix applied to that same input, so it limits new error and does not correct earlier error; scales are fixed per group before its columns are rounded and never refitted; the output matrix is rounded on the converted model's final states; the embedding is rounded after the body, against the first normalization's gains | S65 |
| In its runs on Qwen3.5-9B the embedding is the costlier end: body only NLL 3.32 and 78 of 100 on its ARC set; plus output matrix 3.38 and 74; plus embedding 3.48 and 63; embedding alone 3.42 and 59. Its body was converted from the original embedding. Section 2L found that converting the body from the binary lookup removes this cost | S65 |
| Its earlier trainer (soft ternarization in sliding windows) failed on the same model (NLL 9.1 against 2.4). Changing only the target from the original matrices on the converted prefix's input to the original model's own activations lowered activation error by 47% to 62% and raised NLL to 11.8; on one middle window the same change lowered NLL from 9.12 to 8.28. Activation error and language quality moved in opposite directions | S65 |
| In that trainer, with Adam's epsilon at 1e-8, 96% to 98% of trained coordinates had a root second moment below epsilon; 1e-9 lowered first-window error by 24.5% | S65 |
| Started from PrismML's released ternary 9B weights, 2.1 million tokens of scale-only distillation toward Qwen3.5-9B lowered its development NLL from 3.19 to 2.71 and halved its held-out gap to the teacher (0.298 to 0.156); a rank-16 low-rank update did the same. Its reasoning scores after this were not measured | S65 |
| Arai and Ichikawa (QEP) define the fit this plan calls student-input compensation, `min ||W X - W_q X_q||`, and add a propagation strength between 0 (correct no earlier error) and 1 (correct all of it). They use 1/2 by default and 0 for the feed-forward matrices of their largest model, because full correction overfits a small fitting set. At 2 bits it does not always help: with GPTQ in groups of 128 on Llama-2-13B perplexity rises from 16.7 to 20.0. No 1-bit results | S72 |
| Wu, Dhiman and Koshiyama measure the margin between a model's chosen option and its best alternative before and after quantization, on 16 models from 4 down to 2 bits; quantization multiplies the margin by a factor that falls with bit width. In version 5 (5 October 2026): on 400 BFCL tasks, three of five models lose more completed calls than correct tool choices at 3-bit rounding; GPTQ and GGUF flip far fewer decisions to call a tool than plain rounding; on refusals at 3-bit rounding, 4 of 16 models lose most and the other 12 at most 38%. No 1-bit results | S75 version 5, abstract and overview |
| Lotfi and others (Meta): in up to 52% of the failures of 3-bit rounded reasoning models the correct answer appears in the reasoning and is then abandoned; the divergence from the original sits on hesitation words at positions where the original was already uncertain; a penalty on those words lifted a 3-bit 1.5B Qwen distill from 47.0% to 61.2% on MATH-500 with shorter answers; over five benchmarks the gain is 6.2 points at 1.5B and under one point at 7B, 14B and 32B; a penalty on the tokens with the highest divergence from the original, chosen with no word list, repairs as many errors. No 1-bit results | S76 abstract, figure 3, table 1 |
| Lee and others (LFQ, ICML 2026): block-wise rounding matches the original on language modeling and falls short on generation tasks, which they trace to leaving the output matrix out of the fit and to fitting hidden states by squared error; fitting only the last block by cross-entropy on the logits improves generation tasks. This is the published form of C99 | S74 abstract |
| A training method with a trust gradient estimator and Hadamard normalization trains stably down to 1-bit weights and activations, from scratch, with code | S48 |
| A hard constraint on the weight histogram, applied after each optimizer step, lowers 1-bit perplexity by up to 21 points on models up to 610M trained from scratch | S49 |
| Pushing weights toward the quantized set by a regularizer whose weight grows during training was published for binary networks in 2018 | S50 |
| Across compressed models, KL divergence to the baseline tracks the share of answers that flip, and equal accuracy hides flips of 5% or more | S51 |

### 2J. First measurements on real pretrained weights

Model: RoBERTa-base, 124M parameters, as shipped inside spaCy's `en_core_web_trf` 3.7.3 package on GitHub releases (S58), read with a restricted loader that executes nothing from the package (`extract.py`). It is an encoder with GELU and post-layer normalization, fine-tuned by spaCy, so these numbers describe a real trained transformer and not Qwen or LFM2. Groups of 128 along the input axis.

Weights only (`real_stats.py`), averages over the 12 layers:

| Matrix | Naive group-binary weight error | With best column factors | Gain | Groups of 64 | Spread of log column magnitude |
|---|---|---|---|---|---|
| Query | 0.612 | 0.606 | 1.1% | 0.610 | 0.12 |
| Key | 0.622 | 0.612 | 1.5% | 0.619 | 0.13 |
| Value | 0.627 | 0.608 | 3.1% | 0.625 | 0.23 |
| Attention output | 0.615 | 0.605 | 1.5% | 0.601 | 0.15 |
| MLP up | 0.614 | 0.606 | 1.4% | 0.612 | 0.13 |
| MLP down | 0.635 | 0.609 | 4.1% | 0.632 | 0.20 |

- Column magnitudes in these real matrices spread by 0.12 to 0.23, against the 0.5 and 1.0 assumed in `exp_equivalence_note.py`. Column factors gain 1% to 4% in weight space here, not 17% to 41%. Halving the group gains 0.3% to 2.3%.
- Naive error is 0.61 to 0.64, at the Gaussian value of 0.60 plus the effect of heavy tails (entry kurtosis 3.7 to 8.3).

Real activations on real text (`real_acts.py`): 32,000 tokens of English license text, tokenized with the package's own tokenizer, run through the model. For the input of each projection: log-log slope of the covariance spectrum over ranks 5 to 300, participation ratio, and the expected output error of 16 real rows under three conversions.

| Layer | Input of | Spectrum slope | Participation ratio | Group-mean scales | Joint scales | Coordinate-descent signs | Signs flipped |
|---|---|---|---|---|---|---|---|
| 0 | attention | -0.99 | 101 of 768 | 0.622 | 0.586 | 0.370 | 15.9% |
| 0 | attention output | -1.07 | 85 of 768 | 0.606 | 0.580 | 0.412 | 17.2% |
| 0 | MLP up | -1.00 | 57 of 768 | 0.636 | 0.598 | 0.391 | 15.5% |
| 0 | MLP down | -0.95 | 157 of 3072 | 0.754 | 0.698 | 0.402 | 24.9% |
| 5 | attention | -1.01 | 100 of 768 | 0.631 | 0.607 | 0.396 | 16.0% |
| 5 | attention output | -0.92 | 107 of 768 | 0.649 | 0.621 | 0.430 | 15.8% |
| 5 | MLP up | -1.03 | 95 of 768 | 0.673 | 0.636 | 0.403 | 17.7% |
| 5 | MLP down | -0.93 | 126 of 3072 | 0.719 | 0.656 | 0.439 | 18.7% |
| 11 | attention | -1.22 | 39 of 768 | 0.626 | 0.591 | 0.351 | 15.2% |
| 11 | attention output | -1.19 | 48 of 768 | 0.595 | 0.560 | 0.351 | 15.8% |
| 11 | MLP up | -1.24 | 39 of 768 | 0.627 | 0.579 | 0.338 | 15.7% |
| 11 | MLP down | -1.24 | 52 of 3072 | 0.552 | 0.463 | 0.245 | 18.2% |

- Real activation spectra fall with a slope near -1 at every layer and projection measured. Of the toy's three spectra, exponent 1.0 is the realistic one; 1.5 and 2.0 were optimistic.
- Sign search on real rows with real activations cuts output error by 35% to 55% against group-mean scales and flips 15% to 25% of signs. The toy at exponent 1.0 predicted about 28%.
- After the best single-row conversion a real row still loses 0.25 to 0.44 of its output. No single layer can be converted alone, in every case measured, so whole-model training has to carry the rest.
- With tokens drawn uniformly from the vocabulary instead of real text (`real_fn.py`), the layer-0 spectrum slope is -0.56 and sign search reaches only 0.48 to 0.50. The redundancy comes from the structure of real text.
- Ordered rotation and column factors on real rows of layer 5 (`real_ordered.py`), weight-space error: query 0.603 with rotation alone and 0.588 ordered with sign search, at a real column spread of 0.14; MLP up 0.607 and 0.598; MLP down 0.602 and 0.571, at a spread of 0.20. With the query matrix's own factors exaggerated to spreads of 0.5 and 1.0 the ordered form reaches 0.509 and 0.363. The construction works as designed, and its size on real weights is set by how little the columns differ.
- Rotation alone brings naive error from 0.61 to 0.64 down to 0.60 by removing the heavy tails.
Whole-body conversion without training (`real_whole.py`): all 72 projection matrices of the 12 layers converted to sign and one scale per row and group of 128, embeddings, biases and normalization left alone. WikiText-2 text, 160 sequences of 128 tokens to fit and 80 others to score. Relative error of the hidden state against the teacher after layers 1, 4, 8 and 12, and mean cosine similarity of final hidden states:

| Conversion | Layer 1 | Layer 4 | Layer 8 | Layer 12 | Final cosine | Signs flipped |
|---|---|---|---|---|---|---|
| Teacher on unrelated text, for scale | 1.036 | 0.867 | 0.949 | 1.277 | 0.185 | |
| Original signs, group-mean scales | 0.596 | 0.966 | 1.090 | 1.113 | 0.168 | 0% |
| Original signs, scales solved on the teacher's inputs | 0.424 | 0.676 | 1.099 | 1.174 | 0.261 | 0.7% |
| Sign search per row on the teacher's inputs | 0.308 | 0.513 | 0.785 | 1.095 | 0.367 | 16.2% |
| Same solver, each matrix fitted on the student's own inputs to reproduce the teacher's output, front to back | 0.283 | 0.420 | 0.562 | 0.770 | 0.723 | 27.0% |

- Rounding a real model destroys it: its final states are no closer to the teacher's than the teacher's states on other text.
- Sign search against the teacher's inputs helps the early layers and still collapses by layer 12. The same solver fed the student's own inputs, so each matrix compensates for the error already made upstream, reaches a final cosine of 0.72 with no gradient step. Compensation across layers is the difference between collapse and a damaged but working body, on a real model.
- The compensating conversion flips 27.0% of signs. The released 1-bit Bonsai differs from its source on about 28% (S19). A per-row search that ignores upstream error flips 16%.
- One run, hidden-state error only, an encoder. The converted body is still far from the teacher, which is what training has to close.

- Limits: one model of a different family, one narrow text domain, 16 rows per cell, no downstream metric.

### 2K. A real pretrained causal decoder converted without training

Model: SmolLM2-135M-Instruct, read from the 4-bit GGUF file bundled in the `llm-smollm2` package (S59) and run as a numpy model (`smol.py`): 30 blocks, width 576, 9 query heads over 3 key and value heads, RoPE, SwiGLU, RMSNorm before each sublayer, output tied to the token embedding, which is 21% of the weights. Its perplexity on WikiText-2 with 128-token sequences is 38.7 and its next-token accuracy 33.8%. The teacher is the 4-bit model: 210 tensors are stored at 4 bits, the token embedding at 8 bits and 61 normalization vectors in full precision, and every retention figure here is against that teacher. Groups are 96 wide where the input width is 576 (1.167 bits per weight) and 128 where it is 1536. No layout on a 576-wide row gives exactly 1.125: padding to 640 or groups of 64 give 1.25, four groups of 128 plus one of 64 give 1.139. 96 sequences fit, 32 others score (`smol_exp.py`).

| Conversion | KL to teacher | Top-token agreement | Next-token accuracy | Perplexity | Signs flipped |
|---|---|---|---|---|---|
| Teacher | 0 | 100% | 33.8% | 38.7 | |
| Plain rounding, body only | 10.57 | 6.7% | 3.5% | above 1,000,000 | 0% |
| Plain rounding, embedding in its input role only | 2.59 | 35.5% | 18.0% | 468 | |
| Plain rounding, embedding in its output role only | 3.23 | 16.6% | 10.9% | 883 | |
| Plain rounding, the tied embedding in both roles | 10.50 | 1.0% | 0.7% | above 1,000,000 | |
| Plain rounding, everything | 11.15 | 0.6% | 0.4% | above 1,000,000 | |
| Body: scales solved on teacher inputs | 7.11 | 4.3% | 3.1% | 32,125 | 0.8% |
| Body: per-row sign search on teacher inputs | 5.52 | 11.8% | 5.9% | 7,110 | 16.1% |
| Body: the same search on the student's own inputs, front to back | 2.76 | 31.5% | 16.2% | 455 | 26.4% |
| That body with the tied embedding rounded | 4.69 | 7.1% | 4.5% | 3,265 | |

- Rounding the tied embedding alone, 21% of the weights, breaks the model as completely as rounding all 30 blocks. Each of its two roles alone is survivable; the two together are not. With the best body, rounding the embedding takes accuracy from 16.2% back to 4.5%. The embedding is a problem of the same size as the body.
- The ladder repeats on a second architecture with the procedure unchanged: rounding collapses, per-row search on teacher inputs barely helps, and the same search on the student's own inputs gives a working model, here at 48% of the teacher's accuracy with no gradient step.
- The sign-flip counts repeat almost exactly: 16.1% and 26.4% here, 16.2% and 27.0% on RoBERTa-base, against about 28% in the released 1-bit Bonsai (S19).
- The training-free result is far from the teacher on a 30-block decoder: perplexity 455 against 38.7. Training has to close it.
- Across these nine conversions, rank correlation with next-token accuracy is 1.00 for top-token agreement, 0.93 for KL, 0.92 for perplexity and 0.68 for final hidden-state error. Hidden-state error is a poor selector. The conversions here are far apart, so this says nothing yet about ranking close candidates.
- The variance of the paired difference in per-token correctness against the teacher is 0.20 to 0.25 for these conversions.

### 2L. The tied embedding on the real decoder

Same model, text and scoring as section 2K. The body is the binary one from that section's last ladder row unless stated (`smol_tied.py`, `smol_tied_diag.py`).

The two roles separately, as a diagnostic with the roles untied (not a storable format):

| Body | Input role | Output role | KL | Agreement | Accuracy | Perplexity |
|---|---|---|---|---|---|---|
| Binary | full precision | full precision | 2.76 | 31.5% | 16.2% | 455 |
| Binary | rounded | full precision | 3.84 | 27.3% | 13.2% | 1,482 |
| Binary | full precision | rounded | 4.24 | 9.1% | 6.0% | 2,005 |
| Binary | full precision | least-squares fit on the student's final states | 2.52 | 26.6% | 14.1% | 346 |
| Full precision | full precision | rounded | 3.23 | 16.6% | 10.9% | 883 |
| Full precision | full precision | least-squares fit | 1.59 | 35.0% | 19.2% | 175 |

The tied matrix, one stored copy serving both roles, binary body:

| Tied embedding | KL | Agreement | Accuracy | Lookup error | Signs flipped |
|---|---|---|---|---|---|
| Full precision | 2.76 | 31.5% | 16.2% | 0 | |
| Rounded | 4.69 | 7.1% | 4.5% | 0.64 | 0% |
| Rounded in rotated coordinates | 7.16 | 0.7% | 0.5% | 0.60 | |
| Joint fit, weight 0 on lookup (output only) | 4.82 | 8.7% | 5.2% | 1.51 | 38.0% |
| Joint fit, weight 0.1, 1, 10, token frequencies from the fitting text | 5.16, 5.97, 6.16 | 3.0%, 2.8%, 3.0% | 0.5%, 0.4%, 0.5% | 0.86, 0.85, 0.85 | 37%, 37%, 36% |
| Joint fit, weight 0.1, 1, 10, smoothed frequencies from 87 thousand tokens | 5.07, 5.15, 5.05 | 2.3%, 2.9%, 4.3% | 0.2%, 0.5%, 1.7% | 0.75, 0.68, 0.65 | 35%, 27%, 10% |
| Output-only fit, second pass on the new hidden states | 8.78 | 2.5% | 1.6% | 2.06 | 43.3% |
| Output-only fit in rotated coordinates | 3.99 | 12.4% | 7.1% | 1.29 | |
| The same, second pass | 11.37 | 1.0% | 0.8% | 2.17 | |

The joint fit is the one proposed by an outside reviewer: per row, mean squared logit error on frozen student hidden states plus a frequency-weighted squared lookup error, signs and scales solved. Lookup error is the relative error of the looked-up vectors, weighted by held-out token frequency. Rotation is 9 blocks of a 64-point Hadamard transform.

- The output-role fit is sound by itself. With the roles untied it more than recovers what rounding the output role costs, and with the binary body it reaches a lower KL than the original output matrix, because it compensates the body's error at the last step.
- Tied, it fails. Every joint setting loses to plain rounding on KL, and no tied form without training gets past 7.1% accuracy against 16.2% with the embedding left alone.
- Cause 1, the roles pull one stored row in opposite directions. The output fit cuts relative logit error on the 1,000 most-predicted rows from 0.47 to 0.14 and raises their lookup error from 0.39 to 1.78, flipping 31% to 38% of signs. The final hidden state is strongly uneven across directions, so the fit moves row error into directions the output never reads, and the lookup reads all of them.
- Cause 2, the hidden states do not stay frozen. Changing the rows changes every lookup, so the states the fit was solved on no longer exist: a second pass makes it worse, not better.
- Cause 3, the objective. 82% of the mean square of the teacher's logits is the per-position average over the vocabulary, which the softmax ignores (52.5 of 63.7). A least-squares fit on raw logits spends most of its effort there. On the full precision body the fit drives raw logit error to 0.03 and still leaves KL at 1.59.
- Cause 4, vocabulary coverage. 12,288 fitting tokens contain 2,413 of 49,152 token ids; 16.7% of held-out tokens were never seen, so their rows get no lookup weight. Smoothed frequencies from 87 thousand tokens leave 4.8% unseen and do not rescue the fit. The reviewer's test model has 1,024 token ids, all seen.
- Rounding the output role costs more than rounding the input role (accuracy 6.0% against 13.2%), which agrees with the finding that tied matrices are shaped mainly by the output role (S60).
- A case where KL and accuracy disagree on close candidates: the fitted output matrix beats the original on KL (2.52 against 2.76) and loses on accuracy (14.1% against 16.2%) and agreement (26.6% against 31.5%). Agreement sides with accuracy.

**The order that works (`smol_c85.py`, `smol_c85b.py`).** The tied matrix is fixed first and the body is converted afterwards, front to back, each matrix fitted on the student's own inputs, which now start from the binary lookup.

| Tied matrix | Body converted from | Lookup role only (original output matrix): KL, accuracy | All binary, both roles: KL, agreement, accuracy |
|---|---|---|---|
| Original, left in full precision | original lookup | | 2.76, 31.5%, 16.2% (body only) |
| Rounded | original lookup | 3.84, 13.2% | 4.69, 7.1%, 4.5% |
| Rounded | the rounded lookup | 2.79, 16.2% | 4.25, 9.2%, 5.6% |
| Fitted for the output role on the teacher's final states | that matrix as lookup | 2.89, 16.3% | 2.96, 25.4%, 13.1% |
| The same, with the final normalization gain refitted through the binary output matrix, softmax-aware | that matrix as lookup | | 2.60, 26.2%, 13.2% |

- The lookup role costs nothing once the body is converted from the binary lookup. The body absorbs the lookup error as it absorbs its own, even when that error is larger than the embedding itself (relative lookup error 1.12 for the output-fitted matrix, 29% of its signs changed).
- That removes the conflict of cause 1: the matrix can be fitted for the output role alone. Fitting it on the teacher's final states needs no student, which removes the circle of cause 2.
- The final gain is 576 full precision numbers the format already stores. Refitting it against the teacher's logits with the per-position vocabulary mean removed (cause 3) lowers KL from 2.96 to 2.60, below the body-only model's 2.76, at equal accuracy.
- Result of this first fit: a fully binary decoder, embedding included, with no gradient step, at 39% of teacher accuracy against 48% with the embedding untouched.

**The output role on its own, and what improves it (`smol_c84.py`).** The tied matrix is scored here as an output matrix on the teacher's own held-out final states, with no converted body involved. The teacher's accuracy is 33.8%.

| Tied matrix | KL | Agreement | Accuracy |
|---|---|---|---|
| Rounded | 3.23 | 16.6% | 10.9% |
| Fitted on the teacher's final states (the fit of the table above) | 1.59 | 35.0% | 19.2% |
| That fit continued for two more passes of sign search | 1.42 | 36.1% | 20.1% |
| Two more passes, each row fitted to its original row plus the mean error of all rows | 1.27 | 39.7% | 21.6% |
| The same, with positions weighted by teacher probability over a uniform floor: floor 400, 40, 4 | 1.26, 1.25, 1.32 | 39.2%, 38.5%, 37.6% | 21.6%, 20.6%, 20.9% |

- The output role is the largest single loss in the model: on the teacher's own states the best binary output matrix here keeps 64% of the teacher's accuracy. The losses do not add: the all-binary model below loses much less than this plus the body's loss.
- An error shared by every vocabulary row changes no probability. Fitting each row to its original plus the current mean row error stops the search from spending signs on that shared part. It is worth 0.14 KL.
- The sign search of the first fit had not converged: 5% of signs changed in the next pass and 2% in the one after. More passes are worth 0.17 KL on held-out text. The body's matrices are fitted by the same search under the same stopping rule and have not been checked for this (C98).
- Weighting by the teacher's probabilities is what the second-order form of the KL divergence prescribes. It adds nothing over the shift, and a final gain refitted with those weights is worse than the uniform-centered one (KL 3.29 against 2.60 on the first model). The teacher's top 64 tokens hold 83% of its probability on this text and the logit errors are far too large for a second-order form.

Whole pipeline from the better matrix (two more passes with the shift, body converted from it as the lookup, final gain refitted uniform-centered): **KL 2.54, agreement 27.7%, accuracy 14.4%**, against 2.60, 26.2%, 13.2% from the first fit and 2.76, 31.5%, 16.2% with the embedding untouched. With no gradient step, the embedding now costs 1.9 points of accuracy; rounding it cost 11.7.

**Training from the all-binary start (`smol_train_tied.py`).** Every matrix is trained straight through its signs, the tied matrix with the gradient of both its roles; latent magnitudes come from the teacher's weights, signs and scales from the conversion; the final gain is held at its refitted value. Data order, learning rate (3e-4), seed and loss are those of the body-only run of section 2M, which is the reference column. Hand-derived gradients of the tied matrix and the final gain match finite differences (relative difference below 1e-8 on rows the lookup uses, 3e-6 on rows only the output uses).

| Training tokens | All binary: KL, agreement, accuracy | Embedding untouched: KL, agreement, accuracy | Accuracy gap |
|---|---|---|---|
| 0 | 2.54, 27.7%, 14.4% | 2.75, 31.5%, 16.2% | 1.9 |
| 4,096 | 2.54, 24.0%, 13.8% | 2.38, 30.9%, 16.4% | 2.6 |
| 12,800 | 2.17, 29.6%, 15.3% | 2.11, 33.6%, 17.0% | 1.7 |
| 38,400 | 1.94, 34.1%, 18.1% | 1.81, 36.4%, 19.0% | 0.9 |
| 76,800 | 1.87, 35.1%, 18.9% | 1.70, 37.9%, 19.5% | 0.6 |
| 153,600 | 1.74, 37.5%, 19.7% | 1.61, 39.0%, 20.7% | 1.0 |
| 230,400 | 1.69, 38.3%, 20.8% | 1.56, 40.3%, 22.0% | 1.2 |

- The all-binary model learns at the rate of the body-only model and stays behind it: by 0.6 to 1.2 points of accuracy and 0.12 to 0.17 KL from 38,400 tokens on, against 1.9 points at the start. At 230,400 tokens it is at 61% of teacher accuracy against 65%. One accuracy figure on this held-out text has a standard error near 0.6 points, so whether the gap is still closing is not resolved.
- Signs changed from the start: 0.23% of the body's and 0.80% of the tied matrix's.
- Adam's epsilon (1e-8) against the gradients: for body latents 0.3% of coordinates have a root second moment below ten times epsilon and the update direction keeps 99.6% of its norm, so the body's training in section 2M was not held back by it. For the tied matrix 48% of coordinates are below ten times epsilon and the direction keeps 78%: rows of rare tokens get gradients small enough for epsilon to shrink their steps. Whether that helps or hurts is not tested (C96).
- One seed, one learning rate. Not yet done: a model with a 150 thousand token vocabulary, where far more rows are unseen in any fitting text.

### 2M. Unknowns worked on the real decoder

Same model, text and scoring as section 2K. Training here is hand-written numpy (`smol_train.py`), because this workspace refuses to install a training library; its gradients match finite differences to 1 part in 100,000 on every kind of matrix in blocks 0, 14 and 29.

**Spectra and column spread (U1, `smol_u1.py`).**

| Matrix | Rounding error | With free column factors | Gain | Column spread (range over blocks) | Kurtosis |
|---|---|---|---|---|---|
| Query | 0.622 | 0.609 | 2.1% | 0.153 (0.055 to 0.667) | 5.3 |
| Key | 0.620 | 0.607 | 2.1% | 0.160 (0.063 to 0.720) | 5.0 |
| Value | 0.626 | 0.608 | 2.9% | 0.239 (0.139 to 0.454) | 3.8 |
| Attention output | 0.614 | 0.603 | 1.8% | 0.177 (0.106 to 0.322) | 5.3 |
| Feed-forward gate | 0.609 | 0.607 | 0.2% | 0.073 (0.035 to 0.120) | 5.1 |
| Feed-forward up | 0.609 | 0.606 | 0.5% | 0.096 (0.063 to 0.123) | 4.1 |
| Feed-forward down | 0.613 | 0.607 | 0.9% | 0.091 (0.034 to 0.146) | 4.2 |
| Token embedding | 0.671 | 0.500 | 25.5% | 0.292 | 8.3 |

- Inputs of the 16 projections sampled (blocks 0, 10, 20, 29): spectral slope from -0.72 to -1.83, median -0.98. Participation ratio from 4 to 190 directions, 0.3% to 15% of the width. The largest direction holds 7% to 75% of the second moment. The final hidden state: slope -1.17, participation ratio 16, largest direction 46%.
- Both quantities repeat what RoBERTa-base showed (section 2J): slope near -1, and body columns too even for free column factors to matter.
- The embedding is the exception in weight space and not in function. Free column factors cut its weight error by a quarter, and the converted model is no better: accuracy 0.5% against 0.7% rounded with a full precision body, 0.8% against 4.5% with the binary body (`smol_embcol.py`). Weight error does not predict function.

**Where the damage sits, and whether errors cancel (U5, U6, `smol_swap.py`, 16 held-out sequences).**

| Student | KL, whole body binary | Feed-forward restored | Attention restored | One kind restored: worse in | One block restored: worse in | Sum of single-block KLs |
|---|---|---|---|---|---|---|
| Plain rounding | 10.51 | 6.43 | 12.23 | 1 of 7 | 6 of 30 | 42.06 |
| Compensated, no training | 2.65 | 1.07 | 3.93 | 7 of 7 | 14 of 30 | 6.56 |
| Rounding, then 76,800 tokens of training | 3.18 | 5.98 | 10.63 | 7 of 7 | 30 of 30 | 43.22 |
| Compensated, then 76,800 tokens of training | 1.68 | 1.11 | 2.84 | 7 of 7 | 30 of 30 | 6.40 |

One kind of matrix rounded alone, everything else original, KL: query 2.72, key 2.16, attention output 2.76, value 4.98, gate 7.22, up 12.09, down 12.60.

- Under plain rounding errors compound. A single kind of feed-forward matrix, rounded alone, is enough to collapse the model.
- In every student that works, errors cancel, because the parts were fitted to each other's errors. Putting any one kind of original matrix back makes it worse, 7 of 7 in three students. After training, putting any one block back makes it worse in 30 of 30. The whole body's KL is a fraction of the sum of its single-block KLs.
- A swap test on a working student therefore measures how tightly the parts are fitted to each other, not which part is bad. Keeping selected blocks in full precision is not a free rescue: everything around them has to be refitted. The open ternary pipeline reports the same thing from the other side: refitting scales toward the original weights destroyed its conversion (section 2I).
- The damage is in the feed-forward matrices. With them restored and attention still binary, the untrained compensated student scores 24.9% accuracy against 16.7% with the whole body binary. The round-to-nearest sweep on Qwen3.5-9B ranks the same way (section 2I).
- For LFM2 (section 2F): 64% of its weights are feed-forward matrices of the same form, and its convolution blocks add a second gated product. It has less of the kind that converts easily, attention, 5% against 20%. The proxy says LFM2 is no easier per weight than a Qwen-style decoder, and its hard part is the same kind. This is a prediction from another model, not a measurement on LFM2.

**Retention against training tokens (U2, `smol_train.py`).** Binary body, embedding and gains untouched, loss KL to the teacher over the whole vocabulary, Adam, 512 tokens per step, 87,936 distinct training tokens, one seed. Learning rate chosen per start from three values at 25 steps.

| Processed tokens | From plain rounding: KL, agreement, accuracy, retention | From the compensating start: KL, agreement, accuracy, retention |
|---|---|---|
| 0 | 10.57, 6.7%, 3.5%, 10% | 2.76, 31.5%, 16.2%, 48% |
| 4,096 | 7.62, 0.7%, 0.6%, 2% | 2.38, 30.9%, 16.4%, 49% |
| 12,800 | 5.04, 5.0%, 3.4%, 10% | 2.11, 33.6%, 17.0%, 50% |
| 38,400 | 3.65, 16.9%, 9.5%, 28% | 1.82, 36.4%, 19.0%, 56% |
| 76,800 | 3.15, 20.7%, 11.1%, 33% | 1.70, 37.9%, 19.5%, 58% |
| 153,600 | | 1.61, 39.0%, 20.7%, 61% |
| 230,400 | | 1.56, 40.3%, 22.0%, 65% |

- The compensating start is worth more than the whole training budget tested: plain rounding after 76,800 tokens is still below where the compensating start begins with none.
- From the compensating start the curve is still rising at the end, about 3.7 points of retention for each of the last two steps in token count.
- At these budgets few signs move, 0.2% in either run against the 26% the training-free conversion had already flipped, and those few matter. Three runs from the identical binary start, same scale learning rate, scored at 38,400 tokens: latent magnitudes restored from the teacher KL 1.82 and accuracy 19.0% (0.06% of signs changed); constant latent magnitudes, which lets no sign change and so trains scales only, 1.97 and 17.4%; restored magnitudes with a ten times larger sign learning rate 2.02 and 18.8% (0.54% changed). The state used to train a binary model is a factor of its own, separate from the binary model it starts as, as an outside reviewer found on small decoders and as S70 argues: latent magnitudes act as inertia against sign changes.
- Which signs changed, and what they are worth (`smol_signs.py`, `smol_zero.py`). The 66,220 signs changed by 38,400 tokens of training are 0.06% of the body, spread evenly over all seven kinds of matrix, and every one sits on a weight the teacher holds at or near zero: 17% on exact zeros of the 4-bit teacher, the rest at no more than 1.4% of their group's mean magnitude. These are signs the teacher gives no information about. Put into the untrained start with its scales untouched, they alone take KL from 2.76 to 1.88, against 1.97 for training the scales alone and 1.82 for both together. Frozen and followed by scale training on the same 38,400 tokens they reach 1.77. Undoing them one kind of matrix at a time costs 0.002 to 0.095 each and undoing the last ten blocks' share costs 0.29, so the gain is spread over many coordinated changes, not carried by a few.
- They cannot be picked in one pass (`smol_signs2.py`, `smol_freesigns.py`). Twenty-one ways of choosing signs to flip from the loss gradient at the start model, accumulated over 12,288 tokens, all made the model worse than leaving it alone: ranked by first-order gain over all weights or over the smallest quartile (KL 32 to 100), with a diagonal curvature term (31 to 118), or restricted to the near-zero weights (2.9 to 33), even where up to 66% of the chosen flips matched the ones training made. The same number of near-zero signs flipped at random costs far less (3.5 against 33). Flips chosen together from one gradient move together in the steepest directions and overshoot. The useful changes have to be found in sequence, each after the others have moved, which is what training does.
- These budgets are four orders of magnitude below published binary ones per weight (about 0.002 processed tokens per body weight here against about 10 for 13.5 billion tokens on a 1.4 billion weight body), so this is the start of the curve and says nothing about where it ends.
- The embedding is untouched here, as in the published 89% result. One seed and one learning rate per start; held-out accuracy carries a standard error of 0.6 points.

**Metric ranking among trained checkpoints (U3, `smol_u3.py`).** Rank correlation with next-token accuracy:

| Set | Checkpoints | KL | Agreement | Perplexity |
|---|---|---|---|---|
| All trained | 20 | 0.96 | 1.00 | 0.96 |
| From the compensating start | 11 | 0.99 | 0.99 | 0.99 |
| From plain rounding | 9 | 0.65 | 0.98 | 0.65 |
| Accuracy of 16% and above | 8 | 0.99 | 0.97 | 0.99 |

- Agreement ranks as accuracy does in every set. KL fails in the rounding family, where early training lowers KL from 10.6 to 7.6 while accuracy falls from 3.5% to 0.6%.

**Weight fingerprints of students whose conversion is known (U4, `smol_forensic.py`).**

| Student | Signs changed against the teacher | By quartile of original magnitude in the group, smallest to largest | Stored scale over the group's mean magnitude |
|---|---|---|---|
| Compensated, no training | 26.1% | 36.9%, 30.1%, 23.1%, 14.2% | 0.93 |
| Compensated, then 230,400 tokens | 26.1% | 37.0%, 30.1%, 23.1%, 14.2% | 0.93 |
| Rounding, then 76,800 tokens | 0.2% | 0.9%, 0.0%, 0.0%, 0.0% | 1.00 |
| Released 1-bit Bonsai 1.7B, as reported | 28.4% | not reported | 2.26 |

- The training-free compensation reproduces the share of changed signs in the released model and not its scales. Its scales sit just under the mean magnitude; the released model's are 2.26 times it. No conversion run here or by the outside reviewer (1.01 to 1.41 on its small decoders) produces that ratio. A least-squares fit of scales to original weights cannot exceed 1, so the released scales were not fitted to the weights. A fit to layer outputs can exceed 1, as the reviewer's own runs show, because the best scale for fixed signs is `b'Cw / b'Cb` under the input second moment `C`, and scale can also be traded between neighboring matrices. The ratio alone therefore does not identify the mechanism.
- Short training changes only the smallest weights' signs. Compensation changes signs across all magnitudes. The split by magnitude therefore separates the two mechanisms where the total does not, and the total alone says nothing about whether a model was trained: the public report's reading of 71.6% agreement as "no retraining" does not follow.

**Local measures against measured damage (U1).** For rounding one block alone, rank correlation with the measured KL over the 30 blocks: activation-weighted local output error 0.68, rounding weight error 0.18, column spread -0.01. Block 0 has a lower local error than block 10 (0.51 against 0.61) and nine times the damage (KL 6.47 against 0.72). Local error is a partial guide on this model and no guide to the worst case.

**Fitting-set size (U1, `smol_calsize.py`).** The subspace holding 90% of input energy, median over 16 projection inputs: 6.2% of the width when measured on 128 positions, 13.4% on 512, 18.9% on 2,048, 22.1% on 8,192. It captures 58%, 72%, 80% and 82% of held-out energy. A small fitting set overstates redundancy, as an outside reviewer found on small decoders; from about 2,000 positions the estimate is stable on this model, and 18% of held-out energy stays outside it at any size tested.

## 3. What is not known

Each unknown is owned by a checklist item in section 9. None is to be filled by assumption.

| Unknown | Checklist item |
|---|---|
| The training loss, data and token count that reach PrismML's quality | C12 to C16 |
| Whether our harness on Apple Silicon reproduces PrismML's published scores, and by how much it differs | C4 to C7 |
| Peak memory and throughput for full latent-weight training of a 1.7B model in MLX on the M5 Max | C10 |
| Whether stock mlx-lm can load a 1-bit g128 checkpoint without a fork | C8 |
| Whether EvalScope, or another harness, can score a model served from MLX or llama.cpp on a Mac with rule-based scoring only | C4 |
| Whether Hadamard rotation helps binary weights at small scale. PrismML's rotated releases are ternary only | C17 |
| Whether LFM2's multiplicative gates tolerate low-bit projections | C19 |
| Which LFM checkpoint is the target | C18 |
| Whether PrismML's evaluation hotfix scripts, mentioned in S1 appendix B.5.3, are public | C4 |

## 4. Theory and hypotheses

### 4A. Working theory: conversion is re-parameterization, not approximation

A trained layer produces the same outputs on real inputs for a whole family of weight settings, because real inputs do not excite every direction. One-bit conversion works by moving to the member of that family whose entries already sit near plus or minus one scale per group, and snapping there. Rounding the existing weights approximates the wrong object.

The governing quantity is **redundancy**: weights per row divided by the number of input directions the data really uses.

- **Existence.** For a row of width `d` whose inputs span `k` directions, split into `G` scale groups, an exactly equivalent row exists with at least `d - k + G` entries at their group's maximum magnitude. This follows from counting active constraints at a vertex of the linear program "minimize the sum of group maxima subject to equal outputs". Confirmed numerically in section 4B. The count assumes inputs confined exactly to `k` directions. Real inputs have a spectral tail, and section 4B shows that the benefit then depends on how fast the spectrum decays, because an equivalent row carries most of its energy in the lightly used directions.
- **Prior results it joins.** Minimum infinity-norm representations of a vector in an overcomplete system have entries of nearly equal magnitude and are less sensitive to element-wise quantization (S15). Noise-shaping quantization of a trained layer has error that decays with layer width (S16). Stochastic mirror descent on an overparameterized model converges to the global minimum closest to its start under the chosen potential, and a large-q norm potential stands in for the infinity norm (S14, S17). PrismML's founders wrote S14 and S17, and S18 reviews mirror descent inside a one-bit analysis.
- **The Caltech mechanism is the same object, reached by training.** The linear program in the existence argument minimizes the sum of group infinity norms subject to equal outputs. The rigid-cage potential of S37 is the infinity norm plus a small ridge term, and mirror descent started at zero converges to the fitting solution that minimizes its potential (S14). Section 4B confirms that cage mirror descent, trained only on outputs, lands on the linear program's solution. A linear program cannot be run on a network. Mirror descent can.
- **From a pretrained start, the force that works is the wall moving inward.** Mirror descent stays as close to its start as the potential allows. A pretrained model already fits, so from that start the cage alone moves nothing. A pressure that pushes each weight's magnitude toward its group's mean, which is what a kurtosis term does, ends on exactly the signs the weights started with, because zero repels in both directions and no weight ever crosses it (section 4B: zero flips in every run). Lowering the cap is different. Weights that reach the cap become binary, and the fit pushes the remaining free weights, through zero where needed, to compensate. This is the trade of fit against potential in the regularized form of S37. Each step of it is a convex problem for a single layer, so the result does not depend on the optimizer or the seed.
- **Every training objective scores the whole converted model.** A good binary row is built from large individual weight errors that cancel. If a training step makes a random subset binary, with probability `p` each, the expected error is `p^2` times the fully binary error plus `p(1-p)` times the sum of the individual errors, an exact identity for additive errors. The second term rewards staying close to the original weights, which is the rounding objective. Section 4B shows it shrinking a 1.9 to 8.3 times advantage of the better row to between 0.97 and 1.40. The same reasoning applies to any schedule that scores one part's error before its partners are converted. Candidates A, D and G score the whole model at every step. Candidate F is the one exposed, and C49 measures by how much.
- **What it explains in section 2.** Retention rising with model size (2C). The fingerprint of the released 1.7B binary weights, about 28% of signs flipped against the base and group scales about 2.26 times the naive mean (S19): a weight-rounding method would show no flips and a ratio of 1. PrismML's full precision list (2A): a 4-tap convolution kernel, one-value-per-direction norm weights and 48-wide state projections are all tensors with almost no redundancy.
- **Where the pressure should land.** An independent test found ternarizing only the MLP far more damaging than ternarizing only attention (S20), and PrismML's largest losses are on knowledge benchmarks (S5 section 6). Under this theory both point at the MLP as the low-redundancy part. This is to be measured, not assumed (C28).

### 4B. Toy evidence

Seventeen toy scripts, and six scripts on real weights described in section 2J. Seeds are stated per script. One of them trains a small real network. They use synthetic weights and inputs, so they test the mechanism and nothing about real models.

`scripts/toy/exp_nullspace.py`: one row of width 512, four scale groups of 128, inputs confined to `k` directions, error measured on held-out inputs.

| Redundancy `d/k` | Entries at plus or minus scale | Naive sign error | Equivalent-then-snap error |
|---|---|---|---|
| 1.14 | 13.3% | 0.74 | 1.34 |
| 1.33 | 25.8% | 0.72 | 0.90 |
| 2 | 50.8% | 0.76 | 0.46 |
| 4 | 75.8% | 0.75 | 0.21 |
| 8 | 88.3% | 0.70 | 0.11 |
| 16 | 94.4% | 0.70 | 0.07 |

- The saturated fraction equals `(d - k + G) / d` in every run.
- Naive error is flat near 0.7 at every redundancy. Equivalent-then-snap error falls with redundancy and is 3.5 times lower at 4x and about 10 times lower at 16x.
- Below about 1.33x redundancy, equivalent-then-snap is worse than naive. Low-redundancy tensors must not be converted this way.
- The equivalent rows flip 30% to 54% of signs against the original row.

`scripts/toy/exp_gain.py`: eight residual blocks with random weights, gated (`silu(a) * b`, three matrices in a product) and ungated (two matrices).

| Path | Scale rule | Block contribution kept | Final relative error |
|---|---|---|---|
| Gated | error-minimizing | 0.25 | 0.84 |
| Gated | gain-preserving | 1.03 | 1.80 |
| Ungated | error-minimizing | 0.39 | 0.74 |
| Ungated | gain-preserving | 1.02 | 1.25 |

- Naive snapping shrinks each matrix's signal to `(E|w|)^2 / E[w^2]`, which is `2/pi = 0.637` for Gaussian weights. Three matrices in a product give `0.637^3 = 0.26` and two give `0.41`. Measured: 0.25 and 0.39.
- A naively snapped gated network therefore keeps about a quarter of every block's contribution. The output is mostly the residual stream passing through.
- Restoring the gain through the scale alone made total error worse. The idea of a gain-preserving scale as a better starting point is rejected by this test: the shrinkage protects the output while the noise is unshaped.
- Derived prediction for LFM2: its convolution block uses one projection three times in a product, then an output projection, so naive snapping should keep about `0.637^4 = 0.16` of each block's contribution. To be measured on the real checkpoint (C29).

`scripts/toy/exp_twosided.py`: a 16 by 96 matrix, inputs confined to `k_in` directions, downstream reading `k_out` output directions, error measured as read downstream.

| Input redundancy | Output redundancy | Entries at plus or minus scale | Count predicts | Naive error | Equivalent-then-snap error |
|---|---|---|---|---|---|
| 2 | 1 | 53.1% | 53.1% | 0.61 | 0.44 |
| 2 | 2 | 77.8% | 78.1% | 0.61 | 0.27 |
| 2 | 4 | 88.5% | 90.6% | 0.58 | 0.28 |
| 4 | 1 | 78.1% | 78.1% | 0.61 | 0.21 |
| 4 | 2 | 90.1% | 90.6% | 0.57 | 0.14 |
| 4 | 4 | 94.8% | 96.9% | 0.61 | 0.18 |

- The two-sided count holds exactly at low redundancy and within 3 points at high redundancy.
- Output-side room cut the error by about a third going from 1x to 2x. Going from 2x to 4x did not help. Input-side redundancy is the stronger lever in this test.

`scripts/toy/exp_exact.py`: 24 sign weights, inputs of rank 2, every one of the 2^24 sign vectors enumerated, agreement with the full precision row's output sign computed analytically. Mean of five seeds.

| Tail variance per unused direction | Naive signs | Greedy search | Best of all sign vectors |
|---|---|---|---|
| none | 80.95% | 99.67% | 100.000% |
| 0.1% of total variance | 79.60% | 96.40% | 97.33% |
| 0.1% of a used direction | 76.39% | 92.20% | 93.59% |
| 1% of a used direction | 74.04% | 87.81% | 88.92% |

- With an exact null space, a perfect binary row exists and greedy search nearly finds it.
- A tail of 0.1% per direction costs 6.4 points of agreement even for the best possible sign vector. The limit there is existence, not the optimizer: greedy is within 1.4 points of the true optimum in every row.

`scripts/toy/exp_realistic.py`: one row of width 1024, eight groups of 128, inputs with a power-law spectrum and no exact null space. Median relative output error over three seeds.

| Spectrum exponent | Directions holding 90% of energy | Naive signs, magnitude scales | Naive signs, jointly solved scales | Optimized signs, jointly solved scales |
|---|---|---|---|---|
| 0.0 | 922 | 0.60 | 0.60 | 0.60 |
| 0.5 | 834 | 0.60 | 0.60 | 0.53 |
| 1.0 | 483 | 0.65 | 0.60 | 0.41 |
| 1.5 | 40 | 0.52 | 0.34 | 0.15 |
| 2.0 | 6 | 0.62 | 0.25 | 0.09 |

- With a flat spectrum nothing helps, and the error equals the theoretical value `sqrt(1 - 2/pi) = 0.603` for sign binarization of Gaussian weights.
- Solving a row's group scales jointly against the input covariance is a closed-form step. It gives nothing on flat spectra and cuts error by a third to a half on concentrated ones.
- Sign optimization within one layer leaves an error of 0.41 at exponent 1.0. Layer-local conversion is near lossless only when the real spectrum is strongly concentrated. What the real spectra are is the first thing to measure (C28).

`scripts/toy/exp_varpro.py`: two ways to search signs when a row's group scales are solved jointly. "Alternating" improves signs at fixed scales and then re-solves the scales. "Variable projection" judges every candidate flip after re-solving all of the row's scales for that flip.

| Synthetic spectrum exponent | Alternating | Variable projection |
|---|---|---|
| 0.5 | 0.560 | 0.559 |
| 1.0 | 0.377 | 0.368 |
| 1.5 | 0.186 | 0.172 |
| 2.0 | 0.097 | 0.067 |

On a trained network (scikit-learn digits, layers 64, 256, 128, 10; the 128 by 256 middle layer converted at one FP16 scale per 128 weights; five train and test splits; 540 held-out images each; teacher accuracy 97.85%):

| Method | Agreement with teacher | Accuracy | Layer output error |
|---|---|---|---|
| Naive | 98.48% | 97.19% | 41.29% |
| Alternating | 99.52% | 97.74% | 6.84% |
| Alternating, best of 8 restarts | 99.44% | 97.70% | 6.46% |
| Variable projection | 99.59% | 97.93% | 5.64% |

- Variable projection gave the lowest layer error in every condition, by 1% to 31% on synthetic spectra and 13% against the 8-restart control on the trained network.
- Its agreement gain over the 8-restart control was 0.15 points with a standard deviation of 0.24 across five splits, which is not distinguishable from zero.

`scripts/toy/check_radix_package.py`: a check of an outside proposal, "radix operator encoding". An attention head's value and output projections act as one operator, their product. If the operator only needs `K` directions, the remaining intermediate channels can repeat a direction at scales 8, 4, 2, 1 and so act as digits, giving each coefficient `128 / K` bits with every weight still binary and no added computation. The proposal's own code and result files were read, its reported numbers matched its files, and a subset re-run reproduced them. Its code was then run on spectra its experiments did not include. Relative operator error for two 128 by 128 binary factors:

| Input spectrum | Naive, each factor alone | Factors optimized jointly | Radix encoding then refinement |
|---|---|---|---|
| 8 directions, no tail (its files) | 77% | 3.8% | 0.008% |
| 8 directions, tail of 0.01% (its files) | 77% | 6.1% | 4.0% |
| 8 directions, tail of 1% (its files) | 77% | 28.1% | 34.6% |
| power law, exponent 1.0 (three seeds) | 75% to 78% | 34% to 35% | 44% to 45% |
| power law, exponent 1.5 | 72% to 80% | 25% to 26% | 27% to 30% |
| power law, exponent 2.0 | 70% to 82% | 15% to 17% | 13% to 15% |
| power law, exponent 3.0 | 69% to 84% | 5.8% to 7.2% | 3.3% to 4.3% |

- Optimizing the two factors as one operator cuts error from about 77% to between 4% and 35% in every condition. Naive conversion of each factor alone is the wrong starting point for attention pairs.
- Radix encoding beats joint optimization only when the spectrum is very steep: exponent 2 or more, or an exact low-rank input with no tail. Any tail at all removes its advantage.
- In the proposal's trained test, a two-block vision transformer on digits, using statistics of the attention-mixed inputs instead of raw token inputs raised agreement with the teacher in all three comparisons (99.41% against 98.00%, 99.19% against 98.44%, 98.89% against 97.19%). That step is exact by linearity: the value projection only ever acts on attention-weighted mixtures of tokens.
- The same trained test cannot speak to LLMs on rank. Its tokens are four-pixel patches, so its activations cannot exceed a handful of directions by construction.
- A defect in the proposal's code: the digit limit per direction is not enforced, which overflows at 4 directions and spends about a quarter of the channels on digits below FP16 resolution at 8.

`scripts/toy/exp_cage.py`: the row and groups of `exp_nullspace.py`. Per group, potential `||w||_inf + (eps/2)||w||^2`. The inverse map was derived here from the convex conjugate: sort the dual magnitudes, the `k` largest all map to one cap `alpha/eps` with `alpha = (sum of the k largest - 1)/k`, the rest map to `x/eps`, and a group whose dual magnitudes sum to 1 or less maps to zero. This matches equation 28 of S37 and round-trips to machine precision. Mirror descent on output error only, `eps = 0.003`, 300,000 steps, medians over seeds 0, 1, 2.

| Redundancy `d/k` | At cap: linear program | At cap: cage from zero | Snap error: linear program | Snap error: cage from zero | Group kurtosis: linear program | Group kurtosis: cage from zero |
|---|---|---|---|---|---|---|
| 1.33 | 25.8% | 19.1% | 0.915 | 0.938 | 1.72 | 1.82 |
| 2 | 50.8% | 39.5% | 0.472 | 0.505 | 1.35 | 1.50 |
| 4 | 75.8% | 64.3% | 0.209 | 0.235 | 1.15 | 1.25 |
| 8 | 88.3% | 79.5% | 0.092 | 0.110 | 1.06 | 1.12 |

- Cage mirror descent from zero fits the outputs exactly and reaches nearly the linear program's solution: group caps agree within 0.05 of the mean-magnitude ratio in every run, and per-run snap error is 3% to 37% above the linear program's.
- With `eps = 0.05` the ridge term dominates and only 6% to 35% of entries reach the cap. The ridge weight has to be small against `2 * cap / (group size * mean square weight)`.
- Started from the original row, the weights moved by less than `4e-15` in relative norm in every run. The cage alone does nothing to a model that already fits.
- Group kurtosis, the fourth moment over the squared second moment, is 1 for a group that is exactly plus or minus one value, 1.8 for uniform and 3 for Gaussian. It falls toward 1 as redundancy rises. It gauges how binary a group is and says nothing about whether its signs are good (`exp_pressure.py`).

Fingerprint of the equivalent row against the original, from the linear program rows of the same runs, medians over seeds 0, 1, 2:

| Redundancy `d/k` | Signs flipped against the original | Group cap over the original group's mean magnitude |
|---|---|---|
| 1.33 | 30.7% | 2.52 |
| 2 | 32.0% | 1.47 |
| 4 | 35.7% | 0.96 |
| 8 | 38.1% | 0.67 |
| Released 1-bit Bonsai 1.7B against Qwen3-1.7B (S19) | about 28% | about 2.26 |

- Rounding predicts no flips and a ratio of 1. Re-parameterization predicts flips near 30% at every redundancy and a ratio that falls as redundancy rises. The released weights sit on the re-parameterization side on both counts.
- The ratio depends on the weight distribution chosen for the toy row and on how S19 defines its naive mean, which is confirmed under C7. No redundancy figure for the real model is read off this table.

`scripts/toy/exp_pressure.py`: the row, groups and power-law spectra of `exp_realistic.py`. Every method starts from the original row, which fits exactly, and is scored the same way: take its final signs, solve the eight group scales jointly, report the error. Medians over seeds 0, 1, 2; 10,000 steps per method.

| Spectrum exponent | Original signs | Coordinate descent from original signs | Straight-through, best of five step sizes | Magnitude pressure, plain or under the cage | Cap lowered to 0.8 of mean magnitude, signs taken | Same, then coordinate descent |
|---|---|---|---|---|---|---|
| 1.0 | 0.521 | 0.376 | 0.379 | 0.521 | 0.406 | 0.363 |
| 1.5 | 0.502 | 0.213 | 0.192 | 0.502 | 0.213 | 0.173 |
| 2.0 | 0.170 | 0.083 | 0.075 | 0.170 | 0.133 | 0.056 |

- Magnitude pressure, ramped over six orders of magnitude, flipped no sign in any run under either geometry. It drove every group to kurtosis 1.00 and returned the original signs. A weight distribution that turns bimodal during training is therefore no evidence that useful signs were found.
- Lowering the cap flipped 14% to 20% of signs at a cap of 0.8. Followed by coordinate descent it gave the lowest error of all methods in 9 of 9 runs, by 4%, 10% and 25% against straight-through training at exponents 1.0, 1.5 and 2.0. The cap of 0.8 was picked after seeing the path; a cap of 1.0 wins 8 of 9.
- The straight-through baseline is plain gradient steps with linear decay and scales re-solved every 20 steps. It is a toy baseline, not a tuned one.

Along the cap path, before any snapping, medians over the same runs. Each cell is the share of entries at the cap, then the fit error of that half-binary row:

| Cap over original mean magnitude | Exponent 1.0 | Exponent 1.5 | Exponent 2.0 |
|---|---|---|---|
| 1.75 | 15.6%, 0.135 | 16.6%, 0.048 | 15.2%, 0.010 |
| 1.0 | 45.4%, 0.274 | 46.9%, 0.110 | 43.9%, 0.023 |
| 0.6 | 68.5%, 0.406 | 70.5%, 0.176 | 70.4%, 0.043 |
| 0.45 | 76.1%, 0.477 | 80.4%, 0.220 | 83.4%, 0.060 |
| 0.3 | 86.2%, 0.566 | 89.7%, 0.295 | 93.2%, 0.098 |

- This is the existence claim of section 4A under a spectral tail, as a curve. At exponent 2.0 a row with 83% of its entries on the cap reproduces the output within 6%. At exponent 1.0 there is no cheap point on the curve, and a single row cannot absorb the conversion alone.
- The same curve can be measured on a real network during training, per layer, because the model stays an ordinary full precision model with clipped weights at every step.

`scripts/toy/exp_maskrank.py`: setup of `exp_realistic.py`. Row A is the original signs with jointly solved scales. Row B is coordinate-descent signs with jointly solved scales. Squared errors as a share of the row's output energy; the random-subset objective uses `p = 0.5`, computed from the identity in section 4A and confirmed by sampling 2,000 masks. Seeds 0, 1, 2 in order.

| Spectrum exponent | Fully binary error, A over B | Random-subset objective per weight, A over B | Random-subset objective per group, A over B |
|---|---|---|---|
| 1.0 | 1.89, 2.13, 2.01 | 1.08, 1.10, 1.15 | 1.17, 1.16, 1.24 |
| 1.5 | 2.88, 5.89, 4.04 | 0.97, 1.11, 1.01 | 1.07, 1.45, 0.83 |
| 2.0 | 3.59, 8.25, 7.64 | 0.99, 1.19, 1.40 | 0.70, 1.34, 1.01 |

- A ratio below 1 means the objective prefers the worse row. That happens in 2 of 9 runs at each mask level, and in the other runs the better row's advantage is almost erased.
- In seed 0 the sum of individual weight errors is 0.28 to 0.49 of the output energy for both rows, against 0.006 to 0.27 for the fully binary error. Under random subsets the term that is unrelated to the final model dominates the objective.

`scripts/toy/exp_scalesplit.py`: setup of `exp_realistic.py`, with the same 1.125 bits per weight spent as 128 signs and a 16-bit scale, 64 signs and an 8-bit scale, 32 and 4-bit, or 16 and 2-bit. Scales are stored on a log grid over the row's own range. Medians over seeds 0, 1, 2.

| Spectrum exponent | 128 with 16-bit | 64 with 8-bit | 32 with 4-bit | 16 with 2-bit |
|---|---|---|---|---|
| 1.0 | 0.373 | 0.375 | 0.372 | 0.379 |
| 1.5 | 0.259 | 0.255 | 0.247 | 0.253 |
| 2.0 | 0.114 | 0.123 | 0.117 | 0.128 |

- The log grid's two endpoints are stored per row, 32 bits on a 1024-wide row, so the split layouts sit at about 1.156 bits per weight here. That favors them, and they still show no gain.
- With unstructured Gaussian weights, halving the group at 8-bit scales changes nothing measurable. Groups of 32 with 4-bit scales gain 5% at one exponent. Two-bit scales lose what the smaller groups gain.
- The weight-space gain from splitting a group is exactly `(n/4)(a - b)^2` for half-group mean magnitudes `a` and `b`. The toy weights have `a` near `b` by construction. Real weights may not, which C50 measures.

`scripts/toy/exp_multilayer.py`: a 64-256-256-256-10 ReLU network trained on the digits set. The two 256 by 256 matrices are converted to sign and one scale per row and group of 128; everything else is frozen in full precision. Students match teacher logits on noised training inputs for 3,000 steps and are scored on held-out inputs. Seeds 0, 1, 2 in order.

| Arm | Relative logit error | Agreement with teacher's top class |
|---|---|---|
| Original signs, group-mean scales | 0.676, 0.688, 0.682 | 0.985, 0.977, 0.988 |
| Straight-through, best of three step sizes | 0.017, 0.019, 0.017 | 0.998, 1.000, 0.997 |
| Shrinking cage for 80% of steps, then straight-through | 0.021, 0.023, 0.021 | 0.995, 0.998, 0.995 |
| Shrinking cage, signs taken with no final stage | 0.267, 0.262, 0.267 | 0.988, 0.987, 0.990 |

- Straight-through training won 3 of 3, by about 20%. The single-row advantage of the cap path did not carry to a nonlinear network with two converted layers at equal steps.
- At the end of the cap path 68% of weights sat on the cap, 18% of signs had flipped, and the clipped full precision model's error was 0.036 to 0.044, already above the straight-through result.
- Both trained arms recover the teacher to within about 2%, so this network is easy to convert and the test separates methods only weakly.

`scripts/toy/exp_penalty.py`: setup and scoring of `exp_pressure.py`, from a fitted start. Each group is normalized by a cap equal to its original mean magnitude and boxed to plus or minus 1, and the penalty `g - sqrt(g) * ||u||_2` is ramped over six orders of magnitude. The penalty is zero only where every entry is plus or minus 1. Seeds 0, 1, 2 in order.

| Spectrum exponent | Coordinate descent from original signs | Penalty signs | Penalty signs, then coordinate descent | Signs flipped by the penalty |
|---|---|---|---|---|
| 1.0 | 0.376, 0.357, 0.449 | 0.358, 0.339, 0.418 | 0.354, 0.334, 0.412 | 11% to 12% |
| 1.5 | 0.200, 0.200, 0.302 | 0.162, 0.170, 0.234 | 0.152, 0.160, 0.228 | 10% to 12% |
| 2.0 | 0.141, 0.051, 0.094 | 0.120, 0.042, 0.085 | 0.093, 0.037, 0.064 | 6% to 7% |

- Every weight ended on a vertex in every run, so nothing is left to snap. The penalty's signs alone beat coordinate descent from the original signs in 9 of 9 runs, and by 6% to 34% after a coordinate-descent pass.
- Its push on a weight is proportional to that weight, so small weights are left to the loss. The magnitude pressure of `exp_pressure.py` pushes small weights hardest, which is why it returned the original signs.
- With the cap at twice the mean magnitude the result is worse than coordinate descent in 9 of 9 runs. The cap has to sit near the final scale.

`scripts/toy/exp_vertex_ml.py`: the two-layer network of `exp_multilayer.py`, same teacher, data, scoring and step count. The vertex penalty of H21 runs for 80% of the steps with exact gradients, then a straight-through stage for 20%. Seeds 0, 1, 2 in order.

| Arm | Relative logit error | Agreement with teacher's top class |
|---|---|---|
| Straight-through, best of three step sizes | 0.017, 0.019, 0.017 | 0.998, 1.000, 0.997 |
| Vertex penalty, then straight-through | 0.015, 0.016, 0.015 | 0.998, 1.000, 0.998 |
| Vertex penalty alone, no straight-through at any step | 0.020, 0.020, 0.019 | 0.995, 1.000, 0.995 |

- The penalty followed by a short straight-through stage beat straight-through training in 3 of 3 runs, by 12% to 16%. Alone, with exact gradients throughout, it put every weight on a vertex, flipped 12% to 13% of signs, and landed within 5% to 18% of straight-through training.
- The network is easy, both arms' best step size sat at the edge of the grid in most runs, and the margin is small. This shows the penalty survives a nonlinear network where the shrinking cage did not; it does not show an advantage on a language model.

`scripts/toy/exp_equivalence_note.py`: two tests, setup of `exp_realistic.py`. Seeds 0, 1, 2 in order.

Free column factors. A matrix of 32 rows whose columns differ in typical magnitude by a log-normal factor, spectrum exponent 1.5. A function-preserving gauge moves a per-column factor into the neighbouring layer's rows, where the group scales absorb it, so the effective matrix is sign times row-group scale times column factor at no stored bits. Column factors are the closed-form additive fit of log magnitudes.

| Column spread | Sign and row-group scales | With free column factors |
|---|---|---|
| 0 | 0.442, 0.480, 0.475 | 0.450, 0.469, 0.479 |
| 0.5 | 0.478, 0.489, 0.520 | 0.387, 0.405, 0.419 |
| 1.0 | 0.653, 0.606, 0.650 | 0.414, 0.427, 0.383 |

- Error falls 17% to 19% at a spread of 0.5 and 30% to 41% at 1.0, in 6 of 6 runs, and is unchanged with no spread. The gain exists only where real columns differ in magnitude, which C67 measures.

`scripts/toy/exp_colscale.py`: the column-factor setup above, comparing two ways to get the factors: the additive fit of log magnitudes, and the leading singular component of the absolute weights per group of 128 columns, which S55 proves is the exact weight-space optimum for a sign matrix times a rank-1 magnitude matrix, with error equal to the squared norm minus the squared leading singular value of the absolute weights. S55 states it for a whole matrix; here it is applied to each block of rows by 128 columns. Seeds 0, 1, 2 in order; function error, then weight-space error.

| Column spread | No factors | Log fit | Singular component |
|---|---|---|---|
| 0.5, function | 0.536, 0.511, 0.520 | 0.467, 0.438, 0.430 | 0.463, 0.428, 0.431 |
| 1.0, function | 0.639, 0.612, 0.650 | 0.427, 0.442, 0.419 | 0.419, 0.434, 0.411 |
| 0.5, weights | 0.715, 0.712, 0.710 | 0.598, 0.595, 0.596 | 0.590, 0.588, 0.590 |
| 1.0, weights | 0.876, 0.859, 0.888 | 0.554, 0.568, 0.543 | 0.535, 0.559, 0.533 |

- S55 analyzes this scaling and never trains with it. It also shows that for unstructured Gaussian entries the leading singular vectors are nearly constant and capture 2/pi of the energy, the same as one scalar, which is the zero-spread row above. Any gain therefore rests entirely on real weights having column structure (C67). Its own post-training 1-bit result on ResNet-18 is 0.1% top-1, against 66.1% with training.
- The singular component gave lower weight-space error than the log fit in 9 of 9 runs and lower function error in 8 of 9, by 1% to 3%. Having column factors at all is the large effect; which fit is used is a small one.

Commit and compensate. Weights are committed one at a time to the nearest vertex, always the one whose commitment leaves the least error after the free weights compensate optimally. For one linear row this is exact, and it is the ordering of Optimal Brain Quantization.

| Spectrum exponent | Coordinate descent from original signs | Commit and compensate | Commit and compensate, then coordinate descent |
|---|---|---|---|
| 1.0 | 0.376, 0.357, 0.449 | 0.496, 0.472, 0.619 | 0.378, 0.359, 0.439 |
| 1.5 | 0.236, 0.281, 0.219 | 0.425, 0.568, 0.444 | 0.251, 0.269, 0.228 |
| 2.0 | 0.117, 0.069, 0.158 | 0.166, 0.167, 0.219 | 0.101, 0.072, 0.134 |

- Its signs were worse than plain coordinate descent in 9 of 9 runs. After a coordinate-descent pass it was better in 5 of 9 and worse in 4, with no consistent gain.

`scripts/toy/exp_offset.py`: one row of width 1024 with eight groups of 128, stored as `scale * sign + offset`, which is the two-values-per-group layout MLX already stores at 1.25 bits per weight. The offset multiplies the sum of the group's inputs, so each group supplies one full precision direction. Inputs follow a power-law spectrum. Median error over three seeds; single rows are noisy.

| Spectrum exponent | Energy in the top 8 directions | Sign and scale | Offset added, basis left alone | Offset added, basis aligned first |
|---|---|---|---|---|
| 0.5 | 7% | 0.60 | 0.58 | 0.57 |
| 1.0 | 36% | 0.65 | 0.66 | 0.47 |
| 1.5 | 76% | 0.48 | 0.55 | 0.33 |
| 2.0 | 93% | 0.53 | 0.55 | 0.23 |

- A free offset in an arbitrary basis did nothing measurable.
- Rotating first, so the highest-energy input directions land on the group-sum directions, gave the lowest error in all 12 runs, and the gain grows with how concentrated the input energy is.
- The rotation used is a function-preserving change of basis. Whether real residual streams are concentrated enough is measured under C28.

### 4C. Hypotheses

Each is written so a result can prove it false.

- **H1, format.** The linear weights of Qwen3-1.7B can be moved to sign plus one FP16 scale per 128 weights, with training, such that the suite score is statistically non-inferior to PrismML's released 1-bit Bonsai 1.7B. False if no recipe in section 2E, or combination of them, reaches non-inferiority under the protocol in section 6.
- **H2, recipe.** Distilling from the full precision original into latent weights is sufficient for H1. Eight candidates are raced: (A) straight-through training, BitDistill style; (B) progressive squeeze, BinaryLLM style; (C) sign-value decomposition init, OneBit style; (D) straight-through training with the Hadamard rotation inside the training loop, which an independent test found cut the ternary perplexity ratio on a 1.7B model from about 2.09 to about 1.37 times the teacher's, and to 1.14 with learning-rate decay (S20); (E) migrate-then-snap, defined in H8; (F) block-wise conversion with error feedback, defined in H10, with and without the on-policy stage of H19; (G) the shrinking cage, defined in H20; (H) the vertex penalty, defined in H21. False if all eight stay below the answer key.
- **H3, rotation.** A fixed Hadamard input rotation raises retention at the same bit rate, for binary and for ternary. False if the paired difference with and without rotation has a 95% confidence interval that includes zero or is negative.
- **H4, transfer.** The recipe that wins on Qwen3-1.7B, applied to LFM2 with no change to the recipe, reaches retention within the margin of its Qwen retention. This is the formula claim. False if LFM2 retention falls below Qwen retention by more than the margin. The result is graded: same recipe with only shape-dependent settings succeeds; architecture-specific initialization was needed; optimizer or data had to be retuned; only Qwen succeeds. Only the first is the formula claim. Pretraining extent is reported to change post-training quantization damage, and the two families differ in it (Qwen3 reports 36 trillion pretraining tokens; LFM2's figure is to be confirmed at source), as well as in tokenizer, data and training objective, so a failure is not attributed to architecture alone. A cleaner test of the pretraining effect is one architecture at several published pretraining checkpoints. Batch 7 (`docs/research/batch-7-findings.md`): the target is the LFM family at two points, LFM3-1.7B and LFM2-1.2B, pending the owner's choice; LFM3-1.7B matches Qwen3-1.7B in size, width and head size. "No change to the recipe" means the same losses, schedule, token count, estimator and scale rule, with data generated by each model's own teacher in its own formats. Seven arms attribute a shortfall to the convolution blocks, the embedding, post-training, the design generation, the data or the tuning (section 4G). After the comparison (`docs/research/batch-7-comparison.md`): the claim is tested as an equivalence, two one-sided tests against a margin of five points with paired resampling of questions that keeps teacher and student scores of both models together; a point estimate inside the margin with an interval that crosses it is inconclusive. The step threshold on LFM is computed from the LFM teacher's own scores on the ruler, half its mean summed over ten tasks, and is not the 29.1 points of the Qwen table. Which settings count as shape-dependent, and whether a rule computed from the teacher's statistics is allowed, is fixed in writing before the Qwen recipe is frozen. Neither LFM chat template inserts a default system message, and the two generations write tool calls differently (a Python-style list in LFM2, XML blocks in LFM3); the ruler fixes the system text and parses each model's own call syntax. On PrismML's harness LFM2-1.2B in 16 bits scores 41.08 on the ten benchmarks (52.9, 23.5, 25.4, 77.5, 27.7, 62.2, 42.2, 36.0, 37.0, 26.4 in the order of the Qwen table): a step of five points is 20.5 summed points and 70% retention is an average of 28.8. Two of the ten, GPQA Diamond and MuSR, are at or under chance for this teacher, so retention on LFM2-1.2B is also reported with those two set apart.
- **H5, exceptions.** In LFM2, keeping depthwise convolution kernels and normalization weights in FP16 is enough. The projections around the gates can be low-bit. False if an ablation shows the gate projections must stay in full precision to reach H4. Batch 7: every published low-bit model with a block of this shape (three Mamba models at two and three levels) keeps the depthwise convolution in full precision and converts both projections; none converts the embedding. Odds that kernels and normalization gains are the only exceptions needed: 60% (`docs/research/batch-7-findings.md`, sections 3D and 4D). After the comparison: the reference runtime's quantizer skips the short-convolution kernel by name at every width, and its 1-bit type is 18 bytes per 128 weights. The exceptions (depthwise kernels and one-dimensional tensors in 16 bits) are part of the format and are declared before any run, with the true overall bits per weight reported: 1.1266 for LFM2-1.2B, 1.1283 for LFM3-1.7B. A strict arm with the kernels binary is a separate labelled variant (idea I28). PrismML's own hybrid is the nearest precedent and was already in section 2B: Bonsai 2 27B keeps the convolution weights, the recurrence parameters and every normalization weight in full precision, 0.0976% of the language model, where the earlier 27B release had made them three-level.
- **H6, noise fingerprint.** A model converted this way shows the reduced sensitivity to a 4-bit KV cache that PrismML reports (S3 table 6). This is a diagnostic, not a success gate.
- **H7, redundancy law.** A layer's conversion loss is predicted by its measured redundancy: input effective rank against row width, in the rotated basis, on real activations. False if per-layer loss and measured redundancy show no rank correlation on Qwen3-1.7B.
- **H8, migrate-then-snap.** Keep the weights in full precision and train with exact gradients under distillation while pulling each group toward plus or minus its scale, through a mirror-descent update with a large-q group potential or an explicit penalty, in the rotated basis. Snap only after the weights have migrated, then polish. The fraction of weights within a tolerance of plus or minus scale is tracked during migration. False if, at equal training tokens, the snapped model's dev metric is not better than candidate D's. One public attempt at a mirror-map update on ternary weights performed far worse than its control (S20). That attempt was ternary, where a two-point attractor does not fit a three-level alphabet. Binary is the untested case. A published algorithm fits this step: DiscQuant proves that, when the gradients of the end loss are approximately low rank, all but a small number of weights can be moved onto a quantization grid with bounded loss on the true data distribution, and gives a practical rounding method with code (S28). It was demonstrated at 3.25 bits. Its use on a binary grid with group scales is the test here, and its gradient-space formulation replaces the input-only view wherever the two disagree. Section 2G bounds what to expect from this step alone: a mirror-descent parameterization of group-binary codes with cross-layer error compensation, found by jointly optimizing codes and scales on a small calibration set, with no large-corpus training, reached 9.56 times the full precision perplexity on a 1.5B model (S35). Migration is therefore a stage inside full distillation training, never a substitute for it. Batch 8: a published one-shot method trains a small low-rank update on the already rounded model and merges it into the 16-bit weights before rounding, so the model being rounded is one that rounds well; that step alone took a 13B model from perplexity 14.22 to 9.67 at 1.61 bits (S158). Batch 9: NanoQuant's block procedure is a published form of this. After each matrix is converted, the block's unconverted matrices retrain against the full-precision block's output; on Qwen3-8B that step takes perplexity from 206 to 15.07 (`docs/research/batch-9-findings.md`, section 3B).
- **H9, gated blocks.** After naive snapping, each LFM2 convolution block keeps about 0.16 of its contribution and each Qwen3 MLP block about 0.26. False if measured block gains on the real checkpoints differ from these by more than the spread across layers. Batch 7: the block has no nonlinearity and is a cubic polynomial of its input; its exact freedoms are four scale factors per channel, signs included (`docs/research/batch-7-findings.md`, section 4E).
- **H10, depth-wise error feedback.** Convert one block at a time. Each block is trained on the student's own incoming residual stream to reproduce the teacher's outgoing residual stream, so later blocks cancel the error earlier blocks left behind. The residual stream plays the role of the integrator in a noise-shaping loop. Block-wise training of all parameters followed by a short end-to-end pass is established at 2 bits, including a 70B model converted on a single 80 GB GPU with under 3 points of loss (S21). Two consequences are claimed here: only one block needs gradients in memory at a time, and every token supplies a full hidden-vector target at every block instead of one next-token label. False if block-wise conversion with student inputs does not beat end-to-end straight-through training on the dev metric at equal tokens.
- **H11, gauge fixing.** A transformer has exact function-preserving transforms: residual-stream rotation, invertible maps on a value and output pair (within the value space of one key-value head, undone on the columns of every query head that shares it), reciprocal factors on a query and key pair that commute with the position rotation where queries and keys are normalized with learned gains, as in Qwen3, LFM2 and LFM3, and per-channel scaling between the SwiGLU up and down projections (S22, S23). Choosing, before any training, the equivalent model whose weights sit closest to plus or minus group scale costs no data and no accuracy. S22 uses such transforms for 4-bit quantization. Their use as the starting point for binary migration is the test. False if the gauge-fixed start gives no dev-metric gain over the fixed Hadamard start at equal tokens. LFM2's convolution block has its own exact freedom: scaling the three gate branches of a channel by `a`, `b` and `c` and dividing the matching column of the output projection by `abc` leaves the block unchanged, three free numbers per channel. Every transform used is first checked for equal outputs in full precision, including cached decoding, because normalized queries and keys with rotary positions do not survive arbitrary rotations. Where a layer's row scaling is absorbed by its own group scales, the matching column factors of its partner come free: the down projection's columns against the up projection's rows, the attention output projection's columns against the value projection's rows, and LFM2's convolution output columns against its gate rows. The factors have a closed form, the additive fit of log magnitudes, and gave 17% to 41% lower error in the toy wherever columns differed in magnitude (section 4B). A rotation of the residual stream is not used as a folded transform: with a tied embedding and output matrix it must commute with the final normalization gains, which leaves only signed permutations, and published rotation code unties the matrix to get around that. Rotation enters only as a fixed transform applied at run time inside each layer, as PrismML does. A second absorber widens this. The normalization layer ahead of a projection has a full precision gain per channel, and dividing a projection's columns by a factor while multiplying that gain by the same factor changes nothing, which is the scaling used by SmoothQuant and AWQ; AWQ's code divides the normalization weight and multiplies the columns of every projection that shares it (S56). Sign times a rank-1 magnitude is also how OneBit starts, storing and training one value per whole row and one per whole column (S9, S57). The layout here has one scale per row and group of 128 plus the column factor, which contains OneBit's magnitudes as a special case, keeps the original weights as the latent start, and needs no added normalization. What is tested here is getting the column vector at no stored bits inside the g128 layout, and per group. The query, key and value projections share one factor per column because they share a normalization, and so do the gate and up projections. With both absorbers, column factors are available on about 1.41B of Qwen3-1.7B's 1.72B parameters, 81.9%, at no stored bits; the tied embedding and output matrix is not covered. Rotation and absorbed factors combine if their order is kept: store the binary matrix for `W C^-1 R^T`, put `C` into the normalization gain, and apply the rotation after the gain, so the layer computes `Q R C D x`. Nothing extra is stored and the deployed operations are the existing normalization and rotation; FlatQuant uses the same ordering at higher bit widths. On real rows the ordered form with sign search gave 1.5% to 5% lower weight error than rotation alone at the real column spread, and 19% and 41% when the same factors were exaggerated to spreads of 0.5 and 1.0 (section 2J). On the first real weights measured the spread of column magnitudes is 0.12 to 0.23 and column factors gain 1% to 4% in weight space (section 2J), so this is a small free improvement unless Qwen's or LFM2's matrices show more structure. Batch 8: an orthogonal change of basis fitted so rotated rows look two-humped, with no training, took a 13B model from perplexity 21.66 to 10.12 at 1 bit (S155). The paper does not say whether its transform folds into neighbouring weights. Batch 9: a rotation is free only where it cancels. LittleBit-2's sits between two factors; TWLA's stays on the activation path at run time; a single sign matrix has no inside, so only the network's own symmetries are free (`docs/research/batch-9-findings.md`, section 3B). After the batch 9 comparison, the exact conditions (`docs/research/batch-9-comparison.md`, section 4D): a rotation R of the residual stream is absorbed by every untied matrix, but at the output it needs a diagonal gain D' with R D' R^T equal to the final normalization's gain D, which the tied matrix cannot make up; with distinct gains only signed permutations pass. In the feed-forward block a shared reordering of channels and a rescaling of the up branch pass. A map on a query and key pair must commute with the position rotation. After conversion a reordering is free only if it keeps each group of 128 together. Batch 12: Ternix measures shared per-input scales at ternary on Qwen3.5-9B, at a multiply on activations at run time: development KL 0.356 to 0.339 and 1.3 points on six of seven tasks at 5,000 steps (S202). RoleQ places scales per output unit on the matrices that read the residual stream and per input unit on those that write it, a run-time multiply there, and on ternary Qwen3-1.7B takes perplexity from 222 (per output unit) to 136 before training (S197). Under H11 the input factors of the writing matrices are free by absorption.
- **H12, two-sided redundancy.** Error in a layer only matters along input directions the data uses and output directions later layers read, so the free room is `m*d - k_out*k_in` entries for an `m x d` matrix. Toy result in section 4B: the count holds within 3 points, and output-side room lowers error up to about 2x, then stops helping. False on real models if a redundancy measure that includes output sensitivity predicts per-layer loss no better than the input-only measure of H7.
- **H13, bits follow redundancy.** With the redundancy map in hand, the bit budget is assigned per layer: below 1 bit where redundancy is high, ternary where it is low, for the same average. Binarized LLMs have been pushed below 1 bit per weight (S24); that paper's claim that they tolerate random sign flips rests on a figure not available and a table its own text contradicts (`docs/research/batch-11-findings.md`, section 2C). False if the redundancy-assigned model does not beat the uniform 1-bit model at equal bytes with a paired 95% interval that excludes zero. Evidence against: a study tested three ways of locating quantization damage (task circuits, where the model computes, and weight statistics), found none sufficient and the damage diffuse, and concludes that the next bit is better spent globally. Its probe was 4-bit rounding, not trained binary (S44, full read under C52).
- **H14, bigger then shrink.** At a fixed byte budget, converting a larger model beats keeping a smaller one at higher precision. PrismML reports this for ternary (S5 section 6.1) and S21 reports a 2-bit 70B model outscoring a full precision 13B model at lower memory. Under H10, the model that can be converted on one machine is bounded by holding the weights plus one block's gradients, not by end-to-end training memory. To be measured under C10.

- **H15, aligned group offset.** Store `scale * sign + offset` per group and first apply a function-preserving change of basis that puts the highest-energy input directions on the group-sum directions, so those directions are carried in full precision. This costs 1.25 bits per weight, which equals PrismML's shipped MLX packing and exceeds the 1.125 of their GGUF packing, and is always reported at its true rate. The same idea is published for grouped 4-bit activation quantization (S32). False if, on Qwen3-1.7B at equal bytes, it does not beat symmetric binary at 1.25 bits per weight with a paired 95% interval that excludes zero. A low-cost variant, training only scales and offsets on PrismML's frozen binary checkpoint, is run first as a diagnostic of how much loss the full precision side parameters alone can recover. The toy test predicts little from that variant.
- **H16, attention pairs as one operator.** Value and output projections, and query and key projections, are initialized by optimizing each pair jointly against attention-mixed input statistics, not by converting each matrix alone. Factorizing a matrix into two scaled sign matrices is published as a compression method (S36). The use here adds no factor: it uses the pair the transformer already has. Where C28 shows a head's operator spectrum is steep, radix encoding is tried as the initializer for that head. False if, after block-wise training at equal tokens, the joint initialization gives no dev-metric gain over per-matrix initialization. This addresses attention only. The public evidence places most of the damage in the MLP (S20), which has no such linear pair.
- **H19, on-policy healing.** After conversion, train the student on its own generated trajectories with the full precision teacher supplying targets, so supervision lands where the converted model actually drifts. Published at 2 and 3 bits with code, starting from block-wise calibration, with a reported gain of 10.26 points over the strongest compared baseline on Qwen3-8B at 2 bits (S29, S30). A failure-weighted variant samples prompts where teacher and student diverge most and keeps a fixed regression set. Prompts are drawn from sources disjoint from every benchmark. False if on-policy healing does not beat fixed-corpus distillation on the dev metric at equal tokens. Prediction to check: it recovers long-horizon categories more than knowledge categories. A paired-prompt arm is compared inside this stage: prompts that differ in one fact, with an added loss on the difference between the student's and teacher's change in logits. That loss is bounded by twice the sum of the two ordinary losses, so it adds weight and no new constraint, and any gain comes from what the pairs cover.
- **H20, shrinking cage.** Train the full precision weights under distillation from the original, in the rotated basis, with ordinary exact gradients, and after every step clip each group of 128 to a cap that is lowered on a schedule. Weights on the cap are binary with the cap as their scale. Free weights compensate. No straight-through estimator is used until the last free weights are settled, by sign search or a short straight-through polish. Per layer, the share of weights on the cap against the dev metric is logged at every evaluation, which gives the conversion's cost curve while it runs and a per-layer measure of how much converts for free. This is the trade of fit against potential in S37 with the rigid cage, applied per group; S37 states none of per-group caps, rotation or distillation. A magnitude-equalizing term is not used to choose signs (section 4B). False if, at equal training tokens, candidate G does not beat candidate D on the dev metric. Standing after the toy tests: it beat straight-through training on single rows in 9 of 9 runs and lost on a two-layer network in 3 of 3 (section 4B). It stays in the race as one arm and is not the lead candidate. Its per-layer cost curve is kept as a diagnostic whichever arm wins. Prior work, batch 6 (`docs/research/batch-6-findings.md`, section 4C): converting the largest weights first while the rest train with exact gradients is INQ (S130); a per-group penalty on the largest magnitude of language model weights is MagR (S120); the end point for one layer is the minimum-maximum row of S15. The nearest published method is ASkewSGD (S135): each weight is allowed an interval around one of its levels, the interval is annealed toward zero, full-precision weights train by exact backpropagation with no estimator, and signs are taken at the end. On ResNet-18 with binary weights it scores 46.95% on ImageNet against 45.85% for BinaryConnect and 66.39% in full precision; its theorem covers a fixed interval only. It differs from this hypothesis in the constraint (two-sided intervals at fixed levels per weight, where the cage is an upper bound per group whose value is the scale), in having no distillation and no pretrained start, and in scale. A cap per group that descends and serves as the scale, run end to end under distillation, was not found. Two published results weigh against it: random partition relaxation (S131) did best with at least three quarters of the weights quantized from the start, and INQ reports nothing at two levels. The end condition (`docs/research/batch-6-comparison.md`, section 4B): a descending cap does not by itself bring every weight onto it. For the target (1, 0) with independent inputs the best point under a cap c is (c, 0) at every c, and the second weight never reaches the cap. A closure rule is part of the hypothesis: hold each group's Euclidean norm at R and lower the cap to R over the square root of 128, where every magnitude must equal the cap (idea I24). That set is not convex and no convergence result covers it. Before any run of this or another optimizer of our own, two checks on paper: its first update at the teacher is not zero, and its end point is exactly representable in the format. Tokens spent in a closing straight-through phase count against the arm. Batch 9, the two checks (`docs/research/batch-9-findings.md`, section 2C): from the parent the cage starts exactly at the parent and nothing moves until the cap first cuts a weight, since loss and gradient are zero at the teacher; with the fixed-norm closing it ends exactly in the format because a sphere and the cube inside it meet only at corners; the fixed norm is the parent's root-mean-square, 1.25 times the mean magnitude for bell-shaped weights, while both released models store more, so the radius has to be a trained parameter; from a released model it is exact and cannot move a sign without a reopening schedule. ASkewSGD's proof covers a fixed band only and its paper has no scale. After the batch 9 comparison (`docs/research/batch-9-comparison.md`, section 4C): the cage is written as a group norm of sqrt(128) times a trained scale a with every magnitude at most rho times a, rho falling to 1; the nearest point keeps signs and has magnitudes min(c, t |y|) with t by bisection, which clipping then rescaling does not give; while closing, the squared distance to the format is at most 128 c^2 minus r^2.
- **H21, vertex penalty.** Train full precision weights under distillation with exact gradients, each group boxed to its cap, with the penalty `g - sqrt(g) * ||u||_2` ramped up until every weight is on a vertex. The formulation is an exact restatement of the binary constraint and has prior art in binary optimization; its use with group scales and whole-model distillation is the test. It beat sign search on single rows from a fitted start in 9 of 9 runs (section 4B). False if, at equal processed tokens, candidate H does not beat candidate D on the dev metric. On the two-layer network, the test the shrinking cage lost, it beat straight-through training in 3 of 3 runs when followed by a short straight-through stage, by 12% to 16% (section 4B). Used alone it lost in 3 of 3 runs here and in 3 of 3 runs of an independent implementation (2.4% to 2.8% error against 1.7% to 2.1%). Its only supported role is a first stage ahead of straight-through training, and it is not the lead candidate.
- **H22, fixed occupancy.** PrismML's second-generation ternary groups hold exactly 42 zeros of 128 in 96.65% of groups and never more (section 2B). That is a rank rule, not a threshold rule: the 42 smallest latent magnitudes of a group are zero whatever their size. It is not the least-weight-error choice, which has 46% zeros for Gaussian weights. A rank rule keeps every group's code occupancy fixed while training moves the latents, which a per-group threshold does not. Test in the ternary rung: the fixed-count ternarizer against the least-error threshold, same start, same tokens. The binary analogue to test with it: a fixed sign balance per group.
- **H23, outward scales.** The released 1-bit model stores scales 2.26 times the base's group mean magnitude (section 2M), which no fit to weights or to layer outputs produced here. A patent figure shows a matrix trained by mirror descent with two modes at plus and minus 0.03, beside the same matrix trained conventionally with one mode at zero (section 2B). Both fit training that pushes weights outward to a shared magnitude instead of fitting a scale to them. Measured from the patent's drawings, though, that shared magnitude is 1.21 times the conventional matrix's mean magnitude, well short of 2.26 (`docs/research/batch-10-figures-comparison.md`, sections 2 and 8). Not established: a function-space fit and scale traded between neighboring matrices can also raise the ratio. Tests in the audit: the scale ratio by kind of matrix, and how much the stored scales vary within one matrix, against the 15% spread of magnitudes in the patent's figure. A ratio that is large only for query and key matrices would be a free gauge under their normalization; a ratio that is large everywhere is outward training.

Examined and not adopted, with reasons:
- **Starting from PrismML's ternary checkpoint.** The formula must convert a model that has no PrismML release, including LFM2. A ternary stage built by our own recipe remains admissible as a step inside a candidate.
- **Sign repair by searched XOR patches as the route to the target.** The supporting result is five held-out fixes with no breakage among 14 controls, which bounds the regression rate only below about 19%. It is retained as a probe for locating which rows matter.
- **Paired sign flips as a separate method.** It is the same cancellation mechanism as H8, and a synthetic test of it lowered calibration error without lowering held-out error.
- **Sub-1-bit codebooks (S31).** Covered by H13.
- **Exhaustive or clustered exact search over sign configurations.** In the enumeration test, greedy search was within 1.4 points of the true optimum in every condition. The optimizer is not the binding limit at the layer level.
- **Searching for sign configurations that satisfy the teacher's decisions as hard constraints.** Not tractable at this number of variables, and generation by sampling needs the teacher's distribution, not only its top choice. A margin term can be compared against plain distillation inside the healing stage.
- **Choosing rotations by a binary-compatibility criterion on row correlations.** The underlying fact is sound: a rotation preserves the correlations between rows, and sign vectors cannot realize every correlation pattern. Testing a whole matrix against that condition is not computationally practical, and the free transformations of a 1.7B model have about two million parameters against 1.4 billion signs, so they can shape statistics and cannot make the weights binary.
- **Rebuilding MLP or LFM2 gate computations from designed arithmetic circuits of binary neurons.** The identity `SiLU(z) - SiLU(-z) = z` is exact, so two gated neurons can form an exact product feature. Using it requires knowing which function each group of neurons computes. No test of it exists.
- **Ordering the conversion by a controllability analysis.** Untested and costly. Converting single blocks with the rest intact gives the same information empirically.
- **A conversion curriculum that groups components by how their errors interact.** It repairs the penalty that random or sequential partial conversion puts on cancelling errors (section 4A). Candidates that score the whole model at every step do not incur that penalty. The four-way interaction measurement it rests on is kept as a diagnostic (C49).
- **Choosing distillation examples by an experimental-design criterion over parameter-perturbation responses.** No result at language-model scale supports it, and it needs a Jacobian product per candidate example and direction. The failure-weighted sampling of H19 is the simple form. It is reopened if on-policy healing stops improving while the student still fails on categories the sampled prompts cover.
- **Smaller groups with lower-precision scales as the target format.** Same bit rate, no gain on unstructured weights at 64 with 8-bit scales (section 4B), and it leaves the g128 layout that existing kernels load and that T1 requires. C50 measures whether real weights have the within-group structure that would change this.
- **Choosing which weights to commit by how much of their error the rest can compensate.** In the one setting where its linear model is exact it is Optimal Brain Quantization's ordering, and it lost to plain sign search in 9 of 9 toy runs (section 4B). A whole-model version needs sketched Jacobians at every stage. It is reopened only if it shows a tenfold saving in computation at matched quality on the two-layer network, the bar its proposer set.
- **Searching for a different exact parameterization of an isolated block.** An argument from the singularities of SiLU says a same-width SwiGLU block is fixed by its function up to permutation and scaling, and LFM2's gated convolution is likewise recoverable from its operator. Neither argument has had outside review. Both agree with the count in H11: exact freedom is small, and the room is in behavior on real inputs.
- **Fitting only scales or channel coefficients to the teacher's operator in closed form, and sign-parity search inside SwiGLU.** Their proposer's own tests were negative: 91.30% error against 91.35% for plain rounding, and worse than straight-through training.

One idea was examined and dropped: widening a layer by duplicating neurons to manufacture redundancy. Two binary copies of a weight give three levels at 2 bits, which is ternary at a worse rate, and copies with different scales reproduce ordinary multi-bit weights. It buys nothing that more bits per weight would not.

## 5. Trophies

A trophy is won only when its evidence file exists in the repository and was produced by a script. No trophy is awarded from a chat report.

| Trophy | Definition of success | Evidence |
|---|---|---|
| **T0, honest baseline** | Our harness scores Qwen3-1.7B FP16, PrismML's released 1-bit 1.7B and PrismML's released ternary 1.7B. Two identical runs of each give identical per-question outputs. Every benchmark row reports question count and standard error. The ordering FP16 above ternary above binary holds with paired 95% intervals that exclude zero. Differences from PrismML's published scores are tabulated with a stated cause | `results/T0/` manifests and table |
| **T1, format parity** | Our packer and unpacker round-trip PrismML's released 1.7B 1-bit weights bit for bit. A checkpoint written by our code loads and generates in an unmodified upstream runtime | `results/T1/` hash comparison and load log |
| **T2, floor** | Untrained conversion of Qwen3-1.7B is measured on the dev metric and the suite in two forms: sign with group mean scale, and sign with group scales solved jointly against input covariance (S33). This is a measurement with no threshold | `results/T2/` |
| **T3, recipe race** | Each candidate recipe is trained on identical data, identical token budget and identical seeds. The dev metric is reported with seed spread. The winner is chosen by the rule written down before the race. The benchmark suite is not touched during this trophy | `results/T3/` and the pre-registration file |
| **T4, match the answer key** | Our 1-bit Qwen3-1.7B is non-inferior to PrismML's released 1-bit 1.7B on the primary metric, under section 6, across all seeds, with every seed reported | `results/T4/` |
| **T5, transfer** | The T4 recipe, unchanged, applied to the chosen LFM2 checkpoint, meets H4 | `results/T5/` |
| **T6, frontier** | A result PrismML has not published: binary with rotation beating PrismML's released binary 1.7B with a paired 95% interval that excludes zero, or the same on LFM2 against the best public low-bit build of that model | `results/T6/` |
| **T8, north star** | A strict binary model, at 1.125 bits per weight, retains 99% of its full precision original on the primary metric. For reference, PrismML's published binary models retain 70% at 1.7B and 89.5% at 27B, and their best ternary retains 98.2% | `results/T8/` |
| **T7, independent replication** | A fresh agent, given only the repository and no conversation history, reruns T4 and lands inside the reported confidence interval | `results/T7/` |

### 5A. Releases

How finished work is published, by the owner's ruling of 25 November 2026.

- A release is frozen. It is a fixed set of weights in the fixed format, pinned by hash, with its manifest and its scores on the ruler. Nothing in a release is changed after it is published.
- Improvement ships as the next release: the same format, retrained or converted again, scored on the same ruler, and compared with the release before it by the paired test of section 6.
- Each five-point step is a candidate release. The first release does not have to be the best the format can hold. It has to be reproducible and honestly scored. 99% is where the line of releases is headed.
- The format outlives any one release. A change of format starts a new line under its own name.
- Precedent: PrismML held its format and size fixed from Bonsai 2 to Bonsai 2.5 and raised agentic coding from 63% to 90% of the 16-bit score by retraining alone (S154).

## 6. Statistical protocol

This follows the recommendations in S13: standard errors from the Central Limit Theorem, clustered standard errors where questions come in related groups, and inference on question-level paired differences when two models are compared.

### 6A. Why this matters here

Binomial standard errors at PrismML's published question counts and 1-bit Bonsai 1.7B scores, computed by `scripts/se.py`:

| Benchmark | Questions | Standard error | 95% half-width |
|---|---|---|---|
| GPQA Diamond | 198 | 2.88 | 5.64 |
| MuSR | 756 | 1.81 | 3.55 |
| GSM8K | 1,319 | 1.30 | 2.55 |
| MATH-500 | 500 | 2.12 | 4.16 |
| HumanEval+ | 164 | 3.89 | 7.62 |
| MBPP+ | 378 | 2.54 | 4.98 |
| IFEval | 541 | 2.08 | 4.07 |

For the average of those seven, the standard error is 0.94 points. An unpaired comparison of two models has a 95% half-width of about 2.6 points. A claim such as "we matched them within 2 points" cannot be defended with unpaired suite averages. Paired analysis on identical questions is required, and where the suite still cannot resolve the margin, the question pool is enlarged (rule 7).

MMLU-Redux, IFBench and BFCL v3 are missing from the table because their question counts for PrismML's 1.7B run are not stated in S1. The harness records them at T0.

### 6B. Rules

1. **Primary metric.** The unweighted mean of the 10 benchmarks in section 2D. Fixed now. All other numbers are secondary.
2. **Paired comparisons.** Every model answers the same questions with the same prompts and decoding. Differences are computed per question, then averaged. Benchmarks with grouped questions use clustered standard errors.
3. **Decoding.** Greedy, temperature 0, thinking disabled, fixed seed, the same output-token budgets as S1 appendix B.3. A determinism check runs before any scored run.
4. **Scoring.** Rule-based only. No paid model API is used as a judge. A response the rule parser cannot read is scored wrong for every model alike. This will lower absolute scores against PrismML's published numbers, which is why T0 measures all three models on our harness.
5. **Dev metric.** Recipe and hyperparameter choices use only a held-out text set, and the deciding number is KL divergence to the full precision teacher, reported for the whole set and for each stratum of it. Perplexity is logged and never decides a choice: a quantized model's perplexity can improve while 18.7% of its interpretable features fall below 0.9 correlation with the original, none below 0.5 (S45). The benchmark suite is used only when a trophy is claimed. Beside KL, every evaluation logs top-token agreement with the teacher on teacher prefixes and on the student's own prefixes, the first position where greedy generation diverges, and the share of positions where KL is below the exact amount needed to flip the teacher's top choice, `p_a*log(2p_a/(p_a+p_b)) + p_b*log(2p_b/(p_a+p_b))` for its top two probabilities. Before the race winner is chosen, these are rank-correlated across saved checkpoints against a held-out task set that shares nothing with the trophy suite; if KL misranks, the deciding number is replaced by the one that ranks best. Every accuracy comparison with the teacher is also reported as its two parts, answers the teacher had right that the student lost and answers the teacher had wrong that the student gained, because equal accuracy can hide both. Until that check has run on the model being trained, no candidate is cut on KL alone: a cut needs a loss on both KL and top-token agreement larger than the spread between seeds. On real-decoder conversions agreement ranked as accuracy did where KL did not (section 2L), and on an outside reviewer's small decoders the rank correlation with accuracy across eight close starts was 0.91, 0.71 and 0.74 for agreement against 0.43, -0.19 and 0.79 for KL.
6. **Seeds.** A trophy-claiming configuration is trained with at least three seeds. All seeds are reported. If the seed spread is too wide to decide the trophy, more seeds are added. Seeds are never dropped.
7. **Margin.** The non-inferiority margin for T4 is `M = 1.4` points on the primary metric. T4 passes when the 95% confidence interval of (ours minus PrismML's released weights), from question-level paired differences, lies entirely above `-1.4`.
   - **Basis.** A margin states the largest loss still counted as a match, and is fixed before any data (S25). T4 is a replication claim, so the margin is the difference the reference evaluation itself could not reliably detect: the difference PrismML's suite had only 33% power to detect between two independently scored models, at two-sided alpha 0.05. This is the "small telescopes" standard for replications (S25).
   - **Derivation.** `scripts/toy/margin.py` computes it from PrismML's published question counts and 1-bit Bonsai 1.7B scores alone. The standard error of the 10-benchmark mean is 0.69 to 0.71, the standard error of a difference is 0.97 to 1.00, and the 33% power difference is 1.47 to 1.52 across every bracketed value of the three question counts PrismML does not state. The strictest value, rounded down, is 1.4.
   - **Alternative considered.** The clinical-trial convention defines non-inferiority as preserving a fraction, often 50%, of the reference's effect over no treatment (S26). Here the reference's effect over an untrained conversion is tens of points, so that convention would allow a loss far too large to call a match. It is not used.
   - **Scale checks.** 1.4 points is 16% of the gap between PrismML's binary and ternary 1.7B models (40.88 and 49.58), so a match leaves 84% of the distance to the next operating point. The stricter engineering convention for deterministic conversions, 99% of the reference score (S27), would be 0.41 points. It is reported as a secondary result and is not the gate, because a trained conversion carries seed variation that a deterministic conversion does not.
   - **Noise is handled by sample size, never by the margin.** Showing non-inferiority with 80% power at one-sided alpha 0.025 needs a paired standard error of the difference of 0.50 points or less. T0 measures the suite's paired standard error. If it exceeds 0.50, the question pool is enlarged from a list fixed in `PREREGISTRATION.md` before any trained model is scored. HumanEval+ alone carries about 32% of the suite's variance at 164 questions, so enlargement starts with the code benchmarks. If the pool cannot reach 0.50, the T4 verdict is reported as inconclusive with its interval, not as a pass.
   - **T5** uses the same rule with retention as the quantity, its margin computed by the same script from the LFM2 suite's question counts.
   - **T8.** A 99% retention claim against a teacher score near 58 allows a loss of about 0.58 points, which needs a paired standard error near 0.21. That is 5.8 times the evidence of T4 multiplied by the ratio of the two paired variances, and a near-lossless student disagrees with its teacher on fewer questions than two different 1-bit models disagree with each other, so the ratio is measured, not assumed. Observed retention and statistically established retention are reported as two separate results.
   - **Power.** The quantity tested is the recipe's score averaged over its seeds, question by question, against the reference. Its variance has three parts: the spread between seeds divided by the number of seeds, the question noise divided by the number of questions, and their interaction divided by both. Question-level correlation with the reference shrinks only the question part; it says nothing about the spread between training runs. The question part: with unpaired standard error of the difference near 0.98, a paired standard error of 0.50 needs a question-level correlation of at least 0.74, measured at T0 between PrismML's released models (C55); benchmarks with grouped or contiguous items use cluster standard errors. The seed part: the seed count is fixed from the measured standard deviation of the suite score across the first seeds of the reference run, by the exact one-sided noncentral-t calculation at alpha 0.025 and 80% power (`scripts/tools/paired_evidence.py`). For T8's 0.58-point allowance, ignoring question noise, that is 4 seeds at a seed standard deviation of 0.2 points, 8 at 0.5 and 26 at 1.0. The maximum seed count is written into `PREREGISTRATION.md` before the first trophy run, the two sources of uncertainty are reported separately, and a claim about the recipe is distinguished from a claim about one trained model. Three seeds do not support inference that treats seeds and questions as jointly random: the two-way cluster-robust test rejects 12% to 17% of the time at a nominal 5% with ten clusters per dimension (S62), no bootstrap is exact for crossed effects and the row-and-column bootstrap is justified only when both counts are large (S63). The question-level formulas, clustered and paired, are those of S64, which does not treat training seeds.
8. **One test per trophy.** Each trophy has one pre-stated comparison. Extra comparisons are labeled exploratory.
9. **Negative results stay.** A failed recipe keeps its manifest and its row in the results table.

10. **Staged race.** Before any candidates are compared, the published rotation-in-loop ternary run (S20) is reproduced at its own budget if the ternary rung is adopted, as the reference point. Cheap starting points are screened next at 250 thousand to 1 million tokens: ordered column factors, and per-group threshold shifts with the original weights frozen (2,048 trainable values in the two-layer test, where it reached 2.2% to 2.7% error against 1.7% to 2.1% for straight-through training). Candidates are compared at cumulative checkpoints of 100 thousand, 1 million, 10 million and 100 million processed tokens, on the fully snapped model, and the field is cut at each stage by a rule written before the stage starts. A candidate is not cut for a slow start alone: its curve's slope counts. Unique tokens, processed tokens and trainable parameters are logged separately. Retention gained per processed token is a reported result, because published low-bit training budgets of 10 to 30 billion tokens are out of reach on this hardware. The latent state a candidate trains from is declared and controlled: latent magnitudes restored from the teacher inside each group are the default, constant magnitudes and a magnitude set from the exact cost of flipping each sign are the controls (section 2M). The conversion order is fixed: the tied embedding matrix first, fitted for its output role on the teacher's final states, each row against its original plus the mean row error, with the sign search run until fewer than 1% of signs change in a pass; then the body, front to back from that binary lookup; then the final normalization gain (section 2L). Every binary candidate starts from the student-input compensating conversion unless its own method forbids it: on a real decoder that start was worth more than 76,800 tokens of training from plain rounding (section 2M). If the ternary rung is adopted, its candidates include a fixed-count ternarizer, 42 zeros in every group of 128, beside the least-error threshold (section 2B).
11. **Training text and the hidden-state term are factors.** A layer-wise hidden-state matching term is tested on and off for each surviving optimizer: OneBit reports a large gain from it (S9) and a 1.125-bit study reports it hurting in-domain perplexity (S35). The first stages cross each surviving optimizer with four kinds of text: generic, balanced task families, teacher-generated trajectories and student-generated trajectories. No text overlaps the trophy suite. Math and code retention are scored at every stage beside the text measures, on tasks outside the trophy suite: an open ternary conversion matched the official model on perplexity while scoring 30 of 100 on GSM8K against 77 for the official model, and the teacher's own math and code answers as training text moved that to 69 (section 2I).
12. **Teacher cache.** Distillation targets for the main training text are stored as token ids sampled from the teacher's distribution, 32 to 50 draws per position, never as top-k probabilities, which bias the student toward over-confidence (S61). Full teacher distributions are stored for a small verification set, and each stage checks that training on sampled targets tracks training on full targets there. On an outside reviewer's small decoders, KL after equal training was 0.204 with full targets, 0.209 with 32 sampled ids and 0.255 with the top 32 plus one remainder bucket. The speed gain reported for sampled targets is not assumed for binary training on a Mac.

## 7. Reproducibility rules

1. Every model and dataset is pinned by repository name and revision hash.
2. Every run writes a manifest: code commit, model revisions, data hashes, seed, hyperparameters, hardware, runtime versions, and the per-question outputs.
3. Result tables are generated from manifests by a script. No number in a table is typed by hand.
4. The environment is locked with a lockfile committed to the repository.
5. Run logs prune themselves after 3 days. Manifests and per-question outputs are results, not logs, and are kept.
6. No machine-specific or personal data (home paths, hostnames, account ids) appears in code, manifests, commits or docs.
7. All work happens on a local task branch created from a clean main. Nothing merges to main without the project owner's approval.
8. This file carries the checklist in section 9. It is updated in the same commit as the work it describes.

## 8. Where the work runs

| Work | Where | Basis |
|---|---|---|
| Training and evaluation | The project owner's Apple Silicon machines, run by a coding agent | The planning workspace was measured at 2 CPU cores, 7 GB RAM, no GPU, and cannot reach Hugging Face |
| Plan, statistics scripts, analysis, pre-registration | Planning session | Same measurement |
| Verification of every agent claim | Read from the repository, never from a chat report | Standing rule |
| Trophy verdicts | Scripts applying section 6 to manifests | Removes self-grading |
| Final check | T7, a fresh agent with no history | Removes shared blind spots |

## 9. Checklist

Status values: `done`, `open`.

### Research

| Id | Item | Status |
|---|---|---|
| C1 | Read all five PrismML whitepapers in full | done |
| C2 | Read the Bonsai-demo README, MODEL-FORMATS and Bonsai 1 guide | done |
| C3 | Read the Qwen3-1.7B model card directly: architecture numbers, license file, recommended decoding, base versus instruct variant Done in batch 5 (`docs/research/batch-5-findings.md`, section 3B). | done |
| C4 | Establish the evaluation harness for Apple Silicon: can EvalScope score an OpenAI-compatible local server, are PrismML's hotfix scripts public, what is needed for sandboxed code benchmarks Done in batch 5 for what the first run needs (section 3D): the harness scores a local server, has a rule-only mode and optional Docker isolation; PrismML's fixes are not public. Its behavior in version 1.4.2 where that differs from the current head is checked when the ruler is built. | done |
| C5 | Read BitDistill, OneBit and BinaryLLM in full, including appendices and any released code, and extract exact losses, schedules and data. Done in batch 2 (`docs/research/batch-2-findings.md`, section 3). Not available: training code for BitDistill and BinaryLLM | done |
| C6 | Read PrismML's MLX and llama.cpp forks for the 1-bit and Hadamard kernel code paths. Done for the Hadamard path as merged into upstream llama.cpp (graph, loader, converter) and for the demo repository's format and backend documents (S66, S67). The MLX fork and the 1-bit kernels remain Done in batch 5 for what the first run needs (section 3C): the 1-bit path in the MLX fork and in stock MLX read at source; stock llama.cpp's type list read. The fork's llama.cpp kernels were not opened; stock runtimes cover the first run. | done |
| C7 | Read the independent Bonsai reproduction study (ThakiCloud/bonsai-1bit-repro) in full: REPORT.md, the paper and the fingerprint scripts. Its README is read. Done in batch 3 (`docs/research/batch-3-findings.md`, `docs/research/batch-3-comparison.md`) | done |
| C8 | Confirm which upstream MLX and mlx-lm versions load 1-bit g128 checkpoints Done in batch 5 (section 3C): stock MLX from 0.32.5, merged 9 October 2026. | done |
| C9 | Count parameters by tensor type in the real LFM2 checkpoint A table computed from the configuration files exists and matches the published totals (`docs/research/batch-7-findings.md`, section 2C); this run confirms it from the files. Method: read only the header of each model file (an 8-byte length, then a JSON table of names, shapes and types), by the script in `docs/research/batch-7-second-reviewer.md`, section 5A. Pin both the repository commit and the weight file's hash. Batch 10 adds one file to read the same way: the tensor listing of the community 1-bit file of LFM3 (S189), to confirm which tensors it holds at 1 bit. Batch 11: a ranged reader that fetches only the header bytes and fails closed is in `docs/research/batch-11-second-reviewer-support/read_safetensors_header.py`, for the project owner's machine. Both parameter totals already reproduce from the configurations (`docs/research/batch-11-findings.md`, section 4). 6 December 2026: the model host's own reading of each file's header gives one storage type and these totals: LFM2-1.2B 1,170,340,608 and LFM2-350M 354,483,968 in BF16, and LFM3-1.7B 1,728,801,536 in BF16, equal to the computed tables. Names and shapes per tensor are still unread. | open |
| C10 | Measure peak memory and throughput for latent-weight training of Qwen3-1.7B in MLX on the M5 Max | open |
| C11 | Search for any published low-bit LFM2 work, with sources Done in batch 7 (`docs/research/batch-7-findings.md`, section 3): none found at 1 bit or three levels; Liquid AI's distilled 4-bit builds and community rounding at about 1.6 to 2 bits exist. | done |
| C25 | Read patent application US 20260220467 (S37) in full: description, equations 1 to 39, figures as described, claims 1 to 20 | done |
| C26 | Read S14, S17, S18 and "Implicit Bias and Convergence of Matrix Stochastic Mirror Descent" (2026) in full Done in batch 6: all four read in full (`docs/research/batch-6-findings.md`, section 2B). None covers a pretrained or a binary start. | done |
| C27 | Read S15 and S16 in full, with the follow-up noise-shaping quantization papers Done in batch 6, with the follow-ups and their use on language models (`docs/research/batch-6-findings.md`, sections 2B, 2E and 2F). No theorem covers a two-level alphabet. | done |
| C28 | Redundancy map and feasibility check on real weights: for every matrix of Qwen3-1.7B and the LFM2 checkpoint, the input covariance spectrum, and on sampled rows the three errors of `exp_realistic.py` (naive, jointly solved scales, optimized signs). Rotation leaves the spectrum unchanged, so raw and rotated bases are compared on the three errors only. For attention, the input statistics are those of the attention-mixed tokens, and each head also reports the spectrum of its covariance-weighted value-output operator against its head dimension. The sign search uses the variable-projection rule of `exp_varpro.py`. Each matrix also reports its within-group magnitude dispersion, `sum(w^2) - (sum|w|)^2 / n` per group as a share of the group's energy, which bounds weight-space error from below and equals 0.363 for Gaussian weights. A layer that converts locally needs no training budget. A layer that does not is not thereby ruled out, since PrismML's released codes fit local activation statistics worse than plain rounding and still work (S20) Spectra are computed per stratum of the data as well as pooled, because a direction that carries little average energy can carry a rare capability | open |
| C29 | Block-gain script: measure each block's kept contribution after naive snapping on both real checkpoints | open |
| C30 | Toy tests of the theory (`exp_nullspace.py`, `exp_gain.py`, `exp_twosided.py`) | done |
| C31 | Read S21, S22, S23 and S24 in full, with released code. Done in batch 4: `docs/research/batch-4-findings.md`, section 3 | done |
| C32 | Extend the redundancy map (C28) with output sensitivity, for H12 | open |
| C34 | Read S28, S29 and S30 in full, with released code. Done in batch 3 (`docs/research/batch-3-findings.md`, `docs/research/batch-3-comparison.md`) | done |
| C35 | Toy test of the group offset (`exp_offset.py`) | done |
| C40 | Outside proposal on radix operator encoding read, reproduced and stress-tested (`check_radix_package.py`) | done |
| C41 | Read S36 in full, with released code Done in batch 6, with the fine-tuning script; the two compression notebooks were not opened (`docs/research/batch-6-findings.md`, sections 3C and 3D). | done |
| C38 | Read S35 in full: method, data, compute and every reported ratio Done in batch 6 (`docs/research/batch-6-findings.md`, section 3B). | done |
| C39 | Variable-projection test on synthetic spectra and a trained network (`exp_varpro.py`) | done |
| C36 | Toy tests under spectral tails (`exp_exact.py`, `exp_realistic.py`) | done |
| C42 | Implement S37's potentials from independently derived maps and automatic differentiation, never from the rendered text: an outside review reports the rendered equation 28 lacks the division by the ridge weight and equation 31 lacks the term from the mean's dependence on every weight. Check equations 16, 17, 27, 28, 31, 36 and 37 of S37 against the equation images in the USPTO or WIPO publication (WO2026161822A1). The web text renders them as broken markup; equation 28 has been re-derived independently and the others have not | open |
| C43 | Read S38 in full: which projections give valid mirror maps, and its results at 1 bit Done in batch 6 (`docs/research/batch-6-findings.md`, sections 2C and 2D). Its stable form is the straight-through estimator. | done |
| C44 | Toy test of the rigid cage per group against the linear program, from zero and from a fitted start (`exp_cage.py`) | done |
| C45 | Toy test from a fitted start under spectral tails: magnitude pressure, plain and under the cage, and the lowered cap, against straight-through training and coordinate descent (`exp_pressure.py`) | done |
| C46 | Search for any measurement of bits stored per parameter in binary or ternary transformers by the method of S40. If none exists, design the measurement at small scale Search done in batch 6 (`docs/research/batch-6-findings.md`, section 4D). Three-level weights are measured (S85): a quarter of the 16-bit model's stored facts at full load, half to three quarters at light load. Two-level weights are not measured anywhere found. The measurement is designed in the same section and tracked as C124. | done |
| C47 | Prior-art read for H20: weight clipping schedules, box-constrained and proximal quantization training, any method that binarizes by a shrinking bound, and "Quantization-Aware Pre-Training with Constrained Empirical Weight Distribution" (arXiv 2609.32659). Nothing about H20's novelty is stated before this is done Done in batch 6 (`docs/research/batch-6-findings.md`, section 4C). Every part of H20 is published; the whole was not found; 55% that it is unpublished, after the second review located ASkewSGD (S135), which shares its central move (`docs/research/batch-6-comparison.md`, section 4A). BinaryRelax and ProxQuant were read at abstract level (C125). | done |
| C48 | Multi-layer toy of H20 against straight-through training at equal steps (`exp_multilayer.py`) | done |
| C49 | Four-way interaction on real weights: for pairs of components (the three projections inside an MLP first, then neighbouring blocks), the loss with neither, either and both naively binarized, and `I = L11 - L10 - L01 + L00`. Decides whether block order matters for candidate F and whether errors across components cancel or compound | open |
| C50 | Inside the C28 script: per group of 128, the half-group mean magnitudes and the share of groups where splitting the scale would cut weight-space error by more than 8-bit scale rounding costs, along rows and along columns | open |
| C51 | Read S46 in full, with released code: whether its reset and noise steps apply at 1 bit with group scales. If they do, candidates A and D use them, so the straight-through arms are the strongest available. Done in batch 3 (`docs/research/batch-3-findings.md`, `docs/research/batch-3-comparison.md`) | done |
| C52 | Read S44 and S45 in full Done in batch 6 (`docs/research/batch-6-findings.md`, section 4B). | done |
| C53 | Read ParetoQ and QuEST in full, with code. Both are published low-bit training recipes that section 2E does not yet cover. Done in batch 4: `docs/research/batch-4-findings.md`, section 2 | done |
| C54 | Outside note of November 22 reviewed: its masking identity verified algebraically and by sampling (`exp_maskrank.py`), its scale split tested (`exp_scalesplit.py`), and three of its cited papers located (S44, S45, S46) | done |
| C55 | At T0, measure the question-level correlation of correctness between PrismML's released 1.7B models on the suite, and fix the seed count for T4 from it (section 6B rule 7) | open |
| C56 | Read S20 again for the token count, batch size and step count of each of its 1.7B runs Done in batch 5 (section 2B): one update is one 512-token window; 20,000 updates are 10.24 million processed tokens. | done |
| C57 | Finish S47: the page read so far stops before its result tables. Record every 1-bit and 1.58-bit score beside its full precision baseline. Done in batch 4: `docs/research/batch-4-findings.md`, section 2B | done |
| C58 | Body and interface attribution on real weights: binary body with full precision embedding and output matrix, the reverse, both, neither. Shows what the strict requirement on the tied matrix costs | open |
| C59 | Block swap with PrismML's released binary 1.7B as the specimen: a full precision Qwen block placed in the trained binary network, and a binary block placed in the full precision network, after confirming layout and basis match. A network that gets worse with a restored block has co-adapted | open |
| C60 | In C28 and C32: sensitivity from sampled gradients of teacher log-probabilities, input side and output side; spectra at rising sample counts; and the energy a calibration subspace misses on separate text. A rank no larger than the sample count is not evidence of redundancy | open |
| C61 | Two-layer network test of the vertex penalty against straight-through training at equal steps (`exp_vertex_ml.py`) | done |
| C62 | S53 read through an extraction of its tables 1, 2 and 4, method and limits (`docs/repair-candidates.md`, section 1). Still to read in full: S52 and S53 with code, "Model-Preserving Adaptive Rounding" (YAQA), and LR-QAT. "Linger and Lose" was read in full in batch 2 and "When Calibration Data Matter" in batch 1 Done in batch 5 by both reviewers (`docs/research/batch-5-comparison.md`). | done |
| C63 | LFM2: equivalence test of the convolution gauge on the real checkpoint; tensor counts from the checkpoint; LFM2-350M as the engineering check before the 1.2B transfer test; confirm the reported IQ1 builds of LFM2 derivatives and any published scores for them Batch 7: the community 1-bit-class builds are importance-weighted GGUF rounding with no published scores (`docs/research/batch-7-findings.md`, section 3B). The convolution block's exact freedoms are derived in section 4E. The only scores under 4 bits on an LFM model: LFM3-1.7B at Q2_K solves 1 of 164 HumanEval+ problems uncalibrated and 51 to 55 calibrated, against 118 in 16 bits (S153). Batch 10 adds four weights-only readings to this script, none run: the share of each kernel channel's energy a sign-only kernel loses, on LFM2 and LFM3; the change in group error from reordering internal channels and hidden units (idea I1); the distance between the original and the 4-bit-adapted LFM2.5 weights by tensor kind (idea I27); and, with forward passes, the same 3- and 4-bit rounding applied to each parent, to compare how fragile the three parents are (`docs/research/batch-10-findings.md`, sections 2I, 4E, 4G) Second review adds: the adapted and original weights' error on the 4-bit grid and a 16-bit rounding control; the group error of the output projection before and after a value-output map (idea I37) | open |
| C64 | Teacher target cache: top-k logits plus the remaining probability mass as one bucket, which gives an exact coarse KL and a lower bound on the full KL; compare against full-vocabulary KL on a sample. Check `mlx_lm/quant/dwq.py`, which already caches teacher targets, as the starting point | open |
| C65 | Format acceptance tests for T1: all-positive and all-negative groups, single-bit changes, zero groups, FP16 extremes, real tensor round trip, tied matrix not duplicated, cached decoding against a dense reference, file bytes against declared rate. MLX's affine 1-bit layout stores two values per group, 1.25 bits per weight, so the 1.125 claim is checked on the symmetric packed file | open |
| C66 | Outside notes of November 22, passes one and two, reviewed: ParetoQ scores, `dwq.py`, S35's optimization and S52 confirmed at source; vertex penalty tested (`exp_penalty.py`) | done |
| C67 | Inside the C28 script, weights only: for the down projection, the attention output projection and LFM2's convolution output projection, the spread of column magnitudes, the residual of the additive log-magnitude fit, and the weight-space error with and without free column factors. For LFM2's convolution, also the share of each channel's gate product that is constant on normalized inputs | open |
| C69 | Extend C67 to every projection fed by a normalization layer, with shared factors where projections share one. Compare four starting points per block, with FP16-rounded scales: plain group-binary rounding; log-fit column factors; singular-component column factors; input-side and intermediate-channel factors solved together over a whole MLP block. Report weight error, activation-weighted error, block output error and KL, and confirm no added stored values or operations | open |
| C70 | Ordered rotation and absorbed column factors tested on real rows (`real_ordered.py`) | done |
| C71 | S55 read in full: framework, appendix A proof, all experiments. AWQ's shared normalization scaling confirmed in its source (S56) | done |
| C72 | OneBit read in full: paper (all sections, tables 2 to 6, appendices) and code (`bitnet.py`, `build_start_ckpt.py`, `kd.py`, `llama_7b.sh`, `convert_llama_to_infer_ckpt.py`, output head in `modeling_bitllama.py`). C5 now covers BitDistill and BinaryLLM only | done |
| C73 | First real-weights measurements, on RoBERTa-base: column structure, scale split, activation spectra on real text at three layers, single-row conversion error (`extract.py`, `real_stats.py`, `real_fn.py`, `real_acts.py`) | done |
| C74 | Which tensors ParetoQ converts, confirmed in its code. C57 now covers only its remaining result tables | done |
| C75 | Repeat C73's activation test on general text and on a decoder with SwiGLU and pre-normalization as soon as one is reachable; add the vertex penalty and whole-block compensation to the real-row test | open |
| C76 | Weights-only audit of PrismML's released binary 1.7B against Qwen3-1.7B, after confirming the two share coordinates: sign migration by original magnitude, group scale ratios, column structure, and for each group the fewest sign mismatches any single threshold on the sorted original weights can reach. An outside audit script exists for this and is reviewed line by line before it runs | open |
| C77 | Confirm at source: the tied embedding handled through one stored rotated matrix in upstream llama.cpp (confirmed, S67); S53's scores against its own teacher; BinaryLLM's whole-model scale search; BitDistill's relation loss. All four confirmed: the first at S67, the second in batch 1, the last two in batch 2 (`docs/research/batch-2-findings.md`, section 3) | done |
| C78 | Outside note of November 22 on plan version 10 reviewed: ordered construction tested on real weights; perplexity-ratio reading of S20 corrected; vertex penalty results reconciled | done |
| C79 | Extend the whole-body conversion on the real model: downstream agreement through the package's tagging head, a second pass, ordered rotation, ternary, more seeds and text; then gradient training on top of the best start if it can be run here | open |
| C80 | Whole-body conversion of RoBERTa-base without training, three ways, on WikiText-2 (`real_whole.py`) | done |
| C81 | SmolLM2-135M-Instruct (30 blocks, width 576, grouped-query attention, SwiGLU, pre-RMSNorm, tied embedding, 49,152 tokens) taken from the `llm-smollm2` package as a 4-bit GGUF file (S59). Use it as the real causal-decoder testbed for P1, P2, P4, U3 and U5. Its width is not a multiple of 128, so the group size and true bit rate are stated with every result, and its teacher weights are already 4-bit Forward pass, tokenizer, attribution, ladder and metric ranking are done (`smol.py`, `smol_exp.py`, section 2K); spectra, a fitted embedding, rotation and training remain | open |
| C82 | Sparse Logit Sampling read (S61); sampled targets compared against top-k plus remainder bucket on an outside reviewer's small decoders; rule 12 written | done |
| C83 | Outside note on plan version 12 reviewed. Its four-way protocol addition is taken into C49: the cross-term of the two logit changes under the teacher's Fisher metric, beside the loss interaction | done |
| C84 | Tied embedding, softmax-aware fit of the matrix itself on SmolLM2 (section 2L). The common-mode shift of the targets and more passes of sign search lower the output role's KL from 1.59 to 1.27 and lift the all-binary model from 13.2% to 14.4%. Weighting by teacher probability adds nothing and hurts the gain refit | done |
| C85 | Tied embedding, embedding-first order on SmolLM2: run in two stages (section 2L). The lookup role is absorbed by the body at no cost; with the matrix fitted for the output role first and the final gain refitted, the all-binary model reaches 13.2% accuracy against 16.2% with the embedding untouched | done |
| C86 | Outside package of November 22 reviewed: its tables recomputed from its raw result files and its seed table re-derived; its tied-embedding joint fit run on SmolLM2 (section 2L, not adopted); its seed-variance correction taken into rule 7; its cache comparison into rule 12; its weights-only audit script and raw 18-byte block codec read and self-tested, kept as tools for C59 and C65 | done |
| C87 | Unknowns U1 to U6 worked in this workspace on SmolLM2-135M: spectra and column spread; restore tests by kind and by block on four students; straight-through training in hand-written numpy from two starts to 230 thousand tokens; metric ranking over 20 trained checkpoints; free column factors on the tied embedding (no gain in function); source reads for PrismML's runtime and LFM2 (sections 2B, 2F, 2I, 2M) | done |
| C88 | OpenBonsai (S65): README, method, refine and audit documents, and the code of its rounding, endpoint, distillation and refinement stages, its Qwen adapter, its run logs and five research reports read in full (section 2I). Not read: its trace generation, export and evaluation code, its abandoned first trainer, and the CAT-Q release it cites, none of which enters a candidate | done |
| C89 | On SmolLM2 with `smol_train.py`: rotation inside the loop (signed Hadamard on the input side, as the runtime applies it); a scale-only control from the compensating start; three seeds per arm for the seed spread rule 7 needs; a longer run on the Mac | open |
| C90 | Run the weights-only audits on the Mac: zero count per group on PrismML's ternary 1.7B files of both generations, sign balance per group and sign flips against Qwen3-1.7B on the 1-bit file | open |
| C91 | Outside package of November 22 on the unknowns reviewed: tables recomputed from its raw files; its latent-state lead tested on SmolLM2 and adopted into rule 10; its fitting-set-size finding repeated on SmolLM2; its critique of the public fingerprint checked against that repository's code and adopted; lost and gained answers added to rule 5. Not adopted: full residual targets (worse in its own test), adaptive replay (did not beat plain streaming in its own test), and the linearized sensitivity measure as a screening tool (it costs two forward passes where measuring the damage directly costs one and ranks better) | done |
| C92 | Before the weights audit (C59, C76, C90): confirm tensor shapes and token-id mapping between the base and the released 1-bit model, score the two in their native position settings first, and report the teacher's probability mass on any vocabulary rows the student lacks. Add to the audit: sign changes by magnitude quartile, and scale ratio by kind of matrix and as a median over all groups | open |
| C93 | On SmolLM2: the flip-cost latent magnitude as a third arm beside restored and constant; the same three at a longer budget and more seeds. Done so far: the changed signs located and valued, and one-pass selection from gradients tested and rejected (section 2M). Still to test: selection in sequence in small steps without latent weights, against straight-through training at equal tokens | open |
| C94 | Second outside package of November 22 on the unknowns reviewed: counts recomputed from its raw files (96 flips favorable on fitting text, 53 on development text, 72 on test text; eight favorable flips applied together made one model worse); its cited study read (S71) and taken as evidence for U5; its scale-ratio counterexample accepted into H23. Not adopted: midpoint gradients as a selection tool (each costs more than measuring the change directly) and further work on the convolution gauge alone (its gain vanished in the full binary model in its own test; the gauge stays under C63) | done |
| C95 | Diagnostics that start from released low-bit weights, on the Mac. Not eligible for any trophy. A: continue distillation of the released 1-bit 1.7B model from the Qwen teacher at fixed format, with latent magnitudes taken from the base model so that near-zero signs can move; retention gained per million tokens says whether its 70% is a ceiling of the format or of its training. B: start a binary model from the released ternary one, keeping its nonzero signs and solving the signs at its zeros. In our own pipeline the same idea is a stepping stone: convert to ternary first, then to binary by solving only the zero positions, against a direct binary conversion at equal cost An open pipeline has run the ternary form of A on the released 9B model: 2.1 million tokens of scale-only distillation halved its gap to the teacher on held-out text (section 2I), so that model is not at the limit of its format on general text | open |
| C96 | Training from the all-binary start on SmolLM2, tied matrix trained in both roles (section 2L): 20.8% at 230,400 tokens against 22.0% with the embedding untouched. Open parts: a model with a vocabulary near 150 thousand; a smaller epsilon and a separate learning rate for the tied matrix; the final gain trained | open |
| C97 | Propagation strength in our own conversion (S72, and the target OpenBonsai uses): the body of SmolLM2 converted at strength 0, 1/2 and 1, where 1 is what every result of sections 2K to 2M used, scored on held-out text; then per kind of matrix | open |
| C98 | Convergence of the sign search in the body: the conversion of section 2K rerun with the search continued until fewer than 1% of signs change in a pass, against the 48% it gave | open |
| C99 | The body absorbing the output role's error as it absorbs the lookup's: the last block's matrices fitted to the teacher's logits through the binary output matrix instead of to the teacher's activations | open |
| C100 | Read the outside forensics project (S73) in full: whitepaper, forensic archive, failure register, experiments, the three gate reports, the paper draft, and the scripts behind its Qwen3-1.7B ladder. Its README, recipe ledger and retention report are read (section 2B). Then its newer discussion thread on the model page Done in batch 5 by the first reviewer (`docs/research/batch-5-findings.md`, section 2). | done |
| C101 | Damage table from published scores (section 1B, step 1): `docs/damage-table.md`. At 1.7B and 1 bit, MATH-500 and BFCL v3 carry 44% of the loss and MMLU-Redux another 14%; instruction following is nearly intact | done |
| C102 | Read S74, S75 and S76 in full. S74 and S76 read in whole; S75 read to 200,000 of 277,669 characters. What each establishes is in `docs/repair-candidates.md`, section 1. Done in batch 4, all three in whole: `docs/research/batch-4-findings.md`, section 1 | done |
| C103 | Ranked repair candidates document (section 1B, step 3): `docs/repair-candidates.md`, first reviewer's version. The second reviewer's version is returned and compared: it confirms the damage ranking on the six benchmarks it could read, misses MATH-500, and starts every candidate from a conversion of our own. Adopted from it: the category guardrail and the per-item gained and lost lists, now in `docs/ruler-spec.md` | done |
| C104 | Ruler specification (section 1B, step 4): `docs/ruler-spec.md`. Three decisions in its section 11 are the project owner's | written, decisions open |
| C105 | Batch 1 of the two-reviewer research (tool-calling data, ScaleQ and CAT-Q with code, the public record on PrismML's method): `docs/research/batch-1-findings.md`, `docs/research/batch-1-second-reviewer.md`, `docs/research/batch-1-comparison.md` | done |
| C106 | Ideas register: `docs/ideas.md`. Every unproven idea with its evidence, odds and cheapest proof | open, kept current |
| C107 | Trials register: `docs/trials.md`. Every intended script or run with its justification. Written specifications: M1 (`docs/ruler-spec.md`) and S1 to S4 (`docs/specs/`). M2, M3 and M4 are specified after the research queue's section 3 is done and approved | open |
| C108 | Open and check three sources the second reviewer surfaced from search excerpts: a second fingerprint analysis of the 1-bit 1.7B, a second discussion thread on the 27B model page, and the config files of the released 1.7B. Done in batch 3 (`docs/research/batch-3-findings.md`, `docs/research/batch-3-comparison.md`) | done |
| C109 | Batch 2 of the two-reviewer research (knowledge loss, optimizers for discrete weights, BitDistill with OneBit and BinaryLLM): `docs/research/batch-2-findings.md`, `docs/research/batch-2-second-reviewer.md`, `docs/research/batch-2-comparison.md`. Ideas I12 to I16 and trial S4 came out of it | done |
| C110 | Paired damage map of the released 1-bit 1.7B against the teacher, forward passes only (`docs/trials.md`, S4): where the loss sits, whether the layers still line up, whether arithmetic width changes answers | open |
| C111 | Settle on paper, for the sign-and-scale trial's specification: the learning-rate schedule (S73 against S85), the form of a budget on sign changes (I13), and the handling of the tied matrix's two roles (I12) Batch 9 adds two items to settle here (`docs/research/batch-9-comparison.md`, section 4A): whether the scale is its own trained parameter with the sign latent's margin as a free setting, or the mean magnitude of the latents; and which backward rule is used, the identity through the whole rounding or the derivative of the mean magnitude with only the sign passed through. | open |
| C112 | Read the body of S33 and the PRISM article on recall under quantization (S117). S33 read in full in batch 5 (`docs/research/batch-5-findings.md`, section 1C). The article read in full from its file (`docs/research/batch-5-prism-comparison.md`) | done |
| C117 | Reading of the released model's fingerprint on paper, with no reference files: one displacement number reproduces the published sign statistics; three tests added to S2; S5 redefined as movement against budget. `docs/research/fingerprint-displacement-reading.md`, idea I21 | done |
| C118 | Read everything Precision Numerics has published on Boole in full: both model cards, both blog posts if two exist, the runtime repository, its llama.cpp fork, the 32B preview. Record any statement of method, data or budget Done by the first reviewer in batch 8 (`docs/research/batch-8-findings.md`, section 2): the runtime repository in full, the launch post, both model pages and the fork's commit list. No method, data or budget is stated anywhere; the loader calls the scales learned. One post exists. The organization page and the discussion tabs were read afterwards and add nothing on method. The chart of per-task scores was read from the owner's image (C130). | done |
| C119 | Read the rest of the outside study of PrismML's 1.7B files (github.com/AbdelH2O/ternary-bonsai-study): its research log, replication plan, and its 0.8B reports not yet read (`QAT08.md`, `QAT08_CHAT.md`, `GPTQ_PILOT.md`, `GPTQ_V2.md`), and any result of its planned 1.7B run Done by the first reviewer in batch 8 (`docs/research/batch-8-findings.md`, section 3): every report, the trainer, the file-comparison script and its two result files. No 1.7B run exists; the repository has not changed since 6 October 2026. | done |
| C120 | Batch 5 of the two-reviewer research (recipes and repairs not read to the end, the outside forensics project in full, the facts under the first benchmark run): `docs/research/batch-5-findings.md`, `docs/research/batch-5-second-reviewer.md`, `docs/research/batch-5-comparison.md`. Ideas I22 and I23 added | done |
| C121 | The PRISM article in full, and the second reviewer's audit of it checked against the article: `docs/research/batch-5-prism-prompt.md`, `docs/research/batch-5-prism-second-reviewer.md`, `docs/research/batch-5-prism-comparison.md`. A recall, copying and composition probe added to S4; a limit added to idea I16 | done |
| C122 | Read the survey of methods under 2 bits kept by the PRISM article's second author (`under_2bit_literature_survey.md` in github.com/arpitsinghgautam/llm-quantization-gallery), for any 1-bit or ternary recipe or measurement this plan does not hold Done by the first reviewer in batch 8 (`docs/research/batch-8-findings.md`, section 4): the survey in full; BWLA, SAGE-PTQ, PV-Tuning and PTQ1.61 read at source through a fetch tool. SAGE-PTQ's 1.03 bits leaves out about 4 bits per weight of group index. PV-Tuning is prior art for idea I13 and had been missed in batch 2. | done |
| C123 | Batch 6, first reviewer: mirror descent and its relatives, compensation and factorization, the structure of damage, the prior-art search for H20 and capacity: `docs/research/batch-6-prompt.md`, `docs/research/batch-6-findings.md` | done |
| C124 | The two-level capacity measurement on synthetic biographies: stored bits per weight for one sign with one scale per 128, from scratch and distilled, tied and untied output matrix, beside 16-bit and three-level controls (design in `docs/research/batch-6-findings.md`, section 4D). Not run without the project owner's approval Added from the second review: an arm on random strings beside the synthetic facts; stored bits reported both signed and floored, per attribute and in total; every score taken from the packed checkpoint; a plateau rule stated before the run; checkpoints through training so a late loss of facts is seen when it happens. Criticized on paper in batch 9 (`docs/research/batch-9-findings.md`, section 4E): no conversion arm, though conversion is the project's operation; two loads are too few for a curve; one trainer measures the trainer as much as the format; groups of 128 do not fit a narrow model; the tied arm does not test a tied matrix that is 18% of the weights; two sizes show no trend; report per stored bit as well as per weight; it speaks to facts and not to procedures. Prediction to state before any run: 0.2 to 0.3 bits per weight at full load. From the second review, adopted (`docs/research/batch-9-comparison.md`, section 8): a fully specified random source with its entropy computed for the draw actually made; the signed cross-entropy bound per attribute and for whole records, never clipped per attribute; held-out paraphrases of the same facts and a held-out world as controls; a teacher that never sees held-out facts; several loads from under to over the counting bound; depth and width variants; independent worlds as the unit of replication; a plateau rule and a primary checkpoint named in advance; and a reading rule: success at an early checkpoint followed by collapse is a training failure, not a limit of the format. By the reviewers' rulings of 26 November 2026 its specification is to be written now with both reviewers' requirements; no run is approved by that. | open |
| C125 | Read: LittleBit-2; the TWLA method (arXiv 2606.13054) behind S128; the appendix of S129; BinaryRelax (arXiv 1801.06313) and ProxQuant (arXiv 1810.00861) in full; the two compression notebooks of S134 Added after the comparison, read by neither reviewer in full: the structured Kashin paper (arXiv 2609.11687); PBBQ; the 2026 memorization paper (arXiv 2611.01564); the last fifth of S137 with its appendix; the proofs and appendix of S135; the code of S136. Batch 9, first reviewer (`docs/research/batch-9-findings.md`): BinaryRelax (S50), ProxQuant (S164) and ASkewSGD (S135) read whole with appendices; LittleBit-2 (S165) and the structured Kashin paper (S168) whole; AF1 (S137) to its end; TWLA (S167) to 70% with its ablation; the appendix of S129, whose figure values came back unreadable. Not reached: PBBQ and arXiv 2611.01564 (not found by search), the two notebooks of S134, the code of S136. Those move to C136. | done |
| C126 | Batch 6, second review filed and compared: `docs/research/batch-6-second-reviewer.md`, `docs/research/batch-6-comparison.md`. Its claims checked at source; S135 to S137 added; H20 restated with its end condition; idea I24 | done |
| C127 | Batch 7, first reviewer: the LFM target, low-bit LFM and models built like it, carrying a recipe from Qwen to LFM: `docs/research/batch-7-prompt.md`, `docs/research/batch-7-findings.md` | done |
| C128 | Batch 7, second review filed and compared: `docs/research/batch-7-second-reviewer.md`, `docs/research/batch-7-comparison.md`. Its claims checked at source; the transfer test, the format's exceptions and the LFM step threshold restated; ideas I27 and I28 | done |
| C129 | Batch 8, first reviewer: Boole, the rest of the outside study, and what may be missing under 2 bits: `docs/research/batch-8-prompt.md`, `docs/research/batch-8-findings.md` | done |
| C130 | Read Boole's per-task scores from the chart in its model repository. Done from the image supplied by the owner (`docs/research/batch-8-findings.md`, section 2E). The same released 1-bit model scores 67.4 on BFCL in Boole's run and 34.9 in PrismML's table; that benchmark is 3.25 of the 4.09 points between the two averages | done |
| C131 | Batch 8, second review filed and compared: `docs/research/batch-8-second-reviewer.md`, `docs/research/batch-8-comparison.md`. Its claims checked at source: the run script and summary of the independent 1.7B ternary run (S108), the Boole author's earlier papers, the tying algebra | done |
| C132 | Read RaBiT (S161) in full with its released code, and NanoQuant's start procedure (S162): the nearest published relatives of Boole's unknown trainer. Record the single-matrix case, the scale parameters, the start, the loss, the optimizer and the token count Done in batch 9 (`docs/research/batch-9-findings.md`, sections 3B to 3D). RaBiT's code refuses one path in three places though its forward function accepts one; its scales are a row and a column vector per path, trained as free parameters; the embedding and output matrix stay in full precision and frozen; loss is the teacher's outputs plus every layer's hidden states; 200M tokens for six passes; AdamW unless Muon is switched on; the code has an unreported chat-data path with the loss on assistant turns. Its ablation credits its gain to coupling two paths (6.55 to 5.84), which one path lacks. NanoQuant stores two low-rank sign factors, so it is not Boole's storage; its start retrains the block's unconverted matrices after each conversion, which is worth more than its factorization (perplexity 206 to 15.07 on Qwen3-8B). Boole's scales are free trained numbers, as in both code bases; its group scales, binary tied matrix and single path match neither. Not read: NanoQuant's factorization routine, statistics, rank rule and kernels; the last 16% of its paper. | done |
| C133 | Read the trainer of the independent 1.7B ternary run (S108): done, the second reviewer's reading confirmed (`docs/research/batch-8-comparison.md`, section 4A). The Boole author's page: done; it lists a Boole-2B and a 1-bit Boole-27B-preview dated November 2026 whose posts do not load yet (section 4B). The forum thread with his replies: the fetch tool blocks the site | done |
| C134 | Watch for the two announced Boole models (a 2B, and a 1-bit Qwen3.8-27B preview): read their posts, pages and files when public. The author's forum replies are closed as a line of work by the owner's ruling of 26 November 2026 | open |
| C135 | Batch 9 brief written and given to the second reviewer: `docs/research/batch-9-prompt.md`. Three parts: training under a constraint with two paper checks on each candidate method; factorization, rotation and binary-training papers (C125, C132); what two-value weights can store (C125, C124) | done |
| C136 | Left unread after batch 9: PBBQ and arXiv 2611.01564 (neither found by search); the two compression notebooks of S134; the code of S136; the last 30% of S167; LittleBit (S166) beyond its abstract; NanoQuant's factorization routine, statistics, rank rule and kernels; the binary appendix tables of S169; S172 to S174; the first Kashin paper (arXiv 2404.09737) After the comparison: PBBQ is read to its midpoint and arXiv 2611.01564 to 72%; their remainders stay here, with the three-level Qwen3-4B report (S128) and the published version of RaBiT beyond its Qwen3 table. Read in full on 26 November (`docs/research/batch-9-findings.md`, sections 2G, 3 and 4): all of the above, and with them the code of BinaryRelax, ProxQuant, ASkewSGD, PV-Tuning, LittleBit, NanoQuant, RaBiT and SDQ-LLM, the published RaBiT paper whole, and S7 whole. What these tools cannot read: the values inside figures. Not found: public code for S133. | done |
| C137 | Batch 9, second review filed and compared: `docs/research/batch-9-second-reviewer.md`, `docs/research/batch-9-comparison.md`. Checked before anything was taken: the flip-pricing formula, the projection identity, the re-tying rule and the counting bound by arithmetic; the RaBiT Qwen3 table in the paper's published version; Spectra's task tables; PBBQ's method; the memorization paper's capacity figures; the old LittleBit unpacker by repository read | done |
| C138 | The open decisions handed to the two reviewers by the project owner's ruling of 26 November 2026: trading between benchmarks within a step, starting points, rotation, a second set of scales for the tied matrix, models outside the format, the reference for progress, the LFM checkpoints, normalization gains, what must hold before a run or the capacity measurement is specified, and the draft ruler. Brief to the second reviewer, as eleven open questions with evidence and its sources and without options or any reviewer's ruling: `docs/research/rulings-prompt-1.md`. Open until both have ruled and the rulings are compared Returned and compared on 26 November 2026: `docs/research/rulings-1-second-reviewer.md`, `docs/research/rulings-1-comparison.md`. Ten of eleven questions settled; the form of the per-benchmark test is open. The first brief was declined by the second reviewer for steering and rewritten. | done |
| C139 | Write the format and graph contract ruled on 26 November 2026: half-precision scales stored non-negative, the zero scale, groups along a row, padding of short tensors and how it is counted, the grouping of depthwise kernels (the second reviewer's tap-by-tap proposal, held as a proposal), and a full manifest of what the inference graph reads (`docs/research/rulings-1-comparison.md`, section 5) Batch 10 inputs: the reference converter writes every gain and every depthwise kernel in 32 bits and its quantizer leaves them alone, gives a tied embedding 6 bits unless told otherwise, and converts LFM3's head-gate matrices like any matrix; bits per weight under four storage choices for the three models; three tool formats across LFM2, LFM2.5 and LFM3 (`docs/research/batch-10-findings.md`, sections 2F, 3B, 4F) Batch 10, second review: a complete layout rule is proposed (matrices along the input dimension; kernels as a tap by channel matrix; a vector as one row; short tails pooled in a fixed order; an unlisted tensor kind stops the conversion). One point needs the project owner's ruling: LFM2's query and key gains are 64 long, and pairing them (1.125 bits), padding them (2.25 bits) or a short group (1.25 bits) are three different formats (`docs/research/batch-10-comparison.md`, sections 4B, 4C) Rulings, round 2: the layout is settled between the reviewers as T1 and waits for the owner's word, since it changes "a group of 128 along a row". Kernels grouped across 128 adjacent channels for each tap; a vector that divides by 128 as one row; LFM2's query gains then key gains of a layer as one group; an unlisted tensor kind stops the conversion; padding (2.25 bits on those weights) and short groups (1.25) are other formats. Codec: scale a non-negative finite 16-bit number, zero allowed, one stored form, 18 bytes a group. Channel order as the parent has it; any rescaling or reordering belongs to the formula's procedure. The contract also takes the decoder's tests on made-up inputs and the rule that the packed file is what is scored. The pooled query and key scale holds the same functions as two separate scales (`docs/research/rulings-2-comparison.md`, sections 3B and 9). Batch 11: the reference converter writes one-dimensional tensors and normalization weights in 32 bits, the token embedding and output matrix in 16 bits for its ternary file types, and falls back to 16 bits when a tensor fails to quantize; the conformance check reads what each tensor was written as, not the file type (`docs/research/batch-11-comparison.md`, section 4D). | open |
| C140 | Rewrite the ruler to the rulings of 26 November 2026 before any model is scored: full BFCL v3 as the primary tool score with the single-turn score as a bridge; three classes of result; four references; the per-benchmark test with its form marked open; exact item counts; paired resampling by question Batch 10 inputs: Liquid AI's open scorer covers three of the ten benchmarks; its cards give the Qwen parent with thinking off on six of the ten in its own harness; that harness uses few-shot prompts and loose parsing, so LFM parent scores must be measured on this ruler; the LFM2.5 template writes the day's date into tool prompts, so the date is pinned; GPQA Diamond's standard error at these scores is 3.3 points (`docs/research/batch-10-findings.md`, sections 2D, 2E, 4F) Rulings, round 2 add to the ruler: chance values fixed before scoring; a benchmark flagged when its parent is less than 5 points above chance or not shown above it, and still under the loss test; a chance-corrected figure on a fixed subset with a stable denominator; one policy for reasoning-mode breaks, fixed in advance, with template fixtures hashed; five classes of outcome; the 3-point margin applied against the lineage anchor as well as the predecessor (`docs/research/rulings-2-comparison.md`, section 9). From Liquid AI's public harness, read on 26 November 2026 (`docs/research/batch-10-findings.md`, section 2E): parent and student are scored through one runtime and one answer path, since its scores differ by runtime; counted runs are made one sample at a time, since batched greedy decoding matched the serial run on 17 of 30 completions; a chance value is stated for the scorer in use, since a generative scorer gives zero to an answer it cannot parse; truncations and mode breaks are counted per item. S177 gives the only published repeat noise for LFM models: over five sampled repeats the seven-benchmark mean spreads 0.14 to 0.31 points and a single benchmark up to about 2. That is evaluation noise at temperature 0.6, not spread between training runs. From the LFM3 report (S190, sections 6 and 7.6, appendix A): LFM3-1.7B reasons by default, an empty reasoning block turns it off, and the model follows that less consistently on reasoning-heavy tasks; every text score in the report is with reasoning on, so no published thinking-off number exists for it. The LFM3 parent's mode-break rate is measured per benchmark before any comparison. LFM2's tokenizer adds its start token through its post-processor and its chat template writes the same token, so a templated prompt encoded with special tokens on carries it twice; the fixture checks for exactly one. Pipette's own repeat noise, from files that should match their reference (`docs/research/pipette-quality-rows.md`): 8-bit files sit up to 2.6 points from their full-precision reference on a single benchmark, and PrismML's three packings of identical weights differ by up to 2.8, at five sampled attempts per item. LFM3's tokenizer configuration carries its response parser: reasoning in its own field between think tags, tool calls as XML-inline `<function=...>` with `<parameter=...>` values kept unstripped, content closing at `<|im_end|>`; the LFM3 fixtures use it (batch 12 recovery). | open |
| C141 | Write draft specifications, none accepted or run by being written: the artifact check; baseline scoring of the parent and comparators; scales alone with gains frozen; gains alone; both; signs alone and signs with scales; conversion from the parent (`docs/research/rulings-1-comparison.md`, section 8) Added on 26 November 2026: a control that trains on labels alone in the exact format, on the same data and settings as distillation. In Liquid AI's paper at 4 bits it scored below plain rounding (`docs/research/batch-10-followup-comparison.md`, section 6). Added in batch 12: the artifact check counts the packed file's signs against the trained signs before any scoring, and the training specification keeps latents in FP32 or with compensated writes; exported BF16 latents reverted 96% of a ternary fine-tune's code changes (S198). | open |
| C142 | Write what "the same formula" means before any LFM score is seen: inputs, algorithm, loss, data rule and every shape-dependent setting fixed in advance; anything tuned on a confirmatory target is reported as adaptation Batch 10: a draft of the rule is in `docs/research/batch-10-findings.md`, section 3C: what is carried over number for number, what is recomputed from the target by a procedure fixed in advance, what may not be touched, and three things that look like shapes and are not Second review adds two settings that look like shapes and are not: the unit a stage is measured in (documents, or the target's own tokens), and any cut of the teacher's distribution to its top entries, which is a different share of each vocabulary Rulings, round 2: two kinds of transfer are named (the same numbers; the same adaptive algorithm). Three locks: the protocol before any score; Qwen development with every experiment logged, choosing on development criteria; the whole recipe hashed for both LFM targets before either is scored. LFM2-350M checks code only. Exposure counted in documents. LFM2-1.2B is scored first and LFM3-1.7B is not scored under a version LFM2's result has caused to be changed. Not yet defined by either reviewer: what Qwen development reads when a recipe is chosen (`docs/research/rulings-2-comparison.md`, sections 4C and 9). From the full text of Liquid AI's distillation paper (S177; `docs/research/batch-10-findings.md`, section 2H): divergence from the parent on fixed prompts ranked four recipes as their benchmark scores did, and weight error did not, so it is a candidate for the development criterion, with prompts from outside the ten benchmarks; a model trained against one format kept 0.47 of 2.24 points when stored in another, so each track is trained in its own layout; and the peak learning rate differed between sizes of one family. Both reviewers, 26 November 2026: the candidate for what development reads on Qwen is divergence from the parent on fixed prompts from outside the ten benchmarks, never divergence from a file's own source and never weight error. Its limits: four recipes at one size in the source, and one benchmark fell while it improved. It is checked against the ruler on Qwen before it is relied on (`docs/research/batch-10-followup-comparison.md`, section 4). | open |
| C143 | Settle the form of the per-benchmark test between the reviewers once a first pair of checkpoints has been scored on the frozen ruler: observed change against a margin, or the lower confidence bound against it (`docs/research/rulings-1-comparison.md`, section 4) Batch 10 proposal for the transfer test: retention with chance removed, a one-sided five-point margin against the frozen Qwen figure, and benchmarks on which the parent is within three standard errors of chance reported and left out (`docs/research/batch-10-findings.md`, section 3D) After the batch 10 comparison: the project's ten-benchmark ratio stays the primary figure with all ten kept, and the chance-corrected figure is reported beside it; the first reviewer's exclusion of near-chance benchmarks is withdrawn. Proposed by the second reviewer and taken: a floor on the Qwen result (70% proposed, 65% for the target). Still open between the reviewers: one-sided against two-sided, and three seeds against five or more by a rule; the spread between seeds is to be measured on Qwen first (`docs/research/batch-10-comparison.md`, sections 4E, 6) Rulings, round 2: closed between the reviewers. One checkpoint is descriptive. A confirmed step needs, on every benchmark, the lower one-sided 95% bound of the mean change across training runs on the fixed items above minus 3 points, against the predecessor and the lineage anchor; the interval that treats items as a sample is printed and governs any statement about ability beyond the suite. Transfer: three labels, not worse, equivalent, better, all computed; the plan's hypothesis H4 fails only on the low side. Runs: five at least, then a number fixed in advance with the spread at its upper estimate and 90% power; for a transfer at a spread of 4 points, 34 a family. A confirmed five-point step needs a true gain above five. Left for the document: the form of the per-benchmark guardrail across families, and the number of runs for a step (`docs/research/rulings-2-comparison.md`, sections 4A and 4C). | open |
| C144 | On paper and by a script on the parent's weights only: fold the 56 gain vectors that sit before attention and the feed-forward block into the matrices that read them, and measure how the spread of magnitudes within groups of 128 changes (idea I34) Batch 10: the fold is not free. It replaces an exactly stored 16-bit gain with a factor per column that the format cannot hold; the script should report the error of the folded and the unfolded parent side by side (idea I34, corrected) Rulings, round 2: only gains whose every reader is a linear map fold exactly (114,688 in Qwen3-1.7B, 65,536 in LFM2-1.2B, 98,304 in LFM3-1.7B). The fold is not the default: a strict arm without it and one with it are both read here and then run on Qwen, and the formula freezes one. Bits per weight are printed over the parent's count and over the count left. Qwen's figure with the remaining 9,216 gains in 16 bits is 1.12500469, not strict (`docs/research/rulings-2-comparison.md`, section 3A). S177 in full: distillation raised weight error by 4.3% to 7.4% while improving every measure of function, and supervised tuning left weight error unchanged while scoring worst. The reading of this row describes the parent; it does not decide between the two strict arms, which are both trained. | open |
| C145 | Batch 10 brief written and given to the second reviewer: `docs/research/batch-10-prompt.md`. Three parts: LFM3 in depth with the 4-bit-adapted weights as a control; the transfer rule in writing, with ideas I24 to I29 and I34; the sources read in part in batches 6 and 7 | done |
| C146 | Batch 10, first review filed: `docs/research/batch-10-findings.md`. LFM3 gathered in one place; the reference runtime's treatment of each tensor kind; a transfer rule, tensor table, test and attribution arms; ideas I24 to I29 and I34 worked through, with I34 corrected and I27 lowered; the sources of batches 6 and 7 finished, with the true storage of two one-shot baselines and a correction on Bi-Mamba. Not opened: the full text of S177 and the results table of S179, each behind an approval that was not given | done |
| C147 | Batch 10, second review filed and compared: `docs/research/batch-10-second-reviewer.md`, `docs/research/batch-10-comparison.md`. Checked at source before anything was taken: the community fidelity table and its manifest, both configuration files, the start of the compensation paper (S35), the inequality in the perceptron note (S41), the MLX build's settings, and the arithmetic of the seed rule and of the plain 4-bit retention. The second review did not meet the reading standard | done |
| C148 | Rulings, round 2: the decisions batch 10 left open, handed to the two reviewers by the project owner on 26 November 2026: tensors shorter than a group, exact changes made to the parent before conversion, what makes the transfer claim auditable, the test of a transfer, benchmarks near chance, whether a transfer depends on the Qwen result, the number of training runs, the form of the per-benchmark test, what may be run after a shortfall, the roles of three further checkpoints, LFM3's reasoning mode, and whether any ruling of round 1 changes. Brief to the second reviewer, as twelve open questions with evidence and its sources and without options or any reviewer's ruling: `docs/research/rulings-prompt-2.md`. Open until both have ruled and the rulings are compared Returned and compared on 26 November 2026: `docs/research/rulings-2-first-reviewer.md`, `docs/research/rulings-2-second-reviewer.md`, `docs/research/rulings-2-comparison.md`. All twelve questions settled between the reviewers, and round 1's open point on the per-benchmark test closed. Five items wait for the owner's word: the layout for tensors with no row of 128, the 3-point loss margin, the 70 and 65 floor, 90% power, and the 5-point near-chance band. Each settled ruling with its reason is in section 9 of the comparison. | done |
| C149 | Write the scoreboard rule ruled in round 2 of the rulings (26 November 2026): the ten-benchmark ruler records every descriptive result; a confirmed claim comes from a recipe chosen by a selection rule fixed in advance and then trained and packed fresh; every attempt is kept in a ledger that is never rewritten; a set of items that no selection has read backs any broad claim and sits beside the ten benchmarks without changing them. What that set contains is not chosen (`docs/research/rulings-2-comparison.md`, sections 4C and 5) | open |
| C150 | Write the reliability record ruled in round 2 of the rulings (26 November 2026): how often the frozen recipe yields a valid packed file, the quality of the runs that do, every failed run with its kind (a fault of the machine or a fault of the method), and any retry rule fixed before testing. Five successes in five show a success rate above 54.9% (`docs/research/rulings-2-comparison.md`, section 5) | open |
| C151 | Batch 10 follow-up: the workshop paper on Liquid AI's distilled 4-bit builds and a copy of the Caltech patent application's text, supplied by the project owner, read by both reviewers and compared: `docs/research/batch-10-findings.md` sections 2H and 4B, `docs/research/batch-10-followup-second-reviewer.md`, `docs/research/batch-10-followup-comparison.md`. No ruling changed. Unseen by both: the application's drawings | done |
| C152 | The drawings of the Caltech application: both reviewers searched and neither obtained one; the project owner supplied the official publication; all 40 pages read and the four histograms measured from the page images: `docs/research/batch-10-figures-first-reviewer.md`, `docs/research/batch-10-figures-second-reviewer.md`, `docs/research/batch-10-figures-comparison.md`. The plan's rows on the application and hypothesis H23 corrected | done |
| C153 | Batch 11, issued 27 November 2026: A, figures in the sources the plan rests on; B, what development reads, and the unread set; C, sources known and not yet read. Brief: `docs/research/batch-11-prompt.md` Returned by both reviewers and compared (`docs/research/batch-11-findings.md`, `docs/research/batch-11-second-reviewer.md`, `docs/research/batch-11-comparison.md`). | done |
| C154 | The development measure, a research item that waits on U3. Second reviewer's contract: training text, a development suite of the project's own in the ten benchmarks' formats from separate sources, a calibration and validation panel of independent recipe families, and confirmation; the decider is signed task correctness on the development suite, with agreement and KL as screens; a cheaper measure ranks close candidates only after passing a gate written in advance on held-out families; its check against benchmark-like scores runs on a replica set of newly written items, never on the ten benchmarks. The first reviewer withdraws its own proposal (agreement as decider, one validation read of the ten) in favour of this one, keeping the three public low-bit models of the parent in the panel (`docs/research/batch-11-comparison.md`, section 4B) From the second reviewer's recovery addendum: every split is fixed as a manifest of documents and token intervals written by one function from the real tokenizer and sequence length, used for both exclusion and scoring; a run fails if any training interval meets a development, validation or test interval, or if a document or a near copy sits in two splits; synthetic tests recreate both leaks of the forensics project (S73, F11) Batch 12: the agreement screen is the expected agreement rate under optimal coupling, one minus total variation (S199); the parent's distribution is stored as its top 128 tokens plus one tail bucket, checked per candidate against full KL because a 1-bit student can move mass into the tail (S206); CAT-Q's ternary Qwen3-1.7B joins the panel (S209); option-order and parser fixtures for MMLU-Redux and GPQA Diamond run on a diagnostic set (S208). Measured reason for the confirmation set: a ternary recipe picked on its development suite scored 91% there and 56% on held-out tasks (S207). Batch 12 recovery: beside every retention figure, report the share of items the parent gets right and the student wrong (L) and the reverse (G); the accuracy change is G - L and the flip rate G + L (S51). Any cheap measure is tested by its selector regret on development candidates: the points given up by picking its best against the best on outcome (S191's near-lossless zone: 0.7 and 1.5 points) | open |
| C155 | Read the LFM3 technical report (S190) beyond section 12 and table 28: architecture, tokenizer, thinking-off behaviour, post-training and figures 6 December 2026: sections 3, 5, 6 and 7 and appendices A and B read through the arXiv text. Architecture and parameter split agree with this plan's table (embedding 262M, feed-forward 1.13B, convolution 218M, attention 116M). Not read: figures, the multimodal sections 4 and 8 to 11, and the case studies. | open |
| C156 | Pipette's quality rows for every file under 4 bits and every LFM file, with the full-precision reference in the same mode, from the rendered results page and its network responses in a browser; its export holds performance only Without a browser, 6 December 2026: the leaderboard page carries 4-bit rows only; the results and data pages fill their rows in the browser. The files under 2 bits that Pipette lists are 27B models: Bonsai-27B at Q1_0, Qwen3.5-27B and Qwen3.6-27B at IQ1_M, Ternary-Bonsai-27B at Q2_g64. 6 December 2026, files under 2 bits read from the rendered results page through the project owner's browser (`docs/research/pipette-quality-rows.md`): all with reasoning on. PrismML's Bonsai-27B at Q1_0, this project's format, keeps 85.6% of Qwen3.6-27B's average (73.4 against 85.7; IFBench 82.8%, IFStruct 87.8%, GPQA Diamond 73.2%, MATH-500 96.3%); llama.cpp's untrained IQ1_M of the same parent keeps 30.5%. PrismML's three ternary packings, identical weights, differ by up to 2.8 points on one benchmark. Still to read: the LFM rows Liquid AI's models read the same way: LFM3-1.7B's 4-bit files keep 99% to 101% of Pipette's reference with reasoning on; LFM2.5-350M at plain Q4_0 with reasoning off keeps 74.1%; 8-bit files land up to 2.6 points above their reference on one benchmark. LFM2 is not on Pipette. Still to read: LFM2.5-1.2B rows | open |
| C157 | Batch 12, issued 6 December 2026: A, what is new since mid-November 2026; B, shortcuts that would save the project work; C, the reading backlog. Brief: `docs/research/batch-12-prompt.md` Both returns filed and compared: `docs/research/batch-12-findings.md`, `docs/research/batch-12-second-reviewer.md`, `docs/research/batch-12-comparison.md`. The owner's recovery addendum: `docs/research/batch-12-recovery-second-reviewer.md`, compared in `docs/research/batch-12-recovery-comparison.md`. | done |
| C158 | Teacher-text candidates: the 76,800 non-thinking rollouts in Qwen3-1.7B's template (S205). Before any use, check its prompts against the ten benchmarks' items, its licence chain and its 14.3% of truncated completions; it is text from a larger teacher, not the parent's distribution. Evidence for the model's own outputs as calibration text: NVIDIA calibrated Bolt E4B's 4-bit file on about one million tokens of RL rollouts from the chosen BF16 checkpoint and gained 2.58 points on the mean of 21 tasks over the uncalibrated file, winning 18 (S211; 4-bit, mostly reasoning on) | open |
| C159 | Batch 13, issued 8 December 2026: A, code that is public and unread, and code announced and not released; B, the files the project's tests stand on (model headers, LFM3's tokenizer, the rollout dataset of C158, Pipette's LFM2.5-1.2B rows) and sources still read in part; C, whether a cheap measure can choose between 1-bit recipes (U3), and new work since 1 December 2026. Brief: `docs/research/batch-13-prompt.md` | open |
| C116 | Find a public pair of a full-precision parent and a 1-bit child trained from it by a known recipe, without an access form. Done by both reviewers: `docs/research/batch-4-pair-search-comparison.md`. ParetoQ's files are not obtainable. Found instead: Boole-1.7B, a second released 1-bit Qwen3-1.7B, and an independent ternary reproduction with a published recipe | done |
| C115 | Batch 4 of the two-reviewer research (which decisions conversion breaks, published 1-bit and ternary training recipes, scale-only training and exact transformations): `docs/research/batch-4-findings.md`, `docs/research/batch-4-second-reviewer.md`, `docs/research/batch-4-comparison.md`. Ideas I19 and I20, trial S5, a margin-survival table in S4, failure fields in M1 and settings for M2 and M3 came out of it | done |
| C114 | Batch 3 of the two-reviewer research (the released model's weights, reasoning recovery from the model's own text, faster and controlled sign training): `docs/research/batch-3-findings.md`, `docs/research/batch-3-second-reviewer.md`, `docs/research/batch-3-comparison.md`. Ideas I17 and I18 and new tests in S2 and S4 came out of it | done |
| C113 | Research queue: `docs/research-queue.md`. Every open piece of reading and paper work, what each helps, its batch, and an account of every open row of this checklist. Research for the next five points is finished when its section 3 is done and its section 5 is settled | open |
| C68 | Outside note on functional equivalence reviewed: column factors and commit-and-compensate tested (`exp_equivalence_note.py`) | done |
| C37 | Read S33 and S34 in full, with released code. Done in batch 2 (`docs/research/batch-2-findings.md`, section 2). S33 is a refiner of error-compensated rounding at 3 and 4 bits with no 1-bit result. S34's one comparison with straight-through training is 100 steps on a 0.13B ternary checkpoint; its models up to 2.7B are trained from scratch with no straight-through baseline. Neither is a candidate optimizer. S34's language-model code is public in `aimlab-wustl/SD-SA` under `llm/` since 29 October 2026; read in batch 12's recovery: its deterministic cap passes every signal tied at the cutoff, and its training copy keeps a dense tensor of the discrete values (`docs/research/batch-12-recovery-comparison.md`) | done |
| C33 | Gauge search script: optimize the exact symmetries of Qwen3-1.7B toward plus or minus group scale and verify identical logits before and after | open |

### Build and trials

| Id | Item | Status |
|---|---|---|
| C12 | Repository created, rules in section 7 in place | open |
| C13 | T0 won | open |
| C14 | `PREREGISTRATION.md` written: margin of 1.4 points and its derivation, the question-pool enlargement list, dev set, recipe race rule | open |
| C15 | T1 won | open |
| C16 | T2 measured, T3 race run | open |
| C17 | H3 rotation test run, binary and ternary | open |
| C18 | LFM2 checkpoint chosen and pinned, license read Batch 7: license read (LFM Open License v1.0: research, conversion and publishing converted weights are permitted with the license attached; commercial use below 10 million US dollars of annual revenue). Candidates with weight revisions recorded (`docs/research/batch-7-findings.md`, section 2I). The choice is the owner's (section 10). Weight revisions for all three candidates are now recorded, LFM2-350M included. On the project's suite LFM2-1.2B is a weak teacher on four tasks (two at chance), which bears on the choice: `docs/research/batch-7-findings.md`, section 2E. The license half of this row is closed; what remains is the owner's choice of target. | open |
| C19 | H5 exceptions ablation run on LFM2 | open |
| C20 | T4 won | open |
| C21 | T5 won | open |
| C22 | T6 won | open |
| C23 | T7 won | open |
| C24 | Write-up for the research community: hypotheses, protocol, all results including failures, code and manifests | open |

## 10. Decisions needed from the project owner

1. **Primary metric.** The 10-benchmark mean (section 6B rule 1), or the 6-benchmark mean PrismML headlines.
2. **Judge policy.** Rule-based scoring only (section 6B rule 4), accepting lower absolute numbers than PrismML published.
3. **Repository.** Name, and private until the write-up or public from the start.
4. **Machine.** Which Mac carries training.
5. **Seeds.** Three as the minimum (section 6B rule 6), or higher.
6. **A ternary rung.** Whether to add a trophy for matching Ternary Bonsai at 1.7B with the rotation, beside the binary one. The published evidence in section 2I puts ternary near 95 to 97% retention at small sizes and binary near 70%, and one independent group has already reproduced most of the ternary result. Binary stays the stretch target either way.
7. **The LFM target.** The first reviewer recommends LFM3-1.7B as the target with LFM2-1.2B as a second transfer point and LFM2-350M as the engineering check (`docs/research/batch-7-findings.md`, section 2I). The second reviewer recommends LFM2-1.2B as the target with LFM2-350M as the check, LFM2.5-1.2B-Instruct as the first extension and LFM3 afterwards as a third family (`docs/research/batch-7-comparison.md`, section 6). Both run LFM2-1.2B; the choice is which model is the claim's first result. LFM3-1.7B is Liquid AI's current model and matches Qwen3-1.7B in size; LFM2-1.2B is the only LFM with a published score on the project's ten benchmarks. Settled between the reviewers on 26 November 2026 (`docs/research/rulings-1-comparison.md`): LFM2-1.2B is the first confirmatory target, LFM2-350M the engineering check, LFM3-1.7B a separately locked second target, LFM2.5-1.2B-Instruct a control for a model already adapted to 4 bits. The first reviewer gave way on a fact from LFM3's card: it reasons by default and its maker warns that turning reasoning off is unreliable, while the ruler is scored with reasoning off.
8. **Five items from the rulings of round 2 (26 November 2026).** Settled between the reviewers and proposed to the owner (`docs/research/rulings-2-comparison.md`, section 4B). The layout for tensors with no row of 128: kernels grouped across 128 channels for each tap, a vector that divides by 128 as one row, LFM2's query and key gains of a layer in one group. A loss margin of 3 points per benchmark, against the predecessor and against the lineage anchor. A floor for the first transfer claim: Qwen at 70% retention or above and the target at 65% or above. Run designs at 90% power. A benchmark flagged as near chance when its parent is less than 5 points above chance or not shown to be above it.

## 11. Sources

- S1. PrismML, "1-bit Bonsai 8B", March 2026. https://github.com/PrismML-Eng/Bonsai-demo/blob/main/1-bit-bonsai-8b-whitepaper.pdf
- S2. PrismML, "Ternary Bonsai 8B", April 2026. https://github.com/PrismML-Eng/Bonsai-demo/blob/main/ternary-bonsai-8b-whitepaper.pdf
- S3. PrismML, "Bonsai 27B", July 2026. https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-27b-whitepaper.pdf
- S4. PrismML, "Ternary Bonsai 2 27B", September 2026. https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- S5. PrismML, "Ternary Bonsai 2 2B / 4B / 9B", October 2026. https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-small-whitepaper.pdf
- S6. PrismML-Eng/Bonsai-demo, README.md, MODEL-FORMATS.md, Bonsai1_README.md at commit de058d0. https://github.com/PrismML-Eng/Bonsai-demo
- S7. Microsoft, "BitNet b1.58 2B4T Technical Report". https://arxiv.org/abs/2504.12285
- S8. Microsoft, "BitNet Distillation". https://arxiv.org/abs/2510.13998
- S9. Xu et al., "OneBit: Towards Extremely Low-bit Large Language Models". https://arxiv.org/abs/2402.11295
- S10. "Rethinking 1-bit Optimization Leveraging Pre-trained Large Language Models". https://arxiv.org/abs/2508.06974
- S11. Qwen3-1.7B. https://huggingface.co/Qwen/Qwen3-1.7B
- S12. Liquid AI, "LFM2 Technical Report". https://arxiv.org/abs/2511.23404
- S13. Evan Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations". https://arxiv.org/abs/2411.00640
- S14. Azizan, Lale, Hassibi, "Stochastic Mirror Descent on Overparameterized Nonlinear Models". https://arxiv.org/abs/1906.03830
- S15. Studer, Goldstein, Yin, Baraniuk, "Democratic Representations". https://arxiv.org/abs/1401.3420
- S16. Lybrand, Saab, "A Greedy Algorithm for Quantizing Neural Networks", JMLR 2021. https://arxiv.org/abs/2010.15979
- S17. Azizan, Lale, Hassibi, "Explicit Regularization via Regularizer Mirror Descent". https://arxiv.org/abs/2202.10788
- S18. Akhtiamov, Ghane, Hassibi, "One-Bit Quantization for Random Features Models". https://arxiv.org/abs/2510.16250
- S19. ThakiCloud, "Bonsai 1-bit Reproduction Study", README. https://github.com/ThakiCloud/bonsai-1bit-repro
- S20. "I took Bonsai 2 27B apart: the format is public, the last 8% is trained", discussion 44. https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/discussions/44
- S21. Chen et al., "EfficientQAT: Efficient Quantization-Aware Training for Large Language Models", ACL 2025. https://arxiv.org/abs/2407.11062
- S22. van Breugel, Bondarenko, Whatmough, Nagel, "FPTQuant: Function-Preserving Transforms for LLM Quantization", ICML 2026. https://arxiv.org/abs/2506.04985 Code: https://github.com/Qualcomm-AI-research/fptquant
- S23. "Neural Compression over Equivalence Classes: Exact Gauges and Functional Rate-Distortion". https://arxiv.org/abs/2611.07233
- S24. Dong et al., "STBLLM: Breaking the 1-Bit Barrier with Structured Binary LLMs", ICLR 2025. https://arxiv.org/abs/2408.01803
- S28. Chee et al., "DiscQuant: A Quantization Method for Neural Networks Inspired by Discrepancy Theory", COLT 2025. https://arxiv.org/abs/2501.06417
- S29. Zheng et al., "Right On Q: Recovering Reasoning under Quantization via Self-Generated Trajectories". https://arxiv.org/abs/2610.29378
- S30. Chen et al., "Train Where the Quantized Model Goes: On-Policy Distillation for Low-Bit Reasoning". https://arxiv.org/abs/2609.26708
- S31. Gu et al., "BTC-LLM: Efficient Sub-1-Bit LLM Quantization via Learnable Transformation and Binary Codebook", ACL 2026. https://aclanthology.org/2026.acl-long.1066/
- S32. "PrismQuant: Optimal Null-Space Rotations for Grouped Quantizers". https://arxiv.org/abs/2609.32429
- S33. Kimura, Ichikawa, "JointQ: Joint Scale-and-Integer Quantization for Large Language Models". https://arxiv.org/abs/2611.20384
- S34. Chen et al., "Noise-shaped Sampling and Annealing for Scalable On-the-edge Training of Binary and Ternary AI Models". https://arxiv.org/abs/2610.22621 Code: https://github.com/aimlab-wustl/SD-SA
- S35. Noda, "Cross-Layer Error Compensation and Finite-Sample Feature-Statistics Matching for Extreme Low-Bit Quantization of Large Language Models". https://arxiv.org/abs/2607.14630 Its start is not the teacher: the latent weight is set from the weight clipped at 0.95 of the group's mean magnitude, which clips about 45% of a bell-shaped group; its update differentiates through the squashing function with an adaptive optimizer and is not a mirror step; its two tables differ for the same checkpoints (9.56 and 9.62). Confirmed at source in batch 10.
- S36. Boža, Macko, "Addition Is Almost All You Need: Compressing Large Language Models with Double Binary Factorization", TMLR 2026. https://arxiv.org/abs/2505.11076
- S37. Hassibi, Lale, Naucler, "Systems and Methods for Training Neural Networks and Related Machine Learning Models", US patent application publication 20260220467 A1, application 19/460,181, priority January 24, 2025, published July 30, 2026, assignee California Institute of Technology, status pending. The official publication, 40 pages with 15 drawing sheets, read whole from a copy the project owner obtained. https://patents.google.com/patent/US20260220467A1/en International publication WO 2026/161822 A1 of the same family (PCT/US2026/012584, published 30 July 2026, priority US 63/749,353 of 24 January 2025): 207 claims, among them training-concurrent quantization from a pretrained model by mirror-descent updates that concentrate the weights in two modes, to a single bit (claims 37, 67 to 69). https://patents.google.com/patent/WO2026161822A1/en
- S38. Ajanthan, Gupta, Torr, Hartley, Dokania, "Mirror Descent View for Neural Network Quantization", AISTATS 2021. https://ora.ox.ac.uk/objects/uuid:c4667b8a-45f5-48c4-98e9-ee6175369df7
- S39. Sahin Lale, Google Scholar profile, affiliation line. https://scholar.google.com/citations?hl=en&user=WBLHQKcAAAAJ
- S40. Morris et al., "How much do language models memorize?", arXiv 2505.24832, published in PMLR volume 306. https://arxiv.org/abs/2505.24832
- S41. Altschuler, Tikhomirov, "A note on the capacity of the binary perceptron", arXiv 2401.15092: conjectured capacity about 0.833, lower bound proven by Ding and Sun (2019), upper bound 0.847. https://arxiv.org/abs/2401.15092 The note states its expression at 0.847 is below minus ln 2 by more than 0.002; its own numbers give a margin of 0.00043. The bound survives with a smaller margin, and the same expression gives the threshold (1 + ln 2)/2 = 0.84657 (batch 10, second reviewer, confirmed at source).
- S42. Cover, "Geometrical and Statistical Properties of Systems of Linear Inequalities with Applications in Pattern Recognition", IEEE Transactions on Electronic Computers, 1965.
- S43. Cover, Thomas, "Elements of Information Theory", rate distortion function of a Gaussian source.
- S44. Hu, Ramachandran, "The Structure of Quantization Damage in LLMs: Why the Next Bit Should Be Spent Globally", arXiv 2609.01587. Version 1 is dated 2 September 2026 and version 2 15 November 2026; version 2 adds a column for the share held by the single largest layer and keeps the budget table. https://arxiv.org/abs/2609.01587
- S45. "Perplexity Can Miss SAE Feature Damage Under Quantization", first posted as "How Quantization Changes Interpretable Features", arXiv 2606.03002. https://arxiv.org/abs/2606.03002
- S46. Li et al., "WinQ: Accelerating Quantization-Aware Training of Language Models Around Saddle Points", ICML 2026. https://arxiv.org/abs/2605.17471
- S47. Liu et al., "ParetoQ: Improving Scaling Laws in Extremely Low-bit LLM Quantization", NeurIPS 2025. https://arxiv.org/abs/2502.02631
- S48. Panferov et al., "QuEST: Stable Training of LLMs with 1-Bit Weights and Activations", ICML 2025. https://arxiv.org/abs/2502.05003
- S49. "Quantization-Aware Pre-Training with Constrained Empirical Weight Distribution". https://arxiv.org/abs/2609.32659
- S50. Yin et al., "BinaryRelax: A Relaxation Approach for Training Deep Neural Networks with Quantized Weights", SIAM Journal on Imaging Sciences, 2018. https://arxiv.org/abs/1801.06313
- S51. Dutta, Krishnan, Kwatra, Ramjee, "Accuracy is Not All You Need", NeurIPS 2024. https://arxiv.org/abs/2407.09141 NeurIPS 2024 version with appendix tables 25 to 27: https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0e956681b04ac126679e8c7dd706b2e-Abstract-Conference.html
- S52. Wang et al., "CAT-Q: Cost-efficient and Accurate Ternary Quantization for LLMs", ICML 2026. https://arxiv.org/abs/2606.26650
- S53. Wang et al., "Attend to Your Own Thoughts: Breaking the Barrier for Post-Training Quantization of Reasoning LLMs through the Lens of 1.58-Bit Quantization". https://arxiv.org/abs/2608.01078
- S54. facebookresearch/ParetoQ, README.md results table. https://github.com/facebookresearch/ParetoQ
- S55. Pouransari, Tu, Tuzel, "Least Squares Binary Quantization of Neural Networks", CVPR Workshops 2020. https://arxiv.org/abs/2001.02786
- S56. mit-han-lab/llm-awq, `awq/quantize/auto_scale.py`, function `scale_ln_fcs`. https://github.com/mit-han-lab/llm-awq
- S57. xuyuzhuang11/OneBit, source repository. https://github.com/xuyuzhuang11/OneBit
- S58. explosion/spacy-models, release `en_core_web_trf-3.7.3` (RoBERTa-base weights and tokenizer). https://github.com/explosion/spacy-models/releases/tag/en_core_web_trf-3.7.3
- S59. `llm-smollm2` 0.1.2 on the Python Package Index, bundling `SmolLM2-135M-Instruct.Q4_1.gguf`. https://pypi.org/project/llm-smollm2/
- S60. Lopardo, Harish, Arnett, Gupta, "Weight Tying Biases Token Embeddings Towards the Output Space", Findings of ACL 2026. https://arxiv.org/abs/2603.26663
- S61. Anshumann, Zaidi, Kedia and others, "Sparse Logit Sampling: Accelerating Knowledge Distillation in LLMs", ACL 2025. https://arxiv.org/abs/2503.16870
- S62. Cameron, Gelbach, Miller, "Robust Inference with Multi-way Clustering", NBER technical working paper 327. https://www.nber.org/papers/t0327
- S63. Owen, "The Pigeonhole Bootstrap", Annals of Applied Statistics 2007. https://artowen.su.domains/reports/pbs2.pdf
- S109. An outside study of PrismML's ternary and 1-bit 1.7B files, with its own ternary training on a 0.8B model. https://github.com/AbdelH2O/ternary-bonsai-study
- S110. Permea2.0-1.7B, a repair of PrismML's ternary 1.7B inside its format. https://huggingface.co/taniii1234/Permea2.0-1.7B
- S111. EdgeRazor, 2026. https://arxiv.org/abs/2605.04062 Code https://github.com/zhangsq-nju/EdgeRazor
- S112. GSQ, 2026. https://arxiv.org/abs/2604.18556 Code https://github.com/IST-DASLab/GSQ Its use on PrismML's 27B: https://huggingface.co/ProCreations/bonsai-2-27b-gsq-rco-gguf
- S113. The ten-percent-challenge entry on the 1-bit 1.7B. https://github.com/qeinstein/ten-percent-challenge
- S114. TernaryQuench, an open trainer for CAT-Q's method. https://github.com/penk/ternary-quench
- S115. JointQ, 2026. https://arxiv.org/abs/2611.20384 Code https://github.com/FujitsuResearch/OneCompression
- S116. The upstream MLX change that adds 1-bit weights, commit e0408d47328de4f6a1a67dae48db74c60f16c423. https://github.com/ml-explore/mlx
- S117. PRISM, a diagnostic study of recall under quantization, Discover Computing 29:700, 2026. https://link.springer.com/article/10.1007/s10791-026-10580-5 Its stated code address, https://github.com/Swa-s-tik/PRISM, returned not found on 2026-11-24
- S118. Scion, the forensics project's successor. https://github.com/sky-is-green/scion
- S119. Akhtiamov, Ghane, Pooladzandi, Hassibi, "Implicit Bias and Convergence of Matrix Stochastic Mirror Descent", 2026. https://arxiv.org/abs/2602.18997
- S120. Zhang and others, "MagR: Weight Magnitude Reduction for Enhancing Post-Training Quantization", NeurIPS 2024. https://arxiv.org/abs/2406.00800 Code https://github.com/AozhongZhang/MagR
- S121. Zhang, Zhang, Colbert, Saab, "Qronos: Correcting the Past by Shaping the Future in Post-Training Quantization". https://arxiv.org/abs/2505.11695
- S122. Zhang, Zhang, Colbert, Saab, "Provable Post-Training Quantization: Theoretical Analysis of OPTQ and Qronos". https://arxiv.org/abs/2508.04853
- S123. Zhang, Zhou, Saab, "Post-training Quantization for Neural Networks with Provable Guarantees". https://arxiv.org/abs/2201.11113
- S124. Zhang, Saab, stochastic path-following quantization. https://arxiv.org/abs/2309.10975
- S125. Ghane, Akhtiamov, Hassibi, "One-Bit Quantization and Sparsification for Multiclass Linear Classification with Strong Regularization". https://arxiv.org/abs/2402.10474
- S126. Akhtiamov, Ghane, Hassibi, "Regularized Linear Regression for Binary Classification", ISIT 2024. https://arxiv.org/abs/2311.02270
- S127. "Quantization of Large Language Models with an Overdetermined Basis", 2024. https://arxiv.org/abs/2404.09737
- S128. "Post-Training Ternarization of Qwen3-4B", 2026. https://arxiv.org/abs/2609.01962
- S129. Allen-Zhu, Li, knowledge capacity scaling laws. https://arxiv.org/abs/2404.05405
- S130. Zhou and others, "Incremental Network Quantization", ICLR 2017. https://arxiv.org/abs/1702.03044
- S131. "RPR: Random Partition Relaxation for Training Binary and Ternary Weight Neural Networks". https://arxiv.org/abs/2001.01091
- S132. "Exact Backpropagation in Binary Weighted Networks with Group Weight Transformations". https://arxiv.org/abs/2107.01400
- S133. "Beyond Shadow Weights: Quantization-Aware Training as Quantized-Endpoint Descent", 2026. https://arxiv.org/abs/2609.21834
- S134. Code of S36, Apache-2.0. https://github.com/usamec/double_binary
- S135. Leconte, Schechtman, Moulines, "ASkewSGD: An Annealed Interval-Constrained Optimisation Method to Train Quantized Neural Networks". https://arxiv.org/abs/2211.03741
- S136. "SDQ-LLM: Sigma-Delta Quantization for 1-bit LLMs of any size". Three levels at an oversampling ratio of 2 store 3.16 bits per original weight. https://arxiv.org/abs/2510.03275
- S137. "All for 1-Bit" (AF1): double binary factorization with a correction in the unused directions, a rank budget per layer, and distillation of the scaling vectors with signs frozen. https://arxiv.org/abs/2609.06161
- S138. Liquid AI, "Introducing LFM3: Every Modality for Specialized Intelligence", 27 October 2026. https://www.liquid.ai/blog/lfm3 Model and code: https://huggingface.co/LiquidAI/LFM3-1.7B
- S139. Liquid AI, "Introducing LFM2.5", 5 January 2026. https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai
- S140. Liquid AI, "LFM2.5 Q4_0: Quantization-Aware Distillation for Edge Deployment", 19 August 2026. https://www.liquid.ai/blog/qad
- S141. LFM Open License v1.0, and the LFM2-1.2B repository. https://huggingface.co/LiquidAI/LFM2-1.2B
- S142. "Ternary Mamba: Grouped Quantization-Aware Training of W1.58A16 State Space Models". https://arxiv.org/abs/2606.18114
- S143. "Bi-Mamba: Towards Accurate 1-Bit State Space Models", TMLR 2025. https://arxiv.org/abs/2411.11843
- S144. "Density Field State Space Models: 1-Bit Distillation, Efficient Inference, and Knowledge Organization in Mamba-2". https://arxiv.org/abs/2606.10932
- S145. "Nemotron 3.5 Bolt 74B-A9B 24GB". https://arxiv.org/abs/2610.33039
- S146. "Low-Bit Quantization Favors Undertrained LLMs". https://arxiv.org/abs/2411.17691
- S147. ggml-org/llama.cpp, `src/models/lfm3.cpp` and `conversion/lfm3.py`. https://github.com/ggml-org/llama.cpp
- S148. Liquid AI, the 32-bit weights behind its distilled 4-bit build, with provenance. https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/tree/main/qad
- S149. ggml-org/llama.cpp, `src/llama-quant.cpp` (tensors excluded from quantization) and `ggml/src/ggml-common.h` (`block_q1_0`). https://github.com/ggml-org/llama.cpp
- S150. "Training Dynamics Impact Post-Training Quantization Robustness". https://arxiv.org/abs/2510.06213
- S151. "Scaling Laws for Precision". https://arxiv.org/abs/2411.04330
- S152. "BD-Net: Has Depth-Wise Convolution Ever Been Applied in Binary Neural Networks?". https://arxiv.org/abs/2511.17633
- S153. A Q2_K test file of LFM3-1.7B with scores. https://huggingface.co/vatsal-roy-29/LFM3-1.7B-Q2_K-no-imatrix-BROKEN
- S154. PrismML, "Ternary Bonsai 2.5 27B", November 2026. Read from the file supplied by the owner; notes in `docs/research/bonsai-2-5-whitepaper-notes.md`.
- S155. Zhao, Xu, Yang, "BWLA: Breaking the Barrier of W1AX Post-Training Quantization for LLMs", ACL 2026. https://arxiv.org/abs/2605.00422
- S156. Abdalla, Hussein, Wu, Manocha, "Minimizing the Hidden Cost of Scales: Graph-Guided Ultra-Low-Bit Quantization for Large Language Models", 2026. https://arxiv.org/abs/2606.05429
- S157. Malinovskii, Mazur, Ilin, Kuznedelev, Burlachenko, Yi, Alistarh, Richtarik, "PV-Tuning: Beyond Straight-Through Estimation for Extreme LLM Compression", NeurIPS 2024. https://arxiv.org/abs/2405.14852
- S158. Zhao et al., "PTQ1.61: Push the Real Limit of Extremely Low-Bit Post-Training Quantization Methods for Large Language Models", ACL 2025. https://arxiv.org/abs/2502.13179
- S159. Precision Numerics, Boole-32B-A2.5B-Preview, November 2026. https://huggingface.co/precision-numerics/Boole-32B-A2.5B-Preview-GGUF
- S160. A survey of methods under 2 bits, June 2026, `under_2bit_literature_survey.md`. https://github.com/arpitsinghgautam/llm-quantization-gallery
- S161. You, Lee, Choi, Kim, Chong, Kim, Kim, Kim, "RaBiT: Residual-Aware Binarization Training for Accurate and Efficient LLMs", ICML 2026. https://arxiv.org/abs/2602.05367 Code https://github.com/SamsungLabs/RaBiT
- S162. Chong, Kim, Kim, Choi, "NanoQuant: Efficient Sub-1-Bit Quantization of Large Language Models", ICML 2026. https://arxiv.org/abs/2602.06694
- S163. RCO, a global optimizer of precision allocation under a size budget, 2026. https://arxiv.org/abs/2605.00649
- S164. Bai, Wang, Liberty, "ProxQuant: Quantized Neural Networks via Proximal Operators", ICLR 2019. https://arxiv.org/abs/1810.00861
- S165. Lee, Kim, "LittleBit-2: Maximizing the Spectral Energy Gain in Sub-1-Bit LLMs via Latent Geometry Alignment", ICML 2026. https://arxiv.org/abs/2603.00042
- S166. Lee, Kim, You, Kim, "LittleBit: Ultra Low-Bit Quantization via Latent Factorization", NeurIPS 2025. https://arxiv.org/abs/2506.13771 Code https://github.com/SamsungLabs/LittleBit
- S167. Zhao and others, "TWLA: Achieving Ternary Weights and Low-Bit Activations for LLMs via Post-Training Quantization", ICML 2026. https://arxiv.org/abs/2606.13054
- S168. Cherniuk, Rudikov, Kashin, Oseledets, "Structured Transforms for Low-Overhead Quantization of Language Models", NeurIPS 2026. https://arxiv.org/abs/2609.11687
- S169. Kaushal and others, "Spectra: Surprising Effectiveness of Pretraining Ternary Language Models at Scale", ICLR 2025. https://arxiv.org/abs/2407.12327
- S170. Zhang, "On the Expressive Power of Weight Quantization in Large Language Models", 2026. https://arxiv.org/abs/2606.22249
- S171. Gong, Li, "Strong freezing in binary perceptron models", 2026. https://arxiv.org/abs/2610.06275
- S172. ECO, training with no full-precision copy of the weights by putting rounding error into the optimizer's momentum, 2026. Proof for SGD with momentum; lowest setting 4-bit weights; no trained scale. https://arxiv.org/abs/2601.22101
- S173. CAGE, a correction to the straight-through gradient that subtracts a ramped multiple of the gap between a weight and its rounding, 2025. Lowest setting 2 bits. https://arxiv.org/abs/2510.18784
- S174. "Gradients at quantized weights bias to the low-loss basin", 2026. Straight-through steps return to the basin when rounding error is small against its width; lowest setting 2 bits; the guarantee can fail below. https://arxiv.org/abs/2606.09012
- S175. Li, Guan, Chang, Zhang, Hu, "PBBQ: Plug-In Balanced Binary Quantization for LLMs", Electronics 15(4), 819, 2026. https://www.mdpi.com/2079-9292/15/4/819
- S176. Nguyen, Norman, Reddy, "Meta-memorization and memorization scaling laws in transformers", 2026. https://arxiv.org/abs/2611.01564
- S177. Tadimeti, Maltsev, "Quantization-Aware Distillation for 4-Bit On-Device Language Models", NeurIPS 2026 workshop. Read whole. https://openreview.net/forum?id=Lc5ByfbARS
- S178. Liquid AI's training code with its quantization-aware training profiles. https://github.com/Liquid4All/liquid-finetune
- S179. Pipette, Liquid AI's benchmark of quantized files with Artificial Analysis, and its open scorer. https://github.com/Liquid4All/pipette-scores Results table, not opened: https://pipette.liquid.ai/results
- S180. LFM3-1.7B configuration, model code and chat template; LFM3-1.7B-Base; the GGUF and NVFP4 builds. https://huggingface.co/LiquidAI/LFM3-1.7B https://huggingface.co/LiquidAI/LFM3-1.7B-Base https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- S181. ggml-org/llama.cpp at commit 0e4e925, `conversion/base.py`: the rule that writes one-dimensional tensors, normalization weights and depthwise kernels in 32 bits. https://github.com/ggml-org/llama.cpp
- S182. Jokar, "Transforms for LLM Quantization: The Great Inversion and Format Co-Design", 2026. https://arxiv.org/abs/2608.25188
- S183. Huang and others, "BiLLM: Pushing the Limit of Post-Training Quantization for LLMs", 2024. https://arxiv.org/abs/2402.04291
- S184. Li and others, "ARB-LLM: Alternating Refined Binarizations for Large Language Models", ICLR 2025, with its code. https://arxiv.org/abs/2410.03129 https://github.com/ZHITENGLI/ARB-LLM
- S185. Chiang and others, "Quamba2: A Robust and Scalable Post-training Quantization Framework for Selective State Space Models", ICML 2025. https://arxiv.org/abs/2503.22879
- S186. Phan and others, "Binarizing MobileNet via Evolution-based Searching", 2020. https://arxiv.org/abs/2005.06305
- S187. Model cards of LFM2.5-1.2B-Instruct, LFM2.5-1.2B-Thinking and LFM2.5-1.2B-Base, with Liquid AI's scores for Qwen3-1.7B in both modes. https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- S188. Released code read in batch 10: https://github.com/kartikgupta-at-anu/md-bnn https://github.com/elybrand/quantized_neural_networks https://github.com/AozhongZhang/MagR https://github.com/Tangshengku/Bi-Mamba https://github.com/cs-cmyk/df-ssm https://github.com/AojunZhou/Incremental-Network-Quantization
- S189. A community set of fifteen quantizations of LFM3-1.7B with a fidelity table and a manifest; rounding with an importance matrix, no training. https://huggingface.co/ngquocvinh/LFM3-1.7B-GGUF
- S190. Liquid AI, "LFM3 Technical Report", 30 November 2026. Sections 3, 5 to 7 and 12, table 28 and appendices A and B read; figures and the multimodal sections not read. https://arxiv.org/abs/2612.00514
- S191. "Displacement Is Not Direction: When Perplexity and KL Stop Ranking Quantized LLMs", 2026. https://arxiv.org/abs/2606.19558
- S192. "Perplexity Ranks Activation Quantisers but Understates What They Remove", 2026. https://arxiv.org/abs/2609.23125
- S193. "Compression Breaks Discipline", NeurIPS 2026: required tool calls missed at 4 bits on Qwen3-1.7B. https://neurips.cc/virtual/2026/171153
- S194. The same document as S159.
- S195. Dwork and others, "The reusable holdout", 2015, https://arxiv.org/abs/1506.02629 ; Blum and Hardt, "The Ladder", 2015, https://arxiv.org/abs/1502.04585 
- S196. LISN (Universite Paris-Saclay and CNRS), Triolet 1.7B, model card and `TECHNICAL.md`, November 2026. https://huggingface.co/Zual/Triolet-1.7B
- S197. Knittel, Helbling, Pfister, "RoleQ", 2026. https://arxiv.org/abs/2610.21808
- S198. Sahai, Raj, Srivastava, "Lost in the BF16 Cast", 2026. https://arxiv.org/abs/2610.07853
- S199. Helcig, Kurtic, Alistarh, "SLQ", 2026. https://arxiv.org/abs/2605.02404
- S200. "REAL-Q", 2026. https://arxiv.org/abs/2609.00049
- S201. "TASA", 2026. https://arxiv.org/abs/2607.00908
- S202. Xu, Ji, Sun, Zhuo, "Ternix: Learning and Deploying Ternary Language Models with Shared Scaling", 26 November 2026. https://arxiv.org/abs/2611.36480
- S203. QATFactory, 2026, with code. https://arxiv.org/abs/2609.39223 ; https://github.com/QATFactory/QATFactory
- S204. "Compute-Optimal Quantization-Aware Training", 2025. https://arxiv.org/abs/2509.22935
- S205. YangyiH, Qwen3-4B teacher rollouts, 76k, non-thinking. https://huggingface.co/datasets/YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking
- S206. Li, Zhao, Han, Zhu, "QDA: Closed-Loop LLM Quantization Design with Agents", 17 November 2026. https://arxiv.org/abs/2611.23388
- S207. Lightwave, "Pushing the frontier of ternary post-training quantization", 19 November 2026. https://lightwave.ai/research/pushing-the-frontier-of-ternary-post-training-quantization
- S208. Abbas, Zia, Windridge, "Measurement Artifacts in Trustworthiness Evaluations of Quantized Small Language Models", 24 November 2026. https://arxiv.org/abs/2611.32848
- S209. Intel, CAT-Q checkpoints and BitTern code. https://huggingface.co/IntelLabsChina/CAT-Q ; https://github.com/IntelChina-AI/BitTern
- S210. PrismML llama.cpp fork, release prism-b12220 (pq1_0 at groups of 64), 25 November 2026. https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12220-41c86f7 
- S211. NVIDIA, "Nemotron 3.5 Bolt E4B 4GB" technical report, October 2026. https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- S108. alllwang, an independent ternary reproduction on Qwen3-1.7B with its training record. https://huggingface.co/alllwang/bonsai-repro-1.7B-ternary Its run script and summary show the final run used KL plus 0.1 of a next-token loss, a mixed corpus with mathematics text, and trainable gains and tied matrix, where its model page describes prose and KL only (`docs/research/batch-8-comparison.md`, section 4A).
- S107. Precision Numerics, Boole-1.7B, 11 October 2026. Weights https://huggingface.co/precision-numerics/Boole-1.7B Post https://precisionnumerics.ai/blog/boole-1p7b Code https://github.com/PrecisionNumerics/boole-demo
- S106. HF1BitLLM, Llama3-8B-1.58 at 10 and 100 billion tokens, ternary children of Llama-3-8B-Instruct. https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-100B-tokens
- S105. A 1-bit child of TinyLlama v1.1 trained with BitDistiller in groups of 128. https://huggingface.co/fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline
- S104. ParetoQ's released model files, 30 in all. https://huggingface.co/collections/facebook/mobilellm-6722be18cb86c20ebe113e95
- S103. Shah, "Same Score, Different Model: Two Regimes of Quantization Damage Below and Above the Accuracy Plateau", NeurIPS 2026 workshop. https://neurips.cc/virtual/2026/160501
- S102. Li et al., "Quantization Meets Reasoning: Exploring and Mitigating Degradation of Low-Bit LLMs in Mathematical Reasoning", 2026. https://arxiv.org/abs/2505.11574
- S101. Jang, Yang, Lim, Park, "Flat Score, Amplified Failures: How the Error Budget Masks Damage in Quantized LLM Agents", 2026. https://arxiv.org/abs/2607.27275
- S100. Alimaskina et al., "Extreme Low-Bit Inference in Reasoning Models: Failure Modes and Targeted Recovery", 2026. https://arxiv.org/abs/2606.02011 Code: https://github.com/brain-lab-research/quantized-reasoning
- S99. Zhao, Xu, Sun, Liu, Yang, "All for 1-Bit: Towards Genuine 1-Bit Post-Training Quantization for LLMs", 2026. https://arxiv.org/abs/2609.06161
- S98. "Error Diffusion Replaces Latent Weights: Training Binary-Weight Language Models on a Few Bits of Dithered State", 2026. https://arxiv.org/abs/2610.34566
- S97. Helwegen et al., "Latent Weights Do Not Exist: Rethinking Binarized Neural Network Optimization", NeurIPS 2019. https://arxiv.org/abs/1906.02107
- S96. PrismML, launch press release. https://prismml.com/news/prismml-launches-worlds-first-1-bit-ai-model
- S95. Discussion 62 on the second-generation 27B model page, "I took Bonsai 2 27B apart, part 2". https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/discussions/62
- S94. Chowdhury, Kalaris Labs, "PrismML Bonsai: the team and how to reverse-engineer 1-bit LLMs", 28 October 2026. https://kalarislabs.com/blog/prismml-bonsai-team-1-bit-reverse-engineering
- S93. FujitsuResearch, OneCompression repository: JointQ source, benchmark reports and column-swap module. https://github.com/FujitsuResearch/OneCompression
- S92. Hunyuan Team, "AngelSlim: A more accessible, comprehensive, and efficient toolkit for large model compression", 2026. https://arxiv.org/abs/2602.21233
- S91. Wang, Yu, Zhao, Wang, Han, "LC-QAT: Data-Efficient 2-Bit QAT for LLMs via Linear-Constrained Vector Quantization", ICML 2026. https://arxiv.org/abs/2606.10531
- S90. "Through a Compressed Lens", 2025. https://arxiv.org/abs/2505.13963
- S89. "From Signal Degradation to Computation Collapse", Findings of ACL 2026. https://arxiv.org/abs/2604.19884
- S88. Lv, Zhang, Xia, Ni, Yan, Yu, Hou, Yuan, Bai, "What Makes Low-Bit Quantization-Aware Training Work for Reasoning LLMs? A Systematic Study", 2026. https://arxiv.org/abs/2601.14888
- S87. Okoshi, Otsuka, Fujiki, Motomura, "Towards Quantization-Aware Training for Ultra-Low-Bit Reasoning LLMs", ICLR 2026. https://proceedings.iclr.cc/paper_files/paper/2026/hash/209423f076b6479ab3a4f45886e30306-Abstract-Conference.html Code: https://github.com/yasu0001/ReasoningQAT
- S86. "Train Where the Quantized Model Goes: On-Policy Distillation for Low-Bit Reasoning", 2026. https://arxiv.org/abs/2609.26708
- S85. "Linger and Lose: Knowledge Collapse in Low-Bit Language Models", 2026. https://arxiv.org/abs/2609.32902
- S84. Discussion thread on the second-generation 27B model page, "I took Bonsai 2 27B apart". https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/discussions/44
- S83. Berkeley Function Calling Leaderboard release posts. https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html and https://gorilla.cs.berkeley.edu/blogs/12_bfcl_v2_live.html
- S82. "APIGen: Automated Pipeline for Generating Verifiable and Diverse Function-Calling Datasets". https://arxiv.org/abs/2406.18518
- S81. "Hammer: Robust Function-Calling for On-Device Language Models via Function Masking". https://arxiv.org/abs/2410.04587
- S80. "ToolFlow". https://arxiv.org/abs/2410.18447
- S79. Roshaan, Aaliyan, Bin Zubair, "Compression Breaks Discipline", NeurIPS 2026 workshop. https://neurips.cc/virtual/2026/171153
- S78. "SAGE", 2026. https://arxiv.org/abs/2610.14745
- S77. "ThinkBit: Search Codewords, Recalibrate Scales, Select by Reasoning", 2026. https://arxiv.org/abs/2610.34886
- S76. Lotfi, Kirichenko, Li, Liu, "Quantized Reasoning Models Think They Need to Think Longer, but They Do Not", 2026. https://arxiv.org/abs/2606.00206
- S75. Wu, Dhiman, Koshiyama, "Which Decisions Low-Bit Quantization Breaks, and How to Predict Them", 2026. https://arxiv.org/abs/2608.06564
- S74. Lee, Yang, Choi, Yang, "LFQ: Logit-aware Final-block Quantization for Boosting the Generation Quality of Low-Bit Quantized LLMs", ICML 2026. https://arxiv.org/abs/2605.29756
- S73. sky-is-green, "Bonsai 2 ternary forensics", repository. https://github.com/sky-is-green/bonsai2-ternary-forensics
- S72. Arai, Ichikawa, "Quantization Error Propagation: Revisiting Layer-Wise Post-Training Quantization", NeurIPS 2025. https://arxiv.org/abs/2504.09629
- S71. Xiao, Cao, "Contextual Utility of Quantization Moves in Extreme Low-Bit LLMs", 2026. https://arxiv.org/abs/2609.09867
- S70. Helwegen, Widdicombe, Geiger, Liu, Cheng, Nusselder, "Latent Weights Do Not Exist: Rethinking Binarized Neural Network Optimization", NeurIPS 2019. https://arxiv.org/abs/1906.02107
- S65. esokullu/openbonsai, an independent open pipeline for PrismML's ternary format, with run reports and an audit of the official 9B file. https://github.com/esokullu/openbonsai
- S66. PrismML-Eng/Bonsai-demo, `README.md`, `Bonsai1_README.md`, `MODEL-FORMATS.md`, `BACKEND-SUPPORT.md`. https://github.com/PrismML-Eng/Bonsai-demo
- S67. ggml-org/llama.cpp at commit e300919, `src/llama-model.cpp` (`load_hparams_hadamard`), `src/llama-graph.cpp` (`build_hadamard_input`), `conversion/base.py` (`add_hadamard_metadata`), `src/models/qwen35.cpp`. https://github.com/ggml-org/llama.cpp
- S68. Georganas, Heinecke, Dubey, "Breaking the 1.58-bit Barrier for Ternary LLMs". https://arxiv.org/abs/2609.16338
- S69. ggml-org/llama.cpp, `src/models/lfm2.cpp`. https://github.com/ggml-org/llama.cpp
- S64. Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations". https://arxiv.org/abs/2411.00640
- S25. Lakens, "Equivalence Testing and Interval Hypotheses", including the small telescopes approach of Simonsohn (2015). https://lakens.github.io/statistical_inferences/09-equivalencetest.html
- S26. "A General Framework for Designing and Evaluating Active-Controlled Trials with Non-Inferiority Objectives", on the preservation-of-effect criterion. https://arxiv.org/abs/2510.22071
- S27. MLPerf Inference quality targets, "99% of FP32" per benchmark. https://www.dell.com/en-us/infohub/articles/deep-learning-performance-with-mlperf-inference-v0-7-benchmark
