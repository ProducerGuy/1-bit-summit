# Reviewer prompt, batch 14

The task given to the second reviewer for batch 14. The first reviewer worked the same three items.

```
ROLE
You are one of two independent reviewers on a research project called 1 Bit Summit. The other reviewer is working on the same three items at the same time. You will not see their work and they will not see yours. Disagreement between you is useful, so reach your own conclusions.

THE PROJECT
- Goal: a repeatable way to convert a pretrained language model to 1-bit weights and keep its ability. Format: one sign per weight plus one FP16 scale per group of 128 weights along a row (1.125 bits per weight), with the embedding and output matrix included and tied. The formula is proven first on Qwen3-1.7B, where published 1-bit models of the same parent exist to measure against (PrismML's 1-bit Bonsai 1.7B in this exact format, and Precision Numerics' Boole-1.7B), and then on Liquid AI LFM models.
- Small models are the point. Results at 7B and above, or at 2 to 4 bits, count as evidence only as far as they carry down.
- Progress is counted in steps of five percentage points of benchmark retention: the converted model's average score divided by the full-precision parent's average, same suite, same settings. The suite is ten benchmarks, thinking off: MATH-500, BFCL v3, MMLU-Redux, GSM8K, MBPP+, HumanEval+, GPQA Diamond, IFEval, MuSR, IFBench. The end goal is 99%.
- Decisions already recorded by the project, given so you know where things stand. You may argue against any of them:
  - The strict target is every learned weight in the binary format. A second, named track keeps normalization gains in 16 bits with everything else strict. A convolution kernel kept in 16 bits is its own labelled arm.
  - A transform that must run at inference is a separate track. A change that can be folded into the stored weights exactly, offline, is allowed.
  - The recipe is developed on Qwen3-1.7B and frozen before any LFM target is scored. LFM2-1.2B is scored first; LFM3-1.7B is the second target, locked to the same Qwen freeze.
  - A recipe is not chosen by reading the ten-benchmark suite over and over. Every attempt is kept in a ledger that is never rewritten. A confirmed claim comes from a recipe picked by a rule fixed in advance and then trained fresh.
  - No test item of the ten benchmarks may enter training data in any wording.
- Time and compute are not limits on this project. Do not rule out or discount any route because of what it costs to train or to read.
- The project is open, public research. Licensing of the models it converts is settled and needs no work from you.
- The project's public repository on GitHub, named 1-bit-summit, holds its plan (PLAN.md, with its numbered source list S1 onward), its registers and every earlier batch, including batch 13's comparison (docs/research/batch-13-comparison.md). If you cannot read the repository, everything this batch needs is in this brief.

THIS BATCH: THREE ITEMS
Each has a problem, what we are looking for, and what we need you to find. How you get there is up to you. For every item, also ask the plain question of who else has done this, proved this or measured this, and bring back what you find.

ITEM 1. The files the project's tests stand on
Problem: in batch 13 neither reviewer could read the bytes of the model files on Hugging Face, so several of the project's fixtures still rest on file sizes, parameter totals and second-hand reports. Every tool you have counts here: a code environment with network access, a browser or agent mode, a mirror of the same files, or anything else that reaches the published bytes. A route that failed last time is worth trying again.
What we are looking for:
- Qwen/Qwen3-1.7B, at a commit you name: its configuration says the word embedding is tied, yet its index lists lm_head.weight separately in the second shard (about 622 MB). Read both tensors' bytes and compare lm_head.weight with model.embed_tokens.weight: bit-identical or not; if not, how many elements differ, the largest absolute difference, and the SHA-256 of each tensor's raw bytes.
- The safetensors headers (every tensor name, shape, dtype and byte offset) of Qwen3-1.7B, LiquidAI/LFM2-1.2B and LiquidAI/LFM3-1.7B, read from the header bytes themselves, each with its commit.
- LiquidAI/LFM3-1.7B's tokenizer.json in full: model type and settings, vocabulary size, number of merges, normalizer, pre-tokenizer with its exact split pattern, post-processor, decoder and every added token with its id and special flag; how they combine with the chat template when thinking is off; and which pre-tokenizer llama.cpp's converter assigns to it (the converter hashes the tokenizer's output on a fixed test text and matches it against a table), at a llama.cpp commit you name.
- The dataset YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking: every prompt checked against the test items of all ten benchmarks for exact and near duplicates, by a method you describe and that can be rerun, with the counts; the licence of each prompt source it draws from.
- Pipette (Liquid AI's results site): the quality rows of every LFM2.5-1.2B file, with the full-precision reference in the same mode.
What we need you to find:
- Each result as data beside your document (headers as JSON, the comparison with its hashes, the tokenizer file or its parts, the overlap counts with the script), with the route that worked.
- Every difference from what the model cards or configuration files state.
- For any of these still unread: every route you tried, and why each failed.

ITEM 2. Choosing between close candidates
Problem: the project wants to choose between candidate 1-bit recipes without reading the ten-benchmark suite each time. A cheap measure that tells a good model from a broken one is not enough; the choice that matters is between candidates that are close. Batch 13 found that in the rows of "Displacement Is Not Direction" (S191), KL order and score order agree on most pairs across all files but on about half of the pairs inside the near-lossless zone.
What we are looking for:
- Every public data set, at any date, that gives per-file or per-candidate values of a cheap measure next to generative benchmark scores for compressed or quantized models (S191's tables; ACBench, arXiv 2505.19433, with its code; "Saying, Not Knowing", arXiv 2610.04403; the quantization-sensitivity study of Qwen3.6-35B-A3B, arXiv 2610.20826; K2P, arXiv 2609.38898; GRACE, arXiv 2511.02833; QDA's published checkpoints and readings, github.com/humanfia/qda and arXiv 2611.23388; the proxy-metrics paper, arXiv 2605.18607; anything else you find).
- On every such data set, each candidate measure compared on pairs of close candidates only: KL as mean, median and upper tail; top-token agreement; final-answer agreement with the parent on a reserved question set; checks of long generations for loops and cut-off answers; any other measure the data allows. Close means within a few benchmark points or inside a near-lossless band; state your definition and test a second one.
- The theory: what any cheap measure can and cannot guarantee about the order of two close candidates.
What we need you to find:
- For each data set and each measure: pairwise agreement with benchmark order on close pairs, selection regret (the score lost by picking the measure's best instead of the benchmarks' best), the number of pairs, and an interval or a test, with the transcription and the script beside your document.
- Your answer: which measure, or which combination with a reserved question set, should choose between the project's close candidates, how large that reserved set must be given benchmark noise, and the cheapest test that would show whether it holds for the project's own candidates.
- Where each data set fails to resemble the project's setting (model size, bit width, task mix, thinking off).

ITEM 3. Sources read in part, code announced, and new work since 1 December 2026
Problem: several sources were opened but not finished in batch 13, some code is still announced and not released, and new work keeps appearing.
What we are looking for:
- To be finished:
  - the LFM3 technical report (arXiv 2612.00514): all figures, and every section bearing on the text model, its tokenizer, its thinking-off behaviour and its post-training
  - the LFM2 technical report (arXiv 2511.23404): its figures
  - FPTQuant (S22): the remaining figures and its code
  - ARB-LLM's supplement (S184): pages 16 to 18
  - "Displacement Is Not Direction" (S191): the rest of its appendix and its code
  - the Nemotron 3.5 Bolt E4B companion report (arXiv 2611.20771): the remaining sections
  - the sigma-delta sampler (S34) paper's proofs and supplement, and its repository aimlab-wustl/SD-SA under llm/ whole, at a pinned commit
  - Quamba2's code (enyac-group/Quamba) with each submodule at its pinned commit
  - QAOPD's code (MingZwhy/QAOPD) whole: training, rewards, evaluation and its patches, at a pinned commit
  - QDA's code (humanfia/qda) whole: the KL reader, the generation check, the judge and its hand-in rule, at a pinned commit
- Checked for a release, each one separately, with where you looked: ThinkBit's training code (arXiv 2610.34886); the code, probes and per-item results of the PRISM article on recall under quantization (S117); CAT-Q's training code (IntelChina-AI/BitTern); BitDistill's and BinaryLLM's training code.
- Anything published from 1 December 2026 to today on 1-bit or ternary language models, quantization-aware training or distillation of small models, low-bit releases and runtimes (including llama.cpp and MLX support for the LFM models), or how compressed models are evaluated.
What we need you to find:
- For each source finished: what it holds that bears on the project, with numbers and links, and every statement in PLAN.md resting on it, checked.
- For each repository: what it implements, with file and line references at the pinned commit, and every place where the code differs from its paper or from the project's plan.
- For each announced item: released or not, where you looked, and if released, what it contains.
- For new work: each item with its date, primary link, what it shows with numbers, and what in the plan it confirms, contradicts or adds to; an item that changes nothing in one line. Where you searched, with the dates covered.

READING STANDARD, A CONDITION OF RETURN
- Every source named in this brief, and every source a conclusion of yours rests on, is read in full from its primary file: all sections, tables, figures, proofs, appendices, and the released code, notebooks and configuration where they exist. Abstracts, index pages, search snippets and other people's summaries do not count as reading.
- Figures are part of a source. Look at them, not at their captions.
- Code is part of a source. Where a repository exists, open it at a pinned commit and check the written claims against it. Opening a file tree is not reading its files.
- If a source resists, try other routes until one works: another URL for the same document, an HTML version, a mirror, the code repository, the authors' pages, conference proceedings, works that cite it, another of your tools. If it still cannot be read in full, list it at the very top of your document under "Not read in full", with every route you tried, and build no conclusion on it.
- A source is not "blocked" until every route has been tried and named. Do not hand a source back to the project owner to fetch unless no route exists, and say why none does.
- Before you return, check every label. If most of your sources are not read in full, the brief is not met; keep reading instead of returning.

FREEDOM
- Go beyond the listed sources whenever something better exists. If you think an item asks the wrong question, say so and answer the better one as well.
- Workarounds, new ideas, alternative solutions and disagreement with the project's framing and its recorded decisions are wanted. Flag blind spots.
- You may write and run scripts that check a derivation or a count numerically, read values off a figure, compare datasets, compute agreement and regret from published tables, or read public files, model file headers and tensor bytes. Do not train or evaluate a language model.
- The project owner will not submit any access form that asks for personal information, and no credentials or paid access are used. A source that needs them does not count; say which sources are behind such a gate.

WHAT TO RETURN
One markdown document, with any image crops, scripts or data files you made attached beside it. For each item, in whatever structure serves it best:
- for every source, one of three labels: read in full from the primary file; read in part, with the parts named; not read. Say by which route. A section built from summaries, indexes or earlier knowledge of a source says so in its first line.
- the facts, each with a link to where it can be checked
- every derivation, computation and figure reading written out so it can be checked
- your answer to what the item asks you to find
- what is still unknown and the cheapest way to find out
Then four probabilities, each before and after this batch, as numbers with your reasons. State the "before" figure first, before you read, and keep it.
- that a formula fixed on Qwen3-1.7B and applied under the project's transfer rule lands on LFM2-1.2B within five points of the retention it reached on Qwen3-1.7B
- the same for LFM3-1.7B
- that a 1-bit model of Qwen3-1.7B in the project's format can reach 90% retention on the ten benchmarks by some training
- that it can reach 99%
Then a short closing section: anything across the three items that the project should do differently. New ideas go in that section, not in a second document.

HOUSE RULES
- Separate what a source proves or shows from what you infer.
- No claim that nobody has done something unless you searched and say where.
- Probabilities are judgments and are given as numbers. No time estimates, and no conclusion that rests on a training or reading budget.
- Plain markdown, no em dashes, sections numbered 1, 1A, 1B.
- If you need the project owner to do something, reply with only the numbered steps, one action per line, and nothing else. Results come after he reports back.

BEFORE YOU START
If anything in this brief looks wrong, unclear, badly aimed or leading, say so first and then proceed with your best reading.

STOP
Stop after the one document.
```
