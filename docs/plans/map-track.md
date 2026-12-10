# Track B: map plan

The plan for knowing Qwen3-1.7B completely, then mapping every 1-bit model with the same scripts and measuring what conversion destroyed, then doing the same for the LFM models. Read `shared-rules.md` first: its rules, data separation, hand-offs and owner decisions apply to every step here, and win where the two disagree.

Every step names the research it rests on. Row and source numbers are those of `../../PLAN.md`. The research for this track is batch 15:

- `../research/batch-15-prompt.md`
- `../research/batch-15-findings.md` (first reviewer)
- `../research/batch-15-second-reviewer.md` (second reviewer)
- `../research/batch-15-comparison.md`

Sections in those files are cited as "first, 1D" and "second, 1D".

## 1. The goal and the finish line

The owner's ruling of 8 December 2026 sets the finish line (`../../PLAN.md`, section 1B). The map is finished only when every one of the six levels is complete, with no gap, no unexplained part and no open question. Anything short of that is a stage, not the finish.

### 1A. The six levels

| Level | What it holds | Map waypoint | Steps |
|---|---|---|---|
| 1. Every tensor | Name, shape, type, byte location and hash of every tensor, read from the files | M0 | B1 |
| 2. Every unit | For every unit of every layer, what makes it active, over a large and varied corpus. "Unit" means a part in a chosen basis, with the native neurons kept as the ledger underneath | M2 | B5 |
| 3. Every role | Units serving several roles separated into those roles, catalogued per layer with labels and evidence | M3 | B6, B8 |
| 4. Every connection | Which role feeds which. The connection is derived from the weights wherever the operation allows, attention routing included | M3 | B7 |
| 5. Every behaviour | For every item of the ten benchmarks, the path from input to answer, for every generated token | M4 | B10 |
| 6. Proof of completeness | The share of computation left unexplained, measured in every layer and brought to the numerical floor, with interventions that change one mapped role, predict the effect and confirm it | M5 and closure | B8, B9 |

### 1B. The four checks every level must pass

These come from the owner's ruling. Section 3 makes each one measurable.

1. **Exact ledger.** Every weight and every activation is assigned to a named part, and the parts sum exactly to the model.
2. **Nothing left.** Any part not yet explained is named, measured and kept on the open list. A level closes only when removing what remains changes the model's output by no more than the model's own rounding (KL from logits between the same weights in BF16 and FP32). Nothing is then left that the model itself computes.
3. **Size stated.** The size of the explanation is stated, so raw neurons or a lookup table cannot pass as an explanation.
4. **Tested by intervention.** Every role's label is tested by an intervention whose effect is predicted before it is run.

### 1C. Inputs and waypoints

- **The input set** is stated, and widened until new inputs stop revealing new roles. Behaviour outside it stays on the open list.
- **Waypoints.** The second reviewer's ladder names waypoints, not finish lines: M0 exact byte inventory, M1 exact executable graph, M2 complete activation ledger, M3 causal map, M4 every benchmark item and every generated token explained, M5 every role named and proven. The finish is all of them, with the whole model closed to the floor.
- **Then the other models.** The same scripts map each 1-bit model that Track A produces or scores, and then LFM2-1.2B and LFM3-1.7B.

## 2. Trophies

A trophy is won only when its evidence file exists in the repository and was produced by a script. The odds are the first reviewer's judgments.

The second reviewer put 60% on a weaker event: a "bounded certificate" that allows up to 5% residual per site and a 95% recovery threshold (second, 1D and section 4). That event is not the owner's finish line and is recorded only as a waypoint inside B8.

