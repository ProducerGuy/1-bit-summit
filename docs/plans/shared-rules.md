# Two tracks: shared rules, hand-offs and decisions

The project now runs as two tracks, each owned by one agent:

- **Track A, conversion.** Make Qwen3-1.7B work at 1 bit, then carry the same formula to LFM2-1.2B and LFM3-1.7B. Plan: `conversion-track.md`.
- **Track B, the map.** Know Qwen3-1.7B completely, then map every 1-bit model with the same scripts and measure what conversion destroyed. Plan: `map-track.md`.

This file holds everything both agents must obey, every point where one track hands something to the other, and every decision only the project owner can make. An agent reads this file first, then its own plan. Where this file and a track plan disagree, this file wins and the disagreement is reported as a defect.

Every model, dataset and code base outside the repository is named in `inventory.md`, with its exact identifier, link, role and the steps that use it. An agent uses nothing outside that file without a recorded, approved addition, and never substitutes a similar item for a missing one.

These three plan files are the authority for execution. `../../PLAN.md`, `../trials.md`, `../ranked-work.md`, `../repair-candidates.md`, `../ideas.md`, `../ruler-spec.md` sections 1 to 10 and the older specifications are evidence and backlog: a step uses their content only where it cites it. An instruction there that conflicts with these files is historical and is not followed. Three are known: the ruler's failure split used to choose training text (`../ruler-spec.md`, section 7; `../ranked-work.md`; `../trials.md`, M1), a better start judged only by what it buys within a budget of millions of tokens (`../repair-candidates.md`, section 2C), and the ranking of our own conversion as a science scoreboard (`../ranked-work.md`, section 1). An agent that finds another reports it as a defect before the step it affects runs.

The research behind both plans is in `../../PLAN.md` (rows C1 to C164, sources S1 to S252), `../research/` (batches 1 to 15 and two rounds of rulings), and the registers `../ideas.md`, `../trials.md`, `../ruler-spec.md`, `../ranked-work.md` and `../research-queue.md`. Every step in both plans names the rows and documents it rests on, so a reader can check the reasoning without asking.

## 1. The goal of the whole project

1. One repeatable formula moves a pretrained language model to strict 1-bit weights: one sign per weight and one FP16 scale per group of 128 along a row, 1.125 bits per weight, the tied embedding included (`../../PLAN.md`, sections 1 and 2A).
2. It is proven first on Qwen3-1.7B, where a published 1-bit answer exists, then on LFM2-1.2B and LFM3-1.7B, where none exists, with the recipe frozen on Qwen before either LFM student's quality is read (`../research/rulings-2-comparison.md`, section 9). The one earlier exception is Track B's sealed audit of each LFM parent (decision D14).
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
6. A trophy is won only when its evidence file exists and was produced by a script, and its own predicate has been checked against that evidence. During a sealed campaign the evidence sits in the evaluator's restricted storage; the repository receives it at the end of the development period (rule 9 of section 3). No trophy is awarded from a chat report (`../../PLAN.md`, section 5), and none from a task's status.
7. Every job writes `run.json` before it starts: the command, input hashes, seeds, data order, the data sets it may read, its outputs, and its stop and retry rule. Before the first job of each type, its schema and a gate checker are committed with negative fixtures the checker must reject: an unauthorized split, a stale revision, an unknown source, a missing approval, a changed recipe hash, a mismatched seed, an unapproved runtime, a duplicate attempt and an unauthorized hand-off. The job's reader refuses any input not listed. So an agent never improvises a setting. A failed scientific run is kept. Only a run that broke for a technical reason (a crash, a corrupt file) is rerun, under a retry rule fixed before any result.
8. Every acceptance check returns one of PASS, FAIL, INCONCLUSIVE, BLOCKED_OWNER, BLOCKED_DEPENDENCY or INVALID_TECHNICAL, with its reason. NOT_APPLICABLE is used only for a conditional decision whose condition is absent. A step blocked on the owner holds only the work that depends on that decision; independent work goes on. A scientific FAIL is evidence and triggers only its own branch.
9. **Task instances and approvals.** A static task (writing code, specifications, synthetic fixtures, reading file headers) needs no model-run approval. Every model-executing task instance has a direct, scoped RUN_AUTHORIZED dependency (or an approved exact subjob authorization inside its campaign) and a SPEC_APPROVED record, bound to its frozen inputs, splits, model, operation and environment, and checks D1. Model execution means any forward or backward pass: reference parity, runtime preflight, calibration, teacher generation, pilots, training, scoring, dictionary training and interventions. An authorization for a different model or operation never substitutes, and a decision node alone never grants one. The graph lists campaign templates; the gate creates each concrete authorization after its specification exists.

   Local embedding inference, tokenizer operations that execute a learned model, language-model data creation, paraphrase controls, dictionary and label fitting and every data-steward model call are model execution. Pure tokenization without a model forward, deterministic programmatic generators and file-only screening are static. A mixed task is split into static preparation and authorized model subjobs, each registered with its exact operation, model, role, device, split permissions and output namespace, and the approval is checked at dispatch. A training-only or T-only authorization cannot authorize access to protected R, H or the data steward's control records. Gradient verification is included in the relevant pilot authorization; teacher generation alone is not a backward-pass authorization. The gate's tests enumerate executable operation classes, with negative fixtures for nested and subprocess model calls, not merely nodes declared as model tasks.

   The production gate rejects an unknown edge type, an absent predecessor manifest, a missing retry policy, an expired or stopped campaign, a valid-looking authorization of the wrong scope, and NOT_APPLICABLE without recorded evidence of its condition; no state string alone suffices. Repeated technical attempts consume the registered budget. A stop is an operational command, not a scientific outcome: a stopped campaign keeps its valid completed evidence but launches no new subjob under the cancelled launch record, and a resume follows the registered policy, with the owner's approval where that policy requires it.

   Templates bind to instances. A score, trophy or map audit binds to the exact artifact-producing instance and its evidence ID, never to a task status: a selected recipe certificate for A4.5, a selected recovery artifact for A3.score, an exact file hash for B11, a role-test result for B8.role, and 56 distinct compatible site evidence IDs on one version for B8.all. A task instance is keyed by step, campaign, lineage, model, recipe or map version, split, seed and input hashes. A dependency that needs a step to be done accepts PASS, FAIL or INCONCLUSIVE when the consumer permits them; INVALID_TECHNICAL or a missing output is never done. A technical retry is a new attempt under the frozen retry rule. A scientific FAIL stays recorded and opens a named repair ticket, never a replacement seed. Every consumer checks its predecessors' exact hashes and scope, and a changed specification invalidates only the tasks that depend on it. A "pass" dependency accepts PASS only; a conditional decision edge may also accept NOT_APPLICABLE, only for its recorded condition and evidence hash, and a rejected decision is never permission. A "done" dependency accepts a valid terminal scientific outcome with the consumer's required artifact manifest, never a bare status. NOT_APPLICABLE is not a result of an ordinary task. An INVALID_TECHNICAL attempt gets a new attempt ID only if the registered retry budget and fault class allow it. Approval and transition records are append-only and scoped. The gate's negative tests cover missing and mismatched predecessor manifests, unauthorized retries, stale or wrong-family approvals, negative decisions and conditional bypass. The gate is built in this order before any model job: schema and synthetic task fixtures; gate checks with negative tests for every prohibited transition and permission bypass; isolated result storage; a replay of the whole chain with dummy artifacts and no model (`../research/readiness-review-second-reviewer.md`, section 4, P0-4).

