# 284130deff3a5ff747d28411624d8fc0bc0f225b

# 1 Bit Summit: independent review of the revised original plans

## 1. Verdict

**Approve the architecture and start independent foundation work. Do not authorize autonomous training or award a closure trophy under the current wording.** This is a review of the revised first reviewer's plans in the supplied archive, not a review of my separate independent plans. The revision is a meaningful improvement over 1629d1a. It adopts much of the previous counter-review and second look, including the alternative-start race, coordinated sign repair, native graph as the map skeleton, early map hand-offs, explicit failure branches and the full six-level finish. These are changes in engineering, not just documentation.

The first reviewer also correctly distinguishes a genuine written dependency from a deadlock that could result from reading the pages sequentially. The distinction matters. The older S4 specification already excluded ruler items. I withdraw that portion of my previous objection; the present concern is to make the merged S4/B4 hand-off's split and access contract explicit.

The remaining problems fall into three categories:

- P0: defects to fix before the affected operation is authorized. They can invalidate evidence, make a job impossible to specify, or create avoidable dependency stalls.
- P1: engineering improvements to implement before the corresponding race or closure campaign, rather than wait for a failure.
- P2: corrections to reporting and numerical interpretation. They do not stop independent work.

No new model result exists. I did not run a model, train a dictionary, score a benchmark, change the repository, or open a protected test item. The attached checks are static and mathematical only. No external research was necessary to establish the document-level conflicts. Research claims cited by the plans are not re-certified by this review.

## 1A. Source and reading register

The supplied ZIP has 277 entries, passes ZIP CRC checks, and its archive comment gives the full hash above. This verifies the identity declared by the archive, not an independent cryptographic reconstruction of the Git commit object. All findings refer to this archive. The earlier supplied 1629d1a archive was available and its three plan files were compared with the current versions. The SHA-256 manifest in this package records the exact bytes used.

| Source | Reading | Role |
|---|---|---|
| docs/plans/shared-rules.md | Read in full, lines 1-181 | Authority, protocol, hand-offs, D1-D8 |
| docs/plans/conversion-track.md | Read in full, lines 1-577 | Track A, all steps and trophies |
| docs/plans/map-track.md | Read in full, lines 1-485 | Track B, all steps and trophies |
| docs/research/plan-review-comparison.md | Read in full | Accepted and rejected prior objections; odds |
| docs/ruler-spec.md | Read in full, lines 1-169 | Old ruler and rewrite requirement |
| docs/trials.md; docs/ranked-work.md | Read in part | Trial dependencies, M1-M4, historical instructions and experiment ranking |
| PLAN.md | Read in part, sections 1B, 6 and 10 | Owner's map ruling, statistics and open decisions |
| docs/specs/s1-tool-data-screen.md; docs/specs/s4-damage-map.md | Read in part, relevant screen and S4 sections | Data exclusion and diagnostic preflight |
| Earlier counter-review at 1629d1a | Read in part, revised dependency design and prior odds | Compare previous conclusions, not a new source of policy |

The scope is review of the revised original execution plans, not a repeat of the entire earlier research brief or a comparison against my independent alternative plan. I have not independently completed every companion register, historical paper, or source code audit. File and line citations below are local to the reviewed archive; readers can use the manifest and the original files to check them.

## 2. What the revision fixed

| Prior issue | Revised location | Verdict |
|---|---|---|
| Ruler failure categories choose training text | Shared §3; A1.3 lines 222-224 | Corrected in principle. Actual access isolation remains necessary. |
| Old registers override newer decisions | Shared lines 8-12 | Corrected. Important because old trials still contain contradictory instructions. |
| T1 depends on native runtime support | A1.2 lines 185-190 | Correctly separates T1a/b/c and permits reference science. Payload identity still needs a precise contract. |
| Historical score mismatch treated as integrity failure | A1.3 lines 214-221 | Corrected. No tuning to published 70.2%. |
| Pilot on ruler results | A1.4 lines 231-246 | Corrected conceptually; optional T2 pilot creates a possible lock-order problem. |
| Single start assumed best | A4.4 lines 447-469 | Corrected substantially. Early filtering still assumes ranking stability that has not been measured. |
| Single-flip local optimum | A4.4 arm Q | Strong addition. Must use an optimization split rather than repeatedly accepting updates on held-out development text. |
| Arbitrary budget cap | A4.4 stages | Corrected. Early screens now checkpoints, not absolute ceilings. |
| One view misrepresented as three | Shared X3a/X3b; B4/B11 | Corrected. B11 still needs an explicit validated inventory gate. |
| Full-map closure missing benchmark paths | MAP-CLOSED; B9/B10 | Corrected. Parent path access still coupled to a conversion freeze. |
| Constant residual loophole | Map §3C | Corrected through zero removal and named offsets. Statistical and domain claims still require tightening. |
| Exact graph postponed until dictionary failure | B5 lines 290-292 | Corrected. Native graph is now the permanent skeleton. |
| Map waits for every site before delivering usefulness | B8/B12, X4 | Corrected. Early validated subsets reach conversion. |
| Widening assumes one perfectly detectable role | Map §3F | Formula corrected. Its assumptions and sequential use not yet enforceable. |
| T7 original interval interpreted as prediction interval | Shared D7 | Corrected as a proposed owner choice. Separate replay and scientific replication. |
| Recovery and formula boards merged | A §4 | Corrected. Preserve experiment provenance and do not use released student bytes as parent-only targets. |

The comparison document records the first reviewer's objections to overengineering the scorer firewall. I agree that many separate files are unnecessary. I disagree that sealing outputs only until a recipe is frozen is sufficient for a continuing multi-rung scientific program. This is an evidence-integrity issue, not a preference for more infrastructure.

## 3. Shared rules: remaining amendments

### 3A. P0: a freeze is not the same thing as permanent isolation