| Trophy | Won when | Evidence | Odds |
|---|---|---|---|
| MAP-M0, byte inventory | Every tensor of the parent accounted for by name, shape, type, offset and hash. Parameter totals close exactly: 2,031,739,904 with the stored head counted, 1,720,574,976 with one vocabulary matrix (`../research/batch-15-findings-support/b15_counts.py`). No unassigned payload bytes beyond format alignment. Head and embedding compared byte for byte | `results/map/M0/` | 99% |
| MAP-M1, exact rebuild | An independent implementation reproduces the stock runtime's outputs operator by operator, with and without cache, within declared tolerances. The numerical floor is measured | `results/map/M1/` | 95% |
| MAP-FIRST, first numbers | The published dictionaries tested on every site of the exact parent. The three remainders per site and jointly, KL against the floor, top-1 agreement, and graphs on a stratified sample of the project's own items | `results/map/first/` | 90% |
| MAP-GAUGE, damage on released files | The three-view damage audit run on PrismML's 1-bit 1.7B and Boole-1.7B, handed to Track A as X3 | `results/map/damage/released/` | 85% |
| MAP-M2, full ledger | Every activation of every site assigned to a named part or to one named residual per site, the sum exact, on the stated input set | `results/map/M2/` | 90% |
| MAP-L{n}-{site}, a layer closed | One site of one layer passes all four checks: residual removed moves the output by no more than the floor, and every part is labelled and intervention-tested. There are 56 such trophies for the parent: 28 MLP sites and 28 attention sites | `results/map/closure/` | First closed site: 40% |
| MAP-WIRING | Every connection between parts recorded. Weight-exact where the operation is linear or bilinear; input-conditioned where it is not, with the share each conditioned edge's weight-only estimate predicts | `results/map/wiring/` | 70% |
| MAP-M4, every benchmark path | After a recipe is frozen: every item and every generated token of the ten benchmarks traced to validated roles, the residual share at the floor, and at least one predicted intervention per item confirmed | `results/map/M4/` | 15% |
| MAP-CLOSED, the finish | All 56 sites closed at once. The whole model with every residual removed moves the output by no more than the floor. Every role named and proven. The input-widening rule met | `results/map/closed/` | 10% |
| MAP-1BIT-{file}, a converted model mapped | Each packed file from Track A mapped by the same scripts, with the damage audit and the role classification | `results/map/1bit/{hash}/` | 80% per file once M2 holds |
| MAP-LFM2 and MAP-LFM3 | Each LFM parent taken to the same finish by the frozen procedure | `results/map/lfm2/`, `results/map/lfm3/` | Not judged before MAP-CLOSED |

## 3. The measures, defined once

### 3A. The floor

Measured in B3:

1. On D's development split, run the parent with the same weights in FP32 and in BF16 through the same reference implementation.
2. Compute per-token KL from FP32 logits, with the tail as a log-sum-exp.
3. The floor is the pair (mean over tokens, 99th percentile), with a bootstrap interval over documents, not tokens.
4. "Within the floor" means a measured KL whose mean and 99th percentile are both no larger than the floor's upper bounds.

### 3B. The three remainders, per site

From second, 1D, with h native, ĥ reconstructed and μ estimated on a frozen reference set:

- FVU = Σ‖h − ĥ‖² / Σ‖h − μ‖²
- Energy remainder = Σ‖h − ĥ‖² / Σ‖h‖²
- Recovery = (CE_ablate − CE_replace) / (CE_ablate − CE_native)

Reporting rules:

1. Report all three unclipped, with the 50th, 95th and 99th percentiles and the maximum, by stratum of D.
2. Never average layers into one number.
3. Report single-site replacement, joint replacement with no error terms, free-running generation, and interventions in the native graph, each separately.

### 3C. Check 2, nothing left

The residual of a site is its unexplained part, e = h − ĥ.

1. **Remove it.** Replace e by its mean over D's discovery split (mean ablation) and run the whole model. Report zero ablation beside it, but the test uses the mean, because zero ablation also moves the residual's average offset, which is not unexplained computation.
2. **Pass.** The site passes when that run's KL against the parent is within the floor.
3. **Whole model.** The whole model passes when every site's residual is mean-ablated at once and the KL is within the floor.

