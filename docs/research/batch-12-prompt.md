# Reviewer prompt, batch 12

The task given to the second reviewer for batch 12. The first reviewer worked the same three items.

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
- The project is open, public research. Licensing is settled and needs no work from you.
- The project's public repository on GitHub, named 1-bit-summit, holds its plan, its registers and every earlier batch. The plan is PLAN.md; its list of sources, numbered S1 onward, is in the same file. docs/research-queue.md lists what is open, and its section 6 lists code that was announced and not yet released.

THIS BATCH: THREE ITEMS
Each has a problem, what we are looking for, and what we need you to find. How you get there is up to you. For every item, also ask the plain question of who else has done this, proved this or measured this, and bring back what you find.

ITEM 1. What is new since mid-November 2026
Problem: the project's last full search for new work was made in the middle of November 2026. Since then several things bearing on it appeared without a search catching them: Liquid AI's LFM3 technical report (arXiv, 30 November 2026), Precision Numerics' Boole-32B-A2.5B preview, PrismML's Bonsai 2.5, and a rewritten version of a paper the plan cites. Work published between 15 November 2026 and today, and anything older that the plan's source list does not hold, may change the plan or save it work.
What we are looking for: anything published from 15 November 2026 to today, and anything earlier that is missing from PLAN.md's source list, on:
- weights at 1 bit, ternary or under 2 bits in language models, by training, distillation or conversion, at any size, with results under 4B counting most;
- quantization-aware training and distillation recipes for models of 0.3B to 4B, at any width, where the recipe could carry to 1 bit;
- new releases of low-bit models and their files, reports, code or data: PrismML, Precision Numerics, Liquid AI, Qwen, and anyone else;
- runtime support for 1-bit and ternary formats in llama.cpp, MLX and other runtimes: merged changes, kernels, format specifications;
- studies of how quantized or compressed small models score on benchmarks, and what predicts the loss;
- new versions of papers the plan already cites, where the numbers it quotes changed.
What we need you to find:
- Every such item, each with its date, a link to its primary source, what it shows with numbers, and the PLAN.md rows or sources it confirms, contradicts or adds to. An item that changes nothing is listed as such, in one line.
- Where you searched: each search engine, listing, feed and repository, with the dates covered, so the gaps in the search can be seen.

ITEM 2. Shortcuts that would save the project work
Problem: some of what the project plans to measure, write or build may already exist in public. Finding it before the first run saves the run, or gives a check on it.
What we are looking for, each from 15 November 2026 or earlier:
- Published scores of any 1-bit or ternary model of Qwen3-1.7B (PrismML's Bonsai 1.7B and its ternary version, Boole-1.7B, community builds) on any of the ten benchmarks, with thinking off, beside the full-precision parent under the same settings, with the harness and settings named.
- Released training code, recipes, training data or teacher outputs for 1-bit or ternary language models: PrismML, Precision Numerics, the outside forensics and reproduction projects, academic groups. Also check each item in docs/research-queue.md section 6 (code announced and not released) for a release since.
- Public datasets of answers generated by Qwen3-1.7B, Qwen3 models of similar size, or LFM models, usable as distillation text, with their licences.
- Evaluation tools that already run several of the ten benchmarks together, thinking off, on llama.cpp or MLX files, with known differences from the official harnesses.
- Published tests of whether a cheap measure (perplexity, KL from the parent, top-token agreement, answer flips, hidden-state measures) ranks quantized or compressed models the way downstream benchmarks do, which the project has not yet read. This bears on PLAN.md section 1A row U3: whether such a measure can choose between recipes.
What we need you to find:
- For each shortcut: what exactly exists, where, under what licence, what it would replace or check in the project's plan, and its limits.
- Anything else that would let the project skip or shorten a planned step.

ITEM 3. The reading backlog
Problem: earlier batches left sources read in part. Each may hold a result the project needs or a figure that contradicts its text.
The sources, each in full:
- Figures not yet looked at, read off their axes and checked against each source's text and tables, by their numbers in PLAN.md's source list: S7, S9, S14, S15, S17, S22, S23, S33, S34, S36, S44, S52, S55, S61, S71, S74, S75 (its current version, whole), S135, S136, S137, S155, S169, and figures 2 to 4 of S47. Also figure 1 of S24, whose numbers exist elsewhere only in an appendix table that its text contradicts.
- ARB-LLM's supplement (S184), the pages with its figures; it is in the ICLR 2025 proceedings as the supplemental file.
- llama.cpp: src/llama-quant.cpp whole, conversion/base.py whole, and the vision and audio parts of conversion/lfm3.py.
- Quamba2's code (S185) with its submodules.
- The LFM2 technical report (S12): its figures.
- The LFM3 technical report (arXiv 2612.00514): its figures, and its sections 3, 5, 6 and 7 and appendices A and B where they bear on the text model.
- "Displacement Is Not Direction" (S191) and "Accuracy Is Not All You Need" (S51): appendices, data and code.
- The "Comprehensive Evaluation" study of quantized language models that one reviewer named in batch 11, with the full experimental reconciliation.
- The Nemotron 3.5 Bolt appendix (S145): whether any version of the paper or the authors' pages carries it.
- The tokenizer files of LFM3-1.7B (tokenizer.json, tokenizer_config.json) and the safetensors headers (tensor names, shapes, types) of LFM2-1.2B, LFM2-350M and LFM3-1.7B.
What we need you to find:
- For each source: what it holds that bears on the project, with numbers and links.
- Every statement in PLAN.md and the repository's research documents that rests on one of these sources, checked: confirmed, corrected with the right value, or not checkable and why.
- What remains unread after this item, and why.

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
- You may write and run small scripts that check a derivation or a count numerically, read values off a figure, or read public files, listings and model file headers. Do not train or evaluate a language model.
- The project owner will not submit any access form that asks for personal information, and no credentials or paid access are used. A source that needs them does not count; say which sources are behind such a gate.

WHAT TO RETURN
One markdown document, with any image crops or data files you made attached beside it. For each item, in whatever structure serves it best:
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
