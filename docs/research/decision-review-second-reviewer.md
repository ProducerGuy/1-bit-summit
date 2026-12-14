# Independent decision and execution review
Commit `5d9cb085b9bce29f8107fe877edba282b432c120`
Comparison base `9aabec037045becedf3654e0646806907c584303`

## 1. Verdict and scope

**Accept the combined scientific strategy; approve the three static foundation builds; change the specified execution contracts before the affected model campaigns. No further competing plan is warranted.** This is not a request to stop either track. The owner delegated decisions to both reviewers. I accept the decisions listed below where their content is sound; I do not backdate my assent to decisions made by the other reviewer alone. In particular, D15 is now accepted with the operational qualification below.

The most urgent corrections are: (i) the new prompt sources are not approved training data, (ii) the fingerprint acceptance tests are not portable to the S5 pairs unchanged, (iii) a number of model-execution paths lack campaign authorization, and (iv) the sealed evaluation mechanism must not let a pass/fail result select a later recipe invisibly. Fix those at the corresponding gates, not by holding the byte inventory or codec work.

### 1A. Evidence and reading

Both supplied ZIPs passed CRC checks and have the indicated commit identifiers in their archive comments. This verifies the supplied snapshot identifiers, not an independently authenticated Git history. I compared the bytes of the two snapshots: 13 files changed or were added, none was removed. I cannot assign every changed line uniquely to the four intermediate commits without their individual trees or git history. The review covers the aggregate changes and every item in the owner's brief. The current ZIP SHA-256 is `f0c0c9c1d0071a06b49b05fa307643bfec4c89ac6451d4b375b7681d339399a3`.

Read in full for the decision audit: the current `docs/plans/shared-rules.md`, `conversion-track.md`, `map-track.md`, `inventory.md`, `workflow.py`, `docs/research/consensus-3.md`; reviewed all changed portions of the governing plans against the previous snapshot and the previous readiness review. Read the S1-S4 specifications and historical trial/ruler provisions relevant to the changes; not an exhaustive new audit of PLAN's entire 300 KB research register or all historical primary papers. External verification is at the level of the publishers' model/dataset cards, selected upstream source and repository documentation, not downloaded weights, rows, complete implementation trees or immutable model revisions. The source links in §4 identify these checks and their limitations. Nothing trained, generated or evaluated; only static and synthetic checks.

Line references below refer to the supplied snapshot, not a moving main branch. `check_review.py` and `checks.txt` are independently executable checks of the graph and arithmetic. `workflow.py` regenerated the committed JSON byte for byte: 106 nodes, 177 dependencies, 27 forbidden and 19 required dependencies, all 14 original scenarios PASS. That is genuine progress. It is a static simulator, not the production gate. The additional tests show omissions in its dependency contracts; no actual unauthorized run is alleged.

## 2. Decisions D1-D15

Each verdict below is against `shared-rules.md` section 9, and, where applicable, the previous readiness review §5. Replacement paragraphs are intended to be inserted literally, with the unchanged parts of the decision retained unless stated otherwise.

### D1 (lines 147-152): ACCEPT

The M5 Max training / M2 Ultra mapping assignment, with measured storage and memory and explicit reassignment, matches my recommendation. Do not treat the estimated 90 GB dictionary payload as an upper bound on total storage. Add to the machine manifest actual available capacity for caches, temporary checkpoints, files and immutable evidence, and distinguish streaming from resident memory. This is implementation detail, not a new scientific gate. If the second machine is not available, static Track B work proceeds; no agent silently swaps machines. No machine measurement exists in the supplied archive.

### D2 (154-160): ACCEPT with clarification

Once per campaign rather than once per training job is correct. The owner launching the campaign is not a third scientific review of each branch. Cost is to be recorded, not a reason to infer an approach is impossible. Current line 157 still says each run needs its own approval, contradicting the ruling; conversion A3 opening and A1.7/A5 also imply per-job or owner specification approval.

Replace the last sentence of D2's "What it is" and append to the ruling:

> Writing a specification approves no model execution. Both reviewers approve the exact campaign specification hash, resource envelope, split permissions, seed schedule, retry policy and branching rules once; the owner launches that authorized version and may stop it. The launch record binds the approval to the installed gate and execution environment. An instance outside the frozen scope requires a new version and approval; an authorized branch does not. All model execution includes forward-only pilots, calibration, reference parity, teacher generation, scoring, dictionary training and interventions. Resource and odds estimates inform prioritization and execution planning; an unrun route is not evidence of impossibility.

The reviewer cannot approve a generic future campaign before its concrete spec exists. The four RA nodes currently do not bind a concrete version; §3 explains how to implement that.

### D3 (162-172): ACCEPT, with implementation precision

All five items agree with the previous rulings. The convolution layout must be a logical grouping along channels at a fixed tap; short vectors and LFM2 Q/K pooling are explicit layout exceptions, not hidden padding. Each group has exactly 128 learned values. The declared order Q followed by K and reversal rule must be tested. Per-task 3 raw points, the first transfer floors and near-chance flag stand. The reserve equation is a two-sided normal approximation, not a sufficient universal sample size.

Append:

> The 10.5 d/δ² reserve size is a planning approximation for paired binary outcomes, where d is the discordant-pair probability and δ is an absolute score fraction. Use the frozen weighted ten-format estimator, document/problem clusters and actual pilot uncertainty to simulate the final design. The chosen sample must meet the declared power under those assumptions; the arithmetic expression is not a fixed universal quota. Record both target families' confidence bounds for their own retention ratios.

Independent calculation gives (1.96+1.282)^2 = 10.5074; at d=.10 and δ=.02 the ceiling is 2,627, so the plan's approximate 2,630 is fine.

### D4 (174-185): ACCEPT

Equal macro weighting, full BFCL v3 plus a single-turn bridge, rule-only scoring, five-run minimum and no ternary rung all align. Ternary is a comparator and experimental hypothesis source, not a binary success. Preserve all actual code tests and structured-call outcomes. No local judge needed. Rule-only extraction does not justify trusting arbitrary generated code; keep sandbox controls.

### D5 (187-192): ACCEPT

One guardrail definition, 3 raw points against predecessor AND immutable lineage anchor. A one-sided lower confidence bound must exceed -3, not merely an observed drop less than 3. Do not treat all tasks as independent samples. Keep original benchmark weights.

### D6 (194-202): ACCEPT

The absolute ladder is distinct from incremental gains. A valid first candidate at 83% with a lower bound of 81% can earn F75 and F80 without inventing a five-point improvement. An incumbent at 81% then rising to 84% does not earn F85. Record the paired gain separately. A3.2's edited line 398 correctly implements this. There is no new requirement to have won an earlier absolute rung before a higher rung can be awarded, provided the fixed anchor/predecessor tests are passed. Repeated attempts must use the actual alpha allocation, not silently return to nominal 95% on each try.

### D7 (204-212): CHANGE

Exact replay and fresh replication are right. My separate cross-platform clause was omitted, and no cross-platform byte identity is implied by exact replay. On identical hardware/software, exact replay requires the declared deterministic environment, not merely a similar architecture. Between devices different arithmetic and kernels can change bytes without disproving the recipe.

Replace ruling:

> Option 2. T7a is exact replay of the locked runs within the same declared deterministic environment, with packed payload hashes, container canonicalization and per-item outputs matched. T7b is independent fresh replication, at least five fresh runs and the original runs' uncertainty included, with the equivalence margin and power fixed before any replication result. Cross-platform reproducibility is reported separately: freeze each platform, compare validity, per-item behaviour, numerical differences and equivalence of the recipe's result under the approved margin. A cross-platform mismatch does not erase a valid same-environment T7a and is not silently passed as exact replay. The released reproducibility package declares the environment and input hashes needed by a fresh agent.

T7 still depends on T4 itself. A fresh mean inside an interval for the old mean is not a valid equivalence test.

### D8 (214-219): CHANGE

The tied projection is right; the current wording assumes that two differing stored matrices imply the actual effective teacher has two. That does not follow. Shared §4 line 89 explicitly records loader-dependent tie behaviour. A runtime can ignore the stored head. Choosing a different teacher because a storage comparison is inconvenient changes the estimand. A1.1 line 153 refers to the named loader, whereas D8 says the teacher is the actual graph with both matrices.

Replace ruling:

> X0 first reports raw serialized equality and all stored tensor hashes. Before any score, freeze the effective teacher loader and its actual embedding and output operations, verified by pinned code and approved parity fixtures. If the teacher uses two different matrices, the legal student fits one tied matrix jointly to both roles against those actual teacher outputs. If the teacher uses the embedding for both roles, preserve that effective tying and record that the separate stored head was unused. Do not select a loader according to its benchmark score. The serialized matrices are never called equal if their bytes differ. If the stored matrices match and the effective graph is tied, the conditional decision is NOT_APPLICABLE. If the effective teacher cannot yet be established, A1.1 remains blocked; static B1 is unaffected.

A1.2 must distinguish rejection of a nonconforming strict *artifact* from refusal to convert a source model with two weights. Static B1 may report the code-derived loader policy provisionally; actual runtime verification waits for the approved forward campaign.

### D9 (221-229): ACCEPT

