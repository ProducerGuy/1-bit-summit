# Reviewer prompt, batch 13

The task given to the second reviewer for batch 13. The first reviewer worked the same three items.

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
- Time and compute are not limits on this project. Do not rule out or discount any route because of what it costs to train or to read.
- The project is open, public research. Licensing of the models it converts is settled and needs no work from you.
- The project's public repository on GitHub, named 1-bit-summit, holds its plan (PLAN.md, with its numbered source list S1 onward), its registers and every earlier batch. If you cannot read the repository, everything this batch needs is in this brief.

THIS BATCH: THREE ITEMS
Each has a problem, what we are looking for, and what we need you to find. How you get there is up to you. For every item, also ask the plain question of who else has done this, proved this or measured this, and bring back what you find.

ITEM 1. Code: public and unread, or announced and not released
Problem: several repositories the project's sources rest on are public and have been read only in part, and several pieces of code were announced but not released when last checked. One of these, the sigma-delta sampler's language-model code, turned out to have been public for weeks while the project still listed it as unreleased.
What we are looking for:
- Read in full, at a pinned commit:
  - aimlab-wustl/SD-SA (the sigma-delta sampler, S34): everything under llm/, including the training loop (llm/flame or wherever it lives), how the sampler is driven during training, its configurations and any released logs or checkpoints.
  - enyac-group/Quamba (Quamba2, S185): its main code and each submodule at the exact commit the repository pins.
  - ggml-org/llama.cpp: src/llama-quant.cpp, conversion/base.py and conversion/lfm3.py whole, and the code that defines, packs, unpacks and multiplies the Q1_0 type (ggml headers, CPU and Metal kernels). Also PrismML's fork (PrismML-Eng/llama.cpp): what its Q1_0 and pq1_0 code does differently from upstream.
- Checked for a release, each one separately, with where you looked:
  - ThinkBit's training code (arXiv 2610.34886)
  - the code, probes and per-item results of the PRISM article on recall under quantization (S117); the address the article gives returned not found
  - CAT-Q's training code (IntelChina-AI/BitTern; checkpoints and evaluation are out, training was promised separately)
  - the code of the on-policy distillation paper at about 1.88 bits on Qwen3-1.7B (arXiv 2609.26708)
  - BitDistill's and BinaryLLM's training code
  - QDA's library, evaluator and harness (arXiv 2611.23388)
What we need you to find:
- For each repository: what it implements, with file and line references at the pinned commit, and every place where the code differs from what its paper or the project's plan says.
- For llama.cpp and PrismML's fork: exactly how a Q1_0 group is laid out in bytes, how the scale is stored and applied, which tensors the converter and quantizer allow in Q1_0 (the tied embedding, the output, norms, convolution kernels), and what happens to a tensor whose width is not a multiple of 128.
- For each announced item: released or not, where you looked, and if released, what it contains.