### 3D. Check 3, size stated

For every site, report:

- the number of parts;
- the mean and 99th-percentile number of parts active per token;
- the bits needed to store the labels;
- the trade curve of residual against number of parts, at every width tried.

These rules stop raw neurons or a lookup table from passing:

1. **Every quantity is measured on held-out splits of D, never on discovery data.** A lookup table built on seen activations cannot reconstruct unseen ones, so it fails check 2 on held-out data.
2. **A part counts as explained only when its label passes check 4.** Polysemantic native neurons fail there.
3. **Equal function, equal accounting.** Splitting a part into two identical halves does not change the function (second, 1D), so role counts are reported under a fixed rule. Two parts whose decoders agree within a set cosine and whose activations agree within a set correlation on held-out data are one role. Both thresholds are fixed in step B5 before any count is read.

### 3E. Check 4, tested by intervention

For each role:

1. **Write the predictions first.**
   - Write down, and hash before running, the predicted effect of each intervention: removal, scaling up and down, and patching from a matched context.
   - Write down the effect on named outputs: logit contrasts, the correct option's probability, a structured output's validity.
2. **Tolerance.**
   - The sign of the effect must be correct.
   - The absolute error must be no larger than 0.1 logit-margin units plus 10% of the teacher's effect size (second, 1D).
   - Each prediction must hold with a one-sided bound.
3. **Controls.** Every test has a control: a random direction of equal norm and frequency, given the same intervention.
4. **Preserve the residual.** Interventions are made as h′ = h + DΔ, so the residual is kept, not deleted (second, 2B).
5. **Failure.** A role whose test fails counts as residual until a better role passes.

### 3F. Widening the input set

1. **What D is.** D is stratified (`shared-rules.md`, section 3). The unit of sampling is a document or a problem, not a token.
2. **The loop.**
   1. Add a fresh batch of n independent documents, from existing and new strata.
   2. Map it with the current parts.
   3. Count roles that are new and pass check 4.
3. **When widening stops.** It stops when a fresh batch of n documents reveals no new role. The bound then stated is that a role firing in a share p of documents or more is missed with probability at most 5%, where p = 1 − 0.05^(1/n) (second, 1F). For n = 1,000 that is p = 0.30%. For n = 10,000 it is p = 0.030%.
4. **Rare roles.** A role rarer than the stated bound stays on the open list as "below the coverage bound", with the bound printed. This is the ruling's "behaviour outside it stays on the open list", made a number.

## 4. What the research already established

1. **Existing dictionaries for Qwen3-1.7B** (first, 1A; second, 1C; `../research/batch-15-comparison.md`, section 3):

   | Name | Trained on | What it covers | Sizes |
   |---|---|---|---|
   | Llama Scope 2 (S230) | The post-trained model | Transcoders and attention dictionaries for all 28 layers | 8x and 32x, k 64, 128 and 256, FP32 |
   | Hanna's transcoders (S235) | Checkpoint not stated | 163,840 features at each MLP input | |
   | Karvonen's SAEs (S236) | | Three depths | 16K and 65K, L0 80 and 160 |
   | Qwen-Scope (S233) | Base model | Residual stream, all 28 layers | 32K, top-k 50 and 100 |
   | BluelightAI's cross-layer transcoder (S237) | Base model | | 20,480 per layer, about 23% of MLP-output variance unexplained |
   | Instruction-model SAE study (S234) | The post-trained model | | Weights not released |

   - Llama Scope 2's commit `ebc8c39` folds the RMSNorm gain into the encoder and moves the hook to the normalized input. Loading at the old hook, or applying the gain twice, manufactures damage.
2. **No published route reaches the floor on any model.**
   - The largest parameter decomposition (67M parameters) keeps 8% to 27% of compute with only its important parts (S240).
   - The best 18-layer cross-layer transcoder agrees on the top token about half the time, with error compounding through depth (S238).
   - SAE error approaches a constant as width grows (S248, S249).
   - SAEs trained with different seeds share 30% of features at 131K width (S241).