The delegated ruling now supplies approval of the change to the original trophy. T0 is an integrity result, not reproduction of PrismML's harness. Still report historical mean and retention bands and explain deviations; no calibration toward them. F0 no longer depends on D9. One nuance: repeatability must name which per-item output is compared (text, token IDs, parsed result and deterministic execution outputs), excluding timestamps and wall-clock timings.

### D10 (231-238): ACCEPT

Train a parent stand-in if a site has no compatible published dictionary; report published versus new coverage distinctly. No obligation to run a manifestly incompatible dictionary as if compatible. The earlier native ledger can be earned without a dictionary. The production predicate must require measurements for all 56 sites, not simply completion of a task with some missing results. Stand-ins are D discovery only with approved training authorization.

### D11 (240-247): ACCEPT

Per-file damage audit and classification versus full semantic closure are distinct; the delegated ruling preserves the original trophy. A record must include fixed teacher inventory version and coverage; incomplete teacher inventory is not the same as a complete audit of every teacher role. See B11 below: add explicitly named interim gauge versus full trophy predicate. Do not require all 56 sites to close before starting student mapping, nor award an all-role trophy for a single closed site.

### D12 (249-259): CHANGE

The key correction is adopted: absolute metric tolerance from an independent arithmetic pilot, not candidate SE; zero-removal qualification; explicit proof alternative; joint power and wider domain coverage. My arithmetic reproduces 2.926405 and 4.558580 for one and 56 tests, and 3,744, 6,621, 7,487 for the listed widening multiplicity assumptions. These are not themselves implementation thresholds. The ruling still leaves compactness undefined, and fixes q_L=.8 without stating what to do if the planted detection tests fail to establish that bound. A pilot can estimate numerical variation, not by itself decide the smallest semantic effect that matters.

Replace ruling with:

> Adopt the measurement contract. Before closure confirmation, both reviewers approve a versioned acceptance manifest derived from the independent B3 arithmetic pilot and the declared meaningful-effect policy: each metric and stratum, reference precision, KL direction, absolute tolerance, estimation method, power, role label detection margins, role-equivalence and compactness policy, and the error allocation across tests and looks. No numerical threshold is selected from a candidate's confirmation outcomes. Algebraic identities use proof and matching replay. Plan at least 90% joint power across the required metric/stratum/site family; δ/4.56 is the illustrative 56-single-metric union-bound design, not the final sample size. Widening targets prevalence p=.001 and requires a demonstrated conservative detection lower bound q_L≥.8 on independent planted-role controls; if that fails, improve detection or obtain prior approval of a weaker explicitly labelled coverage certificate with recalculated n, never claim the .8 certificate. Freeze m or its explicit role-ceiling assumption, strata and error allocation before confirmation. Rare and out-of-domain roles remain open. Check 3 requires held-out description length, compact testable descriptions, a frozen role-deduplication rule and an approved compactness criterion; merely recording size does not pass. The first approved thresholds and every later version are retained.

A zero-missed-role calculation bounds a specified family, not the existence of all possible unrecognized roles. For 10,000 roles at p=.001 and q=.8 in one look/stratum, n=15,252 before extra multiplicity. If semantic completeness cannot be established, keep the full trophy open while earning the others. Do not relabel a bounded result as complete.

### D13 (261-267): ACCEPT with security contract clarification

One owner install is preferable to manual scoring every file. Reviewer-approved code, data ACL, locked runtime and release policy are essential. The evaluator must not execute arbitrary user-supplied code from a request, and development cannot query its logs. A complete receipt can still leak through timing or conditional scheduling.

Append:

> The installed service and adjudicator accept only typed requests for registered packed hashes and approved evaluator/campaign versions, with no arbitrary code or path supplied by a caller. Approval of the install authorizes no score. The service has no development-readable output channel except a fixed-schema receipt; result-dependent dispatch remains restricted, or is logged as exposure and begins a new development lineage. The owner has stop authority and protected trophy access, but must not relay scientific verdicts during a sealed selection period. Use a separate data-steward and H allocation role, and test their boundaries before any real protected data is read.

### D14 (269-275): ACCEPT

First preregistered qualifying Qwen, not T4, is the correct first transfer. Freeze both targets before either is scored; record each later stronger recipe as a separate transfer version. If deciding which qualifying recipe is "first" is result-dependent, the adjudicator uses a fixed submission sequence, not race completion time, and a scoped transfer execution context. If the agents are told which one qualified, shared §3 rule 9 applies and disclosure is logged. Do not let a disclosed target result cause an unlabelled second transfer.

### D15 (277-281): ACCEPT choice, CHANGE definition

I agree with a parent-derived covariance floor as the first formula anchor, imported released file as recovery anchor, and a separate projected Boole lineage. All are named before results; the covariance floor is better grounded than an arbitrary weaker baseline. But A4.1 line 425 makes both folded and unfolded forms, so it does not name a unique anchor. F0 precedes construction of the floor, hence it can freeze the generator/spec, not the future file hash. The as-imported release may be outside the strict format; it can be a comparator/anchor, not a strict rung. Boole's projection may itself lose ability; report the unprojected score and projection loss as well.

Replace ruling:

> F0 fixes the anchor generator and comparison scope before any relevant score. Formula: the unfolded covariance-solved strict floor of the pinned parent, with its calibration manifest, exact solver, packing and tie rule fixed; if an exactly folded variant is separately studied it is a declared alternate lineage with its own precommitted anchor, not a substitute chosen by score. Recovery: the specified released Bonsai file as imported and decoded under the frozen reference, with non-strict aspects recorded; Boole: the precommitted tied projection as its own lineage, with the original unprojected Boole result and projection loss reported separately. Register the artifact hash when the frozen generator first completes and before any anchor or descendant score is read. On the first rung, predecessor equals anchor; thereafter predecessor is the preregistered incumbent for the same lineage, never a convenient weaker checkpoint. Inapplicable or invalid anchor blocks only that lineage's rung, not static work or other lineages. Neither comparator outside the strict codec nor an oracle earns a strict rung. Absolute thresholds and the predecessor and anchor guardrails remain mandatory.

This accepts D15 now as joint review, not a change to the absolute rung requirement. If the reviewers instead choose a folded canonical anchor, they must record that alternative before construction; do not leave it ambiguous.

## 3. Implementation of readiness corrections and workflow

### 3A. Accept what was implemented

`consensus-3.md` lines 18-26 accurately reflects important textual changes. Shared §3 rule 9 now isolates ledgers as well as raw scores, has an adjudicator and H steward, one-use V_audit, and planted-record boundary testing. Shared §2C item 9 now states typed authorization, task identity and valid completion states. D9 is absent from F0; D10 gates MAP-FIRST; D12 gates wiring and LFM closure. F1p does not wait for F0. L_rec, F1s and reserve dependencies exist before the main recovery selection. `QUAL` gates F2 independently of T4, and A6 waits for T4. T6 wording correctly requires a positive lower bound. MAP-M4 and separate LFM predicates exist; A4.1Lf/Lr split; A4.2 uses files not T2 score; T1a reconstructs the container rather than copying it. B9 has joint metric/stratum language. I accept these changes. The tests reproduced.

The following are residual execution defects, not a reason to replace the architecture. `workflow.py` lines 18-19 expressly acknowledge that it is a simulator. Do not claim the production gate has been built. The graph's own checks cannot certify rules they never test.

### 3B. Authorization and readiness

Executed `check_review.py` shows eleven model-execution paths have no ancestor of ANY of the four authorization nodes: B3, A1.2c, A2.3pre, A1.3score, A1.5, A1.4, A2.3, A2.4, A4.1, A4.1Lf and B5native. A1.2c even lacks D1. This conflicts with shared §2C item 9, not with permission for static code. In addition, generic RA_race inherited by A5 or A6 cannot authorize a different target or fresh replication merely by transitivity. `RA_map` inherited by B11/B13 does not guarantee authorization for each file or family.

Replace the workflow authorization comment and add an invariant:

> A static task requires no model-run approval. Every model-executing task instance has a direct scoped RUN_AUTHORIZED dependency (or an approved exact subjob authorization in the containing campaign) and a SPEC_APPROVED record, bound to its frozen inputs, splits, model, operation and environment; all such instances check D1. An ancestor authorization for a different model or operation never substitutes. The static graph lists a campaign template, and the gate instantiates concrete authorizations after spec creation, never grants one based on a decision node alone.

Concrete node-level corrections: create a scoped reference/parity campaign for B3, A1.2c, A2.3pre; an evaluation campaign authorization for A1.3score, T2score and each confirmation submission; a data generation/steward campaign for A1.5 and B2 if it generates text; reserve pilot under F1p and approved pilot authorization for A1.4; diagnosis campaign for A2.3/A2.4, floor calibration and forward ladder; native-ledger forward authorization B5native. Scope B4p, B4d, B5overlay, B6-B13 to their actual parent/student/version, and authorize A4.2, A4.6, A4.7, A5 and A6 separately where not within the frozen same campaign. Each can be built statically before its run. Do not require the floor to exist before its own authorization, and do not hold static A1.2 on D1. A1.3build is synthetic-only; an actual forward smoke test must be a separate authorized job.

