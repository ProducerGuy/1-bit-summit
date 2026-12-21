8ba2b07825bf227a88a3de0f16f065f862d8178d

# 1 Bit Summit: complete repository review and adversarial audit.

## 1. Ruling and closure ledger

**Defects found. Planning remains open.**

This document supersedes the earlier review and reading addendum's closure figures. It incorporates their reproducible findings without changing the original evidence. The three FIXED entries submitted to this review are counted once. Additional symptoms within an existing returned group do not inflate the count.

| Closure ledger | Result |
|---|---:|
| Previous defects resolved | 1 |
| Previous defects remaining | 2 |
| Additional independent regressions | 0 |
| Newly discovered defects | 8 |
| **Total outstanding** | **10** |
| Full-commit reading compliance | Complete (coordinated semantic read) |

The initial targeted review narrowed the three groups to two. The exhaustive read found eight further independent, pre-existing problems, including legacy mathematical evidence and active prose contradictions. That is an increase in the known backlog, not evidence of eight new regressions introduced by consensus 15. Every defect remains blocking under the owner's rule.

| Entry | Decision | Core reason |
|---|---|---|
| P1-08 | Return | History loses FIRST_QUAL before F2; incomplete history validation, terminal-evidence and cut semantics, named predecessor closure, recipe-key domain. |
| INV | Return | Direct and nested model operands, same-family validation and floor/selector comparisons not fully enforced. |
| N13-01 | Confirm | Named fail-closed CLI stops for original malformed catalogue cases and fresh W8/W9. |
| N15-01 | New | Stale scheduling prose contradicts the lawful graph. |
| N15-02 | New | Trophy and ruler publication text conflicts with restricted evidence. |
| N15-03 | New | S3's heuristic search is still given impossible scientific interpretations. |
| N15-04 | New | Rigid-cage inverse verification mishandles the zero region. |
| N15-05 | New | S191 score-noise calibration is incorrectly established from different packagings. |
| N15-06 | New | Shrinking-cage projection formula lacks the zero-support case. |
| N15-07 | New | Single-flip refit formula omits nonnegative-scale boundary. |
| N15-08 | New | Patent gradient error claimed to vanish with layer size, without mathematical warrant. |

## 2. Reading and reproducibility

Archive SHA-256 e60c22d8491ef705b8ca40ebf0828efb14410525ddf6a893e3d4d7f180bfb458. The comment declares the exact full commit on line 1. CRC, extraction byte comparison and all file digests pass. This establishes the supplied archive identity, not an independent reconstruction of the Git object.

**Full-commit reading complete: 566/566 files, 104,142 lines, 10,332,144 bytes.** The seven disjoint partitions contain all tracked archive files with no omitted or duplicate paths. The owner authorized dividing the read, and the review team completed all assigned partitions during this single continuation. I personally read all governing execution plans, the current consensus and ledger, PLAN.md, registers and current specs and replay sources; the other readers covered the current checker and all historical research/support material. All are read in full from this supplied archive, using complete semantic batches rather than sampling.

| Partition | Files | Lines | Status |
|---|---:|---:|---|
| Governing plans, specs, registers, current consensus/replays | 27 | 5,604 | Complete |
| Current executable checker and generated declarations | 7 | 36,620 | Complete |
| Historical audits A | 89 | 11,863 | Complete |
| Historical audits B | 91 | 10,904 | Complete |
| Historical audits C | 127 | 13,107 | Complete |
| Research and experiments A | 146 | 14,179 | Complete |
| Research and experiments B | 79 | 11,865 | Complete |
| **Total** | **566** | **104,142** | **Complete** |

The support/coverage/full_read_manifest.tsv gives exact paths, source hashes, file sizes and complete line spans for each reader; per-reader notes, assignments, range/reading ledgers, reversible projections and the verifier are included. The root read 97/97 bounded chunks, histories 55/55, 53/53 and 57/57, research 65/65 and 62/62; the code reader read all 4,426 workflow lines and the complete check log, catalogue, contract, crosswalk and workflow JSON in full raw or verified lossless form. The verifier confirms disjoint 100% recorded coverage, not semantic comprehension by itself; the readers' notes and explicit complete read reports are the substantive attestation. This supersedes both earlier incomplete reading labels. It is a coordinated full read, not one reader personally rereading all 104,142 lines.

The full-read ledger is separate from the archive structural scanner. A hash, parse, successful replay or file listing alone is not a read. The readers reviewed substantive content and recorded notes. Extremely repetitive generated tables and logs were read through reversible, complete record views, with exact reconstruction checks. Executable logic and governing prose were read directly. The earlier historical reports' incomplete external source statuses remain incomplete: this is a full reading of the submitted repository, not a fresh independent reading of every external paper cited in it. No models were loaded, trained, or evaluated. Only static and synthetic checks ran. No source repository files were edited.

The baseline reran: 498/498, stdout byte-identical to workflow_check.txt, SHA-256 9963d9a592cf1e21301359f75c6109355336ec52df29038a8c236215f685f8ba. Passing the enumerated suite is not proof of correctness; the fresh full-CLI survivors W5 and W6 remain.

The prior review's actual replay results and row-by-row checks are retained in appendix A. In particular W5 and W6 passed the full CLI suite wrongly, W7 did not, and W8/W9 and all five earlier malformed-declaration CLI cases failed as required. Additional witnesses in this full read are direct static or math checks. An optional extended whole-suite rerun of the already-enumerated legacy mutants was restarted; its completed-prefix log is included, separately from the completed required fresh whole-suite mutations. At packaging, 11 completed legacy-mutant cases are recorded (11 expected rejections, 0 unexpected outcomes); no completion of that additional entire batch is asserted. This distinction concerns test replay, not reading coverage.

## 3. Additional evidence in the existing returned groups

### 3A. P1-08

Retain the original sections 3A–3E (appendix A). FIRST_QUAL and F2 must be distinct durable records, including when target pins arrive late. The addendum's exact replacement for conversion-track.md:55 is still required:

> FIRST_QUAL is an immutable private adjudicator record holding the exact passed Qwen cohort and recipe, denominator, anchor, prior predecessor, allocated test error and ordered submission sequence. F2 consumes that exact record and adds both pinned target specifications and locks; a delayed target pin or lock never changes the first-qualified Qwen record.

Do not fix delayed freeze by making target readiness a prerequisite of Qwen qualification. Do not substitute another recipe. Prior validation must cover all issued attempt and history fields, and scoped terminal infeasibility must not be inferred from mere waiting. The original direct and full-CLI cases test these distinctions. See appendix A for exact negative and positive tests and repairs.

### 3B. INV: actual operands, not any reachable model ancestor

Retain W5/W6 whole-CLI and W10 direct mutants, plus appendix B's unmodified A4.2 comparison witness. A4.2 missing parent/RTN is an actual present row omission, not merely a hypothetical static validation escape. Require exact parent and both floor file inputs, or split analytic P1 from the full screen. Do not introduce T2's protected scores as dependencies.

**Additional direct family mutant:** catalogue.py:1810 correctly specifies A5.lfm2.floor's subject A5.lfm2.pin. workflow.py:2457–2469 and 2479 check ancestry and generic model class, plus the family/purpose of external inventory literals, but do not check the family of a graph-node subject. Change just that subject row to A5.lfm3.pin, reachable as ancestor through F2. direct_subject_scope.py shows catalogue_rules=[] and full_check=[]; the rendered crosswalk faithfully repeats the wrong identity. This is a local static checker survivor, not a new full-suite survivor. A cross-family parent is not a valid subject merely because it is a graph ancestor. This extends W10's nested case to direct operands.