ITEM 2. The files the project's tests stand on, and sources still read in part
Problem: some files the project's scripts and fixtures depend on have never been read whole, and several sources were opened but not finished.
What we are looking for:
- The safetensors headers (every tensor name, shape and type) of Qwen3-1.7B, LFM2-1.2B and LFM3-1.7B, as published on Hugging Face, with the commit each was read at. Read the header bytes themselves; a parameter total or a listing from a model page does not count.
- LFM3-1.7B's tokenizer.json in full: vocabulary size, merges, normalizer, pre-tokenizer, post-processor and special tokens, and how they interact with its chat template when thinking is off.
- The dataset YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking (non-thinking rollouts of Qwen3-4B-Instruct-2507 in Qwen3-1.7B's template), as candidate training text: its prompts checked against the test items of all ten benchmarks for exact and near duplicates, by a method you describe and can be rerun; the licence of every prompt source it draws from; and its truncated completions.
- Pipette (Liquid AI's results site): the quality rows of LFM2.5-1.2B, every file of it, with the full-precision reference in the same mode.
- Sources read in part, to be finished:
  - the LFM3 technical report (arXiv 2612.00514): all figures, and sections 3, 5, 6 and 7 and appendices A and B where they bear on the text model
  - the LFM2 technical report (S12): its figures
  - FPTQuant (S22): the remaining figures and its code
  - ARB-LLM's supplement (S184): the figure pages themselves
  - "Displacement Is Not Direction" (S191): the rest of its appendix and its code
  - the Nemotron 3.5 Bolt E4B companion report (arXiv 2611.20771): the remaining sections
  - the sigma-delta sampler paper (S34): proofs and the full supplement
  - the figures of S7, S9, S14, S15, S17, S23, S33, S36, S44, S52, S55, S61, S71, S74, S75, S135, S136, S137, S155, S169, figures 2 to 4 of S47, and figure 1 of S24, wherever not yet looked at
What we need you to find:
- The headers and the tokenizer as data files beside your document, and any difference from what the model cards or configuration files state.
- For the dataset: the overlap result with the method and code, the licence chain, and whether it can be used as training text without breaking the rule that no test item of the ten benchmarks enters training data in any wording.
- For each source finished: what it holds that bears on the project, with numbers and links, and every statement in PLAN.md resting on it, checked.
- What remains unread after this item, and why.

ITEM 3. Can a cheap measure choose between 1-bit recipes?
Problem: the project wants to choose between candidate recipes without reading the ten-benchmark suite each time. That needs a cheap measure (KL from the parent, top-token agreement, the expected agreement rate under optimal coupling, answer flips on a held-out item set, hidden-state measures, or something else) that picks among 1-bit or near-1-bit candidates the way the benchmarks would. The sources the project has already read on this question: S51 ("Accuracy Is Not All You Need"), S74 (LFQ), S75 (the decisions paper), S191 ("Displacement Is Not Direction"), SLQ (arXiv 2605.02404), REAL-Q (arXiv 2609.00049), TASA (arXiv 2607.00908), QDA (arXiv 2611.23388), and the measurement-artifacts study of quantized small models (arXiv 2611.32848).
What we are looking for:
- Any further study, data set or experiment, published or released at any date, that tests whether a cheap measure ranks heavily compressed models (1 bit, ternary, under 2 bits, or the hardest settings studied) as generative benchmarks do, especially between candidates that are close.
- Anything published from 1 December 2026 to today on 1-bit or ternary language models, quantization-aware training or distillation of small models, low-bit releases and runtimes, or how compressed models are evaluated.
- Your own analysis of the question from all of it: which measure, computed how, on what text, with what check against the benchmarks, and where it fails.
What we need you to find:
- For each source: what was measured, on which models and settings, the agreement numbers, and its limits.
- Your answer: whether such a measure can be trusted to choose between 1-bit candidates, under what conditions, and the cheapest test that would tell the project whether it holds for its own candidates.
- For new work since 1 December: each item with its date, primary link, what it shows with numbers, and what in the plan it confirms, contradicts or adds to; an item that changes nothing in one line. Where you searched, with the dates covered.

READING STANDARD, A CONDITION OF RETURN
- Every source named in this brief, and every source a conclusion of yours rests on, is read in full from its primary file: all sections, tables, figures, proofs, appendices, and the released code, notebooks and configuration where they exist. Abstracts, index pages, search snippets and other people's summaries do not count as reading.
- Figures are part of a source. Look at them, not at their captions.
- Code is part of a source. Where a repository exists, open it and check the written claims against it.
- If a source resists, try other routes until one works: another URL for the same document, an HTML version, a mirror, the code repository, the authors' pages, conference proceedings, works that cite it. If it still cannot be read in full, list it at the very top of your document under "Not read in full", with every route you tried, and build no conclusion on it.
- A source is not "blocked" until every route has been tried and named. Do not hand a source back to the project owner to fetch unless no route exists, and say why none does.
- Before you return, check every label. If most of your sources are not read in full, the brief is not met; keep reading instead of returning.

FREEDOM
- Go beyond the listed sources whenever something better exists. If you think an item asks the wrong question, say so and answer the better one as well.
- Workarounds, new ideas, alternative solutions and disagreement with the project's framing and its recorded decisions are wanted. Flag blind spots.
- You may write and run small scripts that check a derivation or a count numerically, read values off a figure, compare datasets, or read public files, listings and model file headers. Do not train or evaluate a language model.
- The project owner will not submit any access form that asks for personal information, and no credentials or paid access are used. A source that needs them does not count; say which sources are behind such a gate.

WHAT TO RETURN
One markdown document, with any image crops, scripts or data files you made attached beside it. For each item, in whatever structure serves it best:
- for every source, one of three labels: read in full from the primary file; read in part, with the parts named; not read. Say by which route. A section built from summaries, indexes or earlier knowledge of a source says so in its first line.
- the facts, each with a link to where it can be checked
- every derivation and every figure reading written out so it can be checked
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