Evidence: shared §3, rule 3; X5; A4.5; B10. Ruler outputs are available after one recipe freezes. A later cycle can still adapt to earlier ruler outputs. On a public, reusable ruler, reading the raw results, explanations, or even a detailed diagnostic aggregate can influence the next challenger. Alpha spending handles repeated testing under an appropriate fixed hypothesis or independent evidence process; it does not automatically undo adaptive reuse of the same labeled sample.

This is more serious than someone deliberately cheating. Both agents are tasked with solving the next obstacle. Giving them the failures of the exact examination they must later pass makes leakage a natural consequence of following the project goals.

Paste-ready addition to shared §3:

> The development view contains only T, its approved optimization/calibration subsets, D_development, V and permitted D-derived hand-offs. R and H are held by a scorer/evaluator role with an explicit read allowlist. A freeze grants the scorer permission to score a specified file; it does not grant the training or selection agent read access to item results. Track B's protected path analysis runs in a separate task context and publishes to an evidence-only location that cannot be consumed by feature training, effect weights, or X4. Public release of protected artifacts is an owner decision. After such release, any development agent or reviewer exposed to them declares that exposure. A new recipe influenced by R can still be scored on R for the historical ladder, but independent confirmation requires a fresh H panel never used for development. Do not describe that panel as the original ten-task ruler. R and H scores are reported separately. No scorer-derived output crosses into a live development branch except the predeclared evidence-only verdict needed to manage the trophy ledger.

Operational implementation can be simple: two directories or worktrees, separate evaluator process/context, an allowlist, and a hash-based manifest. If both work on the same owner's machine, filesystem permissions can strengthen this. A public benchmark cannot be made secret by permissions; prior exposure must be declared. The goal is to prevent project-generated outcomes from feeding choices, not to claim that the teacher's pretraining is contamination-free.

A1.3's question-level correlation between PrismML models is a nuisance-statistic use, not a candidate score. If needed, let the evaluator expose only the predeclared variance summary for sample size, with no item-level data or directional differences. Do not treat the result as a selector or evidence about a new recipe's seed spread.

### 3B. P0: formalize the split and authorization service, not just filenames

Evidence: shared §§2C, 3, 7, 8. The revision's run.json and six result states are excellent. A rejecting checker is not yet defined by the plans: which schema, what exact missing-value conditions, who holds the hashes and where approval lives? A run can have syntactically valid but unauthorized inputs. Data sources may share derived text without byte-identical source documents.

Paste-ready addition:

> Before a first job of each type, commit a job schema and a gate checker with negative fixtures: unauthorized split, stale revision, unknown source, missing owner approval, changed recipe hash, mismatched seed, unapproved runtime, duplicate attempt, and unauthorized hand-off. Validate dependencies and authorization separately from value types. A run's declared data access is checked against its role, and the reader refuses unlisted inputs. The data steward alone runs the contamination screen against R. It emits an exclusion decision and opaque IDs, not test prompts or near-match excerpts. Track source ancestry, translations, templated variants, code tests, tool schemas and generated descendants together. Record screen recall on planted variants, unknown provenance and quarantine status. The screen is not a proof that no paraphrase exists.

Approval of drafting (D2) is not approval to run. Map dictionary training, local labelling and interventions also require explicit run-class authority. Let the owner approve a frozen campaign and its branching rules once; agents can then execute every authorized branch without requesting permission for each permitted repeat. The existing D2 individual-run requirement otherwise creates an owner question for every new model job. This proposal is an approval-policy change, not assumed approved.

### 3C. P0: resolve lock sequencing

A1.6 lists F0, F1, F2 together. A1.3 does not list F0 as a dependency. A2.1 requires a configuration check before F0, and A2.3 may change the ruler's arithmetic. A1.4 permits a T2 floor as a pilot input, while T2 requires F0. Implementing the numbered steps as one monolithic preregistration can create a cycle; this is a conditional interpretation, not a claim that the revision explicitly contains a cyclic DAG.

Paste-ready text:

> A1.6a writes F0 before the first R output: parent identity, format fixture checks, S2 configuration, runtime preflight on non-R text, scorer fixtures, data/access rules, estimands, baseline schedule, margins and retry rules. A1.6b writes F1 after pilot and before candidate comparisons: candidate design, stage rules, query limit, seed counts and selection procedure. A1.6c writes F2 on the qualifying Qwen recipe before any LFM target result. Do not require future locks to exist to complete an earlier lock. A1.4's initial V_pilot uses two fixed files available without T2, or runs after F0 and T2. A later change creates a new version and never changes an earlier manifest.

### 3D. P1: clarify artifact flow and resource priority

X0 and X1 are proper shared dependencies, but byte inventory must not wait for an unrelated machine choice (B1 currently lists D1 while shared D1 says the opposite). X2 currently covers every file produced or scored, including possible intermediate checkpoints. The map agent should accept immutable, deduplicated file IDs and a priority queue; no checkpoint should be silently dropped. The full-map requirement remains for every in-scope packed file. An unresolved backlog is not complete mapping. X3a and X3b must name the same model hash, dictionary versions, inventory version, strata and split. X4 must contain D_effect provenance, causal validation and compatible tensor/hook IDs, not merely a ranked feature list. X5 must distinguish parent evaluation authorization, frozen candidate authorization, and the actual protected generation archive.

### 3E. P1: owner decisions and executable answers

The existing eight decisions are sound as gates. My recommendations remain:

- D1: Track A M5 Max and Track B Mac Studio, conditional on actual capacity and availability; static work on either. Neither machine's measured memory is a veto on the scientific objective.
- D2: approve specifications now; consider campaign-level run authorization with locked branching rules. All actual training and evaluation still await explicit approval.
- D3: approve the five recorded items, with exact LFM short-group layout in the codec schema, 90% design power, and margins treated as claims rather than targets to tune toward.
- D4: keep the ten-task macro ruler, rule-only primary extraction, five independent runs minimum, and ternary as a named optional separate operating point.
- D5: use the proposed three raw task points against both anchors, with no post-result relaxation.
- D6: option 1, absolute rungs; additionally report genuinely confirmed five-point incremental gains separately. Neither predicate substitutes for the other.
- D7: option 2, replay plus independent replication. Define the equivalence margin, the same-environment replay contract, and cross-platform tolerances before running.
- D8: if stored head differs, freeze the actual teacher graph and permit fitting one student tied matrix to both roles. Do not pretend the two original tensors were equal.

