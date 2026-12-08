# Reviewer prompt, batch 15

The task given to the second reviewer for batch 15. The first reviewer worked the same three items.

```
ROLE
You are one of two independent reviewers on a research project called 1 Bit Summit. The other reviewer is working on the same three items at the same time. You will not see their work and they will not see yours. Disagreement between you is useful, so reach your own conclusions.

THE PROJECT
- Goal: a repeatable way to convert a pretrained language model to 1-bit weights and keep its ability. Format: one sign per weight plus one FP16 scale per group of 128 weights along a row (1.125 bits per weight), with the embedding and output matrix included and tied. The formula is proven first on Qwen3-1.7B, where published 1-bit models of the same parent exist to measure against (PrismML's 1-bit Bonsai 1.7B in this exact format, and Precision Numerics' Boole-1.7B), and then on Liquid AI LFM models (LFM2-1.2B, then LFM3-1.7B).
- Progress is counted in steps of five percentage points of benchmark retention: the converted model's average score divided by the full-precision parent's average, same suite, same settings. The suite is ten benchmarks, thinking off: MATH-500, BFCL v3, MMLU-Redux, GSM8K, MBPP+, HumanEval+, GPQA Diamond, IFEval, MuSR, IFBench. The end goal is 99%.
- Time and compute are not limits on this project. Do not rule out or discount any route because of what it costs to train, to compute or to read.
- The project is open, public research. The project's public repository on GitHub, named 1-bit-summit, holds its plan (PLAN.md, with its numbered source list S1 onward), its registers and every earlier batch. If you cannot read the repository, everything this batch needs is in this brief.

A NEW TRACK: THE FULL MAP
The project owner has set a new track. Until now a conversion is judged by benchmark scores alone: a score drops, and nobody can say which internal piece broke or why. The owner's view is that partial knowledge has failed this project every time it was accepted, and that its biggest wins came from complete, documented understanding, as in reverse engineering where every function is identified by scripts and nothing is left unexplained.

The track's goal is a complete map of Qwen3-1.7B, as recorded in the plan:
1. Every tensor: name, shape, type and byte location, read from the file.
2. Every unit in every layer: what makes it active, across a large and varied corpus.
3. Every role: units that serve several roles at once are separated into those roles, catalogued per layer with labels and evidence.
4. Every connection: which role feeds which, derived from the weights so it holds for any input, not traced one prompt at a time; attention routing included.
5. Every behaviour: for every item of the ten benchmarks, the path from input to answer through that map.
6. Proof of completeness: the share of the model's computation the map does not explain, measured in every layer, brought to zero; and interventions that change one mapped role, predict the effect and confirm it.
The same scripts then map each 1-bit model, and comparing the two maps role by role is how the project measures what a conversion destroyed. Map-guided conversion uses the parent's map to decide what to protect.

This definition is the project's starting point, not a settled design. Argue against any part of it.

THIS BATCH: THREE ITEMS
Each has a problem, what we are looking for, and what we need you to find. How you get there is up to you. For every item, also ask the plain question of who else has done this, proved this or measured this, and bring back what you find.

ITEM 1. What a complete map of a 1.7B model takes
Problem: no published work claims a complete mechanistic map of any language model. The project needs to know what exists, how far each method gets, how its incompleteness is measured, and what it would take to close the gap on Qwen3-1.7B.
What we are looking for:
- Every method that decomposes a language model's internal computation into interpretable parts, at any date, with code where released: sparse autoencoders, transcoders and cross-layer transcoders, attention decompositions, attribution graphs and circuit tracing, weight-based (input-independent) connectivity, model diffing and crosscoders, and anything else, including approaches that question this whole family.
- For each: what it covers (which layers and components), how its unexplained remainder is defined and measured, the remainder it reached on which models, how its labels are produced and checked, and how its claims are validated by intervention.
- Tools and published artifacts that already exist for Qwen3-1.7B or models of its family and size (dictionaries, transcoders, graph tools, hosted explorers), with what each covers and how complete it is.
- Whether a remainder of zero is achievable even in principle, what the published evidence says about how the remainder behaves as dictionaries grow, and what "complete" can be made to mean so that it is provable rather than claimed.
What we need you to find:
- A table of methods with coverage, remainder, models and validation, each fact linked.
- Your design for the complete map of Qwen3-1.7B: levels, methods per level, the completeness measure for each level, how every claim in the map is tested, and the data it needs.
- Where the six-level definition above is wrong, incomplete or unmeasurable, and your better definition.
- The cheapest first measurement that would show how far existing tools already get on Qwen3-1.7B.

ITEM 2. Using a map to convert, and to measure what conversion destroys
Problem: the project wants the parent's map to guide which signs, scales and parts of the 1-bit model must be protected, and wants the 1-bit model's map compared with the parent's to see exactly what was lost.
What we are looking for:
- Every published study that tracks interpretable features, circuits or behaviours through quantization, pruning, distillation or fine-tuning: which survive, which die, which change role, and at what bit width.
- Every method that uses interpretability results to guide compression or training (protecting features or circuits, losses defined on features, feature-aware calibration), with results.
- How a map made on a full-precision model can be compared with one made on its 1-bit version when the two models' internal coordinates differ: shared dictionaries, crosscoders, matching methods, and their known failure modes.
What we need you to find:
- For each study and method: models, bit widths, what was measured, numbers, and limits.
- Your answer: whether map-guided conversion is likely to beat conversion judged by output agreement alone, the cheapest experiment that would show it, and the measure of "what was destroyed" the project should adopt.

ITEM 3. Mapping the LFM models, and new work since 8 December 2026
Problem: the second and third targets are hybrid models with gated short convolutions (LFM2-1.2B: 10 convolution and 6 attention layers; LFM3-1.7B: 13 convolution, 6 global attention and 5 sliding-window attention layers, with a sigmoid gate per attention head). Mapping tools are built mostly for attention-only transformers.
What we are looking for:
- Every interpretability method or tool applied to convolutional, state-space or hybrid language models (Mamba, Hyena, LFM, RWKV and others), with what it covers and what breaks.
- Whether a map made on Qwen3-1.7B can transfer in any way to LFM models (shared concepts across architectures, universality results), and what the project's transfer rule would need to say about maps.
- Anything published from 8 December 2026 to today on interpretability of small models, mapping under compression, 1-bit or ternary language models, and low-bit training or distillation of small models.
What we need you to find:
- For each method or tool: architecture covered, what it explains, its remainder, its code.
- Your answer on what mapping LFM2 and LFM3 requires that Qwen does not.
- For new work: each item with its date, primary link, what it shows with numbers, and what in the plan it confirms, contradicts or adds to. Where you searched, with the dates covered.

READING STANDARD, A CONDITION OF RETURN
- Every source named in this brief, and every source a conclusion of yours rests on, is read in full from its primary file: all sections, tables, figures, proofs, appendices, and the released code, notebooks and configuration where they exist. Abstracts, index pages, search snippets and other people's summaries do not count as reading.
- Figures are part of a source. Look at them, not at their captions.
- Code is part of a source. Where a repository exists, open it at a pinned commit and check the written claims against it. Opening a file tree is not reading its files.
- If a source resists, try other routes until one works: another URL for the same document, an HTML version, a mirror, the code repository, the authors' pages, conference proceedings, works that cite it, another of your tools. If it still cannot be read in full, list it at the very top of your document under "Not read in full", with every route you tried, and build no conclusion on it.
- A source is not "blocked" until every route has been tried and named. Do not hand a source back to the project owner to fetch unless no route exists, and say why none does.
- Before you return, check every label. If most of your sources are not read in full, the brief is not met; keep reading instead of returning.

FREEDOM
- Go beyond the listed sources whenever something better exists. If you think an item asks the wrong question, say so and answer the better one as well.
- Workarounds, new ideas, alternative solutions and disagreement with the project's framing, including the new track itself, are wanted. Flag blind spots.
- You may write and run scripts that check a derivation or a count, read values off a figure, compare datasets, or read public files, model headers and published dictionaries. Do not train or evaluate a language model.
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
Add one more, before and after: that a map of Qwen3-1.7B meeting your own definition of complete can be built.
Then a short closing section: anything across the three items that the project should do differently. New ideas go in that section, not in a second document.

HOUSE RULES
- Separate what a source proves or shows from what you infer.
- No claim that nobody has done something unless you searched and say where.
- Probabilities are judgments and are given as numbers. No time estimates, and no conclusion that rests on a training, compute or reading budget.
- Plain markdown, no em dashes, sections numbered 1, 1A, 1B.
- If you need the project owner to do something, reply with only the numbered steps, one action per line, and nothing else. Results come after he reports back.

BEFORE YOU START
If anything in this brief looks wrong, unclear, badly aimed or leading, say so first and then proceed with your best reading.

STOP
Stop after the one document.
```