**Additional current omissions:** inventory.md:51 requires every compared model counterpart; shared-rules.md:65 distinguishes teacher comparison as an operation and conversion-track.md:255–259 requires the original teacher logits. selector_subjects.py identifies ten current selector rows that declare teacherQ and kl, but list only candidates: A3.ckptsel.boole, A3.ckptsel.prism, A3.ckptsel.prism2, A3.sel.boole, A3.sel.prism, A4.4, A4.4cut, A4.6sel, A4.7sel, A4.startsel. All have A1.1 as an ancestor, none directly binds the parent/model reference in TASK_ASSETS; the checker reports no errors. A4.4audit additionally declares teacherQ but lists SELECTED_SET only. If this audit actually does not query/use the parent, remove that operation rather than invent an operand.

**Replacement for inventory 1A and oracle:** "Each model operation names the exact role of every operand (subject, reference teacher or teacher-output artifact, comparison file, initializer, atlas/floor as applicable, or admitted tool), its family and lineage or a reviewed explicit scope exception. Direct graph-node model operands are checked for family, purpose and type, as are external inventory identities and recursively expanded composite members. An ancestor alone is not a sufficient subject obligation. Selection/diagnostic operations using the parent's predictions register that exact parent or typed reference-output artifact beside the actual candidates. A teacher-output artifact authorizes use of those outputs, not a fresh teacher query. The separately reviewed operation contract supplies the required operand roles. Distinguish training initializer from objective-specific admitted teacher/component inputs."

Keep the prior exact minimums, extend to these additional cases, test wrong-family direct and composite operands, and distinguish genuinely neutral shared artifacts. Exact file hashes and permissions remain production-gate obligations. These are additional INV symptoms, not independent defect IDs.

## 4. Newly discovered defects and repairs

### N15-01. Stale scheduling text

**Blocking text/graph inconsistency.** conversion-track.md:140 and map-track.md:202 say that steps run in page order unless marked independent. shared-rules.md:172 makes only registered dependency and instance conditions authoritative. A4.2 is printed before A4.3 yet depends on A4.3 (workflow.py:465); literal page order contradicts the intended early pilot. Appendix B contains the original finding.

Further: conversion-track.md:563 requires A4.2, both forward ladders and F1s for every teacher-dependent arm, then says plain starts run early and only final selection waits for ladder results needed. ordering_witness.py reproduces the actual unmodified simulator: A4.2 and both ladders blocked, A4.4pilot PASS, KL A4.4arm0 PASS, raw arm PASS, RACE_COMPLETE and final A4.4 waiting. With F1s FAIL, first stages still run but selection waits. This is correct early-arm independence; the blanket prose is not correct.

**Replace both phase-order lines:** "Phase and step numbers organize the document. Execution is governed only by registered workflow.json dependencies and the instance's approvals and exact evidence (shared-rules section 7). Steps may run earlier or concurrently where those conditions hold. Report and resolve a graph/text contradiction before dispatching an affected step."

**Replace A4.4's blanket Depends on sentence, retain exact initializer and final selection obligations:** "Each first-stage arm requires A4.4spec, its own exact legal initializer, authorized race design/run and the admitted components its objective uses. Teacher-dependent objectives require the fixed KL reference pilot and their teacher inputs, not the raw-text arm. A start or treatment using P1 screening or a ladder ticket needs that exact passed evidence. F1s is required for V-dependent cuts and selectors, not fixed first-stage training. Record A4.2 and both forward ladders when run or lawfully closed on scoped evidence; the complete-design final selection joins applicable records under RACE_COMPLETE."

This preserves the graph's early work and exact required cut/final selection conditions. If universal waits were genuinely intended, revise the agreed independence ruling explicitly, not by silently enforcing the stale prose.

### N15-02. Restricted evidence publication contradiction

**Blocking information-boundary defect.** shared-rules.md:48,110,134,137 require protected item outputs/scores/failure counts to stay restricted, with only safe registered receipts in development repository; map-track.md:46 correctly states the exception. Conversion-track.md:22 instead requires every trophy evidence file to exist in the repository, :56 tells the scorer to publish gained/lost item lists and :238 names results/T0/ as containing per-item outputs and failure split. PLAN.md:944 repeats the trophy evidence-file mandate, ruler-spec.md:124 says publish gained/lost lists and failure split even though :107 and :118 restrict them.

Failing case: T0 has valid sealed evidence plus a safe Git receipt. It satisfies shared :48 but literal conversion :22 refuses it. Copying that evidence or item lists into the repository violates the stronger shared boundary. No evidence of actual leakage or model execution.

**Replace conversion :22 and PLAN :944:** "A trophy is won only when its script-produced evidence exists and its predicate has been checked. Protected evidence stays in authorized restricted storage; the repository holds only its safe registered content-addressed receipt. No trophy from a task status or a chat report. Disclosure follows the owner's approved release policy and shared-rules section 3."

**Replace conversion :56:** "Retain the item-sampling interval and gained/lost item lists with the score in restricted evidence. Only approved typed release fields and safe receipts cross the boundary."

**Replace conversion :238:** "Outputs: rewritten ruler specification; safe registered receipts in results/T0/. Protected item manifests, per-item outputs, failure split, scores and repeatability evidence remain in the isolated evaluator's restricted storage."

**Replace ruler :124:** "The gained and lost item lists and failure split remain in the restricted score record. No item-level or protected aggregate release occurs except under the owner's registered release and exposure policy."

Test production acceptance of a checked trophy with safe receipt and rejection of unapproved output payloads. No new authorization logic in the planning checker.

### N15-03. S3 finite search not a ceiling

**Blocking scientific readout defect.** docs/specs/s3-grouping-ceiling.md:9 claims the most obtainable and closing I1, :47 calls bounded swaps a ceiling for shared order, :49 factor fit a ceiling, :65 labels arm F a ceiling combination. :86 restricts I1 to down after inferior tested shared order, :87 says scaling does everything sorting does, :89 infers absence of grouping structure, :106 expects factors to bound any grouping. Its own :68 calls a finite heuristic a reachable value, :84/:91 forbid closing on weight error. Conversion-track A2.2 :351 requires the spec as written; :353, trials S3 and current ideas.md:68 correctly reject those inferences. This is an active cited specification, not merely an old rejected research proposal.

**Exact synthetic counterexample:** grouping_counterexample.py. Two rows, 256 columns; patterns a=(1,2), b=(2,1) alternate. Each of two 128-column groups has 64 of each; ordinary sign/mean scale=1.5, total SSE 128, total weight energy 1280. Permute all a together and b together: scales 1 and 2, exactly FP16, SSE zero. With arbitrary positive column factors and fixed groups, reconstructed original-coordinate weights in each mixed group are an outer product of the two row scales and the column factors (all signs positive). Even allowing infinite precision, the grouped matrix has rank at most one. Original group Gram matrix [[320,256],[256,320]] has eigenvalues 576 and 64; its best rank-one SSE is 64. Two groups cost 128 (10% relative error). Factor-only cannot match the zero SSE of sorting. Changing transformed-coordinate metric is no solution to the canonical error problem. This is not a claim about the empirical Qwen matrices.

**Replacements:** S3 title/:9 call it grouping and factor-heuristic diagnostics; "Measure reachable reductions under the declared search and metric. Prioritize functional tests, never close I1 or certify maximum gain." :47/:49 replace ceiling by "independently relaxed finite search, not certified optimal or legal shared transformation." :65 report stored, best observed legal and best observed relaxed combinations separately, canonical errors and explicit real/FP16 scales. :86 "This estimates shared-search cost for the tested solutions, not impossibility of a better shared order." :87 "Factor-only outperforming sorting prioritizes factors for this objective, not exclusion of sorting; test legal combinations." :89 "No detected advantage against the tested random controls, not absence of structure." :106 "No finite heuristic certifies a bound without an independent proof of the optimum." Change A2.2 :349/trial title and mark the old I1 assertion superseded rather than rewriting its historical result. Keep the current correct I1 rule. Add the arithmetic fixture and separate real-scale variance identity from FP16 rounding.