Additional policy decisions to record explicitly: evaluator segregation and release, permitted calibration/optimization sets, owner approval of quantitative closure scope/detection thresholds, minimum useful role size and evidence policy. These are not decisions agents may improvise after seeing a result.

## 4. Track A: every step judged against execution and trophies

### 4A. Foundations

| Step | Verdict | Required answer or amendment |
|---|---|---|
| A1.1 | P0 amend | Record original serialized tensor identities and actual effective teacher graph separately. If D8 permits a two-matrix teacher, A1.2 must accept the explicit conversion from two source tensors into one student parameter, never silently tie the source. X0 byte checks do not wait for X1. |
| A1.2 | P0 amend | Separate raw importer/exporter (lossless round trip of actual release) from canonical strict writer. A released file may encode zeros with arbitrary signs or have different tensor types and metadata. Do not require canonicalization to preserve all original bytes. Explicitly list every legal tensor layout, endian order, type, alias, zero-sign rule, alignment and folded parameter count. T1c uses actual upstream loader and generation with a strict file, not an approximating higher-bit repack. |
| A1.3 | P0 amend | Run F0 first. Separate native arithmetic compatibility from dense reference scores. Specify stochastic GPQA seeds per item and sample, determinism predicate, scorer fixtures for full BFCL v3, every required dataset revision and subset weighting. Baseline outcomes sealed. Historical comparison diagnostic only. |
| A1.4 | P1 amend | Write V_pilot and V_select independently of R and pilot on fixed files. Use a third V_audit panel or candidate-family holdout for actual selector regret. Do not use the same outcomes both to tune a selector and certify its regret. Query limits include all stages, recovery branches and optimizer selection. |
| A1.5 | P1 amend | Cache sampled teacher token IDs as an unbiased estimate of cross-entropy over fresh draws at fixed prefixes; not a literal estimate of KL without teacher entropy. A frozen finite cache can be overfit. Compare resampled, full and fixed sampled targets; verify cache keys include exact teacher, tokenizer, prefix, positions, temperature and sampling law. Screen generated continuations before reuse. |
| A1.6 | P0 amend | Split into F0, F1 and F2 as §3C above. The named approvals and exact test schemas must precede affected jobs. |
| A1.7 | Approve with P1 | Measure actual full latent forward/backward/export, peak memory and throughput; compare blockwise gradient strategy, checkpointing and offload. Do not change objective or permit hidden higher-precision exported weights to accommodate memory. No quality selection. |

A1.2 needs an important explicit distinction. A bitwise round trip of a release's whole GGUF container can require preserving metadata, tensor order, padding and unused bytes. Re-encoding a decoded tensor with zero scale cannot recover arbitrary original sign bits. A zero group with all ff signs and one with all 00 signs decode to the same zeros but differ bytewise. Therefore T1a should use a lossless import representation with preserved raw payload and metadata, and test decoded values plus byte reproduction separately. T1b requires canonical strict representation and rejects malformed strict output. A comparator that is not strictly conforming may still pass lossless import. Do not count the import as a strict result.

Packer predicate for a legal g128 group: 16 sign bytes plus 2 FP16 scale bytes. For a nonnegative finite canonical scale, verify every sign index and endianness with all one-hot sign fixtures. Verify round-to-nearest-even around FP16 ties, subnormal and overflow. Validate payload count using logical groups, not file-size division that includes metadata. A full-precision gain or duplicate tied matrix is a separate artifact type. For LFM, explicitly implement D3's tap-major kernel and Q/K-tail pooling, not a blanket rejection of every non-128 row. No stock-runtime fallback earns T1c.

### 4B. Released-file diagnostics and recovery

| Step | Verdict | Required answer or amendment |
|---|---|---|
| A2.1 | Approve with P1 | Split configuration preflight (before F0) from descriptive scale/sign forensics. Coordinate mismatch is an error or a declared model difference, not evidence of a training recipe. |
| A2.2 | P1 amend | A small sorted grouping improvement on other models does not prove the legal search on this model is exhausted. Separate unrestricted permutation oracle, legal offline gauge, and actual strict performance. A grouping gain may be diagnostic even when it cannot ship. |
| A2.3 | P0 split | Runtime preflight on non-R data before F0. S4 proper after identity and parity, using its exclusion manifest and D-only shared probes where merged with B4. Do not wait for the full map or X3b. Narrow margin loss and early divergence are hypotheses; interventions distinguish actual causes. |
| A2.4 | Approve with P1 | Re-tying formula is correct only for shared signs and diagonal sensitivities. Joint refit with full covariance or local functional objective when coupled; run a scale-rounding control. Block swap includes sham swap and reverse swap, compatible coordinate test and compensation. |
| A3.1 | P1 amend | Explicit released-file strict projection first, if any normalization gains or embedding representation differ. A scales-only arm must state whether its gain signs and scales are frozen, and the anchor must be the actual projected strict file. Test a joint scale solve with both input/output sensitivity as a challenger to ordinary scale gradient updates. |
| A3.2 | P1 amend | Equal-exposure and equal-flip-rate comparisons answer different questions. Treat them as two estimands, not one simultaneous matching constraint. Compare conventional STE, gated/smooth, and explicit discrete repair where the representation allows. Record the rate and direction of sign movement, packed end-to-end loss and effect of scale refits. |
| A3.3 | Approve with P1 | State the exact on-policy loss, behavior policy, importance weighting if any, prefix alignment, generation stop, filter and token accounting. Compare early and late on-policy at matched exposure and logged teacher calls. Never move released-file learned weights onto formula board. |
| A3.4 | Approve with P1 | Include the immediate strict projection loss as its own result. If below the predeclared prioritization bound, continue; if above it, keep a later repair branch instead of claiming the initializer is fundamentally useless. |