3. **One 8x complete replacement is four times the model's block parameters** (5,638,176,768 against 1,409,408,000; first, 1A).
4. **Zero remainder is trivial on its own.** It is reached by raw neurons, by error terms that cancel the gap, or by a lookup table. With a finite dictionary and at most k < d active parts, exact reconstruction covers a set of measure zero (second, 1D). This is why the four checks travel together.
5. **Weight-exact connections exist only for linear and bilinear paths.**
   - Attention routing depends on the input through the softmax: ∂a_i/∂l_j = a_i(δ_ij − a_j).
   - RMSNorm's Jacobian, diag(γ)[I/r − xxᵀ/(d r³)], must be kept whole (second, 1E).
6. **LFM's short convolution is an exact gated polynomial.**
   - Its window is 3 taps in LFM2 (61,440 exact terms) and 7 in LFM3 (186,368 terms). It can be mapped from the weights with zero remainder.
   - Its Jacobian was checked by finite differences (first, 3B; second, 3C; `../research/batch-15-comparison.md`, section 3).
7. **Features largely carry across architectures.**
   - Mamba against Pythia match at 0.74, against 0.76 for two Pythia seeds (S242).
   - Raw Jaccard matching without a null can mislead (S243; second, 3B).
   - Qwen and LFM do not share a tokenizer, so alignment is on character spans.
8. **What compression does to features.**
   - Survival under quantization is graded and predictable from full-precision statistics (S45).
   - Plain weight magnitude matched interpretability signals in the closest published test of interpretability-guided quantization (S246).

## 5. Phases and steps

Each step lists the following:

| Field | Meaning |
|---|---|
| Goal | What the step is for |
| Rests on | The research behind it |
| Inputs | Files and results it needs |
| Work | The outcome required, not commands |
| Outputs | Files it writes |
| Passes when | The acceptance check |
| What the result changes | What each outcome decides |
| Depends on | Steps, hand-offs or owner decisions that must come first |

Steps run in the order given unless marked independent.

### Phase 1. The parent, exactly

#### B1. Byte inventory, M0 (hand-off X0)

- **Goal:** level 1 of the map, and the parent every step of both tracks uses.
- **Rests on:** row C9; first, 1E (L0); second, 1F (M0); the readers in `../research/batch-13-second-reviewer-support/read_header.py` and `../research/batch-14-second-reviewer-support/model_bytes_audit.py`.
- **Inputs:** the parent's files at a pinned revision, downloaded on the owner's machine.
- **Work:**
  1. Read every safetensors header.
  2. Record every tensor's name, shape, type, offset and SHA-256.
  3. Check that the payload bytes are fully accounted for.
  4. Compare `lm_head.weight` with `model.embed_tokens.weight` byte for byte.
  5. Record which matrix each loader version uses.
  6. Hash the tokenizer, chat template and generation configuration.
  7. Write the parent manifest.
- **Outputs:** `results/map/M0/parent-manifest.json`, the hand-off X0.
- **Passes when:** totals close exactly, no byte is unassigned beyond alignment, and the head question has one recorded answer.
- **What the result changes:** if the head differs from the embedding, the map records two matrices for the two roles, and Track A defines its teacher by the named loader.
- **Depends on:** the owner's machine (D1).

#### B2. The map corpus D

- **Goal:** the stated input set, in splits that keep discovery, label validation, causal validation and confirmation apart.
- **Rests on:** second, 1F; row C154's split rule; `shared-rules.md`, section 3.
- **Work:**
  1. Build strata, each from documented sources with licences recorded:
     - general text;
     - code;
     - mathematics;
     - symbolic logic;
     - tables and structured output;
     - multilingual text;
     - tool schemas and call sequences;
     - long context;
     - instructions;
     - ambiguous prompts;
     - negations;
     - rare entities;
     - unusual formatting;
     - multi-turn chat in the parent's template with thinking off.
  2. Screen every document against the ten benchmarks' items and their restatements.
  3. Write the split manifests by one function from the real tokenizer and sequence length: discovery, label validation, causal validation, development, and a hashed confirmation split.
  4. Start with a pilot of 128 sequences per stratum, up to 512 tokens, per split (second, 1G). Enlarge from observed prevalence by the rule of section 3F.