`A1.7` has RA_pilot but no F1p edge. Add F1p (or its own pre-data protocol if approved explicitly). `A4.4base` says baseline specification but its work includes a Qwen pilot: separate writing from actual pilot authorization; add T readiness and fixed pilot split. `A4.6` currently lacks B12 and A1.5 ancestors: B8.first can pass before certificate is delivered or text exists. Add X4_READY(role, version, lineage, data ancestry) produced by B12 and T readiness to the map-race instance, and a fixed start chosen on V under the right F1s version. Keep plain A4.4 independent.

### 3C. State machine and predicates

`ready()` lines 174-184 accepts NOT_APPLICABLE for any pass edge and FAIL for the D8 done edge. Both counterexamples execute in the attached script. D8's gate should be an explicit resolution, not a generic done edge. The current function lets a retry start after INVALID_TECHNICAL without checking a retry budget or manifest. This is acceptable as a toy status demonstration but not enforcement.

Replace:

> `pass` accepts PASS only; a conditional decision edge may additionally accept NOT_APPLICABLE only for the recorded condition and evidence hash. A rejected decision is not permission. `done` accepts a valid terminal scientific outcome with the consumer's required artifact manifest, never merely a status string. An INVALID_TECHNICAL attempt may produce a new attempt ID only if the registered retry budget and fault classifier permit it. NOT_APPLICABLE is not an execution result for an ordinary task. All approval/transition records are append-only and scoped. The gate tests both missing and mismatched predecessor manifests, unauthorized retry, stale or wrong-family approvals, negative decisions and prohibited conditional bypass.

Keep scientific failures as valid outputs, e.g. no gain is not a crash. The following specific dependencies are still missing or overloaded:

| Node | Change to contract |
|---|---|
| A2.2 | Needs the actual pinned parent manifest/B1 in addition to codec. Static script can be written immediately. |
| A2.3 / B4d | S4 is not the same as a complete dictionary audit. Define one shared D diagnostic corpus subset and actual X2 file readiness; B4d must also have the RTN null comparator from A4.1 or a separately built strict RTN diagnostic artifact, not T2 scoring. |
| A2.4 | Specify per-pair identity/coordinates and S5 fixture version; projection loss limit frozen before evaluating the projection. No blanket dependency on optional weak pairs to produce Boole projection. |
| A3.1 / A3.score | Split training completion from sealed scoring; currently prose says A3.1 passes only after counted scores, graph says it can finish before ruler. One score task per content hash and source stage, with the applicable freeze/selection evidence; not just A3.1 terminal status. |
| A3.3 | Early instance needs L_rec and T; late instance needs the named packed A3.2 (or specified late-stage) checkpoint. No blanket A3.2 dependency for the early arm. |
| A3.4 | Requires projected Boole artifact validity and passed projection admission, or a recorded nonadmission; A2.4 FAIL as generic done is not a usable file. |
| A4.1 / T2score | Floors PASS on codec and floor manifests; separate T2 scores PASS on complete evaluator evidence. A4.1 currently says scored to pass, contrary to independent A4.2. |
| A4.1Lr / A4.4 | Retain early plain starts. If the race table uses a retraining ladder ticket it must have that ticket's validated legal evidence before that arm runs. If all ladder results are required for final race selection, gate final selection not early training. |
| A4.5 / A4.7 | Multiple recipe versions and per-rung confirmation instances; completion of one does not certify later rungs or allow unapproved extension. |
| T6 | Add alternative per-family predicate keyed to an actual LFM transfer/candidate confirmation; current only A4.5 source cannot award the LFM option in the trophy table. |
| B5native / B5overlay | Split native-only evidence from dictionary-index requirements in B5 pass prose. |
| B7 | Native structural wiring can run independently of labels; semantic wiring needs overlay version and validated or provisional role IDs. MAP-WIRING predicate requires complete scoped wiring, not B7 terminal failure with no graph. |
| B8.first / B8.all | Separate first campaign completed, first validated role certificate, each site's closure predicate and all 56 closed. A fully executed first campaign can legitimately fail, and should not block independent sites. |
| B9 | Requires 56 distinct valid site predicates on one compatible joint map version and numeric/coverage manifest. Not just B8.all generic PASS. |
| B10model | Actual X5 archived generations and audit permission for this file, any lineage (including recovery), not just A4.5 done. Parent traces may start early independently. |
| B11 / MAP-GAUGE | Bind both released-file instances, and their versioned validated parent inventory; early partial gauge can be reported without full predicate. Every X2 file creates its own instance; do not gate its execution on unrelated released-file B4d. |
| B12 | Certify each validated role as soon as it passes, not after all role tests. |
| B13 | Separate frozen method, structural result, semantic closure and benchmark path authorization/evidence per family. LFM3 mapping not gated by LFM2 success. |
| MAP-CLOSED | Require MAP-M0/M1/M2, MAP-WIRING, all 56 compatible site closures, B9 joint evidence and MAP-M4, with version equality and all other-operation residuals. |

The count of 24 trophy nodes is a grouping of templates, not 24 actual achievements. Implement separate F75 etc., R75 etc. and 56 MAP-L predicates keyed by lineage/version. `T7a/b` and `T1a/b/c` have individual evidence even when aggregate trophy open. No test can award a trophy from a task status or existence of an empty file. `passed_before()` constructs a hypothetical state with all ancestors PASS; it tests local topology, not real executable readiness.

### 3D. Isolation and remaining legacy conflicts

The new isolation rule is right. Two old instructions still need explicit removal, not simply the general precedence rule. `docs/specs/s1-tool-data-screen.md` line 120 allows low-recall screening to be used for scale-only training, and line 121 lets baseline failure splits choose text. Both contradict shared §3. `conversion-track.md` A1.3 item 4 (line 220) measures per-question correlation on the two public PrismML files to fix run count. The variance-only information can be used in a blinded, frozen sample size design inside the steward, but it must not inform candidate/data/optimizer choices. Public numbers from the literature are not the same as our own R failures.

Replace S1 §6 last two bullets:

> A screen below its preapproved detection requirement does not release prompts to any training arm, including scale-only distillation. Uncertain or failed cases remain quarantined. Revise and validate the screen on an independent control panel, or replace the source with independently constructed and screened items. Training text proportions are fixed from provenance, T/D development diagnostics and V_pilot, never from project-generated R item results or failure splits.

Add to A1.3 item 4:

> Measure the correlation in the isolated evaluator and keep it restricted. Any use in confirmation sample sizing is a preregistered variance-only internal rule, blind to candidate identities and outcomes; development receives no item records or score-dependent signal. V_pilot supplies all development choices. If a permitted sample-size disclosure is result-dependent, declare its scope and log it under shared §3.

Also resolve the shared §3 rule 1 absolute exclusion versus rule 7 exposed ladder language: an exposed lineage may have descriptive R scores and independent H confirmation but cannot claim R was unseen or use actual R prompts for any training. Any scientific success claim requiring selection-independent R must remain open or be separately labelled. Control leakage through Git history, shared indexing/retrieval, evaluator timing, branch schedules, owner hints and cross-track evidence. Public release at the declared end of a development period does not make later R reuse independent.

## 4. Inventory and external assets

### 4A. General verdict: CHANGE to an admission registry, not a mandatory download list

The inventory is a major improvement, but lines 3, 9 and 10 claim exact identifiers and owner download before work, while almost every revision is still unpinned and several assets are not yet chosen. A parent silently replaced by "the downloaded one" (§2 line 18) violates never-substitute rule. Do not download all dictionaries and all external data before B1 or A1.2. This is about dependency clarity, not a compute ceiling.

Replace §1 items 1-3:

> Each inventory row declares asset ID, role, exact repository and file(s), immutable revision, expected hashes or signed/verified content identifiers, license/provenance status, allowed split and lineage, platform, dependent steps and status CANDIDATE, APPROVED_FOR_ACQUISITION, VERIFIED, ADMITTED, QUARANTINED or UNAVAILABLE. Only ADMITTED assets may enter a model job. Acquisition can precede scientific admission inside a segregated owner-controlled staging area. The owner downloads only the assets of the next authorized stage, including necessary software/dependency locks; agents verify offline at first use. Pin the requested revision before acquisition. A differing revision is a candidate change requiring recorded approval, not an automatic parent replacement. Unknown fields remain explicit and block only the consuming task. No unlisted asset, remote code or credential is used. Record every generated corpus/manifest and its ancestry, including V, D, H and T.

The reference read `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` is an intended Qwen revision from the research; verify actual owner files. Do not call it the effective teacher until X0/D8/parity. Add exact packaging and filename to each comparator. Add `precision-numerics/Boole-1.7B-GGUF` and `PrecisionNumerics/boole-demo` as diagnostic reference candidates; the public source model's native packed Safetensors and the expanded GGUF are not interchangeable. Add PrismML MLX package if actually used by S2, verified from its source (S2 §2 requires all packagings; the present inventory lists only GGUF/unpacked). Otherwise narrow S2 primary scope and record optional packaging checks.

Inventory note line 45 claims a check on December 14, 2026; the review environment date is December 13. The actual archive contains that line; I cannot certify that future-dated observation. Replace date with the actual observation timestamp and record which route supplied it. Do not treat a search cache as a verified current file revision.

### 4B. New training prompts: individual verdicts

**Recommendation: yes to these as investigated source candidates, no to wholesale training approval.** The owner can stage the first, second and fourth under quarantine once licenses and exact revisions are pinned. Hold the third until provenance permits a safe subset. The following external publisher cards were inspected for provenance and format, not full corpus rows. No contamination counts are available. "Only prompts" does not avoid a contaminated prompt. A parent answering a restated test question creates another contaminated descendant.

