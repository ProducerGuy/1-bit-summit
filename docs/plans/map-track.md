# Track B: map plan

Every external model, dictionary, dataset and code base this plan uses is listed in `inventory.md`. The plan for knowing Qwen3-1.7B completely, then mapping every 1-bit model with the same scripts and measuring what conversion destroyed, then doing the same for the LFM models. Read `shared-rules.md` first: its rules, data separation, hand-offs and owner decisions apply to every step here, and win where the two disagree.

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
2. **Nothing left.** Any part not yet explained is named, measured and kept on the open list. A level closes only when removing what remains changes the model's output by no more than the model's own rounding (KL from logits between the same weights in BF16 and FP32). Output equivalence is one necessary check within the declared domain; every unexplained contribution stays accounted for and open until all four checks establish its explanation or an explicitly proved scoped null role. No finite output test alone proves global semantic completeness.
3. **Size stated.** The size of the explanation is stated, so raw neurons or a lookup table cannot pass as an explanation.
4. **Tested by intervention.** Every role's label is tested by an intervention whose effect is predicted before it is run.

### 1C. Inputs and waypoints

- **The input set** is stated, and widened until new inputs stop revealing new roles. Behaviour outside it stays on the open list.
- **Waypoints.** The second reviewer's ladder names waypoints, not finish lines: M0 exact byte inventory, M1 exact executable graph, M2 complete activation ledger, M3 causal map, M4 every benchmark item and every generated token explained, M5 every role named and proven. The finish is all of them, with the whole model closed to the floor.
- **Other models, independently at readiness.** The same versioned methods map each verified 1-bit file that Track A produces or scores, and LFM2-1.2B and LFM3-1.7B under their own frozen adapter and data contracts. Their native work need not wait for Qwen map closure.

## 2. Trophies

A trophy is won only when its evidence exists, was produced by a script, and its predicate has been checked against it. Protected evidence (per-item benchmark paths, sealed generations) stays in restricted storage with a safe content-addressed receipt in the repository (`shared-rules.md`, section 3, rule 12). Each odds cell gives the first reviewer's figure, then the second reviewer's, after the plan review (`../research/plan-review-comparison.md`, section 6) unless the cell names another source.

The second reviewer put 60% on a weaker event: a "bounded certificate" that allows up to 5% residual per site and a 95% recovery threshold (second, 1D and section 4). That event is not the owner's finish line and is recorded only as a waypoint inside B8.