- **Outputs:** D's manifests and hashes.
- **Passes when:** the screen runs clean, the split check finds no shared interval or near copy, and the manifests are hashed.
- **Depends on:** B1, for the tokenizer.

#### B3. Exact rebuild and the floor, M1 (hand-off X1)

- **Goal:** an implementation the map can open at every operation, proven equal to the stock runtime, and the floor every later check uses.
- **Rests on:** second, 1F (M1) and 1E (the exact operators); first, 1E (L1).
- **Work:**
  1. Implement the forward pass so that every operation is visible, with an operation ID: embedding lookup, RMSNorm with its denominator, query and key normalization, rotary positions, grouped-query attention with the actual query-to-key-value head mapping, softmax with mask, output projection, SwiGLU with both branches, residual adds, final norm, and the head.
  2. Test operator by operator against the stock runtime, with and without cache, prefill against incremental decode, across sequence lengths and padding.
  3. Measure the floor of section 3A on D's development split.
- **Outputs:** the implementation under `scripts/map/graph/`, its parity tests, `results/map/M1/`, the hand-off X1.
- **Passes when:** every operator and the final logits match within declared tolerances in every mode, and the floor is measured with its interval.
- **What the result changes:** the floor is the "nothing left" line for every later check in both tracks.
- **Depends on:** B1, B2.

### Phase 2. First numbers

#### B4. The first measurement (C163), with the damage audit on released files

- **Goal:** how far existing tools get on the exact parent, and the first damage measurement on real 1-bit files.
- **Rests on:**
  - row C163;
  - first, 1G;
  - second, 1G, 2B and 2D;
  - `../research/batch-15-comparison.md`, section 3.
- **Inputs:** the dictionaries of section 4, item 1, each pinned by revision and hash; B3's implementation; D; PrismML's 1-bit 1.7B and Boole-1.7B as Track A loaded them (X2).
- **Work:**
  1. **Compatibility.** For each dictionary, record the checkpoint it was trained on, its hook, and its gain convention. Load Llama Scope 2 at the normalized hooks with the gain folded once. Base-model dictionaries are candidates, never assumed to fit the post-trained model.
  2. **Per site.** For every MLP site and attention site, under every dictionary that covers it, report the three remainders of section 3B. Compare against native coordinates, a PCA basis of matched rank, and a sparse native-neuron baseline.
  3. **Jointly.** Replace every site at once with no error terms. Report KL against the parent and top-1 agreement, both against the floor, on same-prefix and free-running text. Repeat with error terms frozen at their mean.
  4. **Graphs.** Build attribution graphs for a stratified 100 of D's validation items, never the ruler's. Record completeness and replacement scores.
  5. **Sweeps.** Increase width and L0 separately, not together. Plot residual, joint fidelity, causal prediction error and unresolved share for each.
  6. **Damage on released files.** Run on PrismML's and Boole's files, in the same pass as Track A's S4, the three-view damage audit of step B11. Use the frozen parent dictionary only here, since the other two views need dictionaries trained on the student. Add a parent-only round-to-nearest file and a parent-against-parent null.
- **Outputs:** `results/map/first/`; `results/map/damage/released/`; the first X3.
- **Passes when:** every site has numbers under every dictionary that covers it, the joint run is reported against the floor, and the null comes out at zero damage within its interval.
- **What the result changes:**
  - It chooses the starting basis for each site. The basis is chosen by causal validation and coverage, never by atom count.
  - It turns the open list into numbers.
  - It gives Track A its first damage gauge.