| Source | Verdict | Primary evidence | Qualification |
|---|---|---|---|
| nvidia/OpenMathReasoning | CHANGE: conditional candidate | https://huggingface.co/datasets/nvidia/OpenMathReasoning ; https://huggingface.co/datasets/nvidia/OpenMathReasoning/blob/main/README.md | CC BY 4.0 release; 306K unique problems with solutions and 193K additional problem-only examples described; source includes AoPS and some MATH training-set questions. Prior decontamination is not our ten-task screen. Dedup problem families, recover ancestry, reject MATH overlap; do not use generated CoT, TIR, GenSelect outputs. |
| nvidia/OpenCodeReasoning | CHANGE: conditional candidate | https://huggingface.co/datasets/nvidia/OpenCodeReasoning ; https://huggingface.co/datasets/nvidia/OpenCodeReasoning/blob/main/README.md | CC BY 4.0 release; 735,255 solution records over 28,319 unique programming questions. TACO, APPS, CodeContests and Codeforces ancestry. split_1 has 167,405 rows requiring recovery by dataset/split/index rather than an inline prompt. The card excludes some upstream test splits, not all Summit code-task restatements. |
| nvidia/OpenScienceReasoning-2 | REJECT current admission; keep provenance investigation | https://huggingface.co/datasets/nvidia/OpenScienceReasoning-2 ; https://huggingface.co/datasets/nvidia/OpenScience | CC BY 4.0, 1.6M synthetic Q/A pairs; explicit purpose includes improving GPQA-Diamond. Updated original questions plus new generated questions and new DeepSeek-R1-0528 solutions. This is a risk indicator, not proof of overlap. Need seed provenance, inheritance and complete screening before release. |
| HuggingFaceFW/fineweb-edu | CHANGE: conditional generic-text candidate | https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu ; https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/main/README.md | ODC-By v1.0 database; educational filtered Common Crawl. Card describes 1.3T-token release and prebuilt 10B/100B/350B samples, not an instruction prompt pool. Contains web text that may reproduce benchmark items. Pin a sample/dump, source URLs and document IDs; screen before chunking, and use as generic text rather than arbitrary chat prompts. |

Proposed replacement inventory §6B:

> All four entries are QUARANTINED candidates, not authorized T. OpenMathReasoning: use unique `problem` records with AoPS/MATH ancestry and upstream rights checked; exclude unknown ancestry, all contaminated clusters, and all supplied generated solutions/selection prompts. OpenCodeReasoning: admit only reconstructed unique `input` problems with pinned upstream dataset/split/index and license; add TACO and APPS as explicit dependencies for split_1 or exclude split_1 until reconstructed. Exclude all upstream test-derived or Summit-overlapping task families, not just the CodeContests and Codeforces tests already excluded by the publisher. Do not import R1 output or solution. OpenScienceReasoning-2: no admission until original and generated question ancestry, seed sources and GPQA/MMLU-related risk are resolved; untraceable clusters remain excluded. FineWeb-Edu: pin the chosen sample or dump and source document IDs; use only screened generic text, not presumed questions. Preserve dataset attribution and upstream terms for each record. An owner download into quarantine is not permission to train. Independently authored, verified problem generators with fresh seeds and exact answer oracles supply missing domains and an alternative to any rejected source. Use the same screening and manifest gates on their outputs.

#### Why I would add our own data generators now

This is an engineering improvement, not a new benchmark. We have narrow task families with large ability loss; generic distillation alone can preserve the teacher's wrong answers. Include independent programmatic math, executable small code tasks, tool schemas/state machines, logic and instruction constraint generators, using independent authored grammars and seeds never taken from R. For knowledge, use source-attributed independently chosen facts and questions, not benchmark derivatives. For science use dimensionally consistent synthetic problems with exact answers where possible, plus independent human-verified conceptual questions. Keep teacher-right and teacher-wrong strata, and matched KL-only/verified-answer arms (A4.4 already contains them). Record the template family and all derived variants together so no generator seed or near-copy crosses T/V/D/H. Generate new H from a separate authoring context. These routes let us avoid a questionable dataset without waiting for it to be cleared; the best text mix is a development experiment, not an a priori declaration.

### 4C. Screen S1 and release policy (critical before any corpus is admitted)

S1's exact positive controls and negative control are helpful; the 80% restatement result is a minimum diagnostic, not proof of no missed test paraphrase. S1 §3D's 10% query / 25% tool thresholds are still proposals and §8 still asks for a decision. Recommend adopt as conservative whole-source rejection triggers, with every identified or uncertain cluster excluded even below them. They do not authorize a contaminated remainder. The source ancestry rule wins when actual test derivation is known. A negative control with more than 1% flags triggers adjudication and calibration, not automatic loosening. Broad source overlap could be real. Report denominators and confidence intervals for positive-control strata, ANN recall or exact search verification, and hard negatives. A single embedding cosine threshold is not portable across embedding models. Exact/normalized/n-gram, semantic retrieval and independent task-structure matching must be used, not any one method alone; code tests and tool signatures need structural comparisons.

Replace S1 §5 and §8 threshold language:

> Before the admission campaign, freeze the screen's candidate-retrieval recall test, matching thresholds, detector version, independent planted controls (exact, normalization, translation, changed numbers/names, semantic paraphrase, code/test equivalence, schema/multi-turn equivalence) and a minimum acceptable lower confidence bound for detection by stratum. At minimum exact and normalized positives are all caught. The existing 80% restatement point estimate is a diagnostic; failure of the approved detection bound blocks admission. No false-negative tolerance authorizes known restatements. The 10% query and 25% tool-definition flags are conservative whole-source rejection thresholds, not safe contamination allowances. The data steward adjudicates uncertain clusters in a restricted review file, returning opaque exclusions only. Repeatability, lineage exclusion and cross-split checks must pass. Never export benchmark text or its generated paraphrases into the development repository. For missing/gated sources, proceed with approved alternatives; do not bypass terms.

I do not choose the numeric semantic detector precision/recall bound from unmeasured embeddings. Both reviewers approve it in the concrete S1 spec before use. Even an excellent detector cannot prove the universal absence of every paraphrase; retain the operational limitation and quarantine unknown ancestry. Do not read test content for prompt generation.

### 4D. S5 pairs: each verdict and purpose

S5 is useful as a diagnostic of what successful and unsuccessful low-bit training does to weights. It is not proof of what PrismML's secret training did and not a prerequisite to learn from the two same-parent Qwen files. `trials.md` line 45 and `docs/research/batch-4-pair-search-comparison.md` lines 46,82 support this hierarchy. I agree with the intent to use contrast pairs, disagree with requiring all of them or applying S2's Prism-specific test unchanged.

| Pair | Verdict | Evidence and limitation |
|---|---|---|
| all lwang (`alllwang/bonsai-repro-1.7B-ternary`) vs Qwen3-1.7B | ACCEPT candidate, high priority | Publisher raw card https://huggingface.co/alllwang/bonsai-repro-1.7B-ternary/raw/main/README.md declares 1024-wide signed Hadamard basis, 42 zero and 86 signed entries per 128 group, BF16 folded-back storage; 20,000 × 8,192 = 163,840,000 processed tokens. Transform both parent and child to identical coordinates, audit the numerical effect of BF16 storage, report zero state separately. Not strict binary. |
| fredericowieser TinyLlama v1.1 BitDistiller vs TinyLlama/TinyLlama_v1.1 | CHANGE to optional control | https://huggingface.co/fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline identifies parent and asymmetric clipping/CAKLD, BF16 stored type. Self-reported four-task QA mean .378; neither matched parent score nor raw packed binary code proven. Card did not confirm the 400 steps or grouping in the viewed text; repository research reports them. Verify exact revision/config before comparison. |
| HF1BitLLM 100B vs Llama3-8B-Instruct | CHANGE to optional family control | https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-100B-tokens ; https://huggingface.co/blog/1_58_llm_extreme_quantization ; https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct. Publisher describes continuation from best short-run linear checkpoint, not independent 100B-from-parent trial. NousResearch is a candidate copy of the original, not proven byte-identical to exact trained parent by its card. |
| HF1BitLLM Linear-10B | ACCEPT as optional paired family | https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-Linear-10B-tokens. Named schedule, compare with common parent only after actual tensor/format/provenance check. |
| HF1BitLLM Sigmoid-k100-10B | ACCEPT as optional paired family | https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-Sigmoid-k100-10B-tokens. Same caveat. The three siblings are not three independent architecture replications. |

Primary code/blog indicates gradual ternary *and activation* quantization. A BF16/BitNet container or a downloaded 1.58-labelled file is not proof of exact ternary weight geometry. The 8B group is informative about continuation schedules and qualitative signatures only. Do not use their quality figures as Qwen retention evidence. If the precise original parent hashes cannot be proven, mark approximate lineage, not a verified pair. Do not use a mirror to bypass license or access terms.

Replace inventory §3A opening and A2.4 item 1:

> S5 has a required core: the pinned PrismML/Qwen and Boole/Qwen released pairs, with exact coordinate and effective-parent checks. The independent ternary reproduction is the first additional diagnostic when its transform and source identity are verified. TinyLlama and the three HF1BitLLM checkpoints are optional contrast pairs, retained in the ledger and run under individually approved identity and decoding adapters. The three HF1BitLLM files are one related family. Each adapter records parent revision, child revision, tensor matching, transformations, group width, zero/asymmetric states, storage and scale definition; it refuses an unsupported geometry. Apply the common measurement definitions unchanged only on a common valid domain, report non-comparable statistics as such, and never impose PrismML's historical numerical acceptance targets on another pair. Required-core Boole projection and block swap do not wait for optional contrast acquisition. These observations diagnose candidate mechanisms and do not enter the parent-only training lineage as learned weights or deltas.

### 4E. Runtime and repository moves

ACCEPT ggml-org/llama.cpp as the named unmodified runtime for T1c; pin the exact upstream commit and build flags. PrismML's fork is a reference only. Upstream `src/llama-quant.cpp` https://github.com/ggml-org/llama.cpp/blob/master/src/llama-quant.cpp has a quantization eligibility function excluding 1-D tensors and named norms, while https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/quantize.cpp lists Q1_0 as 1.125 bpw. This confirms the quantizer is not a proof of strict every-learned-weight support; it does not by itself establish loader/kernel impossibility. The actual T1c test remains open. Avoid a modified runtime or hidden float norms, and use the independent strict decoder for science even if T1c fails. Do not freeze a current main branch instead of a hash.

ACCEPT names `https://github.com/decoderesearch/circuit-tracer` and `https://github.com/OpenMOSS/Llamascopium`; both public current repository pages returned. Exact old redirects, commit correspondence and API compatibility not independently pinned. Record those on acquisition.

CHANGE Boole demo not-found note. Direct URL `https://github.com/PrecisionNumerics/boole-demo` returned an internal retrieval error here, but a separate indexed search returned its public README, two commits, package and test tree; https://huggingface.co/precision-numerics/Boole-1.7B links to it, and https://huggingface.co/precision-numerics/Boole-1.7B-GGUF identifies the GGUF and pinned-runtime demo. This is evidence of a public release and intended loader, not proof of present exact repository bytes or a complete implementation audit. Replace note:

> Direct access was unsuccessful on the prior check; public indexed repository documentation and both model cards identify the Boole demo. Recheck the actual commit on acquisition, record its status and pin the loader and test code before use. Include the separate expanded GGUF in inventory for reference parity; preserve Safetensors shared signs/two scales and GGUF separately stored matrices as distinct packaging.

No new forms/credentials were used in this review. GPQA and xLAM are listed as gated: if the owner elects not to accept terms, do not acquire through another route that evades them. S4 can use its MMLU-only branch; full ruler T0 cannot omit GPQA and claim ten benchmarks. Build scorer fixtures without those assets.

### 4F. Five unresolved choices

1. Labelling model (B6): ACCEPT deferred to campaign spec. Require local, pinned revision, prompt, seed, decode and hypothesis template; independent deterministic/human validation, not self-validation. Provide a native rule-based labeling baseline and permit unresolved roles.
2. Embedding model (S1): CHANGE from just "one open model" to pinned local embedding baseline plus calibrated retrieval/index configuration, tested recall on each task family, exact/structural fallback. Select on planted controls and hard negatives, not on how much candidate text survives. No specific model approved without that specification; candidate choice is an agent task, not an owner question.
3. Negative control (S1): CHANGE. Independently constructed, provenance-documented instruction-only corpus with no tool calls and separate known hard negatives, all screened; no shared prompt generator seeds with T/V/D. A public set can be a supplemental candidate, not presumed clean. Freeze before running. Do not reject real flags merely to meet <1%.
4. Instruction/knowledge prompts: ACCEPT deferred candidates but require concrete independently authored generators and provenance sources in the first A1.5 spec. The present inventory also misses sources for B2 D, V and H. Add generated-asset rows and the steward manifests, not a generic approval of unknown data.
5. No judge: ACCEPT under D4. Rule-based scoring, exact checks, executable tests; ambiguous/unsupported extraction handled by the frozen policy and reported. No paid API.

## 5. Every new step's goal, work and pass test

Verdicts here apply to the new acceptance contracts, not a request to remove the experiments. Each quoted replacement is paste-ready. The graph repairs in §3 apply as well.

### A2.1 (conversion lines 314-326): CHANGE

Correct goal and S2 coordinate-first dependency. Accept 28.38% ±0.1 point and scale ratio 2.257 ±0.01 as a historical reproduction target on the identical verified pair and definitions (S2 §6, §8), not a criterion for whether an actual measured difference is real. S2's all-groups-no-zeros assumption can fail for a valid zero-scale group; distinguish arbitrary zero sign bits. Sign agreement near .5 is a clue, not proof of rotation or mismatch, and agreement >.5 is not proof of identical basis. The interpretation "growth everywhere means scales carry part of recipe" is not causal evidence; either pattern only motivates tests.

Replace pass/reading:

> Pass the synthetic oracle, grouping/scale decoding, identity/coordinate checks and deterministic replay. Report historical PrismML fingerprint targets only for the identical pair, matrix selection and definitions; a discrepancy opens a reproduction ticket with exact packaging/revision/weighting, not a fabricated match. Zero-scale groups are counted separately and do not imply a wrong format. A suspected coordinate mismatch blocks affected comparisons until resolved. Scale distribution and sign movement are descriptive; claims about training causality require controlled legal repairs.

### A2.2 (328-336): CHANGE

S3 §3C uses sorted order and bounded swaps (20 passes). That is a heuristic reachable value, not a certified global ceiling. It tests weight-space distortion, not downstream capability. A small gain on other architectures cannot close I1 for all Qwen body methods. Exact permutation parity must precede any model-level claim; the tied matrix and norm vector transforms preserve both roles. S3 §3A's group variance formula is unnormalized squared error for the least-squares scale before FP16 rounding, not the relative error itself.

Replace:

> Pass the S3 synthetic fixtures, reproduce identical tables under fixed seeds, verify legal shared transformations algebraically and report FP16-rounded and real-scale results separately. Label independent sorted orders and free factors that cannot be folded as oracle/heuristic diagnostics, not realizable strict variants. The normalized squared error is the summed group error divided by the relevant original squared norm; a real-scale group error equals 128 times population variance of magnitudes. A small observed weight-error gain lowers priority only for that tested ordering and objective; it does not close I1 globally. A larger effect registers a parity-tested end-to-end legal arm.

### A2.3 (338-351): CHANGE

S4's top-token agreement ≥99% is a useful initial compatibility screen, insufficient for "same model" at the score level. Same coordinates, dtype, sequence positions, logits and cache path need measured equivalence; separate model/runtime variants. A difference >8 points may reflect harness rather than defect; do not tune toward published numbers. X3a needs compatible parent dictionary and D corpus in B4d, S4 is primarily diagnostic. Narrow misses may respond to scales; early hidden-state drift does not establish sign-only repair.

Replace:

> Pass pinned coordinate, template, scorer and deterministic replay fixtures. Report the ≥99% top-token preflight plus paired logit/probability/cache discrepancies and prespecified numerical tolerances; unresolved backend differences stay named rather than passed as equivalence. Explain outside score deviations as comparability limitations or genuine defects, without tuning toward them. S4 is complete with its registered diagnostic items and outputs; X3a is separately completed by the compatible dictionary view on the same authorized D subset, with exact X2 file hash. Report hypotheses about scale/sign, mid-layer and format damage, and test them against matched interventions before attributing causes.

### A2.4 (353-364): CHANGE

Retie derivation is correct for scalar quadratic sensitivity with shared signs: minimizing h_in(s-u)^2 + h_out(s-v)^2 yields s=(h_in u+h_out v)/(h_in+h_out) and the stated cost. With h=(2,6), u=1,v=3, s=2.5, cost=6 (executed). General coupled Hessian does not reduce to independent scalar average. FP16 rounding nearest neighbours only minimizes the separable local quadratic when other coordinates fixed. Need actual sign compatibility, both roles and full model loss. S5 fingerprint acceptance must be generalized as §4D. Block swap bidirectional is a diagnosis, not causal attribution to a single destroyed block because surrounding weights coadapt.

Replace pass:

> The required core S5 pairs pass their identity/decoder fixtures and applicable common fingerprint measurements; optional pairs have their own terminal records. Re-tie synthetic scalar and coupled cases reproduce a reference constrained objective; check legal FP16 scale candidates, nonnegative scale, zero total sensitivity and nonshared sign cases explicitly. Produce a strict-audited Boole projection with separate full-forward validation, or record why none is admissible. Bidirectional block swaps on every registered block use identical contexts, matched random restoration controls and report paired effects with uncertainty; oracle swaps are not strict candidates. Finish even with an adverse scientific result; only a valid projected file that satisfies the frozen V_pilot admission limit opens its recovery lineage.

### A3.1 (370-382): CHANGE

The three arms and label control are right. "Signs unchanged" conflicts with training binary gains if their signs move. Clarify whether only dense signs are frozen versus gains. If the recovery start has FP16 norms, a strict candidate must project them before counted evaluation. Training should not wait for ruler score; current PASS requires all counted scores. A flat slope on the ruler cannot trigger development without exposure; use T/D/V pilot or registered V selection instead. Require each arm's valid terminal outcome, not all scientifically successful runs.