The recovery board is a useful opportunity to earn an actual product rung while building a parent-only formula. It is not a substitute for transfer. A result learned in the recovery experiment can motivate a publicly specified mechanism for the parent-only race, provided no released model weights, student activation targets or student-generated training trajectories derived from that model enter the parent-only line without declaring a different lineage.

### 4C. Formula board and the strongest engineering route

| Step | Verdict | Required answer or amendment |
|---|---|---|
| A4.1 | Approve with P1 | Run group-mean RTN and covariance scale solve as the two canonical floors. Optional exact-gauge and folded variants are separate no-gradient initialization diagnostics; report the data used to fit them. Define calibration matrix damping, singularities, constrained solve tolerance, zero-scale handling and exact FP16 recheck. Neither awaits recovery. |
| A4.2 | P1 amend | Compensating start P1 is useful, not entitled to dominate. Its sign-change stop must also report packed loss and legal scale convergence. Add a controlled bidirectional repair sweep and tied-role conflict metric. Do not wait for all small pilots, only the two settings it actually needs. |
| A4.3 | Approve with P1 | Each pilot states its question, pinned small parent, outcome-to-setting mapping and non-removal rule for 1.7B. Reproduce the proxy only as engineering. Pilot-derived cuts are not proof of performance at 1.7B. |
| A4.4 | P0/P1 amend | Define the complete design, paired stage schedule and independent confirmation before the first comparison. Do not eliminate an initializer solely by ranking under plain STE; initialization and optimizer interactions are a core scientific question. Q arm must not use held-out D as a per-move optimization objective. See below. |
| A4.5 | P0 amend | Make the attempt family, fixed R/H roles, run counts, multiple attempts and anchor choice executable. Lock the recipe before training fresh. The protected evaluator returns a ledger result, not repair instructions. |
| A4.6 | P1 amend | Add a map-guided sign-level repair arm and effect-targeted initialization arm beside feature loss, with matched native-sensitivity, random sign, shuffled-map and equal-budget controls. Validate X4 subset and do not wait for entire T3 or map closure. The first matched test estimates marginal contribution of map information; the next integrated recipe can combine successful components. |
| A4.7 | Approve with P0 statistical fix | 99% contrast is correct. Use the approved error budget and joint task guard. The capacity experiment cannot veto a directly confirmed result. |

The revised A4.4 already adopts P0 (two floors), P1 (compensating), P2 (cyclic repair), and P4 (gauge/fold), plus Q. These are meaningful. The missing engineering improvement is to test the most important interactions without prematurely deleting a method because its cheap baseline was weak. First compare a sparse crossed design in which every initializer meets at least two qualitatively different optimization mechanisms (one latent, one discrete or compensated). Include direct activation-aware sign-and-scale fitting as a distinct start, not just scale optimization with RTN signs fixed. Use common random numbers and matched examples. Retain a champion from each mechanism until the preregistered extension test has enough evidence. If a late winner requires a new start, that is a new candidate version, not a forbidden departure from the race.

Paste-ready text for Q:

> Candidate sign sets are proposed and evaluated on an authorized optimization subset of T or on a disjoint T_inner validation subset explicitly classified as adaptive development, not on D, V_select, H or R. A group-scale refit solves the coupled constrained objective over all touched scales and checks legal FP16 values. Record local quadratic improvement, whole-model teacher-output objective, per-role conflict, accepted/rejected flips and deterministic tie rule. Screen only fixed packed checkpoints on D_development, use V_select only at scheduled selection gates, and keep V_audit independent. Compare k=1,2,4,8 and extended interaction search with equal-scale-refit controls; extend only through the locked branching rule. Never declare global optimality from one local minimum.

For the tied matrix, let b be the sign vector and H a positive semidefinite calibration covariance. For one uncoupled group, minimizing (w-sb)^T H (w-sb) gives s*=max(0,b^T H w/(b^T H b)) when the denominator is positive. For multiple coupled groups the joint objective contains B^T H B; independent group scales are not generally optimal. A zero denominator means the local objective is insensitive, not that an arbitrary scale is functionally equivalent. Recheck in legal FP16 representation and verify on whole-model output. For input and output roles, use the combined objective, report separate residuals, and test a jointly fitted start against sequential fitting. This directly targets a plausible obstacle to T4. It is not evidence that one recipe already wins.

Do not let the 135M proxy determine which Qwen route exists. Neither the published size nor the one-seed 48% accuracy result certifies the best 1.7B initialization. The owner has explicitly said time and compute do not exclude a route. The revised text correctly permits extension, but the phrase "strongest starts are then crossed with strongest optimizers" must not silently eliminate an interaction.

### 4D. Transfer, replication and release

| Step | Verdict | Required answer or amendment |
|---|---|---|
| A5 | P0 amend | Split F2_plain from F2_map. Plain transfer requires a qualifying Qwen freeze and declared adapter procedure, not a completed map-procedure campaign. Freeze both targets together. Implement and score strict no-training floors for each after freeze; the current A4.1 claims a floor for each parent but A5 has no explicit action. Use LFM2-350M only for mechanical verification. |
| A6 | P1 amend | T7a bit-for-bit reproducibility on a declared environment, T7b independent statistical replication with predeclared margin and sample size. Release manifests, exact dependency hashes, scorer and proof records, with owner authorization. A stronger later Qwen recipe can receive a new transfer version, but prior LFM outcomes never choose the frozen target recipe or erase primary failure. |