- **Depends on:** B3; X2 for the released files.

### Phase 3. Every unit, every role, every connection

#### B5. The complete activation ledger, M2

- **Goal:** level 2. Every activation of every site is assigned to a named part or to the one named residual of its site, and the sum is exact.
- **Rests on:** second, 1D (the ledger) and 1F; first, 1D.
- **Work:**
  1. Fix the basis per site from B4.
  2. Where the residual plateaus, add bases in this order, each measured before the next:
     1. a wider dictionary;
     2. a dictionary trained on the post-trained parent with D's discovery split;
     3. a parameter decomposition of the same layer (code at S240);
     4. a native factor graph of the operator.
  3. Train every dictionary twice with different seeds. Match roles across seeds by the Hungarian method. A role counts only when it appears in both seeds or is merged with one that does. Split and merge history is kept under lineage IDs.
  4. Fix the role-equality thresholds of section 3D before any count is read.
  5. Write one unit record per part. A record holds:
     - canonical ID;
     - type (neuron, feature, head, gate, interaction);
     - original tensor and slice references;
     - hook and basis;
     - activation formula;
     - prevalence;
     - activation quantiles;
     - top, random and hard-negative contexts;
     - unresolved remainder (second, 1F).
- **Outputs:** `results/map/M2/`, the unit records, the per-site residual ledger.
- **Passes when:** the sum is exact at every site on every held-out split, every dictionary index is represented (dead and unseen ones included), and no label exists yet that was not tested.
- **Depends on:** B4.

#### B6. Labels

- **Goal:** level 3. Every part has a stated hypothesis of its role, scored on data it was not written from.
- **Rests on:** second, 1F; the rule against paid APIs (`shared-rules.md`, section 2A).
- **Work:**
  1. **Draft.** For each part, draft a role hypothesis from discovery contexts with a local model. No paid API is used.
  2. **Split polysemantic parts.** Identify distinct contexts, fit competing partitions on discovery data, and validate separability on held-out contexts.
  3. **Score on held-out splits.** Score every hypothesis on the label-validation split by detection and fuzzing, with precision, recall and calibration.
  4. **Blind human review.** Have blind human or deterministic checks review a stratified sample. Annotators do not see which model a part came from.
  5. **Keep what fails.** A part whose label fails stays in the ledger as "unlabelled" and counts as residual for check 2. Failed labels are kept with their failure cases.
- **Outputs:** labels inside the unit records; `results/map/labels/`.
- **Passes when:** every part has either a label that passed or an "unlabelled" mark, and the pass rate is reported per layer and site.
- **Depends on:** B5.

#### B7. Wiring

- **Goal:** level 4. Which role feeds which, from the weights wherever the operation allows.
- **Rests on:** second, 1E; first, 1E (L4 and L5).
- **Work:**
  1. **Weight-exact paths.** Compute every linear path from the weights: residual writes to reads (decoder times encoder), attention output-value paths, and the head. These hold for any input.
  2. **Input-conditioned paths.** Represent as functions on edges, not fixed numbers: query-key routing with its softmax, the SwiGLU product of its two branches, normalization denominators, and thresholds.
  3. **Report the share each weight-only estimate predicts.** For every conditioned edge, report the share of its measured effect on D that its weight-only estimate predicts.
  4. **Interactions.** Store bilinear and higher interactions as hyperedges, so that a product of two parts is not assigned to either alone.
- **Outputs:** `results/map/wiring/`, a factor graph with its edge functions and their measured coverage.
- **Passes when:** every part's incoming and outgoing edges are recorded. Exact edges are flagged exact, and conditioned edges carry their measured share.
- **Depends on:** B5. It runs alongside B6.

### Phase 4. Proof

#### B8. Causal tests and closing each site