Replace pass/reading:

> Freeze the exact mask and distinguish unchanged dense signs, trainable binary gain signs, and any named 16-bit gain track. Each arm finishes its registered checkpoints or a valid preregistered stop with full attempt record; invalid technical attempts are not completion. Audit decoded packed values, tied aliases, masks and FP16 scale storage. A3.1 training completion needs no ruler score. Each selected frozen strict file is submitted separately under the recovery selection lock and counted only by the isolated evaluator and its rung predicate. Extension/switch decisions use the frozen T/D/V development rule, never an exposed R slope. A failed arm stays in the ledger and does not block independent recovery branches.

### A3.2 (384-399): ACCEPT D6 wording, CHANGE execution test

The revised rung line is exactly right. Equal exposure and equal sign-change rate are distinct estimands; specify controlled optimizer, seed matching and schedule. The "fixed closed-book knowledge probe" must be authorized non-R data. Every arm finishing last checkpoint contradicts registered divergence/technical stop; use valid terminal records.

Replace:

> Start from the content hash chosen under the recovery V_select lock, query allowance and lineage. Run every registered arm to its scheduled checkpoint or preregistered scientific stop; record movement, separate compute ledgers, sign-change matched estimand and packed codec validity. Invalid runs follow the frozen technical retry rule. The fixed closed-book probe is a pinned development-only split. Report adverse outcomes; no new arm is selected on R. Rungs are awarded only by section 2B (D6).

### A3.3 (401-408): CHANGE

Good early/late on-policy and matched fixed-text controls. Need a named start for each; late stage cannot run from an unspecified future A3.2 file. Teacher generation and every student continuation screened before reuse. Objective reverse KL needs support semantics, no silent approximation. "If it helps, enters formula" can transfer method knowledge, but not released weights/targets/learned deltas or optimistically select based on protected score.

Replace pass and implication:

> The early instance starts from its registered recovery initializer; the late instance starts from the named, valid recovery checkpoint selected by the authorized development procedure. For each, match prompts, processed tokens, seeds and exposure, declare teacher scoring prefixes/objective/support and extra rollout compute; screen all generated descendants. Record paired development intervals and every terminal attempt. A positive authorized development comparison prioritizes a new parent-only on-policy arm from its own fresh weights, parent targets and approved T; no recovery-derived learned quantities or ruler decisions cross boards.

### A3.4 (410-416): ACCEPT principle, CHANGE conditional outcomes

A precommitted loss limit is correct, and nonadmission does not prove recovery impossible. Do not encode "passed" as both successful training and rejected projection. Use a branch disposition distinct from a scientific success.

Replace:

> If projection is valid and passes the registered admission limit, run A3.1/A3.2 from its immutable hash under its own recovery campaign and anchor. If not, record NOT_ADMITTED with the measured reason and a legal projection repair/revival ticket; this completes the admission decision, not the training or a rung. A missing or technically invalid projected artifact blocks only this branch. No other recovery waits for it.

### A4.1 (420-435): CHANGE

Important improvement: two legal floors plus forward-only and retraining ladder. Correct covariance objective for fixed signs B. Need calibration H definition by matrix/role, coupled tied scales, PSD check, zero handling, signed groups, logical groups and FP16 refit. Ordinary least-squares scale group mean is only optimal for identity metric. Synthetic two-coordinate example in attached check gives weighted optimum 2.8 vs mean 2, weighted squared error 3.6 vs 10. Do not imply coordinatewise neighbouring FP16 values globally solve coupled discrete scales. Both with/without fold creates four variants if both options applied, T2 text says two; choose predeclared canonical unfolded floors and separately labelled fold versions. D15 fixes anchor. Pass currently needs evaluator score, which contradicts A4.2 no-score dependency. Rank only observed legal repairs, oracle ladder merely suggests them.

Replace floor pass and ladder pass:

> A4.1 file generation passes when the two canonical unfolded floor artifacts (group-mean and covariance-solved) are valid strict files, calibrated solely on the authorized T split with fixed covariance, damping, solver, tied-role and FP16-refit rules. Report KKT/constraint residual or objective gap where computable, and distinguish approximate rounded scale optimization from certified optimum. Folded variants are separate named arms with exact pre-quantization parity. T2score is a separate task, and T2 requires complete sealed scores of both canonical files; unscored floor files may already feed A4.2 and the forward ladder. The forward ladder finishes with complete oracle probe/control records; the retraining ladder with registered legal repair tests and their negative results. No oracle's score is a strict result. Rank by observed legal recovery with intervals, not oracle restoration magnitude alone.

### A4.2 (437-454): CHANGE

Parent-derived compensating start is valuable. <1% signs changing is a stop diagnostic, not convergence guarantee. Fitting output role then input/body and final gain may harm embedding use; keep explicit tied-role comparison and other initializations. The new pass only says scored on D/screen, omits validity and proof of no training.

Replace:

> The P1 packed file passes strict codec and lineage audits; every matrix's fitting objective, covariance data, sign trajectory and stopping reason are recorded; the single tied matrix serves both roles and final gains obey the strict track. Compare output-first and joint-role fit where the specification calls for it. A1.5/T calibration supplies all fitted quantities, and D development only screens fixed checkpoints. Use the exact floor hashes, not T2 scores. Report valid diagnostics even if P1 loses; retain other starts. Do not claim a global optimum from the one-flip stop.

### A4.3 (456-475): ACCEPT with small correction

Pilot protocol and three seeds per arm, never eliminate Qwen route on 135M, are correct. Nine items are still not runnable until concrete arm grid, corpus, held-out panels, packing, seeds and outcomes are frozen. Current dependency only D1/D2 in text, graph adds F1p. Replace dependency/pass:

> Depends on F1p, pinned SmolLM2-135M and the authorized pilot campaign, with approved pilot data and codec/format fixtures. Each registered pilot arm has its valid terminal record, all planned seeds or explicit technical failures under the frozen retry rule, and the resulting priority/settings hypothesis or unresolved status. A pilot cannot remove a 1.7B route or become its confirmation.

### A4.4 (477-539): CHANGE

The combined approach remains the strongest: at least two optimization mechanisms per start, matched verified-answer controls, coordinated search, no fixed final ceiling, and revived candidates. But pass currently lets *every* arm be unrun with a reason, yet T3 trophy requires every arm trained or cut by prewritten rule. `T3` needs a real preregistered comparison and replayable selection, not a winner chosen from one convenient run. Common baseline pilot and concrete stage table must precede choices. `A4.4` can start early without all retraining ladder results, but any adaptive selection of tickets must follow a frozen design and only T/D/V data. The T_inner designation is adaptive development, not a final validation split. Preserve hard failures vs scientific negatives.

Replace pass:

> Every required start is compared under at least two registered mechanisms at matched exposure, and every required control and candidate reaches its scheduled stage or a precommitted valid cut; optional or technically unavailable arms remain separately identified, with reason and revival condition. The complete design includes a nonempty matched race and one champion per required mechanism until its extension criterion is assessed. A cut is not a scientific impossibility claim. The winner replays from immutable V_select records under the approved query allowance and fixed selection rule; V_audit is one-use independent regret evidence. T3 remains open if required comparisons were never executed or the selection rule cannot be replayed. No sealed R evidence selects an arm.

### A4.5 (541-551): ACCEPT principle, CHANGE confirmation design details

Fresh training, 1.4 raw point non-inferiority, separate predicate outcomes and receipt-only development are right. At equality, normal-approximation SE≤1.4/(1.96+1.282)=.432 raw points; good. Earlier preregistration line 284 still says 0.50; make it derived from actual alpha/power, not historic threshold. Each further rung is a new version with separate locked error allocation and valid predecessor/anchor. If 5 runs all finish but fewer than fixed valid runs exist, do not award a trophy. Preserve both conditional quality and reliability.

Replace:

> For each frozen recipe, fix valid-run target, attempt schedule, technical retry policy, alpha allocation and paired run/document/item estimator before training. Report every attempted run and validity rate. Each confirmation emits complete restricted evidence and separate T4/rung/T6/QUAL predicates, not an aggregate task PASS. At nominal two-sided 95% and true equality the 90% normal-approximation SE target is .432 raw points for T4; recompute for the actual allocated alpha and pilot variance, including both run and item dependence. Later attempts use the registered development choice and independent confirmation policy; no protected result changes a development choice without exposure record.

### A4.6 (553-574): CHANGE

I strongly support the direct map-guided sign repair and effect-targeted start. The work includes G_sign and E_init but outcome rule line 573 mentions only E/F. G_sign/E_init could win even if E/F fail; do not miss that path. Need match search compute separately from tokens, not just "same budget"; record candidate evaluations. Control C magnitude/sensitivity plus all named controls; multiplicity, role ancestry and certificate compatibility. H_eff PSD check validates local approximation not global optimum. 128 choose 2 = 8,128; correct.

Replace pass/implication:

> Each map arm and its preregistered matched nonmap controls has a valid terminal record with equalized token exposure and a separately matched search/compute comparison, exact packed-format validity and independent V selection. G_sign and E_init each have their own decision predicate against magnitude, gradient, native sensitivity, random and shuffled-map controls; E/F have the stated feature/intervention controls. A positive, independently confirmed advantage of any registered map mechanism can open a new parent-only recipe version even when others lose. Apply the frozen multiplicity and revival rules; map data and learned effects must be D-derived and lineage-compatible. X4_READY and approved T, F1s and start hash are prerequisites. Plain conversion never waits for X4.