The independent-entry synthetic control in S3 :72 cannot promise zero adaptive search gain solely from IID population structure; specify the null and calibrate across independent matrices instead of treating the random seed spread of one matrix as the bound.

### N15-04. Rigid-cage zero region absent from cited verification

**Blocking evidence/fixture defect.** PLAN.md:158 correctly says ||x||_1<=1 maps to zero, citing scripts/cage_inverse_check.py. The latter :6–11 requires subgradient sum abs=1 even at zero, and :12–22 returns x/eps (or x) when no k exists. scripts/plateau_check.py:8–14 correctly handles zero. For psi(w)=||w||_infinity+eps||w||²/2, eps>0, the subgradient at zero is the closed L1 unit ball. Therefore the unique inverse is zero inside and on that ball. Nonzero maximum-set subgradient equality is not the correct criterion at zero.

cage_zero_witness.py (actual existing functions, numpy only) reproduces, eps=.05: x=(0,0) old grad_ok rejects true zero; x=(.1,.2) old inverse=(2,4), true zero, old check rejects true zero; x=(.25,-.75) old inverse=(5,-15), true zero. Random 40-dimensional nonzero round trips do not validate the boundary.

Related: scripts/toy/exp_pressure.py:37–45 computes the prefix count from sorted magnitudes versus negative alpha for ||x||_1<1. Its k==0 guard cannot handle that case. With x=(.1,0,...,0), g=128, eps=.003, alpha=(.1-1)/128 and k=128; the first weight is incorrectly negative instead of zero. See math_edge_cases.py/log. This is a defect in that historical implementation, not proof that its historical trajectory entered the zero region.

**Change:** preserve the old logs and script versions; add corrected synthetic verifier. In grad_ok, if w is exactly zero test sum(abs(x))<=1+tol. In the corrected inverse, first if sum(abs(x))<=1 return zeros_like(x); nonzero branch uses plateau_check's minimal-k construction. In vectorized pressure map, mask each group's zero-zone condition before computing/clipping alpha, and output zero for those groups. Add zero, interior, boundary, exterior/signed tests. Re-run the mathematical fixture and explicitly check range of the toy run's former inputs if preserved; keep results provisional until verified. Do not run any model in this review. PLAN:158 should label original comparison as sampled nonzero branch and link the corrected verification when it exists.

### N15-05. S191 noise transfer is not an empirically calibrated selector bound

**Blocking sourced-claim correction.** PLAN.md:1179 C154 asserts identical weights in three packings score 0.37 points apart pooled SD, "so even a perfect measure would agree 66% to 88% in S191's silent zone." The source is docs/research/batch-14-comparison.md and its support simulation. The pooled dispersion measures differences among packagings of several ternary models on Pipette's different reasoning-on model/task/backend setting, not repeated stochastic measurements of the identical S191 artifact and evaluation. The simulation adds independent Gaussian errors of that magnitude. Conclusions conditional on that assumption are legitimate; it is not an established noise expectation or upper limit for S191 or strict Qwen conversion. This does not invalidate S191's actual near-zone rank observations.

**Replacement C154:** "A pooled between-packing SD of .37 points was observed on the separate Pipette configuration. Using it as a hypothetical independent Gaussian noise SD in a sensitivity simulation yields 66–88% agreement in that S191 subset; the assumption is not calibrated to S191 repeated scores or the project's ruler. True S191 measurement variability is not known from these rows. Use paired repeated runs on the project's preregistered development panel, with the actual settings and candidate families, to calibrate noise and any selector threshold. KL remains a screen, not a validated close-candidate selection metric." Correct the corresponding causal language in the batch comparison by an explicit erratum rather than changing old results. No numerical threshold from this cross-study hypothetical should enter the actual selection lock.

### N15-06. Shrinking-cage projection must complete the norm on zero support

**Blocking math specification correction.** PLAN.md:918 H20 describes the nearest point as keeping signs with magnitudes min(c,t|y|), t found by bisection. The cited batch-9-second-reviewer.md:129 explicitly supplies the omitted branch. Example y=(1,0), c=1, r²=2: every finite t returns second magnitude zero and norm² at most one, but feasible points with both magnitudes one exist. No bisection can find the required radius; exact format closure is not obtained as described by the abbreviated rule. See math_edge_cases.py.

**Replacement H20 and its active I24-linked summary:** "For 0<=r²<=n c², maximize sum |y_i|v_i over 0<=v_i<=c, sum v_i²=r². When the nonzero support spans the requested radius, solve v_i=min(c,t|y_i|) by monotone bisection, retaining nonzero signs. Otherwise saturate every nonzero coordinate and allocate the remaining squared norm among zero coordinates under the cap by a deterministic predeclared rule, assigning zero-coordinate signs by the tied rule. At closure r²=n c², every magnitude is c; choose the legal rounded FP16 group cap and corresponding radius before declaring strict closure. No convergence of projected optimization follows." Reject infeasible radii. Test zero vector, partial support, closure, and FP16 scale. This restores the already-reviewed source branch, not a new optimizer.

### N15-07. Nonnegative group-scale constraint missing from sign-flip refit formula

**Blocking math evidence correction.** docs/ideas.md:21 I13 prices a one-sign flip by .5*(r²/d-r'²/d'), r=s^T H w, d=s^T H s, and later uses the unrestricted ratio r/d. The strict scale is nonnegative. At fixed signs, the optimum for d>0 is max(0,r/d); reduced optimum is .5*(w^T H w - max(0,r)²/d). At d=0 for PSD H, Hs=0 and r=0; any admissible scale has identical quadratic error, use the frozen tie rule. Compare rounded allowed FP16 candidates to obtain actual codec objective. Negative scale could be replaced by flipping *all* signs, but that is not a free single-sign update under a budget.

Example H=I, w=(1,2), s=(+,+). Initial r=3,d=2, optimum scale=1.5 and half squared error=.25. Flip the second sign, r'=-1,d'=2. Unconstrained formula gives .5*(9/2-1/2)=2 additional loss; legal scale zero gives .5*(9/2-0)=2.25 additional loss. Embed in 128 by zero-padding w, then the same strict inequality holds (see math_edge_cases.py). The source's random-group test does not establish the clipped boundary. This is consistent with the correct nonnegative formula at ideas.md:53 I45 and the requirement of legal refits.