### 2D. Arithmetic rules every number obeys

1. Every KL divergence is computed from logits in FP32, with the tail as a log-sum-exp, never with `F.kl_div` on half-precision probabilities, which errs by -19% on an 8-bit Qwen2.5-1.5B with 30% of tokens negative (S223; `../research/batch-14-comparison.md`).
2. KL is always measured against the original parent, never against a file's own source. In Liquid AI's 350M arms, KL to the original teacher ordered all 6 pairs and KL to each arm's own source ordered 3 (`../../PLAN.md`, row C154).
3. Remainders are reported unclipped, with the 50th, 95th and 99th percentiles and the maximum, never as one averaged number that hides a bad layer (`../research/batch-15-second-reviewer.md`, section 1D).
4. Every comparison of two models is paired on identical items, with the items the parent had right that the student lost and the reverse reported beside the change (`../../PLAN.md`, section 6B, rules 2 and 5).

### 2E. Starting the static work

The first three tasks (B1, A1.2build, A1.3build) are static: they execute no language model and read no R or H content. A1.2import and A1.2layout are static too, and follow once their staged file or X0 exists.

1. **Bootstrap manifest first.** Before B1, A1.2build or A1.3build, the agent writes a local bootstrap manifest and one build specification per task, naming its exact input assets or synthetic fixtures, versioned schemas, toolchain lock, command interface, allowed directories, output evidence and pass or fail oracle. Both reviewers approve each build specification; that approval is not approval to run a model.
2. **Paths are configuration.** Three configuration names hold every location: `SUMMIT_ASSETS` (the owner's staged files, read-only), `SUMMIT_RESULTS_PRIVATE` (restricted evidence) and `SUMMIT_PUBLIC_MANIFESTS` (what may be committed). The owner sets them on his machine. No machine path is written into any public file.
3. **Asset manifest.** The owner's staged assets are described by a manifest of relative path, repository, revision and expected SHA-256 per file (`inventory.md`, section 1). Agents verify offline against it.
4. **Toolchain.** The owner installs the locked toolchain and its offline dependencies and records an install receipt. Agents never install software or request credentials.
5. **Outputs.** One directory per task and version, an append-only record of each instance and attempt, and deterministic synthetic fixtures. Public manifests never contain protected results.
6. **Blocks.** A missing asset returns BLOCKED_DEPENDENCY and a missing owner install BLOCKED_OWNER, for the affected artifact only; independent work goes on. Synthetic fixtures need no staged asset, so code starts before staging.
7. **Not a gate yet.** `workflow.py` is a simulator of the graph. No model job runs until the production gate of section 2C, item 9 exists and has passed its negative tests.
8. **Two day-0 statuses.** DAY0_DRAFT_READY permits reading the repository and writing the bootstrap and build specifications and pure static source and fixture design. DAY0_BUILD_AUTHORIZED means the required build specification is approved by both reviewers and its local toolchain is available. Missing staged model assets block only the real-file branch, not generic synthetic fixtures. Build specifications may be revised before execution by recorded approval. No owner choice of algorithm, numeric policy or tool version is delegated implicitly. A model job stays prohibited until the production gate passes all required negative tests and the specific campaign is approved and launched. The graph reports static nodes ready from topology; actual build readiness also checks the bootstrap manifest.

## 3. Data separation

The same text must never serve two purposes that could flatter a result. These sets are fixed once, as manifests of documents and token intervals written by one function from the real tokenizer and sequence length, and used for both exclusion and scoring. A run fails if any training interval meets a development, validation or test interval, or if a document or a near copy sits in two sets (`../../PLAN.md`, row C154, recovery addendum).

| Set | What it is | Who may read it | Who may never read it |
|---|---|---|---|
| R, the ruler | The ten benchmarks, scored with thinking off (`../ruler-spec.md`) | The isolated evaluator of decision D13, only to score a named frozen file for a trophy or a step. Per-item outputs and the failure split go to restricted evidence storage. A freeze lets the evaluator score a file; it never gives a development agent read access to item results, scores or failure counts, before or after that freeze. Agents receive a completion receipt and a technical error class; verdicts go to the owner's trophy ledger and are released under the owner's release policy. Track B's benchmark-path work (map level 5) runs in a separate audit context whose outputs never feed dictionaries, effect weights, X3 or X4 | Anything that trains, calibrates, labels a feature, chooses text, a setting, a candidate or a stage, or builds a dictionary. Per-item results and the failure split never choose anything |
| V, the reserve | Items written independently of the ten benchmarks in their formats, used to choose between close candidates by paired correctness. Three parts: V_pilot sizes V and calibrates the screen; V_select chooses, with a limit on queries fixed in advance; V_audit measures the selector's regret once and is never used for tuning, so a new selector version needs a fresh audit panel. Sized N = 10.5 d/δ² at 90% power (decision D3, item 4) from a pilot's discordance d: about 2,630 items to resolve 2 points at d = 0.10 (7.85 d/δ² and about 1,960 at 80% power; `../../PLAN.md`, row C154). A new round of choices after the query limit uses a fresh panel | Track A, for selection only | Track B; any training |
| H, the hold-out | A set no selection ever reads, which backs any broad claim (`../research/rulings-2-comparison.md`, section 9) | Read once per confirmed claim | Everything else |
| D, the map corpus | Stratified general text, code, mathematics, tool schemas and calls, long context, instructions, multilingual, rare entities and formats, in separate splits for discovery, label validation, effect weights, causal validation, development and a hashed confirmation split (`../research/batch-15-second-reviewer.md`, section 1F) | Track B. Track A may read D's development split for its KL screen | Training text for Track A. A map weight learned on D may be used as a fixed loss on T; D's text is never trained on |
| T, training text | Teacher-generated answers and screened public prompts (`../trials.md`, S1; `../ruler-spec.md`, section 9) | Track A | Track B, except to measure a trained model on its own training distribution, labelled as such |

Rules on top of the table:

1. No test item of the ten benchmarks enters training, calibration, dictionary training, feature labelling, a feature-preservation loss or any selection, in its own words or restated. A screen for restated items runs before any text is used (`../ruler-spec.md`, section 9; `../research/batch-15-second-reviewer.md`, section 5, item 8).
2. The 76,800-rollout dataset (S205) stays quarantined until it passes the overlap screen (`../../PLAN.md`, row C158).
3. If mapping the ruler's items (map level 5) leads to any change in a recipe, that opens a new development cycle, and the new recipe is confirmed on data its development has not seen. The same items cannot both shape a recipe and confirm it.
4. Splits are assigned by source document before chunking, so no two sets share a document, a near copy, or a teacher or student continuation generated from it.
5. The screen is run by a data-steward role only, and returns an exclusion decision and opaque IDs, never test text or near-match excerpts. It tracks source ancestry, translations, templated variants and generated descendants together. It matches exact, normalized and near-duplicate text, with planted positive controls to measure what it catches, and covers prompts, answers, teacher and student continuations, tool schemas and code tests. An item of unknown provenance is not clean. A clean screen is an operational result, not a proof that no restatement exists.
6. Hand-offs X3 and X4 are built from D only, never from R, H or V.
7. **Exposure is declared.** Any agent or reviewer who sees R item results records it. A recipe influenced by R can still be scored on R for the ladder, but its independent confirmation needs a fresh H panel never used in development. R and H are reported separately, and H is never called the ruler. An exposed lineage may carry descriptive R scores and independent H confirmation; it never trains on R prompts (rule 1 holds for every lineage) and never claims R was unseen. A claim that needs a selection-independent R result stays open for that lineage or is labelled. Leaks are controlled through Git history, shared indexes and retrieval, evaluator timing, branch schedules, owner hints and cross-track evidence. Publishing results at the end of a development period does not make later reuse of R independent.
8. **The ruler is never enlarged.** Adding outside items changes what is measured. An augmented ruler would be a new labelled version with every comparator scored again.
9. **The development repository during a sealed campaign** holds only preregistered specifications, safe manifests, opaque checkpoint identifiers and fixed-form receipts. Raw outputs, scores, verdicts, result-dependent schedules and failure analyses stay in the evaluator's and the audit context's restricted storage, out of reach of development accounts and their retrieval tools. An owner-controlled adjudicator script applies the frozen branching and trophy rules. Anything result-dependent told to development is logged as exposure, and the lineage that received it is labelled. An H steward keeps the claim registry and allocates fresh H panels. Before any real benchmark is scored, the boundary is tested with planted forbidden records: environment variables, caches, logs, Git history, tool access and outgoing hand-offs. The full evidence is published at the end of the development period (`../research/readiness-review-second-reviewer.md`, P0-1).
10. **How the separation is kept.** The evaluator runs as its own service account or on its own machine, with its own storage, and development contexts cannot read its files, logs or paths. A hash proves integrity, not confidentiality. Nothing about a result leaks through job names, schedules or runtime summaries. A public benchmark cannot be made secret; the rule is that project-generated results never feed a choice (`../research/revised-plan-review-second-reviewer.md`, section 3A).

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
| X3a | B | A | The first view of the damage gauge: the frozen parent dictionary applied to a packed file (map step B4), naming the model hash, dictionary versions, inventory version, strata and split | From Track B's first measurement on the released files | A provisional diagnostic, on D only |
| X3b | B | A | The full damage gauge: three views, six-state classification, importance weights, null and positive controls (map step B11) | When B11 has passed for that file | A secondary measure beside retention on every Track A result; MAP-GAUGE and MAP-1BIT need it |
| X4 | B | A | A local causal certificate per validated role: exact parent, hook and version, effect weights from D's effect split only, the target's computation on T, effect size with uncertainty, controls, known failure domain, and matched, shuffled and random controls for the race | As soon as one role is validated by check 4 (map step B8). Neither a whole site nor full closure is needed | Arms E and F of the race (`conversion-track.md`, step A4.6; map step B12) |
| X5 | A | B | Three separate items: the frozen recipe; the scorer's authorization to score its files; the protected archive of exact generations, readable only in Track B's audit context | Freeze first, scores after | Mapping a candidate's benchmark paths (map level M4), never feeding development. The parent's own paths do not wait for X5 (map step B10) |

Every hand-off carries its full data ancestry. Anything derived from a released-file or recovery checkpoint keeps that lineage and never enters the parent-only board.

## 6. Machines and storage

1. The two agents run on separate machines so that neither waits on the other's memory or processor. Which machine each gets is set by decision D1 (section 9).
2. Track B needs large storage. The published Qwen3-1.7B transcoder and attention dictionaries (S230) total about 340 GB in FP32 over both widths and all three k values. One complete replacement at a single width and k value (28 transcoders and 28 attention dictionaries) is about 23 GB at 8x (5,638,176,768 parameters in FP32, `../research/batch-15-findings-support/b15_counts_output.txt`) and four times that, about 90 GB, at 32x, since every part scales with width.
3. Track A needs the training memory measured in row C10 before any training run is specified.

## 7. Reporting and review

1. Each agent reports at the end of every step in its plan: what was done, the evidence files, the check's result, and what the result changes. A step starts when everything it depends on has passed or finished, as `workflow.json` states, and trophies there are separate predicates, never task statuses; the order of steps on the page is not a dependency. `workflow.py` builds that graph, checks it has no cycle, checks the dependencies that must and must not exist, checks that every model-executing task has a direct run authorization, tests the readiness rules against prohibited transitions, and runs its failure scenarios (among them a historical band missed, a runtime that cannot load a strict file, no compatible dictionary, no X4, T4 failing on a qualifying recipe, a failed LFM2 transfer, an open site, a conversion that never qualifies, a broken attempt and an exhausted retry budget). It is a simulator of the graph, not the production gate (section 2E, item 7). A step's "Depends on" line agrees with the graph; where they differ, it is a defect. Steps whose dependencies are met may run side by side, and the agent checks in as each finishes.
2. Both reviewers check every claim against the repository before it is approved. A claim with no evidence file is treated as not done.
3. Any flag an agent raises (a risk, a contradiction, a defect in a plan) is answered before the step it affects runs.
4. Plans are changed only through the review loop. Changes are written into the plan files, not left in chat.

## 8. How an agent treats this plan

Two reviewers wrote these plans and caught each other's errors through five rounds of review. Errors remain, and the fifth round found that the first reviewer's own additions were the least checked part of the plan (`../research/consensus-4.md`). Finding them is part of every agent's job, and an agent that finds one has done good work, not caused a delay.

1. **Check before building.** Before a step starts, read the research its "Rests on" line cites, at the source. Rerun any number the step depends on where a script exists. Check every item it uses against `inventory.md`. Each build or run specification lists the source claims and versions that are actually load-bearing for that task, the exact passages, code and numerical checks, and any recorded unresolved evidence. The agent verifies those claims rather than treating an entire historical bibliography as a new prerequisite. A source not needed for the current validity predicate stays on the research ledger; a missing load-bearing fact gets a bounded resolving check or blocks only its dependent claim. New mechanistic hypotheses enter through registered campaign branches, never through silent changes to a trophy.
2. **A true error is one the evidence shows:**
   - a number that does not reproduce;
   - a source that does not say what the plan says it does;
   - two plan texts, or a plan text and `workflow.json`, that contradict each other;
   - a test that cannot be passed, or that passes without testing anything;
   - an item that differs from its entry in `inventory.md`.
3. **Reporting a true error.** State what is wrong, the evidence, the step it affects and a proposed fix. Pause only that step and the steps that depend on it. Independent work goes on.
4. **A preference is not an error.** A different method that seems better, with no evidence that the written one fails, is recorded as a proposal with its reason and expected effect. The step runs as written. Proposals are reviewed with the next campaign.
5. **No silent changes.** A definition, threshold, trophy, split, dependency or inventory entry changes only through a recorded decision.
6. **Never run an instruction believed to give a wrong result.** Stop that step and report instead. Uncertainty that a check inside the step resolves is not a reason to stop. An experiment expected to give a negative scientific result is not an erroneous instruction: the agent records its prediction and runs the registered experiment. A demonstrated validity, dependency, security, data or implementation defect pauses only the affected instances. If an uncertainty cannot be resolved by the step's own fixtures, the agent registers the smallest check that would decide it and asks for review of the affected specification. A new engineering hypothesis with evidence can enter through the campaign's authorized branching rules or a new version, without waiting for the whole campaign to finish.
7. **Ideas are welcome.** Hypotheses, blind spots and better routes go in the step report.
8. **Every step report ends with "Questions and challenges":** what was checked, the evidence, its classification (true error, preference, expected negative result, open uncertainty), the tasks affected, the proposed amendment, and the independent work that continues. An empty finding still lists what was checked.

## 9. Decisions

The owner delegated these decisions to the two reviewers on 10 December 2026, so that the project works. D1 to D13 were ruled that day, jointly, on the evidence given under each. D14 and D15 were added with the readiness review. The second reviewer's review of commit 5d9cb08 accepted every ruling and amended D2, D3, D7, D8, D12, D13 and D15; the amended texts below are the joint rulings (`../research/consensus-4.md`). Each states what it blocks, the options with their evidence, the recommendation and the ruling. A ruling changes only by a new, recorded decision, never after a result is seen.

Besides these, one approval is recorded: Track B's separate audit context may read the parent's pinned ruler generations (map step B10). It never feeds development. A second approval, for the LFM parents' sealed generations (map step B13, graph node AUDIT_AUTH_LFM), is given by both reviewers with B13's campaign and is not yet given.

### D1. Which machine runs which track

- **Blocks:** everything that runs a model. Drafting, static checks, downloads, the byte inventory and synthetic fixtures do not wait for it.
- **Options:** Track A on the M5 Max MacBook Pro (128 GB) and Track B on the M2 Ultra Mac Studio, or the reverse.
- **Recommendation:** Track A on the M5 Max, because training needs the newest processor and its memory budget is measured there (row C10). Track B on the Mac Studio, whose work is forward passes over large stored dictionaries. Its storage must hold at least one 32x replacement (about 90 GB) plus activation caches.
- **Ruling:** Track A on the M5 Max, Track B on the Mac Studio. Each agent measures its machine's free memory and storage first; the tracks swap only if a measured need says so. A measured limit changes how a job runs (sharding, recomputation), never the scientific goal. The machine manifest records actual free capacity for caches, temporary checkpoints, files and immutable evidence, and separates streaming from resident memory; the 90 GB dictionary figure is not an upper bound on total storage. If the second machine is unavailable, static Track B work proceeds, and no agent moves a track to another machine without a recorded reassignment.

### D2. Approval to write the model-run specifications

- **Blocks:** the specifications of Track A's training runs: the measured steps of A1.7, A3.1 to A3.4 (training from a released file), A4.3 to A4.7 (training from the parent) and A5.
- **What it is:** the research queue says the specifications of M2, M3 and M4 are written only after its section 3 is done and approved (`../research-queue.md`, section 5). Section 3 is done. Writing a specification approves no model execution.
- **Options for running them:** (1) each run approved on its own once its specification is reviewed; (2) the owner approves a frozen campaign once, with its branching rules, and agents then run every authorized branch and repeat without asking again. The same choice applies to map runs (dictionary training, labelling, interventions).
- **Recommendation:** approve writing them now, so that each run's settings are fixed and reviewed before any score exists. For running, both reviewers recommend option 2, since option 1 puts an owner question in front of every job.
- **Ruling:** Write every specification now. Running follows option 2: both reviewers approve each campaign's frozen specification and branching rules once (its SPEC_APPROVED and RUN_AUTHORIZED records, section 2C), and the agents then run every branch it authorizes without asking again. The owner launches each campaign on his machine and can stop any of them. Both reviewers approve the exact campaign specification hash, resource envelope, split permissions, seed schedule, retry policy and branching rules once; the owner launches that authorized version. The launch record binds the approval to the installed gate and execution environment. An instance outside the frozen scope needs a new version and approval; an authorized branch does not. A reviewer cannot approve a generic future campaign before its concrete specification exists. Model execution includes forward-only pilots, calibration, reference parity, teacher generation, scoring, dictionary training and interventions. Resource and odds estimates set priority and planning; an unrun route is not evidence that it cannot work.

### D3. The five items from the rulings of round 2 (26 November 2026)

- **Blocks:** the format contract for LFM tensors (A1.2), the per-benchmark test (A1.3), the transfer floor (A4), and run counts.
- **The five items:**
  1. The layout for tensors with no row of 128: kernels grouped across 128 channels for each tap, a vector that divides by 128 as one row, LFM2's query and key gains of a layer in one group.
  2. A loss margin of 3 points per benchmark, against the predecessor and the lineage anchor.
  3. A floor for the first transfer claim: Qwen at 70% retention or above and the target at 65% or above.
  4. Run designs at 90% power. If approved, the reserve is sized at 10.5 d/δ² (section 3).
  5. A benchmark flagged as near chance when its parent is less than 5 points above chance or not shown to be above it.
- **Recommendation:** both reviewers settled all five (`../research/rulings-2-comparison.md`, section 4B) and recommend them as written.
- **Ruling:** All five items as written. Run designs at 90% power, so the reserve is sized at 10.5 d/δ². Item 1 is a logical grouping along channels at a fixed tap; short vectors and LFM2's query and key pooling are explicit layout exceptions, never hidden padding, and every group has exactly 128 learned values, with the declared order (query, then key) and its reversal rule tested. The 10.5 d/δ² size is a planning approximation for paired binary outcomes, d the discordant-pair probability and δ an absolute score fraction; the final design is simulated with the frozen weighted ten-format estimator, document and problem clusters and the pilot's measured uncertainty, and the chosen sample must meet the declared power under those assumptions. Both targets' confidence bounds are recorded for their own retention ratios.

### D4. Open items in section 10 of the plan

- **Blocks:** preregistration (A1.6).
- **The items** (`../../PLAN.md`, section 10, items 1 to 6):
  1. **Primary metric.** The reviewers' rulings keep all ten benchmarks at their own weight.
  2. **Judge policy.** Rule-based answer extraction, as the reviewers ruled. The no-paid-API rule does not force this, since a local judge model is possible; a local judge, if wanted, gives a secondary score only.
  3. **Repository.** The repository is public, so this item is closed.
  4. **Machine.** Covered by D1.
  5. **Seeds.** The rulings set at least five runs for a confirmed result, the number fixed in advance from measured spread.
  6. **Whether a ternary rung is added.**
- **Recommendation:** record items 1, 2, 3 and 5 as settled by the rulings. Decide item 6 on its own: the reviewers have no ruling on it. A ternary rung is a second operating point and does not change the binary goal.
- **Ruling:** Items 1, 2, 3 and 5 as settled by the rulings: ten benchmarks at equal weight, full BFCL v3 as the primary tool score with the 13-subset bridge, rule-based extraction, at least five runs fixed in advance. Item 6: no ternary rung. A ternary file is scored only as a labelled comparator where row C55 needs it, never as a step on the binary ladder.

### D5. The category guardrail threshold

- **Blocks:** counting a step on the ruler (`../ruler-spec.md`, section 8).
- **What it is:** the threshold a single benchmark may fall while the average rises.
- **Recommendation:** item 2 of D3 supplies it (3 points against the predecessor and the lineage anchor) if approved. One decision, recorded once.
- **Ruling:** 3 raw points per benchmark, against both the predecessor and the lineage anchor, as D3 item 2: the one-sided lower 95% bound of the change must be above -3, not merely the observed drop smaller than 3. Tasks are not treated as independent samples, and the original benchmark weights are kept.

### D6. How a rung of the ladder is won

- **Blocks:** the step rule (`conversion-track.md`, section 2B) and every rung F75 to F95 and R75 to R95.
- **Options:**
  1. A rung k is won when the lower one-sided 95% bound of retention is at least k, with the per-benchmark guardrail against the predecessor and the lineage anchor. The gain over the predecessor is printed as its own field.
  2. The same, plus a confirmed gain of five points over the predecessor.
- **Evidence:** under option 2 a result that lands between rungs, or a first result already above a rung, either leaves the rung unwon or credits a gain that was never made (`../research/plan-review-comparison.md`, section 3).
- **Recommendation:** option 1. Both reviewers agree.
- **Ruling:** Option 1. A rung is won when the lower one-sided 95% bound of retention reaches it, with every per-benchmark guardrail. The gain over the predecessor is printed as its own field, and a confirmed five-point gain is labelled only when its own bound supports it. A higher rung needs no earlier rung won first. Repeated attempts spend the allocated error budget; no attempt silently returns to a nominal 95% bound.

### D7. What replication means (trophy T7)

- **Blocks:** T7.
- **Options:**
  1. As written: a fresh agent's rerun of T4 lands inside the reported interval.
  2. T7a, an exact replay of the locked runs from the repository, matching packed-file hashes and per-item outputs; and T7b, at least five fresh independent runs whose mean is equivalent to the original mean within a margin fixed in advance.
- **Evidence:** the reported interval is for the mean, not for a new run. With five original runs and nothing changed, one fresh run lands inside it about 58% of the time, and the mean of five fresh runs about 83%; the more precise the original, the lower both figures (`../research/plan-review-comparison.md`, section 3).
- **Recommendation:** option 2. Both reviewers agree.
- **Ruling:** Option 2. T7a is exact replay of the locked runs within the same declared deterministic environment, with packed payload hashes, container canonicalization and per-item outputs matched. T7b is independent fresh replication: at least five fresh runs, with the original runs' uncertainty included and the equivalence margin and power fixed before any replication result. A fresh mean inside the old mean's interval is not an equivalence test. Cross-platform reproducibility is reported separately: each platform is frozen, and validity, per-item behaviour, numerical differences and equivalence of the recipe's result under the approved margin are compared. A cross-platform mismatch does not erase a valid same-environment T7a and is never passed as exact replay. The released reproducibility package declares the environment and input hashes a fresh agent needs.

### D8. If the stored head differs from the embedding

- **Blocks:** A1.1 and every conversion of Qwen, only if X0 finds the two matrices differ.
- **Options:** convert to one tied matrix against a teacher that uses two, with the teacher's own logits as the target and the difference reported; or treat Qwen as outside the tied format.
- **Recommendation:** the first, recorded in the preregistration. The second leaves the first model of the project unconvertible under the format's own rule.
- **Ruling:** X0 first reports raw serialized equality and every stored tensor hash. Before any score, the effective teacher loader and its actual embedding and output operations are frozen, verified by pinned code and approved parity fixtures. If the teacher uses two different matrices, the strict student fits one tied matrix jointly to both roles against those actual teacher outputs. If the teacher uses the embedding for both roles, that effective tying is kept and the unused stored head is recorded. A loader is never chosen by its benchmark score. The serialized matrices are never called equal if their bytes differ. If the stored matrices match and the effective graph is tied, the decision is NOT_APPLICABLE. If the effective teacher cannot yet be established, A1.1 stays blocked; static B1 is unaffected. A1.2's refusal applies to a nonconforming strict artifact, not to converting a source model that stores two matrices.

### D9. How T0's two historical checks count

- **Blocks:** trophy T0 only. Development on V and D does not wait for it.
- **Options:**
  1. As written: T0 needs the teacher within 3 points of 58.24 and the released model's retention within 3.5 points of 70.2%. A miss caused by a documented harness difference leaves T0 open.
  2. T0 needs the integrity checks (repeatability, stored form, scorer fixtures, every item scored). The two historical comparisons are reported with the protocol differences found.
- **Evidence:** two published runs of the released model on one harness give 70.2% and 76.4% retention, so the band of 70.2 ± 3.5 can fail for harness reasons (`../ruler-spec.md`, section 3).
- **Recommendation:** the first reviewer recommends option 2. The second reviewer recommends keeping T0 open until the owner amends it.
- **Ruling:** Option 2. T0 needs the integrity checks; the two historical comparisons are reported with the protocol differences found, and nothing is calibrated toward them. Both reviewers recommend it. Repeatability compares generated text, token IDs, parsed results and deterministic execution outputs per item, never timestamps or wall-clock times.

### D10. A map site with no published dictionary

- **Blocks:** trophy MAP-FIRST only.
- **Options:**
  1. As written: published dictionaries on every site; a site none covers leaves MAP-FIRST open.
  2. A dictionary trained on the parent stands in for a missing one, with published coverage reported apart.
- **Recommendation:** option 2. Both reviewers would train the stand-in; the second asks that the owner decide whether it counts.
- **Ruling:** Option 2. A site with no compatible published dictionary gets one trained on the parent, and MAP-FIRST reports published and new coverage separately. MAP-FIRST needs measurements for all 56 sites, not a finished task with missing sites. A dictionary manifestly incompatible with the parent is never run as if compatible. Stand-ins are trained on D's discovery split under an approved run authorization.

### D11. What MAP-1BIT certifies

- **Blocks:** MAP-1BIT for every packed file.
- **Options:**
  1. As written: the file is mapped by the same scripts, with the full damage audit and role classification. Full six-level closure of each file is pursued after, as its own work.
  2. MAP-1BIT certifies the full six-level finish for that file.
- **Recommendation:** option 1, with the per-file closure reported separately so a damage audit is never presented as a completed map. Both reviewers agree that the two must not be confused.
- **Ruling:** Option 1. MAP-1BIT certifies the full damage audit and role classification of that file. Each file also carries a separate full-map status against all six levels, and a damage audit is never presented as a completed map. Every record names its fixed teacher inventory version and coverage; an audit against an incomplete inventory is labelled as such. An early partial gauge may be reported before the full predicate, and student mapping never waits for all 56 parent sites to close.

### D12. The map's acceptance thresholds

- **Blocks:** every MAP-L trophy, MAP-WIRING, MAP-M4 and MAP-CLOSED. Nothing before B8 waits for it.
- **What it fixes, before any closure result:**
  1. **Closure tolerances.** A site passes check 2 when the one-sided 95% upper bound of the paired excess (residual removed, against the rounding control, on the same prefixes, documents and strata) is at most an absolute tolerance δ for every required metric and stratum. δ is set per metric (mean KL, its tail quantiles, logits, behaviour) from the arithmetic variation measured on an independent pilot and from the smallest effect that matters, and is zero for an exact algebraic identity, which is certified by proof and matching replay. δ is never derived from the candidate's own standard error, since a noisier test must not make closure easier. Increasing the sample shrinks the error, never δ. Results are EXACT, WITHIN_APPROVED_NUMERICAL_EQUIVALENCE, FAIL or INCONCLUSIVE. Tail quantiles are compared within paired document resampling.
  1A. **Power.** At 90% power for one test, the standard error must be at most δ/2.927. Across all 56 sites, power is planned jointly: allocating a 10% total risk of a false fail evenly needs a standard error of at most δ/4.56 per site, before multiple metrics (`../research/contest-response-second-reviewer.md`, section 2A). With no tolerance, a site with nothing left passes 5% of the time.
  2. Role validation: across at least two context strata, the predicted direction holds in at least 90% of eligible cases (lower one-sided 95% bound), with dose response, matched nulls and an independent panel (`../research/independent-plans-second-reviewer/`, `03_FULL_MAP.md`, B06).
  3. Widening: a minimum detectable prevalence p, a detection lower bound q_L measured on planted roles, a role ceiling m or an explicit assumption, and an error budget split across strata and looks. Proposed: p = 0.1% at q_L = 0.8, which needs 3,744 documents for one stratum, 6,621 per stratum for ten and 7,487 per stratum for twenty, before m is applied.
  4. The compactness policy for check 3, so raw units with weak labels and lookup tables fail.
- **Recommendation:** approve the contract now and the numeric tolerances once the arithmetic pilot has measured them, before any site is confirmed. A threshold is never changed after seeing which map passes. If the owner wants literal zero excess with no allowance, the exact-proof path stays and statistically unresolved sites stay open.
- **Ruling:** The measurement contract is adopted. Before any closure confirmation, both reviewers approve a versioned acceptance manifest derived from the independent B3 arithmetic pilot and the declared meaningful-effect policy: each metric and stratum, reference precision, KL direction, absolute tolerance, estimation method, power, role-label detection margins, role-equivalence and compactness policy, and the error allocation across tests and looks. A pilot measures numerical variation; it does not by itself decide the smallest effect that matters. No threshold is chosen from a candidate's confirmation outcomes. Algebraic identities use proof and matching replay. Designs plan at least 90% joint power across the required family of metrics, strata and sites; δ/4.56 is the illustration for 56 single-metric tests under a union bound, not the final sample size. Widening targets p = 0.1% and needs a demonstrated conservative detection bound q_L of at least 0.8 on independent planted-role controls. If that bound is not demonstrated, detection is improved, or a weaker, explicitly labelled coverage certificate with recalculated n is approved in advance; the 0.8 certificate is never claimed without it. m or its explicit role-ceiling assumption, the strata and the error allocation are frozen before confirmation. A zero-missed-role result bounds a specified family, not every possible role: at 10,000 roles with p = 0.1% and q = 0.8, one look and stratum needs 15,252 documents before further multiplicity. Rare and out-of-domain roles stay open. Check 3 needs held-out description length, compact testable descriptions, a frozen role-deduplication rule and an approved compactness criterion; recording size alone does not pass. The contract is applied through three scoped locks, each an acceptance manifest derived from it: D12_ROLE_LOCK, D12_SITE_LOCK and D12_PATH_LOCK. Discovery and hypothesis construction need only the approved run specification. Before validating a role for X4, its semantic hypothesis, prediction, eligible contexts, metric-specific effect and label margins, independent intervention panel, matched nulls, power and claim-family error allocation are frozen in a role-test manifest both reviewers approve. D12_SITE_LOCK governs each site's four-check closure and D12_PATH_LOCK protected path acceptance; neither needs all 56 sites already closed. A later changed role or graph invalidates only dependent certificates. The first approved thresholds and every later version are kept. If semantic completeness cannot be established, the full trophy stays open while the others are earned, and a bounded result is never relabelled as complete.

### D13. The evaluator and the release policy

- **Blocks:** every counted score: T0, T2, the rungs, T4, T6, T8, T5a and T5b.
- **What it is:** the owner approves once the evaluator's code hash, its allowed data, its locked runtime and the release policy. A reviewer checks its source and synthetic fixtures. It then runs on its own account or machine: agents submit a run request with the checkpoint hash and its freeze certificate, it scores automatically, and agents get only a receipt. The owner does not run each job. Approving it approves no model run.
- **Release policy:** the full scoreboard is kept private and append-only during a development period and released at its end. Any later lineage that reads it is labelled exposed to the ruler and needs a fresh H panel for independent claims.
- **Recommendation:** approve. Both reviewers agree (`../research/contest-response-second-reviewer.md`, section 2D). The second reviewer's proposed D11 and D12 correspond to D13 and D12 here.
- **Ruling:** Approved, with the release policy as written. Building the evaluator and its separate account is an install, so the owner runs that step once; after that, no counted score needs him. The installed service and adjudicator accept only typed requests for registered packed hashes and approved evaluator and campaign versions; no caller supplies code or a path. Approving the install authorizes no score. The service has no development-readable output except a fixed-schema receipt. Result-dependent dispatch stays restricted, or is logged as exposure and starts a new development lineage. The owner has stop authority and protected trophy access, and does not relay scientific verdicts to development during a sealed selection period. A separate data-steward and H-allocation role is set up, and every boundary is tested before any real protected data is read.

### D14. Which Qwen recipe is transferred first

- **Blocks:** lock F2 and both LFM transfers.
- **Options:** (1) the first preregistered Qwen recipe that qualifies under D3 item 3 (lower one-sided 95% bound of retention at least 70%, with every guardrail); (2) wait for T4 as well.
- **Evidence:** the transfer test has its own floor; requiring T4 would hold transfer on a separate comparison with PrismML's file (`../research/readiness-review-second-reviewer.md`, section 5).
- **Recommendation:** option 1. Both reviewers agree.
- **Ruling:** option 1. Both targets use that same frozen recipe, frozen before either is scored. A later, stronger Qwen recipe gets its own transfer version, reported separately, and never erases the first. If several recipes qualify, "first" is the adjudicator's fixed submission sequence, not completion time. If development is told which recipe qualified, rule 9 of section 3 applies and the disclosure is logged; a disclosed target result never causes an unlabelled second transfer. Both LFM conversion targets' exact parents, effective loaders, format adapters, data and exposure rule and primary conversion recipe are fixed in F2 before any LFM student quality result and before Track A or recipe-selection roles can access any LFM parent or student quality evidence. The only earlier parent-generation exception is a separately approved, isolated Track B benchmark-audit campaign under AUDIT_AUTH_LFM (map step B13). It may produce and retain each pinned parent's ruler generations and any required audit scores under that family's frozen audit protocol. Neither the generations, scores, path explanations, sample-size hints nor result-dependent metadata flow into Track A development or F2 selection. Both first frozen transfer attempts use the same Qwen recipe. The scorer may reuse a pre-F2 parent archive only if model, tokenizer, template, graph, item, random-number, runtime and evaluator hashes exactly match the final transfer denominator; otherwise it makes a new separately versioned parent record without replacing the earlier audit evidence. Prior target-informed method versions are labelled, never called untouched transfer.

### D15. The first anchor of each lineage

- **Blocks:** the guardrails of the first rung on each board.
- **What it is:** each rung is guarded against its predecessor and the lineage anchor. The first anchor must be named before any result, or a convenient weak score could be chosen after the fact.
- **Ruling:** F0 fixes each anchor's generator and comparison scope before any relevant score. Formula board: the unfolded covariance-solved strict floor of the pinned parent (A4.1), with its calibration manifest, exact solver, packing and tie rule fixed; an exactly folded variant studied separately is a declared alternate lineage with its own precommitted anchor, never a substitute chosen by score. Recovery board: the specified released PrismML file as imported and decoded under the frozen reference, with its non-strict aspects recorded. Boole: the precommitted tied projection as its own lineage, with the unprojected Boole result and the projection loss reported separately. The artifact hash is registered when the frozen generator first completes and before any anchor or descendant score is read. On the first rung the predecessor is the anchor; afterwards it is the preregistered incumbent of the same lineage, never a convenient weaker checkpoint. An inapplicable or invalid anchor blocks only that lineage's rungs. The development incumbent, chosen on V, and the sealed scoring predecessor are kept as separate definitions; if the adjudicator's predecessor changes because of a sealed result, that choice is not relayed to development as an optimization signal, or the exposure is labelled. The registered evidence names which predecessor applies before the candidate's score and never moves it to make a rung pass. A comparator outside the strict codec, or an oracle, never earns a strict rung. Absolute thresholds and both guardrails still apply. The choice was the first reviewer's; the second reviewer accepted it and wrote this definition.