### A4.7 (576-585): ACCEPT, CHANGE pass distinction

T8 direct contrast is right. At parent macro 58.24 and true student equality, margin .5824 / 2.9264=.1990 raw point SE (nominal normal approximation). With alpha spending, recompute. Capacity experiment cannot veto observed T8, and its absence need not delay a valid attempt. "Each attempt is run and scored" is a task completion, T8 is separate. Accept with:

> Each registered attempt reaches its valid terminal record under A4.5's campaign and rung rules, with direct T8 contrast and per-benchmark guardrails adjudicated separately. Compute power from actual parent mean, variance and alpha allocation. No failure of the capacity proxy or an open research ticket substitutes for a measured T8 outcome or stops unrelated engineering.

### B8 (343-364): CHANGE

First tractable and hard contrasting site and role-by-role X4 are the right engineering strategy. New PASS says each of 56 has closed or open record; graph says B8.all "every site closed", which is not the same. Avoid one failed role preventing others from being tested. D12 numeric manifest is a prerequisite for closure confirmation, not discovery. Need real role evidence on independent panel, dose-response and hard negatives; no claim of joint closure from separate sites. A certificate must include unresolved inventory coverage. All sites can have an open record on day one; that alone is not a completed causal campaign.

Replace:

> A site campaign finishes when its complete registered intervention and reconstruction tests have valid terminal records, all four checks evaluated, and either a closed predicate or an open residual/repair ledger with uncertainty. A site's trophy is awarded only for all four approved checks on its fresh confirmation panel. First-site campaign completion is not synonymous with first validated role or first closed site; emit X4 per role when its validation passes. All 56 site instances remain independently schedulable. `B8.all` for B9 means 56 distinct compatible site closure predicates PASS, not merely 56 open-or-closed records. Discovery can proceed before numeric D12 confirmation thresholds are approved; no closure is awarded before that approval.

### B9 added rests/pass wording: ACCEPT with explicit version condition

The joint test includes every other operation's residual and all metrics and strata, and requires widening and validated roles. Correct. `map-track.md` §3C distinguishes output-null from explained computation. Replace dependency:

> B9 takes the exact common map version that has all 56 site predicates and structural/non-site residual records, and its independent D12 confirmation manifest. If individually closed sites refer to incompatible bases or changed weights, revalidate the affected sites and joint interactions. The whole-model test and widening use unused panels under the declared error allocation. Rare/unresolved roles stay open; bounded certification does not win MAP-CLOSED.

### B12 (430-440): CHANGE

The certificate is substantially right; shared X4 includes target computation on T but B12 pass omits it. Matched random controls need same sensitivity as well as norm/frequency/count, plus matched search exposure. Effect estimates from D may be fixed functions applied to T but never copy D activation/prompt records into training. Bind role/hash and parent-only lineage, gradients/normalization and exact hook. No R or V or recovery-derived data.

Replace:

> Each X4 is a signed-off local causal certificate with exact parent/model hash, hook, basis/version, role and effect split ancestry, effect uncertainty, frozen weight/target function to be computed on T, known failure domain and matched norm/frequency/sensitivity controls, shuffled weights and random intervention targets. No D text or cached D activations enter training, and no released-file-derived learned quantity enters the parent-only board. Loader verifies hashes, dimensions, hook semantics, derivative/finite-difference fixture and the control generation before enabling that arm. Emit one X4_READY per role immediately; no complete map or unrelated damage audit is required.

### B13 (442-473): ACCEPT strategy, CHANGE acceptance precision

Freeze method early, no full-Qwen closure dependency; correct. LFM2 32 sites and LFM3 48 as architecture hypotheses from current config/research, count actual headers/operators. Preserve convolution tap orientation, separate B/C/X, recurrent buffer boundaries, LFM3 head sigmoid and postnorm. Merely training attention/MLP dictionaries omits convolution semantics: add explicit gated convolution native decomposition and residual-dictionary/conditional-role alternatives. The equation in line 463 is a compact idealization; actual branch projections, bias, tap order, norm and cache must match the pinned implementation before attributing roles. Cross-tokenizer alignment by raw spans is good but token boundary differences and context window coverage must be explicit. The independent map can read target forward activations before conversion F2, but cannot reveal target quality or map-derived repair choices to Track A before the locked transfer. B13 closure text references same finish but needs family-specific B10 and approved path audit.

Replace:

> Freeze the structural procedure and architecture adapter before target measurements; each later causal-method version is separately frozen. Verify actual stored tensor inventory, graph operations, norms, head groups, gates, tap ordering and cache against pinned LFM runtimes. Treat the short convolution as its own mapped site, with native contributions by tap/channel and explicit B/C/X interactions and state; evaluate convolution-specific semantic bases and residuals with the same intervention contract. Validate Jacobians, masks, prefill/incremental replay and window/cache boundaries. Freeze family-specific D12 strata, thresholds and site count before confirmation. MAP-LFM2 or MAP-LFM3 requires its own complete compatible six-level evidence, including its independently authorized protected benchmark paths and joint closure; structural completion earns only the appropriate waypoint. Mapping need not wait for Qwen semantic closure or the other LFM's success. Keep target map results restricted from conversion until both first frozen transfers have finished, except prior-approved non-quality structural interfaces and bug reports; any bug fix follows the versioned transfer rule.

This does not increase the trophy beyond the owner's "same finish" wording; it supplies the missing evidence.

## 6. New agent doctrine (shared §8)

ACCEPT. The plan is an executable hypothesis, not an infallible command. The new evidence-vs-preference distinction is helpful. "Never run an instruction believed to give a wrong result" can be misread as blocking on any subjective worry; preserve the qualification for uncertainties resolved by the test. Require explicit distinction between wrong measurement and an experiment expected to fail scientifically. Add:

> An experiment expected to produce a negative scientific result is not an erroneous instruction. An agent records the prediction and runs the registered safe experiment; a demonstrated validity, dependency, security, data or implementation defect pauses only affected instances. If uncertainty cannot be resolved by the step's own fixtures, register the smallest discriminating check and request review of the affected specification. A new engineering hypothesis with evidence can enter the authorized branching rules or a new version. "Questions and challenges" records checks, evidence, classification, affected tasks, proposed amendment and independent work that continues.

This protects trophy-driven engineering. No preference alone rewrites the plan, but genuine alternative mechanisms are not buried until an entire campaign finishes if its frozen branching rule permits their test.

## 7. Questions that still block a day-one agent

This is the requested literal readiness test: can a fresh agent holding only this repository know what to execute, what files it has, what its result means? It can begin coding immediately. It cannot award MAP-M0, T1 or RULER_INTEGRITY from the supplied archive because assets and implementation are not included. None of the questions below requires opening a new research round. Put their answers into the bootstrap specification before the affected task. Where the answer is an owner-specific path or machine fact, it is a local configuration variable, not a public file or a question about scientific design.

### 7A. Shared bootstrap

| Question | Required answer in repository |
|---|---|
| Which input snapshot and authority? | Exact plan commit and approval manifest; shared rules outrank historical specs. Amend §7/PLAN row C165 to distinguish strategy reviewed from gate built. No model run while only a static simulator exists. |
| Where are assets? Which exact files and hashes? | Define `SUMMIT_ASSETS`, `SUMMIT_RESULTS_PRIVATE`, `SUMMIT_PUBLIC_MANIFESTS` or equivalent config names; schema of owner-supplied asset manifest with relative path, revision and expected SHA; offline verify. Never write machine paths into public evidence. |
| Which language/runtime, dependencies, build/test command? | Freeze approved local toolchain, package/version lock, offline dependencies, fixture command and install receipt. The plans name Python research scripts, but do not yet supply production codec or evaluator. Do not require credentials; owner handles installs. |
| Where to put static outputs, tests, failures and task status? | One canonical directory per task/version, append-only instance/attempt record and deterministic synthetic fixtures; specify allowed input namespaces and output ACL. The public manifest must contain no protected results. |
| Who approves which concrete stage and how? | Both reviewers approve campaign hash; owner launches actual model run once; static tasks use a signed-off build spec but no model-execution permission. A missing asset returns BLOCKED_DEPENDENCY; a missing owner install returns BLOCKED_OWNER. |
| Is everything in inventory needed immediately? | No. Owner stages only day-one Qwen artifacts, chosen PrismML GGUF and tooling for B1/A1.2; scoring data staged restricted later; optional comparators/dictionaries/data do not hold static build. |

### 7B. B1 static byte inventory

