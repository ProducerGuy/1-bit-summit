# Two tracks: shared rules, hand-offs and decisions

The project now runs as two tracks, each owned by one agent:

- **Track A, conversion.** Make Qwen3-1.7B work at 1 bit, then carry the same formula to LFM2-1.2B and LFM3-1.7B. Plan: `conversion-track.md`.
- **Track B, the map.** Know Qwen3-1.7B completely, then map every 1-bit model with the same scripts and measure what conversion destroyed. Plan: `map-track.md`.

This file holds everything both agents must obey, every point where one track hands something to the other, and every decision only the project owner can make. An agent reads this file first, then its own plan. Where this file and a track plan disagree, this file wins and the disagreement is reported as a defect.

The research behind both plans is in `../../PLAN.md` (rows C1 to C164, sources S1 to S252), `../research/` (batches 1 to 15 and two rounds of rulings), and the registers `../ideas.md`, `../trials.md`, `../ruler-spec.md`, `../ranked-work.md` and `../research-queue.md`. Every step in both plans names the rows and documents it rests on, so a reader can check the reasoning without asking.

## 1. The goal of the whole project

1. One repeatable formula moves a pretrained language model to strict 1-bit weights: one sign per weight and one FP16 scale per group of 128 along a row, 1.125 bits per weight, the tied embedding included (`../../PLAN.md`, sections 1 and 2A).
2. It is proven first on Qwen3-1.7B, where a published 1-bit answer exists, then on LFM2-1.2B and LFM3-1.7B, where none exists, with the recipe frozen on Qwen before either LFM model is scored (`../research/rulings-2-comparison.md`, section 9).
3. Progress is counted in steps of five points of retention on one ruler of ten benchmarks with thinking off. The north star is 99% (`../../PLAN.md`, section 1B).
4. The parent and every converted model are mapped completely. The map is finished only when all six levels are complete, with no gap and no open question, each level proven by the four checks in `../../PLAN.md`, section 1B (owner's ruling, 8 December 2026).
5. A result counts only if a different agent, holding nothing but the repository, can reproduce it and reach the same verdict (`../../PLAN.md`, section 1; trophy T7).

## 2. Rules both agents obey

### 2A. Authorship, privacy and public actions

1. Commits are authored and committed as the project owner only. No commit, file or message names an AI author, carries a co-author line or links a session.
2. No push, branch on the remote, pull request, comment, tag or release without the owner's explicit approval of that action. All work happens on a local task branch made from a clean main that matches the remote. Nothing merges to main without the owner's approval (`../../PLAN.md`, section 7, rule 7).
3. No personal or machine data (home paths, hostnames, account ids, user names) in code, manifests, results, logs kept in the repository, or commit messages (`../../PLAN.md`, section 7, rule 6).
4. Agents never read, request, print or store credentials. A step that seems to need one stops and is handed to the owner. Installs and deploys are the owner's to run.
5. Any log an agent writes on the owner's machine prunes itself: nothing older than 3 days. Manifests and per-item outputs are results, not logs, and are kept (`../../PLAN.md`, section 7, rule 5).
6. No paid model API is used for anything: no judge, no labeller, no teacher (`../ruler-spec.md`, section 4). Feature labelling in Track B uses local models only.

### 2B. When an agent needs the owner

1. The reply shows only the owner's numbered steps, one action per line, each command in its own code block. A value the agent must not see is marked "keep private". Anything that must be saved before going on is said outright.
2. Results, sources and notes come after the owner reports back.
3. Owner steps are never written into the directive ledger.

### 2C. Reproducibility

1. Every model, dataset, dictionary and tool is pinned by repository name and revision hash, and every downloaded file by its SHA-256.
2. Every run writes a manifest: code commit, model and data revisions and hashes, seed, settings, hardware class, runtime versions, and the per-item outputs (`../../PLAN.md`, section 7).
3. Tables are generated from manifests by a script. No number in a table is typed by hand.
4. The environment is locked with a lockfile in the repository.
5. Negative results stay. A failed run keeps its manifest and its row (`../../PLAN.md`, section 6B, rule 9).
6. A trophy is won only when its evidence file exists in the repository and was produced by a script. No trophy is awarded from a chat report (`../../PLAN.md`, section 5).

### 2D. Arithmetic rules every number obeys

1. Every KL divergence is computed from logits in FP32, with the tail as a log-sum-exp, never with `F.kl_div` on half-precision probabilities, which errs by -19% on an 8-bit Qwen2.5-1.5B with 30% of tokens negative (S223; `../research/batch-14-comparison.md`).
2. KL is always measured against the original parent, never against a file's own source. In Liquid AI's 350M arms, KL to the original teacher ordered all 6 pairs and KL to each arm's own source ordered 3 (`../../PLAN.md`, row C154).
3. Remainders are reported unclipped, with the 50th, 95th and 99th percentiles and the maximum, never as one averaged number that hides a bad layer (`../research/batch-15-second-reviewer.md`, section 1D).
4. Every comparison of two models is paired on identical items, with the items the parent had right that the student lost and the reverse reported beside the change (`../../PLAN.md`, section 6B, rules 2 and 5).

## 3. Data separation

The same text must never serve two purposes that could flatter a result. These sets are fixed once, as manifests of documents and token intervals written by one function from the real tokenizer and sequence length, and used for both exclusion and scoring. A run fails if any training interval meets a development, validation or test interval, or if a document or a near copy sits in two sets (`../../PLAN.md`, row C154, recovery addendum).

| Set | What it is | Who may read it | Who may never read it |
|---|---|---|---|
| R, the ruler | The ten benchmarks, scored with thinking off (`../ruler-spec.md`) | Track A, only to score a frozen model for a trophy or a step. Track B, only after a recipe is frozen, to map benchmark paths (map level 5) | Anything that trains, calibrates, labels a feature, chooses a setting or builds a dictionary |
| V, the reserve | Items written independently of the ten benchmarks in their formats, used to choose between close candidates by paired correctness. Sized N = 7.85 d/δ² at 80% power from a pilot's discordance d: about 2,000 items to resolve 2 points at d = 0.10 (`../../PLAN.md`, row C154) | Track A, for selection only | Track B; any training |
| H, the hold-out | A set no selection ever reads, which backs any broad claim (`../research/rulings-2-comparison.md`, section 9) | Read once per confirmed claim | Everything else |
| D, the map corpus | Stratified general text, code, mathematics, tool schemas and calls, long context, instructions, multilingual, rare entities and formats, in separate splits for discovery, label validation, causal validation and a hashed confirmation split (`../research/batch-15-second-reviewer.md`, section 1F) | Track B. Track A may read D's development split for its KL screen | Training text for Track A |
| T, training text | Teacher-generated answers and screened public prompts (`../trials.md`, S1; `../ruler-spec.md`, section 9) | Track A | Track B, except to measure a trained model on its own training distribution, labelled as such |

Rules on top of the table:

1. No test item of the ten benchmarks enters training, calibration, dictionary training, feature labelling, a feature-preservation loss or any selection, in its own words or restated. A screen for restated items runs before any text is used (`../ruler-spec.md`, section 9; `../research/batch-15-second-reviewer.md`, section 5, item 8).
2. The 76,800-rollout dataset (S205) stays quarantined until it passes the overlap screen (`../../PLAN.md`, row C158).
3. If mapping the ruler's items (map level 5) leads to any change in a recipe, that opens a new development cycle, and the new recipe is confirmed on data its development has not seen. The same items cannot both shape a recipe and confirm it.

## 4. The parent, pinned once

Both tracks use one parent, fixed once and identified by hash. Track B produces the manifest (its step B1). Track A uses no parent score until the manifest exists.

1. Qwen3-1.7B, the post-trained model with thinking off, at a pinned revision. The configuration says the embedding is tied, but the files store `lm_head.weight` separately, so the stored head is compared with the embedding byte for byte. The loader version is named, because transformers 4.x ties to the embedding, current transformers ties only if the two are equal, and llama.cpp uses the stored head (`../../PLAN.md`, row C9).
2. The tokenizer, chat template and the template's thinking-off form are pinned and hashed.
3. The reference arithmetic is declared: which runtime, which precision. The numerical floor (KL from logits between the same weights in BF16 and in FP32, on D's development split) is measured once by Track B and used by both tracks as the line below which a difference is rounding.
4. The same procedure pins LFM2-1.2B and LFM3-1.7B before either is touched.

## 5. Hand-offs

Hand-offs are numbered X0 to X5, so that they are not confused with the plan's hypotheses H1 to H23. Each hand-off is a file in the repository with a manifest. The receiving agent checks the manifest before using it and reports a defect if anything is missing.

| Id | From | To | What | When | Used for |
|---|---|---|---|---|---|
| X0 | B | A | Parent manifest: every tensor's name, shape, type, byte offset and hash; the head and embedding comparison; tokenizer and template hashes (map level M0) | Before Track A scores or converts anything | Freezing the teacher, the codec's tied-matrix handling, the ruler's loader |
| X1 | B | A | The reference forward pass and the numerical floor, with operator-by-operator parity against the stock runtime (map level M1) | Before Track A uses any KL screen | The KL floor in every screen; the stored-form check of the ruler |
| X2 | A | B | Each packed 1-bit file Track A produces or scores, with its manifest and lineage (starting file, format, ancestor), plus the released Bonsai 1-bit 1.7B and Boole-1.7B files as Track A loaded them | As each file exists | Map levels on converted models; the damage audit |
| X3 | B | A | The damage gauge: for any packed file, the three-view damage audit with importance weights (map step B11) | From Track B's first damage measurement on the released files onward | A secondary measure beside retention on every Track A result |
| X4 | B | A | Frozen dictionaries, effect weights and intervention targets for the map-guided race | When map level M3 holds on the layers the race uses | Arms E and F of the race (`conversion-track.md`, step A4.6; map step B12) |
| X5 | A | B | The frozen recipe and its scored results on the ruler | When a recipe is frozen | Mapping benchmark paths (map level M4) after the freeze |

## 6. Machines and storage

1. The two agents run on separate machines so that neither waits on the other's memory or processor. Which machine each gets is the owner's decision (section 8, D1).
2. Track B needs large storage. The published Qwen3-1.7B transcoder and attention dictionaries (S230) total about 340 GB in FP32 over both widths and all three k values. One complete replacement at a single width and k value (28 transcoders and 28 attention dictionaries) is about 23 GB at 8x (5,638,176,768 parameters in FP32, `../research/batch-15-findings-support/b15_counts_output.txt`) and four times that, about 90 GB, at 32x, since every part scales with width.
3. Track A needs the training memory measured in row C10 before any training run is specified.

## 7. Reporting and review

1. Each agent reports at the end of every step in its plan: what was done, the evidence files, whether the acceptance check passed, and what the result changes. Only one step runs at a time; the agent checks in before starting the next, unless the plan marks steps as independent.
2. Both reviewers check every claim against the repository before it is approved. A claim with no evidence file is treated as not done.
3. Any flag an agent raises (a risk, a contradiction, a defect in a plan) is answered before the step it affects runs.
4. Plans are changed only through the review loop. Changes are written into the plan files, not left in chat.

## 8. Decisions only the owner can make

Each decision below blocks something. Until it is made, the steps that depend on it do not run. Each states what it blocks, the options with the evidence for each, and the reviewers' recommendation where one exists.

### D1. Which machine runs which track

- **Blocks:** everything that runs on a machine.
- **Options:** Track A on the M5 Max MacBook Pro (128 GB) and Track B on the M2 Ultra Mac Studio, or the reverse.
- **Recommendation:** Track A on the M5 Max, because training needs the newest processor and its memory budget is measured there (row C10). Track B on the Mac Studio, whose work is forward passes over large stored dictionaries. Its storage must hold at least one 32x replacement (about 90 GB) plus activation caches.

### D2. Approval to write the model-run specifications

- **Blocks:** Track A steps A2.1 to A2.4 (training from the released file) and A3.4 to A3.7 (training from the parent).
- **What it is:** the research queue says the specifications of M2, M3 and M4 are written only after its section 3 is done and approved (`../research-queue.md`, section 5). Section 3 is done. Writing a specification runs nothing.
- **Recommendation:** approve writing them now, so that each run's settings are fixed and reviewed before any score exists.

### D3. The five items from the rulings of round 2 (26 November 2026)

- **Blocks:** the format contract for LFM tensors (A1.2), the per-benchmark test (A1.3), the transfer floor (A4), and run counts.
- **The five items:**
  1. The layout for tensors with no row of 128: kernels grouped across 128 channels for each tap, a vector that divides by 128 as one row, LFM2's query and key gains of a layer in one group.
  2. A loss margin of 3 points per benchmark, against the predecessor and the lineage anchor.
  3. A floor for the first transfer claim: Qwen at 70% retention or above and the target at 65% or above.
  4. Run designs at 90% power.
  5. A benchmark flagged as near chance when its parent is less than 5 points above chance or not shown to be above it.
- **Recommendation:** both reviewers settled all five (`../research/rulings-2-comparison.md`, section 4B) and recommend them as written.

### D4. Open items in section 10 of the plan

- **Blocks:** preregistration (A1.6).
- **The items** (`../../PLAN.md`, section 10, items 1 to 6):
  1. **Primary metric.** The reviewers' rulings keep all ten benchmarks at their own weight.
  2. **Judge policy.** Rule-based only, which the no-paid-API rule already forces.
  3. **Repository.** The repository is public, so this item is closed.
  4. **Machine.** Covered by D1.
  5. **Seeds.** The rulings set at least five runs for a confirmed result, the number fixed in advance from measured spread.
  6. **Whether a ternary rung is added.**
- **Recommendation:** record items 1, 2, 3 and 5 as settled by the rulings. Decide item 6 on its own: the reviewers have no ruling on it. A ternary rung is a second operating point and does not change the binary goal.

### D5. The category guardrail threshold

- **Blocks:** counting a step on the ruler (`../ruler-spec.md`, section 8).
- **What it is:** the threshold a single benchmark may fall while the average rises.
- **Recommendation:** item 2 of D3 supplies it (3 points against the predecessor and the lineage anchor) if approved.