**Replace I13 flip-pricing formula** with .5*(max(0,r)²/d-max(0,r')²/d'), for positive denominators; handle zero as above. Retain r',d' updates, explicitly distinguish continuous relaxation and legal FP16 refit cost. If whole-group sign inversion allowed, count it in the sign budget. Record this correction in the cited batch-9 derivation/readout, keep its measured numbers and test signed negative, zero and positive crossing plus a PSD null direction. No change to the existing accepted-loss check.

### N15-08. Patent kurtosis gradient error need not shrink with layer size

**Blocking mathematical source interpretation correction.** PLAN.md:159 and docs/research/batch-10-figures-comparison.md:92 claim printed gradient error decreases as 1/layer size, negligible on a real layer. scripts/kurtosis_grad_check.py:5–12 correctly derives the gradient of its stated loss for a 50-vector. Let a_i=|w_i|, m=mean(a), d_i=a_i^4-m^4. True derivative is 8 sign(w_i)*(a_i³ d_i - m³ mean(d)). The printed formula represented in the script gives 8 sign(w_i)*(a_i³ d_i - m³ a_i d_i/p). Replicate a fixed heterogeneous positive pattern k times. m, mean(d), a_i and d_i are unchanged, while p increases. The printed correction tends to zero but the true shared-mean correction is a nonzero constant. Per-coordinate residual does not have to shrink. math_edge_cases.py computes this exactly for repeated (1,2), including the true and printed gradient for the first coordinate and its absolute discrepancy.

**Replacement PLAN:159 and accompanying figure erratum:** "The printed gradient is not the derivative of the stated loss. The displayed 50-vector finite-difference comparison is evidence on that vector, not a size-dependent error bound. The error need not vanish with layer size; use the independently derived shared-mean formula or autodiff, and test gradient agreement across heterogeneous and replicated patterns in the actual declared loss normalization." Preserve the original patent transcription and example. Do not claim measured practical materiality on real checkpoints without evidence.

## 5. Accountability and next convergence test

The full-read request appropriately forced detection of old problems that a targeted regression-only round could miss. The additional points are separate because each entails a distinct active statement, calculation or test repair. Count them once each. Fix the scheduling and publication contradictions centrally; align cited specs and summaries with the already-correct rulings. Fix the mathematical fixtures without rewriting historical results. Separate a mathematical counterexample from a claim about actual model quality. Historical notes contain additional conditional claims and superseded proposals; do not promote one to a new defect solely because its archived text remains present. This review has no real runs or evidence that alters trophy odds.

The planning checker should still validate declarations and scheduling, not become the production authorization engine. The remaining history/key/operand defects are declaration or synthetic semantics defects. Protected storage and byte identity must be enforced in production. Keep the original positive and negative cases, including lawful branch independence, and add the new cases as narrowly scoped regressions. The original review's positions on history values, named pending candidates, existential test default and one-node training abstraction remain in appendix A section 5. The owner should not have to arbitrate an accidental ambiguity where a math proof or explicit current ruling already determines the answer.

**Final ruling:** defects found on 8ba2b07. Planning stays open.

## Appendix A. Original review (its ledger and read-status statements are superseded above)

8ba2b07825bf227a88a3de0f16f065f862d8178d

# 1 Bit Summit: independent adversarial closure review, consensus 15

## 1. Ruling and convergence

**Defects found. Planning remains open.** The existing three reopened groups narrow to two. The original malformed-catalogue group can close. The history, continuation/evidence and recipe-binding group P1-08 and the inventory/subject group INV still have real, reproducible holes. Do not count each symptom of these existing groups as another independent group.

### 1A. Closure ledger

| Closure ledger | Result |
|---|---:|
| Previous defects resolved | 1 |
| Previous defects remaining | 2 |
| Additional independent regressions | 0 |
| Newly discovered defects | 0 |
| **Total outstanding** | **2** |
| Full-commit reading compliance | Incomplete |

Counting: N13-01 confirmed; P1-08 and INV returned. All fresh failures below are assigned to those two already-open umbrellas, including the incomplete validation of altered or stale earlier-version fixtures (P1-08), rather than double-counted as new IDs. Zero independent regressions does not mean zero new failing cases. Lacking a full-commit read is an independent closure condition, not an invented defect count.

### 1B. Identity, method and limits

I used the supplied ZIP, not main. ZIP SHA-256: e60c22d8491ef705b8ca40ebf0828efb14410525ddf6a893e3d4d7f180bfb458. The archive comment is the complete commit hash above; ZIP integrity test passed. This establishes the provided snapshot's declared identity and byte integrity, not an independent Git object signature. No credentials, network fetches, trained models, inference models or benchmark model runs were used. Tests are on the planning simulator only. All direct scripts run against an extracted clean archive. Whole-suite mutations alter disposable copies, never the repository.

I read consensus-15 and closure-ledger first, in full. I reviewed all 64 requested individual table rows against their governing plan passages (28 composite forms, 26 comparison-subject rows, 10 recipe bindings), catalogued in `row_register.tsv`. The table values themselves agree with the relevant source, but the validation does not enforce all obligations. The full-commit reading condition is **not met**: not every line of workflow.py, catalogue.py, the long unchanged registers, or all historical research files in the 620-entry archive was independently reread. I have not treated replay success, automated equality, or a list of archive members as a human-quality full read. I do not claim a general clean bill of health for any unaudited passage. A finding with a specific source and reproduced witness is still valid.

| Run | Actual result |
|---|---|
| Unmodified workflow.py | 498/498; output identical to committed workflow_check.txt (cmp exit 0, both SHA-256 9963d9a592cf1e21301359f75c6109355336ec52df29038a8c236215f685f8ba) |
| reviewer_cases_v10.py | 0 bad |
| first_reviewer_fresh_attacks_v10.py | 0 misses |
| recipe_cases_v10.py | 23 case lines, all ok |
| fuzz_schedules_v10.py seed 7, 1,000 | 350 accepted, 650 refused, 0 crashes |
| fuzz_schedules_v10.py seed 23, 1,000 | 356 accepted, 644 refused, 0 crashes |
| Fresh W5, W6 whole CLI | each 498/498, exit 0, despite wrong subject rows |
| Fresh W7 whole CLI | 499 checks, 498 passed, exit 1; earlier W1/W2 test pins exact original key via its expected error text. Local validator/recipe witness still fails as described. |
| Fresh W8, W9 whole CLI | named early Static failures, exit 1, no workflow output |
| Prior W4, W4b, J19, J19b, J20 whole CLI | named early Static failures, exit 1, no workflow output |
| Submitted extended whole_suite_mutants_v10.py batch | started in disposable copies with concurrency-only change; interrupted before a completed result was returned. No completed full-batch replay is claimed. The exact prior schema cases and fresh whole-suite cases above are independently complete. |

The suite's success is useful evidence about its enumerated cases only. The two new clean-exit mutants W5 and W6 establish gaps in its acceptance boundary despite the clean baseline. The supplied reports and older replays are not a substitute for actual independent completion.

## 2. Each FIXED entry

| ID | Ruling | Evidence and tests |
|---|---|---|
| P1-08 | **Return** | reviewer_cases_v10: C1, C2/C2b, C3, C4/C6/C6b/C7/C8/C9 now pass their previous expectations. recipe_cases_v10 tests stage tuples, raw arms, named selections and earlier-version awards. Fresh L1/L1b replace the first-qualified recipe when F2 was delayed; L2-L5 accept altered history fields or crash on malformed ones; L6/L7/L10/L14 accept prohibited cut closure, L12 a terminal missing component accompanied by a delayed required component, L8 rejects a scoped terminal named predecessor. W7 exposes a catalogue/key-domain hole. Sources and exact repairs below. |
| INV | **Return** | I1-I4 reject the former incomplete or wrongly scoped composites and H screen subjects. All 28 present composite rows are independently enumerated; the 26 present direct comparison obligations are correctly stated as minimums. But W5 and W6 remove indispensable direct subjects from B11.lfm2 and A4.4cut respectively, and catalogue_rules reports no errors. The independently stated required-subject coverage is incomplete. |
| N13-01 | **Confirm** | reviewer_cases_v10 I5 rejects list, mapping, null, number and unknown membership word with the row name. New whole-suite schema stops W8 (duplicate identity across groups) and W9 (mapping-valued mode) exit 1, identify COMPOSITES row CLAIM_CAND.lfm2, and write no workflow.json, zero tracebacks. workflow.py:2265-2297. The exact earlier W4/W4b and J19/J19b/J20 schema cases also stopped at named Static failures, exit 1, no workflow.json. L4/L5 below concern validation of issued history fixtures rather than malformed catalogue row CLI schema, and remain grouped under P1-08. |

## 3. Findings, in severity order

### 3A. High, P1-08: FIRST_QUAL may be silently replaced if F2 cannot yet issue

Sources: conversion-track.md:55,312-317,633; shared-rules.md:329; workflow.py:572 (FIRST_QUAL producer), 2828-2829, 2848-2850, 2894-2904, 3066-3074. The controlling rule is FIRST_QUAL as the immutable first qualifying submission, distinct from the later freeze of the two target specifications. The private submission sequence, not whichever version has ready target files, decides first.

Minimal witness (fresh_direct.py L1b; L1 also blocks F2 directly):

```python
v1 = simulate(forced={"A5.lfm2.pin":"BLOCKED"}, variants={"A4.7":"raw"})
assert v1["QUAL"] == v1["FIRST_QUAL"] == "PASS"
assert v1.get("F2") is None
assert v1.recipes["A4.5train"] == ("kl",)
v2 = simulate(prior=v1, selected={"A4.5train":"A4.7"})
# Observed: v2 F2 PASS; transfer PASS, recipe ("raw",)
# Required: first qualified primary recipe remains ("kl",).
```

L16 (evidence_extra.py) shows the complementary liveness failure: v1 FIRST_QUAL PASS and F2 absent; v2 pin PASS but current A4.5train FAIL, no FIRST_QUAL, no F2 and no transfer. The earlier qualified result is lost even without selecting a competing candidate.

This is not an artificial stop after issuance: F2 actually depends on both LFM pins and locks (the graph has those direct dependencies), so pin delay is a lawful possibility. v1 already qualified and FIRST_QUAL was issued. The implementation only searches earlier `history[i]["F2"]`, stores no first qualification record when F2 cannot issue, and treats v2's qualification as first. Correct retention test could still report a later, stronger version, but primary transfer has changed retroactively.

**Change:** preserve FIRST_QUAL and F2 as separate durable records. On the first lawful qualification record, issue and store an immutable FIRST_QUAL certificate containing (synthetic here) version, exact confirmation identity and ordered recipe. Inherited FIRST_QUAL must never be overwritten, even if F2 is absent. On later fulfillment of both target locks, F2 consumes that exact certificate and issues its first/only primary freeze. Do not make F2 issue before the target locks. In the production gate the certificate binds the actual cohort, ordered submission, denominator/anchor/predecessor, alpha and evidence, as conversion 2B already requires. Add positive test for v1 first qualification with target pin unavailable and v2 successful raw challenger; require both primary transfers to carry v1 KL. Also check v2 can issue F2 from v1 FIRST_QUAL even when v2's own candidate fails or does not run. The previous positive cases in which v1 does not qualify must remain legal.

Implementation sketch: history version fields `first_qual_issued` and `f2_issued` are independent; scan for the first non-null first_qual; seed FIRST_QUAL only when that exact record is available, and key_recipe("F2") resolves only the exact primary frozen recipe. Preserve version identity of the qualification separately from version of issuance of the freeze. Do not use a current candidate's variant merely because an inherited freeze is not yet present.

### 3B. High, P1-08: the validator protects only part of the issued history value

Sources: workflow.py:2670-2697,2755-2768,3060-3077; consensus-15 section 3 (prior schedule unaltered under same graph and contract), shared-rules:66-67. Schedule's own documentation promises current statuses, inherited certificates, history and resolved bindings.

- L2: `v1=simulate(); v1.bindings["confirmations"]["A4.5train"]=("A4.7","v999"); simulate(prior=v1)` accepts a modified binding on an allegedly immutable earlier schedule.
- L3: `v2=simulate(prior=simulate()); v2.inherited.clear(); simulate(prior=v2)` also accepts altered evidence metadata.
- L4/L5: after issuance add an integer key to the status dictionary or to recipes. `_freeze` tries to sort mixed types; the call raises generic TypeError rather than a named malformed/altered-prior refusal.
- L15 (history_policy.py): digest of registered graph/CT is unchanged when TEMPLATE_PROFILES's A4.4arm0 default is switched from KL to independently verified CE. The earlier schedule is accepted under that altered recipe policy. This is not an allegation that an attacker can edit running trusted Python code: it is a synthetic stale-declaration witness. The current hash covers graph edge/kind/producer rows and CT, not all registries that define what those rows mean.

The first two acceptances do not themselves rewrite the protected MappingProxyType history tuple; the simulator obtains the prior history from _ISSUED. Nevertheless the promised all-field validation is false, and silently accepting modified provenance undermines the synthetic witness and future uses. The mixed-key crashes contradict named fixture refusal, even if not exploitable in the real runner.

**Change:** define a closed immutable history record and a separately typed immutable attempt projection. Use the entire issued representation (statuses, recipes, inherited, bindings, history, applicable contract/catalogue/semantic-policy identity) as the prior validation value. Validate exact type, fields and enum/shape of prior status, recipes, binding keys and versions before canonicalization. Then compare all canonical fields against the originally issued read-only snapshot; refuse as invalid prior by name on difference. Snapshot recursively, do not store mutable nested objects by alias. Bind policy identity to reviewed semantic tables, including objectives, template profiles, selectors, continuation rules, recipe keys, optional rules and artifact contracts, or explicitly disallow changes by freezing them when simulator session begins. No persistent hash/signature or new runtime authorization system is needed in this checker. Keep actual artifact and capability checks in the production gate.

Tests: mutated status and recipes with mixed key types; bindings and inherited altered/deleted, wrong recipe identity and version; mutation of each policy table producing a different identity. Legal freshly issued v1/v2/v3 runs and positive prior-award fixtures must still work.

### 3C. High, P1-08: terminal evidence rule accepts an unavailable stage while required predicates still wait

Sources: conversion-track.md:550,561,563; workflow.py:3005-3059; consensus-15 item 3. A4.4cut has pass prerequisites ARM_CKPT, F1s, V_READY, B3, RACE_DESIGN, RA_race, PLAN_CLOSED. Its unique no-checkpoint accounting exception is explicit at conversion-track.md:561: every first-stage member terminal with no eligible checkpoint **and all ordinary non-checkpoint prerequisites hold**.

| Test | Input event | Observed result | Required |
|---|---|---|---|
| L6 | V_READY FAIL, A4.4cut UNAVAILABLE; both first stages PASS | accepts UNAVAILABLE | live checkpoints, no valid no-checkpoint cut |
| L7 | both first stages FAIL, F1s BLOCKED, cut UNAVAILABLE | accepts | pending F1s prohibits closure |
| L10 | both first stages FAIL, V_READY BLOCKED, cut UNAVAILABLE | accepts | pending V_READY/F1s |
| L14 | both first stages FAIL, B3 BLOCKED, cut UNAVAILABLE | accepts | pending floor/selection obligations |
| L11 (positive) | both first stages FAIL, cut and continuation explicitly unavailable, other prerequisites PASS | RACE_COMPLETE PASS, no stage certificate | accept |
| L12 | arm0 profile kl_raw; RAW_ASM FAIL, TDATA.race.teacher BLOCKED; arm0 UNAVAILABLE | accepts | other required component waits (per written rule) |
| L13 (negative control) | same raw failure and RA_race BLOCKED | named refusal | refuse |

Root cause: for a non-template, `scope = unmet` at 3050, so `other=[]` even when an ordinary non-checkpoint prerequisite did not pass; one terminal failure in scope suffices. For a training template the code similarly only checks that at least one member of its *whole* missing component scope has evidence. A terminal failure of one component and a waiting second component count as sufficient scope-wide evidence. This violates the explicit text. It also pre-seeds UNAVAILABLE before validation, so a future extension should avoid letting dependent evidence become self-supporting.

**Change:** one small policy-specific validator for the special no-checkpoint accounting exception, not generic recursive closure alone. Require `cut_non_checkpoint_edges = all direct prerequisites except ARM_CKPT` to pass. Require every mandatory first-stage member's exact terminal negative/no-eligible-checkpoint record and no possible first-stage checkpoint under that frozen design, including delayed handles from a passed member and applicable retry rights. Emit only the accounting disposition; do not emit STAGE_CERT. For template infeasibility, distinguish applicable objective components and named predecessor/certificate obligations from ordinary prerequisites. Each required non-exempt prerequisite must pass. If there are several genuinely impossible applicable prerequisites, record each with its terminal proof; if another applicable prerequisite is merely pending, wait under the existing rule. If reviewers want one impossible component to compensate for every other pending component, that is a change to the ruling, not the implementation of the agreed text. Keep authorization/rulings pending as explicit non-exempt checks. Do not put any actual score or protected field into disposition receipts.

Check L6/L7/L10/L12/L14 fail, L11 succeeds, L13 refuses; preserve C4/C6/C6b/C9 and positive raw-arm unavailability. For liveness, make the no-checkpoint closure's evidence depend on first-stage members, not all possibilities in a checkpoint-version loop that includes its own later stage.

### 3D. Medium/high, P1-08: named predecessor cannot receive its own terminal infeasibility record

Sources: workflow.py:2810-2811,2966-2970,3046-3059; shared-rules.md:66-67 and conversion-track.md:561. L8 explicitly names A4.4arm0 as A4.4armN's predecessor, forces arm0 FAIL, leaves raw arm PASS and tries to close the later stage UNAVAILABLE. It refuses with "every prerequisite of its own scope is met." The aggregate checkpoint/STAGE_CERT is available from raw, but the exact frozen named predecessor is terminally failed; switching to raw is not allowed under the named-route ruling.

This is a liveness hole for a design that really fixed the predecessor. If such a design is intended to close a failed continuation only as a separate valid-cut record, add and test that particular record instead. Do not accept a selector's unrelated checkpoint as evidence of the named predecessor. The positive rule for an unnamed continuation should continue to select a legally passed predecessor.

**Change:** give each continuation's resolved or frozen predecessor certificate its own scoped feasibility predicate. When a named predecessor is terminally failed and its registered retry/continuation policy rules out a checkpoint, permit that exact terminal disposition when the other ordinary predicates hold, regardless of whether another candidate produced a generic STAGE_CERT. A pending named predecessor remains waiting, even if another passed. No eligibility for confirmation or stage certificate follows from predecessor failure. Add L8 plus the named predecessor pending and no-name/raw-passed controls.

### 3E. High, P1-08: both-way key equality now works, but graph binding admissibility is not closed

The ten recorded RECIPE_KEYS and RECIPE_BINDINGS rows are correct on this commit (register). W1/W2 deliberately changing only one table are properly covered by equality. The new W7 is stronger: the checker graph-consistency validator at workflow.py:2400-2414 tests keys T4/T8, F2 and keys starting A5 (only family comparison if present in DL). For a different arbitrary recipe key, no final else-case refuses it. Nor does checking only a family's label guarantee that its exact award/transfer handle is read.

In fresh_catalogue.py W7 both declaration tables are changed to `A6.replay.T5a: A4.5train`, and catalogue_rules returns []. This is a coordinated amendment, not a claim the current rows are wrong. The direct witness separates the recipe values:
- v1 qualifies KL.
- v2 confirms raw from v1's later A4.7, but the primary LFM2 transfer correctly remains KL from F2.
- Unmutated A6.replay.T5a is PASS with KL, bound to A5.lfm2.conv.
- Mutated A6.replay.T5a is PASS with raw, bound to A4.5train, despite its registered matching LFM2 award.

Source: conversion-track.md:637, shared-rules.md:66-67; workflow.py:1193-1199,2400-2414,2894-2904; catalogue.py:2001-2012. Exact key identity, not accidental match of a tuple, is decisive. The full W7 mutant did **not** pass the whole suite: it ended at 499 checks, 498 passed, exit 1, a normal final assertion. The one failure is W1/W2 at workflow.py:3813-3823, because that old test expects the catalogue’s original A5.lfm2.conv in the error string when it temporarily changes the key to A5.lfm3.conv. Thus the regression suite detects the coordinated edit indirectly. Credit that defense; do not call W7 a full-suite survivor. The actual static catalogue check and wrong-replica positive execution nevertheless accept an out-of-domain key, so the local rule should reject it explicitly.

**Change:** a small exhaustive mapping from the two declared conversion task roles and four exact claim-specific replication-handle IDs to allowed recipe key and direct read. For every keyed consumer require precisely the allowed key for its task/claim, with the corresponding direct pass edge. T5a replica direct read REPL_TARGET.T5a -> A5.lfm2.conv, T5b -> REPL_TARGET.T5b -> A5.lfm3.conv; T4/T8 direct read their own handles; A5 conversions directly read F2. Unknown key or wrong key kind/family is a named static failure. Check the entire domain, reject extra or absent keys. Production gate binds actual original award, graph/cohort/file hash and seed, not merely recipe-stage profile. This is a bounded static consistency requirement, not a reason to add another general policy layer.

### 3F. High, INV: direct model-subject coverage still omits critical comparisons

Sources: catalogue.py:1795,1849 (A4.4cut and B11.lfm2); workflow.py:979-994,2418-2428,2443-2483; map-track.md:441-444; conversion-track.md:550,561; inventory.md:51-53. The current rows for both tasks are correct. However the static direct-subject requirement checks only a small reviewed subset, then verifies any nonempty ancestor model with the appropriate class. A correct composite is not a guarantee that the model task reads it.

New mutations:
- W5: replace B11.lfm2 TASK_ASSETS row with only A5.lfm2.pin. It is the full-precision *parent*, not the child file or child's own floor or partial atlas. catalogue_rules returns []; the complete CLI passes 498/498, exit 0. This is a particularly material regression surface because the plan explicitly requires the child's exact bytes, its own structure/floor and the matching parent atlas/floor.
- W6: replace A4.4cut subject with only A1.1. The cut selects among actual arm checkpoints, not just its ancestor parent file. catalogue_rules returns []; the complete CLI passes 498/498, exit 0.
- W10 (direct, coordinated amendment): replace CLAIM_CAND.lfm3 in both catalogue COMPOSITES and COMPOSITE_FORMS with A5.lfm2.pin and A5.lfm3.conv. catalogue_rules returns []. The LFM2 pin is reachable as an ancestor via the shared freeze; it is not LFM3’s reference. The nested check at workflow.py:2395-2399 looks only in ASSET_MODELS, so it skips graph-node constituent family. This is a weakness under a jointly amended (not the current) pair of tables. Check scoped graph-node constituents by their declared family and lineage as well as nested inventory literals; allow only explicit neutral/shared kinds where the plan permits them.
- Both W5/W6 new rows use legitimate same-family model artifacts, so neither general model-subject check nor ancestor check suffices. Re-rendering the crosswalk with the wrong row is expected to reproduce it; a rendered copy is not independent evidence.

**Change:** extend the existing independent subject obligation list, not the size of the simulator's authority. At minimum add all five B11 comparisons and A4.4cut (its actual ARM_CKPT subject). Each B11 row requires the exact X2_FILE or release file, same-family PARENT_ATLAS, child-structure/floor identity and family-appropriate parent-floor evidence as specified by map B11; family names below are graph IDs, not instance identities. The five exact minimum subject sets currently at catalogue.py:1849-1853 are:

```python
"B11.lfm2": {"B13.lfm2.struct", "CHILD.lfm2.struct", "PARENT_ATLAS.lfm2", "X2_FILE.lfm2"},
"B11.lfm3": {"B13.lfm3.struct", "CHILD.lfm3.struct", "PARENT_ATLAS.lfm3", "X2_FILE.lfm3"},
"B11.qwen": {"CHILD.qwen.struct", "PARENT_ATLAS", "X2_FILE"},
"B11.relboole": {"CHILD.relboole.struct", "PARENT_ATLAS", "RELEASED_FILE.boole"},
"B11.relprism": {"CHILD.relprism.struct", "PARENT_ATLAS", "RELEASED_FILE.prism"},
"A4.4cut": {"ARM_CKPT"},
```

Qwen's B3 parent floor is a separate required dependency instead of a model subject. The other expected tasks in the family/child comparison paths need the same distinction, so review the complete direct-subject list against all forward/model operators. Accept extras only if explicitly authorized by scope and needed at the operation; an arbitrary model ancestor is not authority to load it.

Do not duplicate all schema tables from a wrong row. The above rows are a demonstrated minimum repair, not a proof that the other ~218 model-task subject rows are exhaustive. Enumerate only semantically required operands from the task contract, then validate exact/direct subject presence independent of the generated catalogue. Register W5/W6 as a regression pair: each deliberately wrong row, rendered into its crosswalk, must be rejected; the valid row remains positive. Keep I1-I4 and W3/W3b covered. Exact file hash and operand resolution are still production-gate tests.

## 4. Row-by-row ruling

See `row_register.tsv` (64 rows, all individually named, with plan section/line and reason). I accept the *current* 28 COMPOSITE_FORMS, 26 COMPARISON_SUBJECTS minima and 10 RECIPE_BINDINGS entries. This is distinct from accepting their checker completeness. Child/release/parent archive composites bind the actual artifact, not all possible producers. The claim composite chooses precisely one registered lineage/candidate. The compared set is selected under the frozen design, not necessarily the union of all listed producers. The T6 registry is a finite preregistered set. All ten keys name the intended freeze or claim identity.

I confirm the H_AUTHOR artifact correction (catalogue.py:391-393,1594-1596; inventory.md:81; shared-rules.md:136). All three family authors emit the candidate H panel, H_SCREEN receives it together with the registered embedding model, H_CONFIRM consumes its own frozen comparison. I1-I4 now fail under the revised table. The subtype and group-mode repairs are real, not cosmetic. Additional direct comparison obligations W5/W6 are missing from the list, thus INV remains open.

## 5. Independent rulings on decisions in this submission

- **History value rather than replay: accept with changes in 3A/3B.** A frozen issued certificate is the right semantics. Replay is not a source of newly adjudicated facts. The current history implementation still conflates first qualification with first freeze issuance. Correct the value's closed record; do not replay the earlier recipe just to regenerate evidence.
- **Named incomplete candidate: refuse or wait under precise circumstances.** If ready except for that named candidate whose eligibility is *terminally* impossible, named refusal of a contradictory fixture is reasonable. If the candidate is pending under an allowed future schedule or retry, waiting must remain valid. A scheduler snapshot must not confuse quiescence with a proof of final impossibility. A configured recipe whose route has not completed can wait only while a lawful route remains; a logically impossible explicit recipe is correctly rejected at setup. In a real system record the actual terminal outcome rather than throwing an exception that loses the audit record. This is consistent with the user's two rulings if "never became" means terminally, not merely pending.
- **Existential default selection: accept for test fixtures, not a scientific choice rule.** It demonstrates some legal schedule can proceed. It is not proof that the preregistered metric chooses the first recipe encountered. Actual selection remains V-based and frozen, never ruler-based. The one-node-per-training-instance abstraction is acceptable for the declarations-only checker; the gate's tests must verify ordered stage identities and no skipped/reordered/reused state.
- **Binding once:** I support binding one exact candidate before the recipe's conditional component ports are resolved. L9 shows A4.5train not executed (no status), but its recipe/bound candidate already appears. Do not describe a bound/planned recipe as a completed run. Make this projection explicit, or separate configured, bound and executed records; history and awards must consume completion evidence only. No separate ledger defect counted for this wording/representation ambiguity.
- **Evidence:** terminal impossibility must be scoped to the required node, exact profile/route and registered cut, not to an arbitrary other unavailable edge or quiescence. See 3C/3D. If an alternative closure rule is desired for efficiency, specify its scientific claim and authorization conditions first.

## 6. Convergence without adding an authorization engine

I disagree with the statement that the root history and evidence defects are closed, even though every original direct witness now behaves as expected. The corrections should be narrowly targeted: preserve FIRST_QUAL independently; close the issued history schema; write the special cut predicate and per-route terminal evidence; make recipe keys' allowed range and exact typed handles exhaustive; extend the direct subject obligations. These are failures of existing contracts, not movements of the trophy bars. No additional scientific target or generalized security mechanism is proposed.

Prospective hypothesis: several bugs are the same kind of information collapse at different layers: a generic status or existential port substitutes for an identity-scoped proof. In the history it is F2 instead of FIRST_QUAL; at the cut it is any unmet ancestor instead of no checkpoint and passed ordinary prerequisites; at the subject table it is a valid model ancestor instead of the actual operands. One shared discipline (explicit exact record, small local predicate, negative/positive controls with different identities) should close these without increasing the checker toward a production gate. Test interactions, not merely each condition individually. In particular, include a matrix of delay versus terminal failure versus pass for the first-qualified request, target lock, data components, predecessor and cut prerequisites. Test old and current recipes carrying different profiles, since matches in profile can hide misrouting. The supplied fuzz script constructs one default successful base and draws every prior fixture from it (fuzz_schedules_v10.py:12-28). That is why a zero-crash run can entirely miss an already-qualified prior with an unissued F2. Add generated *histories* that vary qualification, F2 readiness, selected route, awards and policy identity in each successive version, not just independently perturbed current versions inheriting the all-pass base.

Blind spots: the simulator uses synthetic objective names, not actual seed, code, manifests, optimizer state or content hashes. It cannot prove byte identity, a selector's correctness, absence of protected information leakage, independent statistical inference, or the model's performance. There were no real model jobs and odds do not change. I did not reread the full historical archive, run production gate tests (not the mandate), or claim other old defects cannot recur. The previous user request and consensus closure requirement explicitly forbid planning closure with an incomplete read. That remains binding.

## 7. Reproduction and final ruling

All evidence paths and commands are in the support folder and its README. Scripts are included as actually executed; the parallel copy of the submitted whole-suite replay differs only in worker count. Original archive remains the user's attachment. Logs distinguish direct results from whole CLI results.

**Final ruling: defects found on 8ba2b07.** N13-01 confirmed. P1-08 and INV remain open. No independent new defect groups counted; fix every shown symptom inside the two returned groups. Neither the outstanding count nor the read requirement is zero, so planning cannot close on this commit.

## Appendix B. Prior reading addendum (historical ledger superseded)

8ba2b07825bf227a88a3de0f16f065f862d8178d

# 1 Bit Summit: reading and verification addendum

## 1. Ruling

Planning remains open. The earlier report's P1-08 and INV defects are still present. A further concrete INV failure and one independent scheduling-text defect are demonstrated below. N13-01 remains confirmed for its original malformed-declaration cases. No training, inference or model scoring occurred. Only the exact uploaded archive was used.

| Closure ledger | Result |
|---|---:|
| Previous defects resolved | 1 |
| Previous defects remaining | 2 |
| Additional independent regressions | 0 |
| Newly discovered defects | 1 |
| **Total outstanding** | **3** |
| Full-commit reading compliance | Incomplete semantic reading; full archive structural check completed |

These are the cumulative figures for 8ba2b07, using the same grouping as the original review, not a second round with three allegedly new findings. The additional subject/dependency fault belongs to the reopened INV group, and must be repaired and tested separately inside that group. An incomplete full-commit read remains a blocker distinct from the number of defects. The new text defect is counted separately, as N15-01 (provisional ID). I do not certify that three is the maximum possible number of outstanding groups.

## 2. Exact archive-wide coverage

`archive_audit.py` opens every file in `1-bit-summit-8ba2b07.zip`, verifies its extraction byte for byte, decodes its complete contents, records its digest and tests file structure. Its log and file register are included. This was performed for 566 of 566 files (10,332,144 bytes, 104,142 lines); archive CRC and byte comparison succeeded. The archive comment is the full revision on line 1, SHA-256 of ZIP `e60c22d8491ef705b8ca40ebf0828efb14410525ddf6a893e3d4d7f180bfb458`. No retrieval failure. Archive identity is declared by its comment; this is not an independently reconstructed Git object.

- All 176 Python source files parsed as Python syntax trees. This is not execution and does not establish algorithm correctness or absence of defects.
- All 18 JSON files parsed successfully. All 21 CSV/TSV files were parsed as delimited records. This is not a validation of each numerical claim.
- All current plan and specification backtick-delimited relative path references in the stated scanner pattern resolve. All referenced C and S numbers in its checked governing documents are within the defined sets, with no gaps in C1-C165 and S1-S252. Historical references are recorded separately in `relative_refs.tsv`. This check is not verification that a cited paper proves the conclusion.
- Relative to 2b435e9, 509 files are byte-identical, 9 existing files changed, and 48 files are new. `file_integrity.tsv` records this for each file, not only selected ones.
- S1 and S4 are byte-identical to the versions expressly reported fully read in the 2b435e9 review. Map plan, contract snapshot, ideas, trials, ranked-work and ruler spec also have unchanged bytes, but the older partial-read labels on those files are not upgraded on that basis.

**Reading distinction:** all archive bytes have been mechanically examined; I have reviewed source passages for each reported failure and the 64 requested table rows in the original review. I have additionally inspected the current shared-rule and conversion/map passages on first qualification, data exclusion/H, staged starts, D8/D12/D14, cut evidence and mapping scope, and the model-subject declarations. I have not independently semantically reread and reconciled all 104,142 lines, particularly the 438 archived research/support files. The archive contains extensive immutable historical material and generated declarations; a digest or parser is not a substitute for reading its argument. The owner's requirement still applies. I am not claiming a full read or a final convergence verdict. No external literature was needed for the concrete internal contradictions. The restarted full whole-suite mutation replay has not completed; the previous original 498/498 baseline and the already completed original and fresh witnesses remain the actual run evidence. Do not count an unfinished replay as a pass.

## 3. Additional demonstrated defect, INV: A4.2 is missing its exact comparison operands and a dependency

**Sources:** `docs/plans/conversion-track.md:459-474` defines P1. Lines 466 and 468 explicitly require the original teacher's final states and logits; line 472 specifies screening against the floor files by exact hash, and line 474 says the packed floor files (plural), not T2's sealed score. A4.1 lines 446-450 defines the RTN and covariance floors separately. `docs/plans/inventory.md:51` does not allow an arbitrary ancestor to stand in for the actual model subject. `docs/plans/catalogue.py:1788` declares A4.2's sole subject as `A4.1cov`. `docs/plans/workflow.py:465-466` directly requires A4.1cov, A4.3's done record and CALIB_T plus ordinary authorization and closure; it does not require RTN at all. The rendered crosswalk faithfully repeats the inadequate catalogue at line 230. Rendering is not validation.

**Failing case:** `additional_subjects.py` executes the unmodified simulator with `forced={'RTN':'FAIL'}`. The actual statuses are:

```text
RTN FAIL
A4.1cov PASS
A4.3 PASS
CALIB_T PASS
A4.2 PASS
A4.startgen PASS
```

See the complete `additional_subjects.log`. This is a failure of the present, unmutated graph, not merely a hypothetical mutation escaping a static check. A4.2 cannot have completed the declared comparison against exact RTN bytes when no valid such file is available. The row also does not identify the original parent as the model on whose states/logits the fitting depends. The prior graph tests do not require the two missing identities. This matters independently of whether the RTN score was available; no R score should be introduced as a dependency.

**Replacement:** for the A4.2 completion record as it is currently defined, require direct passed A1.1, RTN and A4.1cov artifact dependencies, alongside the existing calibration and pilot/authorization prerequisites. Use task subject row

```python
'A4.2': (('A1.1', 'RTN', 'A4.1cov'), False, 'development evidence'),
```

Add `"A4.2": {"A1.1", "RTN", "A4.1cov"}` to the reviewed exact comparison subject obligations. Include graph requirements referencing conversion A4.2 items 1-3, Passes when and Depends on. Add paired tests: RTN failed/blocked -> A4.2's full comparison cannot pass; T2score.rtn failed/blocked with valid RTN bytes -> A4.2's paired comparison remains permitted. If the reviewers want analytic P1 generation to run with only the covariance floor, split generation from the two-floor screening certificate, state which start-candidate certificate may enter the race under that reduced design, and keep the missing comparison open. Do not artificially make analytic P1 require an R score or block independent P4/P5 merely because RTN is unavailable. Update catalogue, crosswalk, generated snapshot and scenario tests consistently after the rule is agreed. No edits to the supplied repository were made.

A related design check for the next repair: P2 specifically follows P1 (A4.4 line 512), while the generic A4.startgen node (workflow lines 467-469) has no P1 requirement. P4/P5 can legitimately run independently, so an existential generator PASS is not by itself wrong. The design accounting must bind an actual P2 instance to its P1 input instead of treating the generic generator's success as satisfying every generator. This is an uncertainty to resolve in the existing prerequisite/asset model, not a separate proven defect counted here.

## 4. Independent text defect, N15-01 (provisional): phase ordering contradicts graph ordering

`conversion-track.md:140` says "Steps in one phase run in the order given unless marked independent." `shared-rules.md:172` specifically says the page order is not a dependency, and the track plan's own A4.2 (lines 470, 474) needs A4.3 items 7 and 8, which appear later on the page (A4.3 starts at line 476). The checker explicitly gives A4.2 a done dependency on A4.3 at workflow:465. The sequential page rule, interpreted literally, requires the pilot to wait for its own dependent and deadlocks this pair; the dependency graph correctly permits the pilot earlier. Shared rules win, so the executable graph is not itself wrong on this point, but shared 7 item 1 instructs reviewers to report a graph/text contradiction rather than leave it for agents to interpret. This is a stale instruction predating this round, not a new regression introduced by consensus 15.

**Replacement for conversion line 140:** "Phase and step numbers organize the document; execution is governed only by the registered dependencies in workflow.json and the instance's approvals and input evidence (shared-rules.md, section 7). Steps may run earlier or in parallel whenever those conditions hold. If the stated dependency and graph disagree, report and resolve the defect before running the affected step." Confirm the A4.3-before-A4.2 dependency and retain the existing parallel/independence controls. No change to the actual graph required for this text correction.

## 5. Convergence and next proof

The history and subject defects in the earlier review still block closure. There is a related textual inconsistency to repair within P1-08: conversion section 2B, line 55 says FIRST_QUAL itself holds both target specifications, while workflow lines 572 and 585 make FIRST_QUAL independent of the target pins and locks and F2 depend on both. D14 and conversion A1.6 (lines 312-317) require the target specifications to be frozen in F2, not the earlier Qwen scientific qualification. Replace the FIRST_QUAL sentence with: "FIRST_QUAL is an immutable private adjudicator record holding the exact passed Qwen cohort and recipe, denominator, anchor, prior predecessor, allocated test error and ordered submission sequence. F2 consumes that exact record and adds both pinned target specifications and locks; a delayed target pin or lock never changes the first-qualified Qwen record." This makes the prior L1b and L16 fixes internally consistent, without relaxing the pre-target-scoring freeze. The new witness shows why the subject audit needs to compare every exact model-operation operand against the written task, not only against the set of permitted model ancestors. Keep all of the prior negative and positive cases. Separate missing artifact evidence from an unscored valid file. Keep the planning checker declarative; actual hashes and permissions are production-gate obligations.

For genuine full reads across revisions, maintain a coverage ledger by file content SHA-256, with exact reviewed ranges, citations and findings, separate from mechanical checks. An unchanged fully read file can retain evidence of its actual earlier complete read; a changed or new file requires substantive reading. If the owner requires a fresh full reread rather than carry-forward even of byte-identical content, do that; no silent change to the closure rule. In either case an unreviewed historical passage must not be labelled read merely because the archive integrity pass succeeded. The included manifest supplies the identity keys but does not certify semantic coverage.

**Final ruling:** defects found on 8ba2b07. The new witness reinforces INV. P1-08 and INV remain unresolved, N13-01 confirmed; N15-01 is a new independent text defect. The reading requirement is not met and planning must not close.