| Trophy | Won when | Evidence | Odds |
|---|---|---|---|
| MAP-M0, byte inventory | Every tensor of the parent accounted for by name, shape, type, offset and hash. Parameter totals read from the headers and compared with the expected 2,031,739,904 with the stored head counted and 1,720,574,976 with one vocabulary matrix (`../research/batch-15-findings-support/b15_counts.py`); a difference is reported and investigated, never forced. No unassigned payload bytes beyond format alignment. Head and embedding compared byte for byte; the serialized inventory and the effective teacher graph are stored separately | `results/map/M0/` | 99% and 98% |
| MAP-M1, exact rebuild | An independent implementation reproduces the stock runtime's outputs operator by operator, with and without cache, within declared tolerances. The numerical floor is measured | `results/map/M1/` | 92% and 82% |
| MAP-FIRST, first numbers | The published dictionaries tested on every site of the exact parent. A site with no compatible published dictionary gets one trained on the parent, and published and new coverage are reported separately (decision D10). The three remainders per site and jointly, KL against the floor, top-1 agreement, and graphs on a stratified sample of the project's own items | `results/map/first/` | 85% and 56% |
| MAP-GAUGE, damage on released files | The full three-view damage audit, with null and positive controls, run on PrismML's 1-bit 1.7B and Boole-1.7B, handed to Track A as X3b: two separately passed audit instances for the frozen PrismML and Boole comparator hashes, with registered coverage. An unrelated file, one role, one instance or the first view alone (X3a) does not win it | `results/map/damage/released/` | 80% and 74% |
| MAP-M2, full ledger | Every activation of every site assigned to a named part or to one named residual per site, the sum exact, on the stated input set. It can be earned on native terms alone, before any dictionary is accepted (step B5) | `results/map/M2/` | 85% and 90% (M2 needs M1; the second reviewer's 90% mixes conditional estimates, `../research/revised-plan-review-second-reviewer.md`, line 292) |
| MAP-L{n}-{site}, a layer closed | One site of one layer passes all four checks of section 3 on a fresh confirmation panel: exact ledger, residual removed by zero removal moves the output by no more than the floor, size stated, every part labelled and intervention-tested. There are 56 such trophies for the parent: 28 MLP sites (L0 to L27) and 28 attention sites | `results/map/closure/` | First closed site: 35%. Each site: second reviewer 24% (MLP) and 14% (attention) |
| MAP-WIRING | Native graph wiring is a structural waypoint. Semantic wiring binds validated role IDs, exact linear or bilinear terms or explicitly conditioned nonlinear routes, and the unresolved coverage; provisional labels never count. Weight-exact where the operation is linear or bilinear; input-conditioned where it is not, with the share each conditioned edge's weight-only estimate predicts. A partial measured graph remains a waypoint; MAP-WIRING needs complete validated wiring coverage, and neither it nor whole-map completion counts an unresolved edge as proven | `results/map/wiring/` | 60% and 48% |
| MAP-M4, every benchmark path | Parent paths after the parent's own pinned scorer archive and audit lock; a candidate's paths after its own recipe or file freeze and X5. The parent's M4 is awardable on its own. Every item and every generated token of the ten benchmarks traced to validated roles, the joint residual removed on the same prefixes within the floor, and one preregistered material predicted intervention per item confirmed. A deterministic replay verifies the exact item prediction; a population claim about an intervention needs independent contexts and controls under D12 | `results/map/M4/` | 10% and 3% |
| MAP-CLOSED, the finish | All six levels, on one map version: MAP-M0, M1, M2, MAP-WIRING, all 56 compatible site closures, the joint B9 evidence with every other operation's residual, and MAP-M4; the whole model with every residual removed moves the output by no more than the floor (B9); every benchmark path of the parent traced (B10); every role named and proven; the input-widening rule met. Under this literal finish any unresolved or below-detection role inside the declared domain leaves MAP-CLOSED open, unless an exact proof resolves it; behaviour outside the declared domain is named as outside the claim. The exact ledger, scoped numerical equivalence, causal-role coverage and a bounded discovery certificate are reported as separate results, and none of them, nor the absence of a detected material residual, is taken for the complete map. Redefining the finish as a bounded-domain detectable-role certificate would be a differently named trophy needing both reviewers and the owner | `results/map/closed/` | 6% and 1% |
| MAP-1BIT-{file}, a converted model mapped | Each packed file from Track A mapped by the same scripts, with the full damage audit (X3b) and the role classification (decision D11). The file's full-map status against all six levels is a separate, later predicate per file (MAP-CHILD-{file}: its own M0, M1, native ledger, roles, sites, wiring, joint closure and paths), and a damage audit is never presented as a completed map | `results/map/1bit/{hash}/` | 75% and 60% per eligible delivered file (`../research/plan-review-second-reviewer.md`, line 581) |
| MAP-LFM2 and MAP-LFM3 | Each LFM parent taken to the same finish by the frozen procedure | `results/map/lfm2/`, `results/map/lfm3/` | Not judged by the first reviewer; second reviewer 0.8% and 0.4% (`../research/plan-review-second-reviewer.md`, lines 582 and 583) |

## 3. The measures, defined once

### 3A. The floor

Measured in B3:

1. On D's development split, run the parent with the same weights in FP32 and in BF16 through the same reference implementation.
2. Compute per-token KL from FP32 logits, with the tail as a log-sum-exp.
3. The floor is the pair (mean over tokens, 99th percentile), with a bootstrap interval over documents, not tokens.
4. This section defines the control distribution and its summaries. The only passing rule for "within the floor" is the paired-excess test of section 3C under decision D12, with its reference precision, KL direction, units and per-stratum tolerances stated.

### 3B. The three remainders, per site

From second, 1D, with h native, ĥ reconstructed and μ estimated on a frozen reference set:

- FVU = Σ‖h − ĥ‖² / Σ‖h − μ‖²
- Energy remainder = Σ‖h − ĥ‖² / Σ‖h‖²
- Recovery = (CE_ablate − CE_replace) / (CE_ablate − CE_native)

Reporting rules:

1. Report all three unclipped, with the 50th, 95th and 99th percentiles and the maximum, by stratum of D.
2. Never average layers into one number.
3. Report single-site replacement, joint replacement with no error terms, free-running generation, and interventions in the native graph, each separately.
4. Report each ratio's absolute numerator and denominator, sample unit and coverage. A zero or near-zero denominator is flagged, never divided through. Ratios above one and negative recovery are kept. FVU (about the held-out mean) and the energy remainder (uncentered) are different quantities.
5. Where the gap between ablation and native is indistinguishable from the numerical floor, normalized recovery is undefined; absolute equivalence is reported instead.

### 3C. Check 2, nothing left

The residual of a site is its unexplained part, e = h − ĥ.

Unlabelled and failed parts count in e, not only reconstruction error.

1. **Remove it twice.** Run the whole model with e replaced by zero, and again with e replaced by its mean over D's discovery split. Both are reported, and neither is chosen after seeing outcomes.
2. **A constant is explained only when named.** A site may keep a constant offset c only if c is recorded as a structural term with its own evidence (the operation that produces it). An unnamed offset is residual, so the test is zero removal.
3. **Pass.** On the same prefixes, documents and strata, compute the excess KL of the zero-removal run over the rounding control. The site passes when the one-sided 95% upper bound of the mean excess, and of its tail, is at most the absolute tolerance fixed in decision D12 for every required metric and stratum, free-running behaviour included, on a confirmation panel never used to choose the map, and the top token and named behaviours hold. Comparing a point estimate with the floor's upper bound is not enough: it ignores the candidate's own uncertainty (`../research/revised-plan-review-second-reviewer.md`, section 5B).
4. **Whole model.** Every site's residual is removed at once. Single sites passing does not imply this: two backup paths can each be removable alone and not together.
5. **What a pass means.** A residual that is large but leaves the output unchanged on D is reported with its energy as output-null on the stated domain, not as zero computation, and is never counted as explained unless its null role has independent evidence. A site can pass output-null while unexplained computation remains (redundancy, an inactive downstream reader), so closure needs the exact ledger, held-out magnitude, role checks and the joint residual test, never output KL alone. Closure is scoped to the admitted input domain and declared equivalences; a finite panel never implies an input-universal proof.
6. **Every site reports one inventory** with disjoint states: validated semantic role, validated structural term, provisional, unexplained, output-null on the declared domain, and below detection coverage. A proven structural function (a normalization denominator, a cache update) explains its operation without a natural-language label; structural and semantic evidence are kept apart.

### 3D. Check 3, size stated

For every site, report:

- the number of parts;
- the mean and 99th-percentile number of parts active per token;
- the bits needed to store the labels;
- the trade curve of residual against number of parts, at every width tried;
- the full description length: encoder, decoder and graph parameters, data-dependent indexes, labels and code, against the native graph.

These rules stop raw neurons or a lookup table from passing:

1. **Every quantity is measured on held-out splits of D, never on discovery data.** A lookup table built on seen activations cannot reconstruct unseen ones, so it fails check 2 on held-out data.
2. **A part counts as explained only when its label passes check 4.** Polysemantic native neurons fail there.
3. **Equal function, equal accounting.** Splitting a part into two identical halves does not change the function (second, 1D), so role counts are reported under a fixed rule. Two parts are counted as one role only when, beyond decoders agreeing within a set cosine (after a fixed decoder normalization and sign convention) and scale-invariant activations agreeing within a set correlation on held-out data, a role intervention and hard-negative test show causal equivalence. Similarity alone shows neither deduplication nor generalization: complete-link clustering bounds a cluster's diameter, not causal equivalence. Thresholds are fixed in step B5 before any count is read, the original parts are kept with their equivalence class and split and merge lineage, and an untested role is never deleted for count convenience. Description length counts any lookup, index or external label model the role depends on.
4. **Compactness** follows the policy the owner approves in D12, fixed before any measurement as a named scoped lock with its allowed measure, not recording size alone.
5. **Exact structure is not semantics.** Native ledgers and groupings of atomic heads or neurons are exact decompositions only at the declared interfaces and floating-point error law; they are not unique semantic parts. Any decomposition can be made numerically exact with a residual, which closes no site. A known linear map does not make a role input-independent: attention, multiplicative gates, normalization and convolution histories are conditional on state. An algebraic operator proof, a finite-domain intervention validation and an extrapolation claim are separate fields.
6. **A label must say more than its index.** A native unit qualifies only with a testable role description and a compact formula, not a memorized output table.

### 3E. Check 4, tested by intervention

For each role:

1. **Write the predictions first.**
   - Write down, and hash before running, the predicted effect of each intervention: removal, scaling up and down, and patching from a matched context.
   - Write down the effect on named outputs: logit contrasts, the correct option's probability, a structured output's validity.
   - Predictions come from the role's stated model, never from an earlier run of the same intervention.
2. **Tolerance, per unit.**
   - For a logit contrast: the sign is correct for any effect meaningfully above zero, and both one-sided bounds of the error lie within 0.1 logit plus 10% of the teacher's effect size (second, 1D).
   - For probabilities and for structured validity: margins of their own, fixed in B8's specification before any test.
   - A predicted near-zero effect needs an equivalence bound, not a sign.
   - A tolerance expressed as a fraction of the parent's effect uses an independent pilot or a joint paired estimate, never a tolerance chosen after seeing that label's result. Dose response and hard negatives refer to a separately frozen material effect, with uncertainty. A role whose measured effect is below the smallest effect of interest gets no material role claim, and this is documented.
   - Necessity, sufficiency, scaling, patching, redundancy and joint effects are separate tests.
   - Each test freezes its prediction, context, intervention strength, target contrast and rule before running, on an independent intervention panel, with its claim family, power and reuse policy stated. A failed or underpowered role stays unresolved.
3. **Controls.** Random directions matched on norm, frequency, layer and sensitivity; inactive roles; parent-against-parent. Label detection (precision and recall on hard negatives) and causal success are reported separately.
4. **Preserve the residual.** Interventions are made as h′ = h + DΔ, so the residual is kept, not deleted (second, 2B).
5. **Failure.** A role whose test fails counts as residual until a better role passes.

### 3F. Widening the input set

1. **What D is.** D is stratified (`shared-rules.md`, section 3). The unit of sampling is a document or a problem, not a token.
2. **The loop.**
   1. Add a fresh batch of n independent documents, from existing and new strata.
   2. Map it with the current parts.
   3. Count roles that are new and pass check 4.
3. **When widening stops.** It stops when a fresh batch of n documents reveals no new role. For a role in a share p of documents, detected with probability q when present, the chance of missing it is (1 − pq)^n. To bound the chance of missing any of m roles at 5%, n ≥ ln(0.05/m) / ln(1 − pq). At p = 0.3%: 998 documents with q = 1; 1,996 with q = 0.5; 8,132 with q = 0.5 and m = 10,000 (`../research/plan-review-second-reviewer-support/checks.txt`). q is measured on planted roles as a conservative lower bound. Discovery widening and confirmation widening are separate runs. Before confirmation, the discovery state, domain and strata, p, q_L, m (or an explicit assumption) and the error budget are frozen (owner decision D12). Fresh documents are drawn from the locked distribution and run through the frozen detector without changing the map. A new role opens a new version, and that panel no longer counts as independent confirmation for it. Repeated zero-new-role looks spend from the error budget. A pass bounds only roles that meet those assumptions; rarer roles and inputs outside the domain stay open.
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
2. **None of the surveyed methods establishes our six-level floor claim on any model** (`../research/batch-15-comparison.md`; retained compute, top-token agreement, FVU and role completeness are distinct measures, and none is inferred from another).
   - The largest parameter decomposition (67M parameters) keeps 8% to 27% of compute with only its important parts (S240).
   - The best 18-layer cross-layer transcoder agrees on the top token about half the time, with error compounding through depth (S238).
   - SAE error approaches a constant as width grows (S248, S249).
   - SAEs trained with different seeds share 30% of features at 131K width (S241).
3. **One 8x complete replacement is four times the model's block parameters** (5,638,176,768 against 1,409,408,000; first, 1A).
4. **Zero remainder is trivial on its own.** It is reached by raw neurons, by error terms that cancel the gap, or by a lookup table. With a finite dictionary, a fixed linear decoder and at most k < d active parts, exact reconstruction covers a set of measure zero in the d-dimensional real space (second, 1D). This holds under those assumptions only: a model's actual activations need not have full dimension or a continuous density, so it does not rule out exact native reconstruction or exact roles on a discrete bounded domain. This is why the four checks travel together.
5. **Weight-exact connections exist only for linear and bilinear paths.**
   - Attention routing depends on the input through the softmax: ∂a_i/∂l_j = a_i(δ_ij − a_j).
   - RMSNorm's Jacobian, diag(γ)[I/r − xxᵀ/(d r³)], must be kept whole (second, 1E).
6. **LFM's short convolution, idealized, decomposes exactly.**
   - The idealized linear tap accumulation with multiplicative branches has a native algebraic decomposition into channel and tap contributions: 3 taps in LFM2 and 7 in LFM3, with 61,440 and 186,368 kernel coefficients. These are kernel coefficients, not proven independent semantic roles. Actual block parity, operating precision, gates, norms, cache and the completeness of roles are tested separately (B13, item 4).
   - Its Jacobian was checked by finite differences (second, 3C; `../research/batch-15-comparison.md`, sections 1 and 5; its section 6 records that the first reviewer did not derive it).
7. **Correspondence across architectures is a hypothesis to test.**
   - In one representation-alignment experiment, Mamba against Pythia scored 0.74, against 0.76 for two Pythia seeds (S242). It suggests testing correspondence; it does not establish independent universal roles or causal transfer to LFM.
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

Phase and step numbers organize the document. Execution is governed only by the registered dependencies in `workflow.json` and the instance's approvals and exact evidence (`shared-rules.md`, section 7, item 1). Steps may run earlier or concurrently wherever those conditions hold. A contradiction between the graph and this text is reported and resolved before an affected step is dispatched.

### Phase 1. The parent, exactly

#### B1. Byte inventory, M0 (hand-off X0)

- **Goal:** level 1 of the map, and the parent every step of both tracks uses.
- **Rests on:** row C9; first, 1E (L0); second, 1F (M0); the readers in `../research/batch-13-second-reviewer-support/read_header.py` and `../research/batch-14-second-reviewer-support/model_bytes_audit.py`.
- **Inputs:** the parent's files at a pinned revision, downloaded on the owner's machine (`inventory.md`, section 2).
- **Work:**
  1. **Pin the parent.** Use the revision, file list and expected hashes of the owner's staged snapshot (`inventory.md`, section 2). If it differs from the research's revision, record the difference and get both reviewers' approval before treating it as the parent.
  2. **Read every safetensors header.** For each file: read the 8-byte little-endian unsigned header length; enforce file bounds; parse the JSON rejecting duplicate keys at all object levels; reject malformed or non-string metadata, unregistered dtype, booleans and non-integer dimensions or offsets; require dtype-by-shape exact byte length, legal payload-relative offset intervals, no gaps, overlaps, truncation or unexplained trailing payload; keep metadata separately. Test the static strict parser on synthetic fixtures (scripts/tools/strict_safetensors_header.py); this parser is a file-format check, not the production runtime gate. Check that the shard index maps every tensor exactly once to its actual file, with no orphan or duplicate.
  3. **Record and hash.** Every tensor's name, shape, type, offset and SHA-256, hashing the raw tensor bytes in file order at their exact offsets, never reserialized arrays. Keep logical parameter count, stored elements, byte totals and the effective graph apart. The expected totals (2,031,739,904 with the stored head; 1,720,574,976 with one vocabulary matrix) are hypotheses checked against header sums, never forced.
  4. **Head against embedding.** Distinguish an absent alias, equal raw bytes, differing bytes, and differing dtype or shape. Compare hashes and streaming byte equality; report numeric differences only after dtype-defined parsing.
  5. **Loader policy, provisionally.** Record which matrix each named loader version would use, read from its pinned code. This is a declared provisional policy; the effective teacher is verified by forward parity later (B3, decision D8).
  6. **Tokenizer files.** Hash `tokenizer.json`, the tokenizer configuration, vocabulary and merges, the special-token map, the chat template (external or embedded), the configuration and the generation configuration as present; list absent optional files; pin the expected prompt fixture IDs. The exact thinking-off rendering can be checked without a forward pass, using the approved tokenizer implementation. No remote model code is imported.
  7. **Readers.** Audit `../research/batch-13-second-reviewer-support/read_header.py` and `../research/batch-14-second-reviewer-support/model_bytes_audit.py` before adapting them, with no network calls. Add local file-only tests: malformed lengths, duplicate keys, overlap, a truncated file, a mismatched index, equal and different heads, an absent alias.
  8. Write the parent manifest. It records every tensor and each alias.
- **Outputs:** `results/map/M0/parent-manifest.json`, the hand-off X0.
- **Passes when:** the local fixtures pass, totals close exactly against the header sums, no byte is unassigned beyond the format's alignment, and the serialized head question has one recorded answer. A mismatch with an expected total opens an evidence ticket, never a silent correction.
- **What the result changes:** X0 carries serialized facts plus the declared provisional loader policy, never invented runtime behaviour. Decision D8 defines the teacher. MAP-M0 rests on B1.
- **Depends on:** the owner's staged parent files; nothing else. B1 runs no model.

#### B2. The map corpus D

- **Goal:** the stated input set, in splits that keep discovery, label validation, causal development and causal confirmation apart.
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
  2. Screen every document against the ten benchmarks' items and their restatements. File-only screening is static; a screen that runs an embedding or other model is its own authorized subjob (graph node B2.screen), and a generated stratum is a separately authorized generation subjob screened the same way. D needs its own admitted-corpus certificate under the exclusion lock before model use (graph node ADMIT_D; `shared-rules.md`, section 3, rule 5).
  3. Write the split manifests by one function from the real tokenizer and sequence length, assigned by source document before chunking: discovery, development, label validation, effect weights, causal development, causal confirmation (a fresh panel per significant map version), widening, and reserve panels for later attempts. The sampler, strata weights and document dependence are written down.
  4. Start with a pilot of 128 sequences per stratum, up to 512 tokens, per exploratory split (second, 1G). Long context has its own length bins up to the parent's supported context, with position and cache-boundary fixtures. Enlarge from observed prevalence by the rule of section 3F.
- **Outputs:** D's manifests and hashes.
- **Passes when:** the screen runs clean, the split check finds no shared interval or near copy, and the manifests are hashed.
- **Depends on:** B1, for the tokenizer, which the model-assisted screen (B2.screen) also needs; the exclusion lock and D's own admitted-corpus certificate (graph nodes EXCLUSION_LOCK, ADMIT_D). If any stratum is generated by a model rather than collected, that generation needs a data-generation run authorization.

#### B3. Exact rebuild and the floor, M1 (hand-off X1)

- **Goal:** an implementation the map can open at every operation, proven equal to the stock runtime, and the floor every later check uses.
- **Rests on:** second, 1F (M1) and 1E (the exact operators); first, 1E (L1).
- **Work:**
  1. Implement the forward pass so that every operation is visible, with an operation ID: embedding lookup, RMSNorm with its denominator, query and key normalization, rotary positions, grouped-query attention with the actual query-to-key-value head mapping, softmax with mask, output projection, SwiGLU with both branches, residual adds, final norm, and the head.
  2. Test operator by operator against the stock runtime, with and without cache, prefill against incremental decode, across sequence lengths and padding.
  3. Before the parity test, write the tolerance for every operator and for the final logits, the reference and stock instrumentation, dtypes, masks, cache semantics, RMSNorm precision, positions and sampling. A final-logit match is not proof operator by operator.
  4. Only after parity passes, measure the floor of section 3A on D's development split.
- **Outputs:** the implementation under `scripts/map/graph/`, its parity tests, `results/map/M1/`, the hand-off X1.
- **Passes when:** in two parts. The parity part (graph node B3.parity, items 1 to 3, on fixtures with no D text): every operator and the final logits match within declared tolerances in every mode, separately on every candidate graph decision D8 needs, their outputs never conflated; this is what A1.1 needs. The floor (item 4): measured with its interval on D's development split, on the exact effective-parent certificate A1.1 emits, which needs admitted D (B2). Where parity already proves the same effective graph, binding the floor to the certificate is a hash check, not a duplicate job.
- **What the result changes:** the floor is the "nothing left" line for every later check in both tracks. MAP-M1 rests on B3. Every map operation on the parent (B4.basis, B4p, B5native, B5overlay, B6native, B6model, B7cov, B7sem, B7validate, B8.first, B8.site, B8.roletest, B8.confirm, B9 and B12) reads the exact effective parent (A1.1) as its subject or reference teacher. Those that fit, label or intervene on the parent (B4.basis, B4p, B5overlay, B6native, B6model, B7validate, B8.first, B8.site, B8.roletest, B8.confirm and B9), and the native ledger (B5native), also read this floor (B3) as their floor operand; the parent path audit (B10parent) reads this floor (B3) too, on the sealed parent generations (PARENT_ARCHIVE.qwen) rather than the parent itself.
- **Depends on:** the parity part (B3.parity): B1, the admitted fixture data (FIXTURE) and a reference parity run authorization (which checks D1). The floor: the parity part, A1.1's effective-parent certificate, B2 and D's admitted-corpus certificate (ADMIT_D), and the reference run authorization (RA_ref).

### Phase 2. First numbers

#### B4. The first measurement (C163), with the damage audit on released files

- **Goal:** how far existing tools get on the exact parent, and the first damage measurement on real 1-bit files.
- **Rests on:**
  - row C163;
  - first, 1G as corrected by `../research/batch-15-comparison.md`, section 8, item 2 (graphs on a stratified sample of the project's own items, never the ruler's);
  - second, 1G, 2B and 2D;
  - `../research/batch-15-comparison.md`, section 3.
- **Inputs:** the dictionaries of section 4, item 1, each pinned by revision and hash; B3's implementation; D; PrismML's 1-bit 1.7B and Boole-1.7B as Track A loaded them (X2).
- **Work:**
  1. **Compatibility.** For each dictionary, record the checkpoint it was trained on, its hook, and its gain convention. Load Llama Scope 2 at the normalized hooks with the gain folded once. Base-model dictionaries are candidates, never assumed to fit the post-trained model.
  2. **Per site.** For every MLP site and attention site, under every compatible dictionary that covers it, report the three remainders of section 3B. A site no compatible dictionary covers gets one trained on the parent's activations from D's discovery split, reported apart from published coverage (decision D10). Compare against native coordinates, a PCA basis of matched rank fitted on discovery data, and a sparse native-neuron baseline.
  3. **Jointly.** Replace every site at once with no error terms. Report KL against the parent and top-1 agreement, both against the floor, on same-prefix and free-running text. Repeat with error terms frozen at their mean.
  4. **Graphs.** Build attribution graphs for a stratified 100 of D's discovery split, never the ruler's. Record completeness and replacement scores.
  5. **Sweeps.** Increase width and L0 separately, not together. Plot residual, joint fidelity, causal prediction error and unresolved share for each.
  6. **Damage on released files.** Run on PrismML's and Boole's files, in the same pass as Track A's S4, the first view of the damage audit of step B11: the frozen parent dictionary only, since the other two views need dictionaries trained on the student. Each site's first view needs that site's matching frozen compatible parent basis (BASIS) and measurement protocol; where the basis is absent, the site publishes NATIVE_ONLY or UNAVAILABLE with its measured structural coverage, never a dictionary damage result, and a native first-view diagnostic never satisfies dictionary coverage. Add a strict round-to-nearest null comparator (the rounding floor RTN, never a T2 score) and a parent-against-parent null.
- **Outputs:** `results/map/first/`; `results/map/damage/released/`; X3a. B4p emits the parent_measurement_qwen evidence certificate with exact parent, producer instance, site and measurement scope, graph and map version, admitted D split and immutable content hash; a native-only site is labelled as such, not a dictionary result.
- **Passes when:** all 56 sites have numbers, the joint run is reported against the floor, and the null passes a two-sided equivalence test per prespecified view against a frozen margin, with an interval narrow enough to decide; an interval compatible with both zero and a material effect is reported as an inconclusive gauge, never as insensitivity. The parent's numbers do not wait for the released files.
- **What the result changes:**
  - It chooses the starting basis for each site. The basis is chosen by causal validation and coverage, never by atom count.
  - It turns the open list into numbers.
  - It gives Track A its first damage gauge.
- **Per site, kept apart.** Each site has its own compatibility result, an eligible basis or the native-only fallback, its measurement evidence and its optional dictionary acquisition disposition. The compatibility and basis step (graph node B4.basis) emits a basis certificate per affected site (BASIS): a compatible published basis, a local fallback fit, or native-only. B5native and architecture-specific structural work never need published dictionary coverage; B5overlay consumes a compatible basis per affected site, not B4's completion status. A missing dictionary leaves its measurement or overlay open; it grants no reconstruction claim and blocks no other family's native inventory. MAP-FIRST rests on the parent's measurement (B4p) over the frozen site universe (SITES.qwen), and D10 still decides which evidence counts for it.
- **Depends on:** B3, admitted D (ADMIT_D) and the map run authorization for the basis step and the parent's measurement (B4.basis, B4p), the parent's measurement also on the per-site basis certificate (BASIS); for each released file, its own verified import (A1.2import.prism for B4d, A1.2import.boole for B4d.boole), its own coordinate and runtime preflight on admitted non-R fixtures, the per-site basis certificate (BASIS), the RTN comparator, admitted D and the map run authorization (B4d for PrismML's file, B4d.boole for Boole's), so one publisher's missing file never blocks the other's first view. Each first view rests on its own frozen basis, the RTN floor control and its own import; neither first view reads or waits for B4p's parent measurement, which is not its evidence. Neither release needs a counted ruler build. S4's per-file predicate joins each first view with that file's paired diagnostic records (`conversion-track.md`, A2.3): S4.prism reads B4d and A2.3; S4.boole reads B4d.boole and A2.3.boole. Bases are chosen on D's development split, never on a causal confirmation panel.

### Phase 3. Every unit, every role, every connection

B4p's fitted PCA basis at matched rank, and every width in its sweep, are dictionary-fit operations (dict). They use the admitted D fitting partition and held-out evaluation split under RA_map, the B3 numerical floor, and the same rank and reconstruction-loss convention as the compared basis. PCA is an explanatory control, not a semantic closure certificate.

#### B5. The complete activation ledger, M2

- **Goal:** level 2. Every activation of every site is assigned to a named part or to the one named residual of its site, and the sum is exact.
- **Rests on:** second, 1D (the ledger) and 1F; first, 1D as corrected by `shared-rules.md`, section 3 (the ruler never enters D).
- **Work:**
  1. Build the ledger on native terms first (`../research/independent-plans-second-reviewer/`, `03_FULL_MAP.md`, B04): a matrix output split by input coordinate, y = Σ W[:,i] x_i; SwiGLU by neuron, y = Σ W_down[:,j] SiLU(g_j) u_j; attention by source position and head, y_t = Σ a_ts W_O V_s. Nonlinear operations are evaluated on their actual inputs, never distributed over a sum. This earns M2 before any dictionary is accepted. Then fix the semantic basis per site from B4 as an overlay.
  1A. Every operation outside the 56 sites (norms, residual adds, the head, the cache) has its own entry and residual. Each site output is a fixed-order sum of validated, provisional and structural contributions plus the residual, with algebraic identity and measured replay error reported separately.
  2. The native graph of B3 is the skeleton every basis sits on: every operation, tensor, channel, head, position and state has an ID, and each semantic basis is an overlay with its own named remainder. Where a site's residual does not fall, the next basis is chosen by the named failure found in B8's loop, not by a fixed order: a wider or parent-trained dictionary, a parameter decomposition (code at S240), conditional or interaction features, or the native factorization itself (`../research/plan-review-second-look.md`, section 4A).
  3. Train every dictionary twice with different seeds. Match roles across seeds one to one by the Hungarian method and, separately, many to many. Agreement across seeds is stability evidence: a role found in both seeds is stable. A role in one seed only can still be valid if causal evidence establishes it in native coordinates. An unmatched part stays unresolved until tested, never dropped. Split and merge history is kept under lineage IDs.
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
- **Passes when** (native ledger, B5native): the sum is exact at every site and every operation outside the sites on every held-out split, with algebraic identity and replay error reported separately. This earns MAP-M2, which rests on B5native.
- **Passes when** (overlay, B5overlay): every dictionary index is represented (dead and unseen ones included), and every role is marked provisional until B6 and B8. This is accounting, not explanation. B5overlay sits on the native ledger and reads it (B5native) as its skeleton.
- **Depends on:** B3, B2, D's admitted-corpus certificate (ADMIT_D), the Qwen site list (SITES.qwen) and the map run authorization for the native ledger (B5native), which earns M2 and runs in parallel with B4. The semantic overlay (B5overlay) takes a compatible basis per affected site (BASIS) and admitted D under the map run authorization, not B4's measurements or completion status. The native ledger and the overlay carry separate version IDs, so a new overlay never invalidates an unchanged native ledger.

#### B6. Labels

- **Goal:** level 3. Every part has a stated hypothesis of its role, scored on data it was not written from.
- **Rests on:** second, 1F; the rule against paid APIs (`shared-rules.md`, section 2A).
- **Work:**
  1. **Draft.** For each part, draft a role hypothesis from discovery contexts by the native deterministic route (graph node B6native), which always runs and emits candidate hypothesis records or explicitly unresolved entries. A local labelling model is an optional second route (B6model), separately admitted (LABEL_TOOL), with its own labelModel operation and authorization; if it is unavailable, the native route still runs and the same validation applies. No paid API is used.
  2. **Split polysemantic parts.** Identify distinct contexts, fit competing partitions on discovery data, and validate separability on held-out contexts.
  3. **Score on held-out splits.** Score every hypothesis on the label-validation split by detection and fuzzing, with precision, recall and calibration.
  4. **Blind review.** Pin each route's procedure: the native rules and their version, and, if it runs, the local labelling model with its prompt, seed and role vocabulary. Have blind human or deterministic checks review a stratified sample, with acceptance thresholds fixed before results. A deterministic check tests the label's claim, not its wording. Annotators do not see which model a part came from.
  5. **Keep what fails.** A part whose label fails stays in the ledger as "unlabelled" and counts as residual for check 2. Failed labels are kept with their failure cases.
- **Outputs:** labels inside the unit records; `results/map/labels/`.
- **Passes when:** every part has either a label that passed or an "unlabelled" mark, and the pass rate is reported per layer and site and per route. Hypotheses are frozen before D's label split is read; hard negatives, prevalence, precision and recall are scored with power and margins fixed in advance. A local model's explanation is a hypothesis, never validation. The label record (B6) rests on the native route (B6native) and passes from it alone; a separately issued optional model-route record, if present, supplements the same frozen hypothesis inventory under its own version, never a prerequisite of native discovery or native completion. The optional route may remain pending indefinitely without blocking B6 or B8; the model route's UNAVAILABLE never validates a role or closes a site. Every family and child uses the same two routes (B13.{family}.disc and .discmodel, CHILD.{child}.disc and .discmodel) with the same role evidence, coverage and acceptance. Each model route (B13.{family}.discmodel, CHILD.{child}.discmodel) needs the admitted labelling model (LABEL_TOOL).
- **Depends on:** the native route (B6native) needs B5native and admitted D under RA_map, not B5overlay, B4 or the optional model route. The model-assisted route (B6model) needs the overlay inventory (B5overlay) with its compatible basis, admitted D under RA_map and its separately admitted labelling model (LABEL_TOOL).

#### B7. Wiring

- **Goal:** level 4. Which role feeds which, from the weights wherever the operation allows.
- **Rests on:** second, 1E; first, 1E (L4 and L5).
- **Work:**
  1. **Weight-exact paths.** Compute every linear path from the weights: residual writes to reads (decoder times encoder), attention output-value paths, and the head. These hold for any input.
  2. **Input-conditioned paths.** Represent as functions on edges, not fixed numbers: query-key routing with its softmax, the SwiGLU product of its two branches, normalization denominators, and thresholds.
  3. **Report the share each weight-only estimate predicts.** For every conditioned edge, report the share of its measured effect on D's effect and causal splits that its weight-only estimate predicts, with its units and denominator.
  4. **Interactions.** Store bilinear and higher interactions as hyperedges, so that a product of two parts is not assigned to either alone.
  5. **Compact, complete.** Edges are stored as factorized tensor contractions that can enumerate every legal edge, structural zeros included, without a dense table.
- **Outputs:** `results/map/wiring/`, a factor graph with its edge functions and their measured coverage.
- **Passes when** (structural, B7native): the exact factorized native graph enumerates every legal structural edge from the native ledger, independent of labels, conditioned edge functions and zeros included; its measured coverage is recorded as UNMEASURED. B7native needs B5native and its approved static specification and executes no model.
  B7cov separately measures conditioned-edge coverage on the admitted D panel under its own map run authorization.
- **Passes when** (semantic, B7sem): the same for the overlay version, with validated or provisional role IDs named. B7sem may run after B6 finishes with failed labels; it publishes provisional semantic wiring for hypothesis construction. A separate authorized post-role validation task (B7validate) constructs the semantic edges from actual validated role certificates, tests conditioned effects on the held-out D causal splits, records both coverage and unresolved edges for every required site/operation against SITES.qwen and the full frozen contribution inventory, and verifies its structural and measured coverage against B7native and B7cov with the same floor and exact graph version. B7validate must emit substantive semantic validation evidence before the validated-wiring predicate (VALID_WIRING) may pass; a structural ledger, provisional B7sem output, completed-but-failed edge probe, or role set without its edge tests cannot substitute. VALID_WIRING rests on B7validate's evidence, the complete role set (ROLE_SET), the site universe (SITES.qwen) and the structural wiring (B7native). A full MAP-WIRING result requires all required edge tests and coverage under the frozen complete-set predicate; unresolved coverage remains a measured waypoint, never closure; MAP-WIRING consumes the native graph and that predicate, and a provisional edge never counts as validated.
- **Depends on:** structural wiring: B5native and its approved static specification, with no run authorization; measured coverage (B7cov): B7native, admitted D and the map run authorization. Semantic wiring (B7sem): B5overlay, the completed label-hypothesis record, identifying unresolved labels, admitted D and the map run authorization. Post-role validation needs ROLE_SET, SITES.qwen, B7native, B7cov, B3, the admitted D partition and the map run authorization. MAP-WIRING needs the registered validated semantic proof from B7validate and measured native coverage on the same graph version, never a failed run with no graph, with the structural wiring (B7native) and decision D12. MAP-WIRING rests on that proof's predicate (VALID_WIRING). MAP-CLOSED consumes MAP-WIRING alongside its independently required joint closure and all site/path evidence.

### Phase 4. Proof

#### B8. Causal tests and closing each site

- **Goal:** level 6, one site at a time.
- **Rests on:** sections 3C to 3F; second, 1D, 1F and 2B; `../research/plan-review-second-look.md`, sections 4B and 4C.
- **First site as a method campaign.** From the registered discovery evidence (always the native ledger behind B6's native label hypotheses and the native wiring B7native, on which discovery depends; B4's measurements, B7cov's measured native edge coverage and B7sem's semantic wiring only where already available at dispatch through the optional evidence port below, never waited for) choose one site with a tractable causal gap and one contrasting hard site under the preregistered rule; pending or absent dictionary work does not delay native discovery. Run the loop below on both, under the same frozen predicates as every site. The procedure that closes the first is reused on the rest. All 56 sites stay in the ledger from the start, and the hard site is never dropped for the easy one.
- **Optional discovery evidence port.** B8.first and B8.site may consult B4p parent measurements, B7cov coverage or B7sem semantic wiring only through their registered nonblocking evidence port. At dispatch resolve the exact compatible available certificates by parent and artifact identity, site, map version, scope, admitted D split, producing instance and immutable hash; freeze their IDs in the invocation input manifest, which may have an empty set. A later arrival cannot extend this invocation's set or hold its dispatch. The reader refuses any unlisted certificate or bytes; the manifest and receipt record the members actually used. Confirmatory role and site evidence still rests on its own preregistered panels and locks; discovery evidence cannot stand in for it.
- **The loop, per site:**
  1. Replace the site with validated roles only and measure the discrepancy with the native output, by zero and by mean removal.
  2. Find the contexts and residual directions whose removal changes the output most, including ones small in energy and large in effect.
  3. For each, test named alternatives: a missing role, a context-dependent role, routing, a joint backup path, a wrong alignment, or a changed representation with the same function. Add a component from the native graph, a conditional dictionary or a targeted residual dictionary.
  4. State its label as a falsifiable rule: trigger conditions, response direction, downstream effect, hard negatives, and what would disprove it.
  5. Hash the predictions, then test with the controls of section 3E.
  6. Freeze the version and confirm on a fresh causal panel. A failure returns to discovery as a new version; the failed panel is not reused as independent evidence.
- **Work:**
  1. **Test every labelled role.** Use the procedure of section 3E, with necessity and sufficiency tested separately. Run joint ablations for parts that may be redundant backups of each other.
  2. **Track each site.** For each site, track the shares of its computation that are explained, unlabelled, failed and below the coverage bound. Also track its residual against the floor.
  3. **Close a site when it passes all four checks.** Each closed site is a trophy (MAP-L{n}-{site}).
  4. **Diagnose open sites.** For a site that does not close, record the leading hypotheses (not a certain cause) from the list in second, 1G: wrong hook, poor coverage, MLP approximation, query-key routing, multiplicative effects, error injection, behavioural drift, or too small a corpus. Then return it to the loop with those hypotheses attached.
  5. **Record the bounded certificate as a waypoint.** Record when the whole model first meets the second reviewer's bounded thresholds (5% residual per site, 95% joint recovery with no error terms, no more than 1 raw point of behaviour lost). It is never presented as the finish.
  6. **Hand on validated subsets.** Each frozen subset of roles that passes is handed to B12 as it passes. No other site or track waits for one open site.
- **Outputs:** `results/map/closure/`, the open list per site.
- **Passes when:** a site campaign finishes when its complete registered intervention and reconstruction tests have valid terminal records, all four checks are evaluated, and it has either a closed predicate or an open residual and repair ledger with uncertainty. A site's MAP-L trophy is awarded only for all four approved checks on its fresh confirmation panel, with real role evidence on an independent panel, dose response and hard negatives. A certificate names its unresolved inventory coverage. Separate sites closing is never claimed as joint closure.
- **Four separate things, never confused:** the first-site campaign finished (B8.first); the first validated role certificate (B8.role), which lets B12 emit X4 for that role at once; each site's closure predicate (B8.site, confirmed as B8.confirm); and all 56 closed (B8.all: 56 distinct, compatible site closure predicates passed, not 56 records that are open or closed). A first campaign that fails blocks no other site; all 56 site instances are independently schedulable. Each site closure trophy (graph node MAP-L-sites, one MAP-L{n}-{site} predicate per site) rests on that site's fresh confirmation (B8.confirm). B8.all consumes those trophies (MAP-L-sites) over the site universe (SITES.qwen).
- **The role certificate.** Before a role is validated for X4, its role-test manifest is frozen under D12_ROLE and approved by both reviewers (`shared-rules.md`, decision D12). Discovery may run before D12_ROLE; an intervention meant as confirmatory role evidence may not. A separate role-test instance (graph node B8.roletest) consumes an immutable role hypothesis registered from B6 or a discovery instance (ROLE_HYP) and binds the exact preregistered intervention and independently admitted panel, family, atlas, role and site, the lock and its run authorization before executing; only that valid attempt can emit a role result (ROLE_RESULT). ROLE_HYP takes its records from the native label route (B6native), the optional model route (B6model) and the discovery instances (B8.first, B8.site). B8.roletest emits ROLE_RESULT. ROLE_HYP and ROLE_RESULT rest on the role-test lock (D12_ROLE). B8.role reads that role result (ROLE_RESULT) and is the predicate on those records, never retroactive approval, and it meets every applicable check-4 predicate on the independent panel. B8.confirm binds the site lock and the exact role set the site's frozen contribution inventory requires (ROLE_SET), not any one role certificate, before its fresh site test; a site closure trophy consumes the site's complete four-check evidence; B8.all checks distinct site IDs and the compatibility of graph, atlas, effective parent, domain and panel; joint closure binds all site versions and coverage. Role certification and site closure stay distinct, and no local X4 waits for all 56 sites. It binds the model, site, atlas version, role and panel hashes. A failed or underpowered role emits no certificate. B12 consumes that exact certificate, never a general B8 status. The partial Qwen parent atlas (graph node ATLAS) rests on the native ledger (B5native) and the validated role certificates (B8.role). ATLAS emits PARENT_ATLAS with its coverage and unresolved roles.
- **Closed universes and complete sets.** Every map version enumerates a closed structural site universe (graph nodes SITES.{family}) independently of its evidence submissions, including every native operation outside the site list, and freezes the design, site, operation, contribution, path and claim obligation universes separately from the evidence submitted to satisfy them; each lists expected IDs, required evidence type, matching scope and allowed disposition per element. SITES.qwen rests on the parent's byte inventory (B1); each LFM family's SITES.{family} rests on its pin (A5.{family}.pin). A complete-set receipt binds the universe hash and the exact validated records; a missing, extra, duplicate, invalid, wrong-version or unresolved record rejects completion, and optional nonexecution is accepted only where that element's registered cut or infeasibility rule allows it. MAP-FIRST needs the frozen 56-site universe (SITES.qwen). Inventories are refined only as new declared versions that keep the old inventory and all coverage denominators; a discovery never erases an unresolved obligation by redefining the denominator. Role-set, wiring, site-closure, joint-closure and path predicates consume exact inventory versions with explicit cardinalities and identity constraints, and reject missing, duplicate, incompatible and unresolved records wherever the predicate requires complete coverage: ROLE_SET reads the validated role certificates (B8.role) against the frozen contribution inventory (ROLE_INVENTORY), and B8.all joins every site of the universe, distinct and compatible on one version. ROLE_INVENTORY rests on the native ledger (B5native) and the site universe (SITES.qwen). Partial evidence may authorize its own local comparisons; it never awards MAP-WIRING as a complete wiring claim. No task's PASS substitutes for its constituent certificates. For several required tests the target error event and power are defined before testing: a 90% joint power target by a union bound over 56 required tests needs per-test power of at least 0.998214 (32 tests: 0.996875; 48 tests: 0.997917). This shows why one site powered at 90% does not power joint closure; it is not a prescribed adjustment. The joint design is computed from the registered number of obligations, which can far exceed 56 once roles and paths are counted; independence is not assumed, and where the full family of claims cannot be enumerated, the completeness estimand stays bounded to the registered measurable obligations. An intersection-union claim that needs every valid component to pass controls its false-positive rate without a correction across components; that solves neither joint power nor the separate reporting of several trophies. The miss probability of section 3F, item 3, bounds detection only for the preregistered role class whose representativeness has been justified.
- **Operations, declared one by one.** Every mixed map stage is decomposed by actual operation: static byte and algebra work, activation collection, dictionary fit, local labelling-model calls, evidence-only label adjudication, causal intervention and protected trace work. A newly fitted or otherwise unregistered optional dictionary needs its own registered typed operation and compatible basis operand before any fit or read; the native discovery template grants neither. Each invoked operation is declared and authorized with its asset class and role; a labelling model needs its own pinned admission (LABEL_TOOL) and is never disguised as an ordinary forward pass. A role hypothesis emitted during discovery is not a confirmed causal result.
- **Depends on:** native discovery (B8.first, B8.site) reads B6's native label-hypothesis record (including unresolved entries) and needs B7native, B3, the applicable admitted D partition and the map run authorization. Optional B4p measurements, B7cov coverage and B7sem provisional semantic wiring are consulted only through the registered nonblocking evidence port above, when present and compatible with the discovery route; a semantic/dictionary intervention binds its own compatible basis and operations. Native discovery (B8.first, B8.site) does not wait for B7sem, B5overlay, B4 or any optional label model. The confirmatory role test (B8.roletest) needs D12_ROLE, its admitted D panel and the map run authorization, and the role certificate (B8.role) needs D12_ROLE before a role is validated; each site's confirmation (B8.confirm) reads that site's discovery record (B8.site) and needs D12_SITE, its admitted D panel and the map run authorization before the site is confirmed; neither lock is needed for discovery.

#### B9. Closing the whole model

- **Rests on:** sections 3C and 3F; the owner's ruling that the map is finished only when all six levels are complete (`../../PLAN.md`, section 1B); second, 1F; decision D12.
- **Goal:** joint closure of the parent, one condition of the finish.
- **Work:**
  1. Widen on discovery data until no new role appears, then run the separate confirmation widening of section 3F on fresh documents.
  2. Then, with every site closed, remove every residual at once by the rule of section 3C, the residuals of other operations included, and run the whole model on a fresh causal confirmation panel of D for this map version, read once. A failure is recorded; a changed map is a new version tested on unused confirmation data.
- **Outputs:** `results/map/closed/`.
- **Passes when:**
  - every required metric and stratum passes the paired-excess test of section 3C jointly, the residuals of operations outside the 56 sites included, with every applicable role, every non-site operation and every cross-site interaction covered; the 56 site trophies stay as they are;
  - every role is named and has passed check 4;
  - the widening rule is met.
- **The finish (MAP-CLOSED)** needs B9 and B10 on the parent: all six levels, so it rests on MAP-M0, MAP-M1, MAP-M2, MAP-WIRING, every site closure (B8.all), B9 and MAP-M4.
- **Depends on:** the exact common map version that has all 56 site predicates passed (B8.all) and the structural and non-site residual records (B5native), with its independent D12 confirmation manifest (D12_SITE), admitted D and the map run authorization. If closed sites refer to incompatible bases or changed weights, the affected sites and their joint interactions are revalidated. The whole-model test and widening use unused panels under the declared error allocation. Rare and unresolved roles stay open; a bounded certificate never wins MAP-CLOSED.

### Phase 5. Behaviour, converted models and the LFM family

#### B10. Every benchmark path, M4

- **Goal:** level 5.
- **Rests on:** second, 1D (item 5) and section 5 (item 8); `shared-rules.md`, section 3, rule 3.
- **When:**
  - The parent's paths: once the scorer has pinned the parent's exact ruler generations and the owner has authorized Track B's separate audit context to read them. They do not wait for any conversion freeze, so a conversion failure cannot block the map's finish.
  - Each 1-bit model's paths: only after Track A has frozen the exact artifact and its scoring protocol (and the recipe for a recipe-derived artifact), and a valid scored or separately approved audit archive exists (hand-off X5). Mapping these items is evaluation, and nothing learned here changes a frozen recipe.
  - Any change it leads to opens a new development cycle, confirmed on data its development has not seen.
- **Work:**
  1. For every item of the ten benchmarks, and for every generated token of its answer as the scorer produced it (seeds, stops and truncations kept), build the attribution graph through the map's parts, residuals explicit.
  2. For each item, remove the joint residual on the same prefixes and compare the output KL with the floor. Report residual energy per token beside it.
  3. For each item and each generated token, replay the exact matching trace under the fixed archive, record causal support and unexplained branches, and confirm one preregistered material predicted intervention per item. Under D12_PATH the reference and reduced-graph outputs and the numerical rounding control are produced on the exact frozen archived prefixes, never a D mean substituted for an item-matched observation; the rounding pair is defined per file and family on the same decoded weights and declared reference precision, and compared separately with the parent floor, inside the audit context only, with no R-derived tolerance sent to development. Item, sample, turn and token IDs, seeds, cache state, stop and truncation and tool observations are bound; external tool execution and sandbox outputs are explicit exogenous trace nodes. Invalid evaluation invalidates the affected path evidence; valid empty, failed or truncated generations are traced through their termination, never deleted. A numerical or causal margin is never estimated from repeated replays of one deterministic item as if they were independent. An item whose answer is invariant under every admissible intervention keeps the trophy open unless a falsifiable structural proof is registered for it under D12; an unchanged answer alone never counts. A deterministic replay verifies the exact item prediction; a population claim about an intervention needs independent contexts and controls under D12. Every missing, failed or underpowered path is reported. An unchanged answer is never evidence of semantic completeness.
  4. Do this for the parent (B10parent emits per-item parent trace certificates (PARENT_PATHS), and a separate all-items predicate MAP-M4), and for each frozen 1-bit model, item by item side by side with the same family's parent trace certificates for the compared item and sample IDs; full parent-path closure is not required. Actual causal positions and content spans are aligned; divergence, termination and incomparable branches are recorded rather than forcing token equality. A child's paths also bind the child's own path lock and validated child-role evidence (CHILD.{family}.locks, CHILD.{family}.role). B10model.{child} reads the child's own floor (CHILD.{child}.struct) as its primary floor operand and the same family's parent floor as a distinct comparison operand. Both are direct named inputs: B10model.qwen reads CHILD.qwen.struct and B3; B10model.relboole reads CHILD.relboole.struct and B3; B10model.relprism reads CHILD.relprism.struct and B3; B10model.lfm2 reads CHILD.lfm2.struct and B13.lfm2.struct; B10model.lfm3 reads CHILD.lfm3.struct and B13.lfm3.struct. The child's rounding pair is formed on its own decoded weights, not the parent's; the parent floor is compared separately under D12_PATH, never substituted for the child's floor. Both input identities, rounding protocols and protected archive prefixes are bound as item 3 specifies.
- **Outputs:** `results/map/M4/`.
- **Passes when:** every item and every token has its trace under definitions frozen before the audit, the roles on each path are covered by validated role evidence, the residual removal passes the test of section 3C, and the item's predicted intervention is confirmed. An underpowered item stays open. An item that fails stays on the open list. Traces on a validated subset may start earlier, but the trophy needs every item.
- **Archives.** Each eligible scoring operation emits a typed immutable per-artifact generation archive: each scored strict floor, each released binary comparator and each valid member of a scored cohort, per family (X5, X5.lfm2, X5.lfm3, and X5.relprism and X5.relboole for the released files outside the strict format). An archive pointer names the canonical parent or artifact by family, semantic item, sample and turn identity, evaluator and protocol, input and output hashes and scoped audit authority. For an eligible unscored artifact, structural and damage work is available at once; a full child map needs a separately registered sealed benchmark audit (graph nodes AUDITSCORE.{family}, under AUDIT_ONLY_AUTH) before M4. That audit never makes the artifact a counted recipe and never informs selection. Every generation archive (X5, X5.lfm2, X5.lfm3, X5.relprism, X5.relboole and the parent archives PARENT_ARCHIVE.qwen, PARENT_ARCHIVE.lfm2 and PARENT_ARCHIVE.lfm3) rests on the installed evaluator (EVALUATOR) that wrote it. Each separately authorized audit-only scorer (AUDITSCORE.qwen and AUDITSCORE.{family}) reads its family's exact verified eligible already-packed strict-file hash (X2_FILE, X2_FILE.{family}), binds the frozen scorer protocol, scorer build, actual integrity and protected item universe and rests on exact scoped AUDIT_ONLY_AUTH and EVALUATOR. AUDITSCORE.qwen rests on F0parent and RULER_INTEGRITY_CORE, not counted F0. Each LFM family's audit (AUDITSCORE.{family}) rests on FAM_LOCK.{family} and FAM_INTEGRITY.{family} after that family's request receipt (RECEIPT.{family}); AUDITSCORE.lfm2 waits for RECEIPT.lfm2, and AUDITSCORE.lfm3 waits for RECEIPT.lfm3. Each audit additionally requires the applicable D14 receipts of its own artifact's registered request, if any, never another family's or an unrelated request's receipts; for an independent verified Qwen RTN file with no applicable request there is no D14 receipt gate. No member of a counted request cohort is audit-eligible, even after disposition (shared-rules 2C item 9); members are scored only through their request. Audit-only archives remain sealed and neither count nor inform selection or expose results or timing to development.
- **Depends on:** the parent (B10parent): the parent's typed generation archive (PARENT_ARCHIVE.qwen, which takes its generations from the parent scorer A1.3parent) from a scoring run whose core integrity passed (RULER_INTEGRITY_CORE), the audit authorization (AUDIT_AUTH), the installed path-audit context (AUDITOR_READY), the map run authorization, validated role evidence (B8.role) and D12_PATH; traces start on validated roles and need not wait for any conversion. Each 1-bit model of any lineage, recovery and released 1-bit comparators included (B10model.{child}): its X5 (archived generations and audit permission for that exact file, admitted by artifact kind, family, score protocol and declared path scope; non-binary comparators such as a 4-bit T6 entry or the ternary release get distinct diagnostic IDs and are not X5), a validated parent atlas for its own family (PARENT_ATLAS), the same family's parent paths for the compared items (PARENT_PATHS), its own child role certificate and lock set (CHILD.{child}.role, CHILD.{child}.locks, which hold the path lock), the installed path-audit context (AUDITOR_READY) and the map run authorization; never the other family's paths or an unrelated complete Qwen map. Each child's paths run as their own instance (graph nodes B10model.qwen, B10model.lfm2, B10model.lfm3, B10model.relprism and B10model.relboole), and an LFM file's on its family's archive (X5.{family}), atlas (PARENT_ATLAS.{family}) and parent paths (PARENT_PATHS.{family}) under the family audit approval (AUDIT_AUTH_LFM); B10model.qwen, B10model.relprism and B10model.relboole rest on AUDIT_AUTH. Provisional traces are labelled and cannot win a path trophy. B9 for the finish. Multi-turn BFCL includes tool execution and state; every sampled GPQA answer is traced. One intervention per item is a minimum, reported beside the coverage of roles each path crosses.

#### B11. Mapping each 1-bit model: the damage gauge (hand-off X3b)

- **Goal:** level 6 for converted models. What conversion destroyed, measured without mistaking a moved feature for a lost one.
- **Rests on:**
  - second, 2B (the three views and the six-state classification);
  - the D-only importance weighting procedure in this step, subject to shared-rules section 3 rule 6 and B12; historical batch-15 first-reviewer section 2D is descriptive and is superseded wherever it implies using reserve, R, H or audit-derived weights for development (dated erratum);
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
  3. **Weight by importance.** Weight each role by its logit influence on D's effect-weight split.
  4. **Rules and controls.** Roles are matched many to many by support, activation and causal effect, not cosine alone. A role is unresolved unless the evidence meets a state's test; lost needs a powered absence test and restoration support. Positive controls: copies of the parent with chosen roles removed or shifted, which the gauge must find.
  5. **Report:**
     - role-count, prevalence-weighted and effect-weighted fractions, each over the fixed teacher inventory;
     - lost / total as a lower bound, and (lost + unresolved) / total as an upper bound;
     - every figure against the seed baseline and the parent-against-parent null.
- **Outputs:** `results/map/1bit/{hash}/`, handed to Track A as X3b.
- **Input:** the exact X2 content hash, parent identity, validated inventory version for the file's own family, compatible graph and hook, and declared scope (`shared-rules.md`, section 2C, item 9). Unscored files are eligible as soon as their bytes pass the verifier. MAP-GAUGE joins two separately passed instances of the same B11 template, one per publisher, for the frozen PrismML and Boole comparator hashes and the exact frozen denominator (graph nodes B11.relprism and B11.relboole); each passes child parity on its own artifact, including its runtime preflight (CHILD.relprism.struct needs A2.3pre, CHILD.relboole.struct needs A2.3pre.boole), and needs the applicable parent atlas and both floor references, as any other B11 does; a missing coordinate or runtime check blocks only that artifact; MAP-1BIT binds its predicate to the specific eligible file and reports the same coverage, partial inventory labelled. Full per-file closure is separate work. Each MAP-1BIT.{family} rests on its file's gauge instance (B11.{family}).
- **Passes when:** the parent-against-parent null passes a powered equivalence test against a preregistered null margin (failure to reject is not enough), the positive controls show the gauge's sensitivity, the coverage denominator is frozen, all three views ran, and every role of the parent's inventory has a state with its evidence. Lost plus unresolved bounds complete loss under the defined states, not all attenuation or functional damage; mechanism and function axes are kept and graded loss is reported separately.
- **Depends on:** one template per family and released file (graph nodes B11.qwen, B11.lfm2, B11.lfm3, B11.relprism, B11.relboole), using that family's admitted D and the exact file. B11 needs two separate floor references: the child's own numerical and graph parity and floor certificate (CHILD.{family}.struct), which every student dictionary, intervention and closure rests on, and the parent's own floor (B3 for Qwen and the released files, B13.{family}.struct for an LFM family) as the comparison reference. Floors are never interchanged by family, shape, label or hash alone; a floor names its subject artifact, effective graph, precision and execution mode, data split and version, reconstruction procedure, tolerances and protocol. A typed partial parent-atlas certificate of the file's own family (graph nodes PARENT_ATLAS and PARENT_ATLAS.{family}: the universe of inventoried parts, its coverage and unresolved roles, bound to the actual effective parent, corpus, adapter and version; a single role certificate authorizes only that role's comparison) for the same exact family, parent identity, effective graph, hook contract and audit scope as the X2 file: Qwen's B8.role for a Qwen file, the family's own role certificate (B13.{family}.role) for an LFM file; a mismatched lineage, data, family or atlas version rejects the join. The strict codec (A1.2build) and the map run authorization; one instance per X2 file, never gated on an unrelated file's B4d. Uncovered roles and unresolved sites are reported, and map completeness is never inferred from successful partial comparisons; a single validated role permits only that role's restricted comparison. Each released file's gauge is bound to its own package bytes and the same gauge denominator: B11.relprism reads RELEASED_FILE.prism; B11.relboole reads RELEASED_FILE.boole. A non-strict released comparator is labelled by its format and scope and never receives a strict conversion trophy.
- **The child's own map (MAP-CHILD).** For every eligible packed file, the six mapping stages run on its exact bytes as one template parameterized by the artifact and instantiated per family and class (graph nodes CHILD.{family}.*: qwen, lfm2 or lfm3 for strict files, and relprism and relboole for the released files under their own class label), not by 56 hard-coded Qwen site IDs: structure, ledger and the child's own floor on its family's admitted D (CHILD.{family}.struct), its own role, site and path locks (.locks), discovery (.disc), confirmatory role tests (.roletest, CHILD_ROLE_RESULT.{family}, .role), validated semantic wiring (.wiring), its closed site universe (.sites_universe), its frozen contribution inventory (.inventory), complete role set against that inventory (.roleset), site closures and their complete-set join (.sites, .allsites), joint closure and widening (.joint). Every child map operation rests on the child's own floor, never using a parent floor in its place. B10 and B11 also bind the same family's parent floor as a separate comparison reference. A child may fit its own optional semantic overlay under the B13 item 4 rule, tied to the exact child bytes, own admitted fitting data and floor; native discovery never fits or reads an unregistered dictionary. An absent optional overlay does not waive any required native contribution, role, site, wiring, joint or path evidence, nor the three required views of the independent B11 damage gauge. Each child map model task (CHILD.{child}.struct, .disc, .discmodel, .roletest, .wirecheck, .sites and .joint) needs the map run authorization. CHILD.qwen.struct reads X2_FILE; each LFM family's CHILD.{family}.struct reads X2_FILE.{family}; CHILD.relprism.struct reads RELEASED_FILE.prism; and CHILD.relboole.struct reads RELEASED_FILE.boole. Child discovery (CHILD.{child}.disc and .discmodel) emits the child's registered role hypotheses (CHILD_ROLE_HYP.{child}). CHILD_ROLE_HYP.{child} rests on the child's lock set (CHILD.{child}.locks). CHILD.{child}.roletest reads CHILD_ROLE_HYP.{child} and emits CHILD_ROLE_RESULT.{child}. MAP-CHILD needs those certificates on one version and the file's exact per-item score archive or separately authorized audit archive, with the same family's parent paths on matching semantic item IDs; a parent's complete map and another family's certificate never substitute, and MAP-CHILD stays open if any required evidence is missing; a gauge plus a path check is not a child map, and no child is closed on its parent's proof. MAP-1BIT stays the damage trophy of D11 on the preregistered covered parent inventory, with incomplete parent coverage reported; a one-role exploratory audit is neither MAP-GAUGE nor a full MAP-1BIT. MAP-GAUGE binds both released-file instances; an early partial gauge is reported without the full predicate. D11 sets what MAP-1BIT certifies. Its full form needs an intervention-validated parent inventory (B8 on the sites concerned), with its version named in every denominator. Each role is scored on two axes, its mechanism and its function, mapped to the six states by a declared rule; unknown or underpowered is unresolved, never lost.

For each child's six-level map, the separate CHILD.{child}.wirecheck model task uses its own validated role-set evidence, site universe, exact native structure and held-out D, with its child's own numerical floor and scoped map authorization. CHILD.{child}.wiring may pass only from that actual measured, complete semantic coverage proof, not a structure or role status. MAP-CHILD joins this proof with its own joint closure, complete site set, paths and damage gauge: MAP-CHILD.{child} rests on CHILD.{child}.wiring, its structure and floor (CHILD.{child}.struct), CHILD.{child}.joint, CHILD.{child}.allsites, its paths (B10model.{child}) and its gauge (B11.{child}). This does not enlarge the separate MAP-1BIT/D11 partial-atlas damage-audit trophy.

#### B12. Map weights for the map-guided race (hand-off X4)

- **Goal:** hand Track A validated map roles as weights and targets for the map-guided race (X4).
- **Rests on:** row C164; `../research/batch-15-comparison.md`, sections 2 and 3, with influence weights fitted only on D's effect-weight split, never on the reserve (its consensus 20 erratum); ideas I44 and I45; `shared-rules.md`, section 5 (X4 as a local causal certificate per validated role).
- **Work:**
  1. Freeze the dictionaries, the effect weights and the intervention targets for the layers Track A's race uses (`conversion-track.md`, A4.6), from roles that passed check 4.
  2. Supply matched random directions of equal number, norm, frequency and sensitivity, with matched search exposure, for arm D; shuffled weights for E_shuffled; random targets for F_random.
  3. Effect weights come from D's effect split only, locked before use; a selection law fitted on that split is distinguished from descriptive importance weighting. Each X4 receipt binds the exact D split, artifact, role certificate, perturbation type and evaluation call count; a D panel reused for repeated guided calibration is no longer independent validation. They may be fixed functions applied to T, never copies of D's activations or prompts in training. No R, V or recovery-derived data enters. State the subset's coverage and its unresolved roles.
- **Outputs:** `results/map/x4/`, one certificate per role.
- **Passes when:** each X4 is a signed-off local causal certificate with exact parent and model hash, hook, basis and version, role and effect-split ancestry, effect uncertainty, the frozen weight or target function to be computed on T, the known failure domain, and matched, shuffled and random controls. Track A's loader verifies hashes, dimensions, hook semantics, a derivative and finite-difference fixture and the control generation before enabling the arm. B12 emits one X4_READY per role as soon as that role passes.
- **Depends on:** B8.role for that role, admitted D (effect weights from D's effect split only) and the map run authorization. It waits for no complete map, no other site and no damage audit.

#### B13. The LFM family

- **Goal:** take LFM2-1.2B and LFM3-1.7B to the same six-level finish with the frozen procedure.
- **Rests on:**
  - first, 3B to 3D;
  - second, 3C to 3E;
  - `../research/batch-15-comparison.md`, section 3, items 6 and 7;
  - `../../PLAN.md`, rows C142 and C161.
- **Work:**
  1. **Freeze the procedure** before its team can access any target measurement capable of shaping it, independent of Qwen's semantic completion. A separately authorized, isolated scorer may run earlier as D14 provides, with neither results nor result-dependent metadata exposed to this map procedure or to Qwen selection. The first structural version does not wait for B4p or B4.basis, and rests on the native implementation's verified common interfaces and the separately approved structural adapter (B3 and B5native), records only B4p's status receipt at dispatch, not its model measurement bytes (the exact scoped terminal status certificate when one exists; PENDING when none has been issued, UNAVAILABLE only with its scoped terminal certificate), and never waits for any Qwen site closing; and it freezes a version of the method and adapter, never a Qwen concept vocabulary claimed universal; independently frozen LFM dictionaries are permitted under D10. The structural method version is frozen before the map and audit team reads any target measurement that could shape it; this is an information barrier, not a dependency of F2, and it need not precede an isolated Track A target score the map team cannot access. Exposure to target measurements is recorded in later method versions. New family role discoveries stay target-local. The first frozen version covers the structural and measurement stages (B1 to B4); each later version of the closure method from B8 is frozen and applied as a new version:
     - the role ontology;
     - the hook semantics;
     - the dictionary width rules from native dimensions;
     - the sparsity and stopping rules;
     - the corpus rules;
     - the alignment protocol;
     - the causal thresholds;
     - what to do with a poorly reconstructed target dictionary.
     What carries across is the procedure, not Qwen's coordinates.
  2. **Pin each LFM parent** and run B1 to B3 on it. Sites are counted from the files: LFM2-1.2B has 32 (16 feed-forward, 10 convolution, 6 attention) and LFM3-1.7B 48 (24 feed-forward, 13 convolution, 11 attention), with norms, gates, embedding and cache in the structural ledger. LFM2's query and key gains, LFM3's head gates, post-sublayer norms and window masks get their own operation IDs and parity fixtures.
  3. **Short convolution, exactly from the weights.**
     - y_t = W_O[C_t ⊙ Σ_r k_r ⊙ B_{t−r} ⊙ X_{t−r}], with 3 taps in LFM2 and 7 in LFM3.
     - The tap order is checked against the library's cross-correlation storage before any role is assigned to a tap.
     - The Jacobian is checked by finite differences on real weights.
     - The B, C and X branches are kept as separate variables.
     - The rolling cache is a node of the graph, checked at chunk and document boundaries.
  4. **Attention, MLP and convolution bases.** A family may separately fit attention, MLP and convolution semantic dictionaries from its own compatible admitted activations as an optional overlay outside its mandatory native route, since none is published. Fitting or inspecting an overlay that entails model execution is permitted only under a separately registered typed operation and approved campaign (D2), with exact parent or child and dictionary operands, fitting-data admission and split, hook, site, version, own numerical floor and a separate held-out compatibility check. Native discovery declares no dictionary fit and no present native template authorizes such unregistered overlay work. Where an overlay contributes to a claimed role, the role requires that actual evidence and compatible basis; the optional overlay itself is not a trophy prerequisite. The analogous optional child overlay follows B11. If a future overlay has no registered declaration, it needs one before it can execute, not an implicit background job. Add LFM3's sigmoid head gate as an input-dependent multiplier, and its normalization after every sublayer. The short convolution is its own mapped site: native contributions by tap and channel, explicit B, C and X interactions and state, with optional convolution-specific semantic bases and residual dictionaries under the separate overlay rule and with conditional roles under the same intervention contract. The equation of item 3 is an idealization; the actual branch projections, bias, tap order, norm and cache must match the pinned implementation before a role is attributed. Jacobians, masks, prefill against incremental replay, and window and cache boundaries are validated.
  5. **Align with Qwen** on raw text character spans, never token IDs, with token-boundary differences and context-window coverage stated. Report algorithm transfer, role correspondence, effect equivalence and retention transfer separately. A role absent in the LFM parent is not imposed from Qwen.
  6. **Family certificates, then the finish.** Each LFM family uses one common, versioned effective-parent registry entry (graph node A5.{family}.pin: raw revision, head policy, graph, tokenizer, native thinking-off rendering and cache protocol), shared with Track A; Track B verifies parity independently and never silently creates a different parent, and a mismatch blocks only that join or defines a separately labelled non-comparable map. Each family has its own admitted D manifest (ADMIT_D.{family}) binding common clean document identities to its own tokenizer, span, position and split hashes, with family-specific generated descendants screened separately; aligned comparison across architectures uses raw spans and source document IDs, never token-ID-specific fitted dictionaries. For each family, freeze an architecture adapter, byte inventory, parity fixtures, native ledger, floor and site inventory (B13.{family}.struct). Separately freeze role, site and path-test locks from that family's own pilot under D12 (B13.{family}.rolelock, sitelock, pathlock). The same declared method and acceptance semantics apply; no Qwen certificate or Qwen numerical floor validates an LFM computation. A family role-test campaign (B13.{family}.roletest) emits a role result before the family role predicate (B13.{family}.role) is considered. Family discovery (B13.{family}.disc and .discmodel) emits the family's registered role hypotheses (ROLE_HYP.{family}); B13.{family}.roletest reads ROLE_HYP.{family}; B13.{family}.roletest emits the family role result (ROLE_RESULT.{family}); B13.{family}.role reads ROLE_RESULT.{family}; and ROLE_HYP.{family}, ROLE_RESULT.{family}, B13.{family}.roletest and B13.{family}.role each rest on the family role lock (B13.{family}.rolelock). A family atlas receipt enumerates the exact validated roles and connections, unresolved parts, coverage denominators, parent, graph, site, panel and version hashes, and effect controls. Partial family certificates are emitted as soon as they pass, without waiting for site or whole-model closure, so Track A's LFM files can be audited by their family's B11 inside the family-map context as they arrive. Then take each LFM parent to the finish of section 1 through separately emitted certificates, even when one campaign implements several stages: the complete role set against the family's frozen contribution inventory over its closed site universe (B13.{family}.roleset, B13.{family}.inventory, SITES.{family}), post-role semantic wiring tests (.wirecheck) over the whole compatible site and operation universe and the exact validated wiring predicate (.wiring), never a role-set or structure status as a substitute, every site closure and their complete-set join (.sites, .allsites), joint closure and widening (.joint) and paths. The family chain, stage by stage: B13.{family}.struct rests on the shared freeze (B13freeze); B13.{family}.atlas reads B13.{family}.role; B13.{family}.atlas emits PARENT_ATLAS.{family}; B13.{family}.roleset reads B13.{family}.role and B13.{family}.inventory; B13.{family}.sites reads B13.{family}.roleset and the site lock (B13.{family}.sitelock); B13.{family}.allsites rests on B13.{family}.sites; B13.{family}.joint rests on B13.{family}.allsites; B13.{family}.wirecheck reads B13.{family}.roleset; B13.{family}.wiring rests on B13.{family}.roleset and B13.{family}.wirecheck; and B13.{family}.paths emits PARENT_PATHS.{family}. B13.{family}.rolelock, .sitelock, .pathlock, .disc, .discmodel, .roletest, .inventory, .atlas, .wirecheck, .sites, .joint and .paths each rest on the family's structure and own floor (B13.{family}.struct); B13.{family}.disc, .discmodel, .roletest, .wirecheck, .sites and .joint each also read the family's admitted D (ADMIT_D.{family}); and B13.{family}.inventory, .wirecheck, .wiring and .allsites each read the family's site universe (SITES.{family}). Family map work runs in its own family-map context, separate from open Qwen development, with its own registries and safe structural receipts. Target structural facts from the file, the pinned architecture code and preregistered correctness and parity fixtures may cross into the frozen graph adapter. Measurements of the target's learned features, activation distributions, sensitivity, D quality, convergence, causal effects or benchmark paths are family-map private and never enter Qwen selection or the primary transfer recipe, unless the exposure is declared and that version is not the untouched primary. No family semantic result flows to Track A until both registered first transfer requests have terminal dispositions and the approved release rule applies. A correctness fault prompts a versioned correction tested on Qwen and both targets, and no original result is overwritten. The LFM parents' ruler generations for their benchmark paths are produced by the evaluator into the audit context under a separate audit approval (graph node AUDIT_AUTH_LFM), sealed from Track A on the same terms.
  7. **The sealed audit, per family.** LFM_AUDIT_LOCK (graph node B13.{family}.lock) freezes the pinned parent and effective graph, the native thinking-off template and mode-break policy, item and sample IDs, the full ten-task scorer version, seed streams, precision, termination and parser, and the family's non-R preflight and parity fixtures. The common ruler protocol is frozen before any audit generation; F0 is Qwen-specific, so the family lock shares the ruler build's task and aggregation contract rather than waiting for F0. B13.{family}.lock rests on the family structure (B13.{family}.struct), the scorer build (A1.3build), the opaque ruler-manifest identity (RULER_ITEMS.pub) and D4. Scorer integrity and repeatability are verified for the family before the archive counts as evidence. An evaluator install is not this lock. LFM_PARENT_GENERATIONS (B13.{family}.gen) needs this lock (B13.{family}.lock), actual pinned LFM parity, the evaluator, AUDIT_AUTH_LFM and an exact evaluation authorization. B13.{family}.gen emits the family parent's sealed generations (PARENT_ARCHIVE.{family}). LFM_PATHS (B13.{family}.paths) consumes that immutable archive (PARENT_ARCHIVE.{family}), a frozen path-atlas version, the family's own path lock (B13.{family}.pathlock), the family role certificate covering the claimed traces (B13.{family}.role), the installed path-audit context (AUDITOR_READY), the family audit approval (AUDIT_AUTH_LFM) and a scoped map authorization. Partial traces may start early; a complete paths predicate needs every required item, token and intervention. MAP-LFM joins all six levels, paths and joint closure for one compatible family and map version, with no dependency on F2, T4 or the other family's map. MAP-LFM2 rests on B13.lfm2.wiring, .allsites, .joint and .paths; MAP-LFM3 rests on B13.lfm3.wiring, .allsites, .joint and .paths. Changes made after viewing protected paths stay in the isolated audit lane; a revised general method is tested on fresh evidence.
- **Passes when** (per model): the structural procedure and architecture adapter are frozen before target measurements, and each later causal-method version is frozen separately; the stored tensor inventory, graph operations, norms, head groups, gates, tap order and cache are verified against the pinned LFM runtimes; family-specific D12 strata, thresholds and site count are frozen before confirmation. Structural completion earns only its waypoint. MAP-LFM2 and MAP-LFM3 each need their own complete, compatible six-level evidence, including independently authorized benchmark paths and joint closure, the same finish as MAP-CLOSED.
- **Outputs:** `results/map/lfm2/`, `results/map/lfm3/`.
- **Depends on:** B3 and B5native for the first structural procedure version (B13freeze), which rests on the native interfaces only: it neither reads nor waits for B4p's measurement evidence and only records B4p's scoped status receipt as item 1 describes. Each family's structural stage (B13.{family}.struct) needs that freeze, the family's effective-parent pin (A5.{family}.pin), its admitted D (ADMIT_D.{family}), its site universe (SITES.{family}) and the map run authorization; the sealed audit and paths follow item 7. It never waits for Qwen's sites to close; LFM3's map never waits for LFM2's; and Track A's lock F2 never waits for it.

## 6. Stop rules

1. **Failed check.** A step stops and reports when its acceptance check fails or an input does not match its manifest. A result that contradicts section 4 is investigated, not suppressed.
2. **Unconfirmed dictionary.** No dictionary is used whose checkpoint, hook and gain convention are not confirmed.
3. **No hidden error terms.** No number is reported with error terms silently restored. Every result states whether residuals were removed, frozen or kept.
4. **Benchmark separation.** No ruler item is read in development. The parent's pinned generations are read only in the audit context under its approval (B10), and a 1-bit model's only after X5. No reserve item is ever read.
5. **No count from one seed.** A count of roles from one seed alone is not reported as a count of roles. A raw count of dictionary entries is an engineering fact and may be reported as such.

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
| Idea I44, the sign-level loss map | B11, B12 and A4.6: a causal sign-influence arm with signed local sensitivity, finite packed flips, matched random and magnitude controls and interaction tests; uncovered edges reported, never an exact role footprint claimed (`../ideas.md`, section 3) |
| LFM maps | B13 |