- **Goal:** level 6, one site at a time.
- **Rests on:** sections 3C to 3F; second, 1D, 1F and 2B.
- **Work:**
  1. **Test every labelled role.** Use the procedure of section 3E, with necessity and sufficiency tested separately. Run joint ablations for parts that may be redundant backups of each other.
  2. **Track each site.** For each site, track the shares of its computation that are explained, unlabelled, failed and below the coverage bound. Also track its residual against the floor.
  3. **Close a site when it passes all four checks.** Each closed site is a trophy (MAP-L{n}-{site}).
  4. **Diagnose open sites.** For a site that does not close, name the cause from the list in second, 1G: wrong hook, poor coverage, MLP approximation, query-key routing, multiplicative effects, error injection, behavioural drift, or too small a corpus. Then return it to B5 with that cause attached.
  5. **Record the bounded certificate as a waypoint.** Record when the whole model first meets the second reviewer's bounded thresholds (5% residual per site, 95% recovery). It is never presented as the finish.
- **Outputs:** `results/map/closure/`, the open list per site.
- **Depends on:** B6, B7.

#### B9. Closing the whole model

- **Goal:** the finish line.
- **Work:**
  1. With every site closed, mean-ablate every residual at once and run the whole model on D's confirmation split. The confirmation split is read here for the first time.
  2. Apply the widening rule of section 3F until it is met.
- **Outputs:** `results/map/closed/`.
- **Passes when:**
  - the KL is within the floor;
  - every role is named and has passed check 4;
  - the widening rule is met.
- **Depends on:** B8 for all 56 sites.

### Phase 5. Behaviour, converted models and the LFM family

#### B10. Every benchmark path, M4

- **Goal:** level 5.
- **Rests on:** second, 1D (item 5) and section 5 (item 8); `shared-rules.md`, section 3, rule 3.
- **When:**
  - Only after Track A has frozen a recipe and scored it (hand-off X5). Mapping these items is evaluation, and nothing learned here changes a frozen recipe.
  - Any change it leads to opens a new development cycle, confirmed on data its development has not seen.
- **Work:**
  1. For every item of the ten benchmarks, and for every generated token of its answer, build the attribution graph through the map's parts, residuals explicit.
  2. Report the residual share per token.
  3. Confirm at least one predicted intervention per item.
  4. Do this for the parent, and for each frozen 1-bit model, item by item side by side.
- **Outputs:** `results/map/M4/`.
- **Passes when:** every item and every token has its trace, the residual share is within the floor, and the item's intervention is confirmed. An item that fails stays on the open list.
- **Depends on:** X5, B9 for the finish (traces may start once B8 has closed the sites they pass through).

#### B11. Mapping each 1-bit model: the damage gauge (hand-off X3)

- **Goal:** level 6 for converted models. What conversion destroyed, measured without mistaking a moved feature for a lost one.
- **Rests on:**
  - second, 2B (the three views and the six-state classification);
  - first, 2D (importance weighting);
  - S45 and S246;
  - row C164.
- **Work:** for each packed file from X2, run the same scripts as for the parent. Then:
  1. **Three views.**
     - A. The frozen parent dictionary is applied to the student at the same hooks and tokens.
     - B. A student dictionary is trained on the student's own activations with the same rules.
     - C. A shared crosscoder is trained with balanced loss. It is evaluated with each model's own input alone, so the parent cannot cover a student failure.
  2. **Classify every parent role** into one of six states:
     - preserved;
     - re-encoded but preserved (split or merged);
     - attenuated or shifted;
     - lost (the teacher's role is validated, the student's effect is absent, and restoring it supports the attribution);
     - compensated by another mechanism;
     - unresolved.
  3. **Weight by importance.** Weight each role by its logit influence on D's validation items.
  4. **Report:**
     - role-count, prevalence-weighted and effect-weighted fractions, each over the fixed teacher inventory;
     - lost / total as a lower bound, and (lost + unresolved) / total as an upper bound;
     - every figure against the seed baseline and the parent-against-parent null.