The revised A5 properly prohibits LFM2 results changing the version applied to LFM3. It still ties F2 to B13's map-procedure freeze via A1.6 line 289. B13 need only freeze its procedure, not finish the map; therefore this is not a demonstrated dependency deadlock. It is an avoidable governance dependency if the plain recipe does not use any map input. Split the locks. If the owner requires the map procedure to freeze first as an administrative rule, produce that static specification early independently of B8/B9. Do not let a semantic-map problem suspend a valid conversion experiment.

For T5, specify both same-numbers and frozen adaptive algorithm claims and do not select the label after outcomes. Non-inferiority, equivalence and superiority are separate. Report actual same-mode parent denominator and mode-break behavior without dropping examples. The lower confidence bounds of Qwen and LFM floor are gates, not post-hoc quality targets. Publish each family's own no-training strict floor, the exact original-versus-folded denominator, and diagnostic arms only after primary frozen outputs are recorded. An LFM3 result remains a distinct architecture and not proof of all Liquid models.

## 5. Track B: every step judged against the full-map objective

### 5A. Structural and diagnostic stages

| Step | Verdict | Required answer or amendment |
|---|---|---|
| B1 | Approve with P0 | Remove D1 dependency for static bytes. Verify header lengths, dtype byte count, nonoverlap/coverage, offsets relative to data section, raw tensor hashes, shard hash and index aliases. Store serialized inventory and effective graph separately. |
| B2 | P0/P1 amend | Explicit independent D_discovery, D_development, D_label, D_effect, D_causal, D_confirm, D_widen and reserve panels for later attempts. Long-context fixtures and all provenance. Define sampler, strata weights, document dependence and screen output allowlist. |
| B3 | P0 amend | Define per-op and final-logit tolerances before parity test; name reference and stock instrumentation, dtype, masks, cache semantics, RMSNorm precision, causal mask, positions and sampling. A final-logit match is not operator-by-operator proof. Measure floor only after parity has passed. |
| B4 | Approve with P1 | Separate parent measurement B4p from released-file diagnostic B4d. All 56 sites must have measured coverage. Use D_development for choosing basis, never final D_causal or D_confirm. A missing or incompatible published dictionary triggers a parent-trained alternative, not a skipped row. |
| B5 | P1 amend | Retain exact native graph and a residual for every unrepresented operation, not only 56 site outputs. Specify numerical summation contract and role inventory IDs. Two dictionaries are stability evidence, not a rule that a valid unique causal role is impossible. |
| B6 | P1 amend | Label hypotheses frozen before D_label testing; score hard negatives, prevalence, precision and recall with power and calibrated margins. Keep unlabelled contributions in residual. A local model's explanation is not validation. |
| B7 | P1 amend | Store factorized graph with edge functions, tensor slices and aliases. Test each graph primitive and sampled contractions against native operator. Every learned weight is accounted for, including those in non-MLP/attention operations. Conditioned routing is not a constant edge weight. |

The revision is correct to make native computation primary. The semantic dictionary layer is an overlay. A raw neuron description such as "fires when neuron 42 is active" is not evidence of a role. But an explicitly proved structural function such as a normalization denominator or a cache update is an explanation of the operation even when it is not a natural-language concept. Do not require one type of semantic label for every arithmetic operation. Keep structural versus semantic evidence separate and do not use structural accounting as a replacement for causal role coverage.

A precise ledger: represent each site output as a deterministic sum of named validated contributions, provisional contributions, structural terms, and residual, with a declared accumulation order and numerical tolerance. Exact algebraic identity is not necessarily exact bitwise equality in floating-point arithmetic. Demonstrate both the algebraic contract and measured numeric replay error; avoid a false failure because sums are reordered, or a false pass because the residual was constructed to cancel any mistake.

### 5B. P0: the four checks are closer, but not complete acceptance predicates

Evidence: map §§1B, 3A-3F and B8/B9. The new zero-removal test is a real correction. The four checks still need the following rules before an agent can decide them without a question.

| Check | Current gap | Paste-ready predicate |
|---|---|---|
| Exact ledger | Exact means unspecified floating-point equality; non-site ops not consistently inventoried | Every operation and tensor accounted for by native graph ID; no unexplained or duplicate payload; per-site and other-operation reconstruction passes predeclared numeric tolerances on frozen held-out panels; record algebraic vs numerical proof separately. |
| Nothing left | Candidate compared against upper CI of floor, with undefined top-token/behaviour margins and no proof of unseen roles | Compute residual-removal versus native KL and arithmetic-floor KL on the same prefixes, document clusters, strata and declared generation mode. Define tolerance and simultaneous mean/tail bounds before observing results. Report both raw residual energy and causal effect. A finite-domain output-null residual is not labelled as explained unless its null role has independent evidence. |
| Size stated | Reports description length but no acceptance rule for useful size; raw native units with weak labels could pass | Report every required count including encoder/decoder/graph, labels, data-dependent tables and code with an explicit serializer; no lookup on seen items or index-only labels. Owner ratifies compactness/description policy before measurements. No arbitrary compression cap substitutes for causal completeness. |
| Intervention | Predicted and observed effects lack defined unit-specific margins and family-level error policy | Freeze prediction, reference context, intervention strength, target contrast, expected effect and equivalence/sign rule; separate detection from effect; use independent intervention panel with positive and negative controls; state claim family, power and reuse policy; failed or underpowered roles remain unresolved. |

The arithmetic floor is an engineering tolerance, not a mathematical equality theorem. Example: a floor interval [0.010,0.020] and candidate interval [0.018,0.019] pass the current upper-bound threshold. They do not show that the candidate effect is no larger than the actual floor, which might be 0.011. The current wording is valid only if the upper bound is explicitly designated an accepted conservative operational allowance. If claiming equivalence to true arithmetic noise, compare paired excess against a preregistered margin, with an upper confidence bound, on independent panels. Do not recalibrate the tolerance after seeing which map passes.