1. Which parent revision? Pin the intended Qwen revision, file list and expected hashes from the owner's staged snapshot. If it differs from the research identifier, record difference and obtain both reviewer approvals before replacing parent. No silent adoption.
2. Which raw header rules? For each Safetensors file read 8-byte little-endian unsigned header length, enforce file bounds, parse JSON without duplicate names, validate dtype and shape, offsets relative to payload start, nonoverlap, byte lengths and contiguous coverage according to format, metadata separately. Check sharded index maps every tensor exactly once to actual file, no orphan/duplicate; distinguish logical parameter count, stored elements, byte totals and effective graph. Hash streaming raw tensor bytes in file order with exact offsets, not reserialized arrays.
3. What if one head absent or differs? Distinguish absent alias, equal raw bytes, differing bytes, differing dtype/shape; no guess. Compare hashes and streaming byte equality, report numeric differences only after dtype-defined parsing; D8 fixes effective teacher by pinned loader, actual forward verification later in B3. X0 contains serialized facts plus declared provisional loader policy, not invented runtime behavior.
4. Which tokenizer artifacts? Hash tokenizer.json, tokenizer_config, vocab/merges, special token map, chat template (external or embedded), config and generation config as present; list absent optional files, pin expected prompt fixture IDs. B1 is static; exact thinking-off render can be validated without model forward using approved tokenizer implementation. Do not import untrusted remote model code.
5. Which reference values? MAP-M0's expected stored 2,031,739,904 and tied 1,720,574,976 are hypotheses checked against header sums, not forced. No unassigned payload bytes except legitimate format alignment; Safetensors data offsets must follow actual format rules. Static proof does not require forward parity. A mismatch opens evidence ticket, not silent correction. X0 schema records every tensor and each alias.
6. How use existing readers? Audit `docs/research/batch-13-second-reviewer-support/read_header.py` and `batch-14-second-reviewer-support/model_bytes_audit.py` before adaptation, no auto-network calls. Add local file-only tests with malformed lengths, duplicate keys, overlap, truncated file, mismatching index, equal/different head and absent alias. Output `results/map/M0/parent-manifest.json` and canonical hashes. No execution on model until separate authorized job.

### 7C. A1.2 codec build

1. Which PrismML GGUF filename/revision, packing and opaque metadata? Inventory must name the exact file and expected hash; use lossless importer for its real format and independent decoder. No raw-file copy passes.
2. What is the canonical strict container? Write a versioned reference container schema (e.g. project-owned tensor manifest + packed payload) independent of GGUF export. Pin header/metadata encoding, tensor ordering, offsets/alignment, aliases, layout mapping, bit order, endian, FP16 scale rounding, zero and overflow handling, checksums and actual bpw denominator. GGUF upstream compatibility is a distinct export adapter/test, not permission to bend strict layout.
3. How handle row width exceptions and all learned tensors? List all Qwen native layouts, vector grouping, tied aliases and D3 LFM tap/QK pooling as explicit exceptions. Reject any unlisted/non-divisible tensor without higher precision fallback; the width rejection applies after approved logical layout. Independent decoder verifies every group, positive bit convention, canonical zero `0000`+16 `ff`, malformed cases, negative zero, subnormals and rounding ties. Lossless import may preserve noncanonical free sign bits distinct from strict writer.
4. Does "every legal tensor" require parent B1 first? Generic codec and synthetic fixtures can run now. Qwen full strict manifest proof must consume X0 for actual parent layouts. Split generic schema from real-model layout certification instead of blocking code on B1.
5. When can T1c run? Only after upstream version/build flags and actual strict artifact plus D1/authorized forward job; no model forward in static build. Check all learned tensors loaded without fallback and effective tied alias, declared backend and actual decoded parity. If upstream cannot load binary gains, T1 remains open and reference path proceeds.
6. What command and expected file artifacts? Implement `scripts/codec` with independent scalar decoder, container parser/writer and tests; expose commands for synthetic fixtures, lossless import comparison, strict artifact validation, byte/parameter accounting. Freeze exact CLI and schemas in first build spec. A1.2 PASS for T1a/b separately from T1c. No actual packed model success claimed from synthetic checks.

### 7D. A1.3build (ruler build, no real score)

1. Which harness? Inventory names scorer repositories but not the integration code or immutable revision. Choose explicit local reference decoder/backend, and pinned official task scorer sources (BFCL full v3, EvalPlus, IFEval, MuSR, IFBench etc.); specify exact split/config, item IDs, expected counts, prompt render, generation policy and versions in rewritten ruler. The build can use fake items and synthetic responses, never open real protected questions in development.
2. Who reads benchmark bytes? Only isolated steward/evaluator. Use a manifest with opaque expected IDs and counts for development. A real benchmark download/term acceptance is not required for synthetic scorer fixtures; full T0 needs all ten approved sets. GPQA unavailable means ruler score blocked, not nine-task substitution.
3. Which scoring and runtime modes? Define exact parser rules, invalid/timeout/truncation denominators, GPQA seeds and sample-level aggregation, serial generation, stop tokens/limits, full BFCL state/multi-turn and bridge, deterministic tool mocks, chance definitions and near-chance flags, equal-weight macro, parent denominator. No external judge. Distinguish output reproducibility from wall time, code execution sandbox from generator process.
4. How compare model variants? Name canonical strict reference decoder, native kernel side results, Boole packed vs GGUF export, model-specific tokenizer/position/chat settings and loader, artifact hash. Freeze parity preflight before F0; no real score during build.
5. What is an acceptance test of the build itself? Golden synthetic fixtures for each task family, exact parsing/aggregation and failure classes, sandbox abuse/no-network/no-host-file tests and deterministic replay, no real test text or answers. Negative authorization and wrong-split fixtures, dummy evaluation/adjudication chain and leak tests. `A1.3build` PASS produces versioned scorer contract, code hashes and fixture evidence, not RULER_INTEGRITY or T0. Install EVALUATOR separately; first real scores require all F0/asset/approval gates.
6. How size statistics? Replace stale 0.50 SE in A1.6 item 3 with approved alpha/power-derived target; freeze document/run/seed unit, item clusters, paired extraction, error-spending and repeated attempts. Keep variance-only sizing inside evaluator. Any historical mismatch remains reported, not tuned away.

**Pasteable shared Day-0 contract:**

> For B1, A1.2 and A1.3build first create a local bootstrap manifest and three static build specifications naming exact input assets or synthetic fixtures, versioned schemas, toolchain lock, command interface, allowed directories, output evidence and pass/fail oracle. Static builders receive no R or H content and execute no language model. They may start with synthetic fixtures before owner asset staging. Actual model bytes are required for B1 and T1a; actual runtime checks, calibration and scoring are separate authorized task instances. Record BLOCKED_OWNER or BLOCKED_DEPENDENCY only for the affected artifact and keep independent work moving. Reviewer approval of the static spec is not approval to train or score.

## 8. Other changes and record corrections

`PLAN.md` row C165 now marked done and points to shared section 8 though decisions are section 9; it lists D1-D13 although D14/D15 exist. `docs/research-queue.md` still says plans "with the second reviewer" in the paper-work row while marked done. `consensus-3.md` says "every correction ... adopted" and "no further plan review"; record this review's remaining gate corrections rather than claim production readiness. Suggested replacement:

> C165: combined scientific architecture approved; reviewer decisions D1-D15 recorded in shared-rules §9 and reconciled by the latest review. Static foundation work authorized. Production gate, asset admission, frozen specifications and campaign execution are separate open implementation obligations, tracked by named tasks. The static workflow graph has passed its synthetic tests; it has not yet enforced permissions on any real model job.

No change to scientific probabilities from new measurements because no new model measurements exist. The revisions improve practical execution readiness but do not establish any retention or closure result. Do not award a trophy for writing a plan, passing this audit or obtaining an indexed model card.

## 9. Release recommendation

**Start B1 static byte inventory, A1.2 codec/fixtures and A1.3build synthetic ruler immediately, as parallel builds.** The owner can stage the exact Qwen and PrismML artifacts and approved offline dependencies. Write F1p, recovery and reference campaign specs in parallel. Build the real typed gate and isolated evaluator before the first affected model job. Adopt D1-D15 with the precise edits above. Download training prompt candidates into quarantine only if the admission policy and owner staging boundary are ready; do not download OpenScienceReasoning-2 as approved training text. Keep S5's two same-parent released comparisons first, then independent ternary, then optional weaker contrasts. Reject no route on cost alone, and do not make optional contrast files dependencies of early recovery.

The important remaining work is engineering: earn the first actual valid packed file and byte inventory, establish the accepted ruler and two floors, then repair specific losses; on Track B, produce exact operator parity and native ledger, then use validated causal roles as early inputs to Track A. The fixes in this review should be committed as local amendments, not another design contest.

### 9A. External retrieval and limitations

Primary publisher model/data cards and repository README or code excerpts consulted at the links above. OpenMathReasoning and OpenCodeReasoning also retrieved by README blob/search route; FineWeb-Edu README and parent FineWeb card; OpenScienceReasoning-2 raw README returned inaccessible but rendered card was available. Its parquet viewer reported scan-size limit, and no corpus rows were inspected. all lwang raw README returned; TinyLlama raw README inaccessible but rendered card returned and identifies parent; the 400-step/group-size detail was not independently confirmed. HF1BitLLM organization, each child card and publisher blog available; NousResearch card available; exact original parent content hashes not verified. Both relocated code repository pages returned; direct Boole demo URL failed, indexed result returned README and tree, and both Boole model cards independently identified demo and separate GGUF. Upstream llama.cpp selected quantizer code excerpts available. No claim of full external repository audits, dataset contamination measurements, model bytes, immutable external commit pins, successful downloads or model execution. These are gates for the actual work, not assertions of permanent inaccessibility.

The source archive and old snapshot were not edited. All changes above are recommendations for the joint reviewers' next commit. The attached checks are static and arithmetic only.