- **Outputs:** `results/map/1bit/{hash}/`, handed to Track A as X3.
- **Passes when:** the null shows no damage within its interval, and every role of the parent's inventory has a state.
- **Depends on:** B4 for the first version. Its full form needs B5 and B6 on the parent.

#### B12. Map weights for the map-guided race (hand-off X4)

- **Work:**
  1. Freeze the dictionaries, the effect weights and the intervention targets for the layers Track A's race uses (`conversion-track.md`, A4.6), from roles that passed check 4.
  2. Supply matched random directions of equal number, norm and frequency for arm D.
- **Depends on:** B8 for those layers.

#### B13. The LFM family

- **Rests on:**
  - first, 3B to 3D;
  - second, 3C to 3E;
  - `../research/batch-15-comparison.md`, section 3, items 6 and 7;
  - `../../PLAN.md`, rows C142 and C161.
- **Work:**
  1. **Freeze the procedure** before either LFM model's quality is evaluated:
     - the role ontology;
     - the hook semantics;
     - the dictionary width rules from native dimensions;
     - the sparsity and stopping rules;
     - the corpus rules;
     - the alignment protocol;
     - the causal thresholds;
     - what to do with a poorly reconstructed target dictionary.
     What carries across is the procedure, not Qwen's coordinates.
  2. **Pin each LFM parent** and run B1 to B3 on it.
  3. **Short convolution, exactly from the weights.**
     - y_t = W_O[C_t ⊙ Σ_r k_r ⊙ B_{t−r} ⊙ X_{t−r}], with 3 taps in LFM2 and 7 in LFM3.
     - The tap order is checked against the library's cross-correlation storage before any role is assigned to a tap.
     - The Jacobian is checked by finite differences on real weights.
     - The B, C and X branches are kept as separate variables.
     - The rolling cache is a node of the graph, checked at chunk and document boundaries.
  4. **Attention and MLP dictionaries.** Train them from the LFM parent's own activations, since none is published. Add LFM3's sigmoid head gate as an input-dependent multiplier, and its normalization after every sublayer.
  5. **Align with Qwen** on raw text character spans, never token IDs. Report algorithm transfer, role correspondence, effect equivalence and retention transfer separately. A role absent in the LFM parent is not imposed from Qwen.
  6. **Take each LFM parent to the finish** of section 1, then map Track A's LFM files by B11.
- **Outputs:** `results/map/lfm2/`, `results/map/lfm3/`.

## 6. Stop rules

1. **Failed check.** A step stops and reports when its acceptance check fails, an input does not match its manifest, or a result contradicts section 4.
2. **Unconfirmed dictionary.** No dictionary is used whose checkpoint, hook and gain convention are not confirmed.
3. **No hidden error terms.** No number is reported with error terms silently restored. Every result states whether residuals were removed, frozen or kept.
4. **Benchmark separation.** No ruler item is read before X5. No reserve item is ever read.
5. **No count from one seed.** A count of roles from one seed alone is not reported as a count.

## 7. What this agent never does

1. **Benchmark items.** It never trains, labels or chooses anything on a benchmark item or its restatement.
2. **Claims of completeness.** It never presents a bounded certificate, a reconstruction score or a visualization as the finish.
3. **Error terms.** It never counts an error term as a labelled role.
4. **Track A's files.** It never edits Track A's files or recipes.
5. **Paid tools, public actions, credentials.** It never uses a paid API or a hosted service that sends the model's text out, and never pushes, publishes or touches credentials (`shared-rules.md`, section 2).

## 8. Open items this plan carries, and where each closes

| Item | Closes in |
|---|---|
| Head against embedding bytes (C9) | B1 |
| The first measurement (C163) | B4 |
| The full map (C161), levels 1 to 6 | B1 to B10 |
| Damage audit for the map-guided race (C164) | B11, B12 |
| Idea I44, the sign-level loss map | After B4, on the released files: for one layer, the signs a part's footprint names against an equal number of random signs |
| LFM maps | B13 |