Also, a residual may be large yet output-null on the domain. Synthetic illustration: h=(2,3), explained=(2,0), residual=(0,3), and output y=h_1. Removing the residual leaves y exactly unchanged although unexplained energy is 9/13 or 69.23%. The revised text already says this should be reported as output-null, not zero computation. The remaining requirement is to prevent that status from being converted automatically into "every role explained." The owner asked for understanding, not just deletion without measurable behavior change.

FVU and recovery need defined zero-denominator policies. If variance is zero, report FVU as undefined with absolute error; if ablation produces no CE loss, report the numerator and denominator of recovery and do not invent 100%. Percentiles of aggregate metrics need a declared unit: token, context, document, intervention or layer. Report unweighted and prevalence-weighted residual diagnostics; do not hide rare hard contexts behind a mean or 99th percentile. Any observed large unexplained effect belongs in the open list regardless of average pass.

### 5C. B8: close the first site, then generalize the method

Approve the tractable site plus hard contrasting site campaign, with amendments. This is the highest-leverage change in the revised map track. A full sparse dictionary can be huge without explaining the role that matters. Start with a known native operation and demonstrate its trigger, effect, negative controls and exact decomposition. On a difficult site, deliberately seek counterexamples and measure which part of the map fails. Maintain a local failure taxonomy with falsifiable alternatives: missing atom, shared atom, conditional routing, multiplicative effect, redundancy, wrong hook or gauge, numerical artifact.

B8 currently freezes each version then confirms on a fresh causal panel. Good. But B4 already chooses bases by causal validation and B8 may use the same named causal split for discovery. Explicitly split D_causal_development from D_causal_confirm, generate a new independent panel per significant map version and log all failed attempts. No basis is accepted from a single seed solely because a feature looks familiar. Conversely, a role unique to one dictionary can be valid if causal evidence establishes it in native coordinates; seed agreement is not a necessary theorem of semantic validity.

For each site, the script should output an inventory with disjoint status labels: validated semantic role, validated structural term, provisional, unexplained, output-null on declared domain, below detection coverage. The owner can inspect the exact remaining open count. Report all 56, even if only one qualifies. The first trophy should not require discovering every role in the model, and its criteria should not be relaxed to make one site pass.

### 5D. B9 and B10: joint closure, widening and protected paths

B9 says apply widening until met "on discovery data"; §3F says the final successful batch is fresh and not used for discovery. Correct this conflict. Discovery widening and confirmation widening are different runs. The math is sound conditional on independent documents, prevalence p, per-document detection probability q, and a finite upper bound m on relevant undetected roles. The attached calculation verifies 998, 1,996, and 8,132 in the plan's examples. It does not establish that these are the correct parameters for Qwen. q must be a conservative lower bound measured on realistic planted roles and cannot automatically generalize to all unknown roles. m needs a defensible ceiling or an explicitly assumed bound. Repeated zero-new-role looks must spend a predeclared error budget or use one locked final confirmation.

Paste-ready rule:

> Freeze the discovery state, the domain and stratum distribution, the minimum detectable prevalence p, lower detection bound q_L, maximum role count m or explicit conditional assumption, and error budget. Draw independent final widening documents according to the locked distribution. Run the frozen detector without modifying the map. If any new role is found, open a new version and discard this panel as independent confirmation for that version. Report coverage by stratum. A zero-discovery pass bounds only the probability of missing roles that meet those assumptions. Roles below the bound and behavior outside the domain remain explicitly open.

This is faithful to the owner's finite-domain widening rule. I am not replacing his finish with a weaker bounded-certificate trophy. The map can close only when all required roles within the declared scope are proven, all sites close jointly, benchmark paths close, and the coverage certificate passes. The proof must state the scope rather than claim that every possible future input or semantic ontology has been exhaustively explained.

B10 depends on X5 after A freezes and scores a recipe. That is justified for mapping candidate outputs. Parent-only paths should be possible once a protected evaluator has pinned the parent's exact R generations and granted a separate read authorization for the isolated map audit. If the owner insists parent mapping also waits for Qwen freeze, state that as an owner gate; otherwise conversion failure can prevent Track B earning its final trophy even if the parent's map is solved. Protected B10 never feeds X4. Use actual generated prefixes and execution trace, not teacher-generated replacement answers. Multi-turn BFCL includes tool execution, state and transitions; sampled GPQA includes every fixed generated replicate. One intervention per item is a minimum, not proof every named role on the path is correct. Include intervention coverage of roles traversed and global B8 evidence, and record failed outputs and cutoffs too.

### 5E. B11, B12 and B13: converted-model mapping and transfer

| Step | Verdict | Required answer or amendment |
|---|---|---|
| B11 | P0/P1 amend | Full damage classification requires an intervention-validated parent inventory, not B5/B6 alone. Emit a provisional three-view diagnostic on validated subsets; the denominator and unresolved count must name that inventory version. MAP-GAUGE requires the full specified three-view coverage, null and positive controls. |
| B12 | Approve with P1 | X4 may ship early as soon as one frozen subset passes B8. Its effect weights come only from D_effect. Include feature/weight projection, hook identity, eligible role set, loss normalizer, matched random/shuffled controls and no protected derivation. |
| B13 | P1 amend | Freeze procedure early, independent of Qwen semantic completion, and apply exact native graph adapters to each LFM. The current convolution formula and counts are design assumptions to verify against the pinned actual implementation. Explicit cache/tap ordering, gating, norm and attention-mask tests are required. Keep target results embargoed from Track A until primary transfer is recorded. |

B11's six states are helpful but need an ordered classification rule. Re-encoded and preserved differs from compensation by a distinct mechanism; a lost original mechanism may be functionally compensated; attenuation is not identical to complete loss. Record two axes: original role/mechanism status and function/effect status. Preserve the six-state display using a declared mapping of those axes; do not claim that lost+unresolved bounds all forms of damage if attenuated or shifted roles are excluded. Report counts and fixed parent effect-weight denominator, with an uncertainty interval for complete loss and a separate graded functional-damage measure. Unknown or underpowered is unresolved, not lost. Student-only reconstruction of a shared crosscoder is required to prevent the parent from imputing a student deficit.

The owner wants every converted model mapped. MAP-1BIT currently says a file is "mapped" when damage audit and classification run, without explicitly requiring B9/B10 for that file. Clarify that the per-file damage-audit trophy is a milestone, and full per-file closure still needs all six levels under the same tests. If the owner intends MAP-1BIT itself to certify complete mapping, strengthen the predicate rather than rename a partial audit as completion. Prior odds of 60% referred to the damage-audit event, not full semantic closure per converted file.

For LFM2 and LFM3, structural inventory includes convolution tap products and all recurrent cache state, not just MLP/attention overlays. Character-span correspondence supports matching roles across tokenizers; it does not establish equal causal effects. Record exact structure, semantic alignment, causal preservation and behavioral retention separately. No LFM target-specific map tuning may change the initial Qwen-frozen transfer recipe.

## 6. Statistics and trophies

### 6A. Corrections that materially affect whether a trophy can pass

1. T4 uses a two-sided 95% interval entirely above -1.4 raw points, equivalent to a one-sided test at alpha 0.025. At 90% power and true difference zero, approximate SE ceiling = 1.4/(1.960+1.282)=0.432 raw points, not the historical 0.50 at 80% power. If using a one-sided 95% bound (alpha 0.05), the different ceiling is 0.478. Choose the existing T4 two-sided interval as stated unless owner changes it. Model run/item clustering and exact finite-sample design still matter. The old ruler/PLAN power numbers must be superseded in the operative specification.
2. T8 uses the direct paired contrast mean(student)-0.99 mean(parent). At parent 58.24 and equality of true means, the approximate SE ceiling is 0.199 at one-sided alpha 0.05 and 90% power. The revision correctly computes this from actual parent score. Repeated attempts use the allocated alpha, not the full 0.05 each time. Report an observed retention of 99% separately from the statistical claim.
3. Per-task three-point NI against both anchors is a joint all-pass requirement. Within a single fixed trophy, intersection-union testing can use each component's level-alpha test. Across adaptive candidates, rungs, repeated map versions and multiple separate claimed successes, specify error budgets by claim family. A combined trophy is not a license for unlimited sequential opportunities.
4. Adding questions from outside the ten original test datasets changes the estimand. Preserve the original R score; report the independent expanded evidence pool and its own score. If the owner authorizes an augmented ruler version, score every comparator again and label that version. Do not silently enlarge the suite after reading its outcomes. The old PLAN §6B question-pool rule is not a sufficient replacement for an independent H policy.
5. Reserve formula 10.5 d/delta^2 is a simple paired binary-item approximation at two-sided 5% and 90% power. At discordance 0.10 it gives approximately 2,627, 10,508 and 42,030 items for 2, 1 and 0.5 raw point differences. The actual V is a macro-weighted mixture with BFCL subset clusters, IFEval multi-instruction items, stochastic replicates and model training variation. Size from independent pilot by simulation, not one pooled item count. Use hierarchical resampling of training runs and item clusters when claiming recipe mean.
6. D6 absolute rung and incremental gain are distinct. A candidate at 86% can establish F75, F80 and F85 simultaneously if all required guardrails and fresh confirmation tests pass. It did not necessarily make three five-point incremental improvements. Report actual predecessor and lineage anchor for each board. If the first baseline is already higher, do not describe an unmeasured improvement as a trophy.
7. T7a exact hash replay is conditional on the locked deterministic environment; a different architecture or kernel can yield non-identical packed bytes. Do not weaken T7a after seeing differences. Define environment class, seeded RNG streams and reproducibility preflight; report T7b independently.

### 6B. Scriptability audit

| Trophy | Scriptable? | Outstanding predicate |
|---|---|---|
| T0 | Yes after F0 | Deterministic item and stochastic replicate manifest; exact score coverage; historical difference report is not threshold tuning. |
| T1 | Yes | T1a lossless release round-trip, T1b canonical strict conformance, T1c unmodified upstream strict execution. All three for T1. |
| T2 | Yes | Two named strict no-training floors, scored under accepted ruler. |
| T3 | Yes, conditional on design | Every declared arm, authorized extension/cut rule, failure ledger, selection replay. No scientific claim merely from completing race. |
| T4 | Yes | Fixed estimand, paired interval, independent training runs, approved margin. |
| F75-F95; R75-R95 | Yes | D6 owner rule, anchors and task guards, attempts, actual lineage; no credit for unmeasured improvement. |
| T6 | Yes after comparator definition | Frozen dated list, eligible candidate format, same-ruler paired superiority; separate Qwen and LFM claims. An outside higher-bit comparator is not proof of a same-format frontier. |
| T8 | Yes | Direct 0.99 contrast, one-sided bound, guards, reliability evidence. |
| T5a/b | Yes | Same frozen recipe, independent target, NI/equivalence/superiority labels, qualifying floors and actual own-parent denominators. |
| T7 | Yes after D7 | Exact replay plus independently powered replication predicate. |
| MAP-M0 | Yes | Actual header and tensor-byte checks, effective teacher graph identity. |
| MAP-M1 | Yes on declared modes | Operator parity and cache fixtures; fixed floor contract. |
| MAP-FIRST | Yes | All 56 sites, real compatible dictionaries, all required measures and joint run. |
| MAP-GAUGE | Partly | Three views, powered null/positive controls, validated parent inventory and matching states; role evidence needs a substantive predicate, not a nonempty string. |
| MAP-M2 | Yes for accounting | Exact algebraic and numeric ledger with residual. Not a semantic-completeness trophy. |
| All 56 MAP-Ln-site | Partly | Four frozen check predicates, independent role evidence, simultaneous closure scope. Same schema for each layer. |
| MAP-WIRING | Yes for structural coverage, partly for semantic edges | Exact graph enumeration contract and measured conditioned-edge effects. |
| MAP-M4 | Partly | Complete protected trace coverage and interventions, plus independently validated role semantics. |
| MAP-CLOSED | Partly | All six levels, joint residual test, fresh widening certificate and scope. Script verifies evidence, not an undefined concept of semantic truth. |
| MAP-1BIT-{file} | Yes for damage audit with defined predicates; partly for full closure | Resolve distinction in §5E. |
| MAP-LFM2; MAP-LFM3 | Partly | Same full predicates, pinned hybrid operators and architecture-specific coverage. |

A script can require a role hypothesis, evidence and validated interventions to exist; it cannot make an ambiguous natural-language concept true by checking that its label is present. Specify formal hypotheses and verification tests in unit records. A human adjudication is acceptable when the policy and scope are fixed, blinded, logged and not result-dependent. Do not call the human judgment a mathematical proof.

### 6C. Probability record and logical correction

No models ran, so there is no empirical reason to update the four scientific judgments: conditional LFM2 and LFM3 transfer within five points 40% and 35%; Qwen reaching 90% by some training 40%; reaching 99% 5%. These are not identical to trophy odds.

The revision repeats my earlier trophy probabilities as unconditional, yet some violate necessary-event relationships. I own that error: my earlier estimates mixed engineering attainability conditional on prerequisites with whole-project unconditional chance. E.g., T2=90% exceeds T0=72%, despite depending on it. MAP-M2=90% exceeds MAP-FIRST=56% and M1=82%. If events A and B satisfy B implies A, P(B) cannot exceed P(A). Do not multiply independent-looking site estimates to get full closure; the site outcomes are strongly correlated.

Keep the prior estimates as a dated judgment record, but relabel engineering estimates when they were conditional and publish coherent unconditional bounds. The revised plan improves execution prospects but cannot demonstrate actual success. No new per-trophy estimates were requested explicitly for this revision; I am not overwriting the frozen record. As a practical priority ranking conditional on prerequisites, M0, reference codec/fixtures, M1 and the no-training floors are the most controllable early milestones. The difficult scientific unknowns remain T4 and the first closed site. My view of the strong 99% and full semantic closure events is unchanged: neither has acquired new measured evidence in a plan revision.

## 7. Dependency and execution order

The supplied JSON is a proposed gate-level correction, not an extraction of current dependencies or a replacement execution plan. Its static checker verifies 52 nodes and 96 edges, no cycles, plain transfer independent of map semantics, map race requiring X4, and full closure requiring B9 and B10. It also tests the conditional F0/T2/V cycle. The proposed parent-only B10 authorization assumes the owner approves the separate protected access gate; without that approval retain the original X5 ordering. The full damage gauge uses a frozen inventory with unresolved roles explicitly counted, not semantic closure of all sites. Each node that runs a model still needs explicit owner authorization; a complete production scheduler must add per-version attempts, actual manifests and owner decision states.

Recommended order:

1. Immediately: B1 raw byte inventory/X0; A1.2 synthetic codec; S2 configuration check; data-steward access and screening contract; owner decisions; draft frozen ruler. No model training/evaluation needed for these static tasks.
2. After approved model preflight: B2/B3 native parity and floor/X1; S4 runtime preflight on non-R text; finalize F0. A1.3 baseline on protected R. Independently train or fit map bases only with authorized D splits and run class.
3. Once F0/codec and calibration available: strict T2 floors. Run V_pilot on fixed candidates, training-memory fixtures and small-decoder pilots. Use the same signed packed contract for all subsequent stages.
4. Separate live branches: recovery-scale/sign/on-policy campaign, parent-derived initialization/optimizer campaign, and B4/B5/B6/B7 mapping. Failure on one branch never stops the other unless the shared input contract is defective.
5. B8 first-site campaign plus contrasting hard site. Hand validated subset through X4 immediately; run controlled map-guided repair as soon as a compatible fixed start is available. B11 per-file diagnostic work can proceed incrementally with labelled unresolved inventory.
6. Frozen plain or enhanced winner gets fresh Qwen confirmation; qualifying freeze starts A5 on both locked LFM targets. No semantic closure gate for a plain recipe.
7. Full map continues B8 across all sites, independent joint B9, protected B10, versioned per-file closure and LFM maps. Keep the full owner finish unchanged.

The early LFM target freeze need not wait until Qwen reaches 99%. The transfer claim has its own qualifying floor. A failed primary transfer is useful evidence and does not require stopping Qwen's improvement work. The agent must not alter both target settings after learning LFM2 outcomes.

## 8. Decision and approval recommendation

I would approve these revised plans as the governing architecture, with the specific P0 amendments above before the affected executions. Compared with the prior version, they are much closer to an autonomous engineering program. They now incorporate enough genuine competing mechanisms that I no longer consider the original compensating start an imposed single solution. I would still insist on the initialization-optimizer interaction test, an explicit sign-level map repair arm and causal-site campaign, because these give us more independent ways to recover from a failure.

Do not hold M0, static codec fixtures, or draft specifications hostage to the remaining disputes. Start those independent tasks when authorized. Do not treat those infrastructure trophies as proof that strict conversion has worked or that a semantic map is complete. The point of a foundation trophy is to make the next obstacle measurable.

The next review should be of concrete run specifications and rejecting gate checks, not a third rewrite of the entire research plan. An agent should receive an approved job manifest with exact paths, inputs, numeric settings, output schema, test command, branch rule and the expected PASS/FAIL/INCONCLUSIVE evidence. A plan that promises to write those later is not yet an autonomous execution contract, even if its science is sound.

The trophies are fixed. The methods remain contestable. I recommend starting the ready engineering branches and solving the remaining named defects in parallel, rather than waiting for unanimous agreement on every possible future obstacle.

No trophies awarded during this review. No model or benchmark runs performed. No public or repository mutation made.
