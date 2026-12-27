## 8. Findings from the fresh entire-archive read

The fresh division of all 682 files was by disjoint exact paths, not by selecting changes. All current and historical text, code, logs, data tables and generated declarations were included. Repeated generated data was inspected using lossless ordered encodings (helpers and reconstruction tests supplied), not an inference from hashes or a sample. The reading ledger records inspected ranges; the verifier checks the declarations against the exact archive bytes. Hashes establish source identity and range coverage, not comprehension. No outside paper is claimed to have been reread simply because its citation or a prior research record is in the archive.

### 8A. P1-08: RETURN, further symptoms

**Authority mismatch.** shared-rules.md:66 still says a “currently qualifying confirmation” creates F2 and that a failed current confirmation never creates F2. Conversion 2B (conversion-track.md:55) instead defines FIRST_QUAL and delayed F2. Case: v1 passes qualification with LFM2 unpinned; v2 fails its own confirmation but both pins hold. The second rule rightly emits F2 from v1 in v2; the first sentence forbids it. Another incomplete fix in P1-08. See full_read_witnesses.py and fresh_interactions.py.

Replace the sentences beginning “The family transfer key is FIRST_QUAL's exact successfully scored qualification instance” through “even when it holds no qualifying confirmation or F2”:

> FIRST_QUAL is issued once, from the earliest eligible ordered confirmation whose QUAL evidence passes. It records the exact confirmed candidate, recipe, score and issuance version. F2 is issued once, in the earliest version in which that issued record and both registered family pins and required protocol locks hold. F2 carries its own issuance version and explicitly names the FIRST_QUAL record and source version consumed; a later attempt's failure neither creates a new FIRST_QUAL nor prevents emission of F2 from an existing one. A family transfer binds the actual issued F2 handle, not the FIRST_QUAL version unless they coincide. No failed, technically invalid or unqualified instance supplies qualification or a substitute recipe. Later candidates and confirmations remain eligible under their own registered rules and never overwrite either record.

**Additional policy identity witness.** workflow.py:1277 RECIPE_CONSUMERS is derived but mutable and not part of graph_identity (2850–54). history_c_identity_witness.py removes A4.5train from that set after a prior was issued. Identity remains equal; earlier schedule accepted; confirmation runs RAW while the named candidate completed KL, with no confirmation binding. Restore set: same attempt is refused. This is an actual recipe-identity violation within the simulator, not just a new allowed status. Derive the sets privately from an immutable reviewed policy at each issuance, include the typed semantic value in identity, and refuse stale derived tables. Apply the binding invariant in 3A to all consumers. No new ID.

### 8B. INV: RETURN, further symptoms

Nine concrete mutations accepted by both catalogue_rules and full_check, isolated in code_support/auxiliary_operands.py and its log. Supplement prior INV witnesses; not nine new IDs.

| Operation | Invalid alteration accepted | Source |
|---|---|---|
| B6model | Delete LABEL_TOOL | crosswalk.md:322; inventory.md:51 |
| B13.lfm2.discmodel | Delete LABEL_TOOL | crosswalk.md:298; inventory.md:51 |
| CHILD.qwen.discmodel | Delete LABEL_TOOL | crosswalk.md:344; inventory.md:51 |
| A1.5desc | Delete generated batch A1.5gen | crosswalk.md:200; inventory.md:51 |
| ONDESC.conf | Delete ONGEN.conf batch | crosswalk.md:369; inventory.md:51 |
| SCREEN | Delete candidate batch being screened | crosswalk.md:401; inventory.md:51 |
| A1.5desc | Replace embedding tool by A1.1 | crosswalk.md:200; inventory.md:51 |
| ONGEN.conf | Replace CKPT.conf with A1.1 (teacher) | catalogue.py:1943; crosswalk.md:385; inventory.md:35,51 |
| A4.4armRaw | Add unadmitted candidate source batch, rendered as admitted data | workflow.py:1058–62,1089–90,2594–2617; inventory.md:35,51 |

The construction accepts a model ancestor rather than the exact tool or subject, and permits extraneous non-model subjects. Last case is a broken declaration, not evidence of actual unadmitted dataset use. Preserve the production-gate distinction. Each embed operation requires the exact admitted embedding tool and exact screened batch, separately; labelModel requires LABEL_TOOL and the scoped subject; student generation requires the context's own checkpoint; raw text uses only its admitted raw objective port. Require exact required role sets plus explicitly defined allowed alternatives and refuse extra undeclared roles or operands. A source candidate on the screening side cannot be reclassified as admitted by adding it to TASK_ASSETS. Apply to all counterparts, not just these cases. Detailed lines and canonical renderings in code_notes.md and log.

### 8C. N15-02: RETURN (reverses initial confirmation)

Two still-operative instructions violate the same restricted-evidence boundary.

1. shared-rules.md:134 rule 9: “The full evidence is published at the end of the development period.” D13 at :319 permits the scoreboard to be released at the end and labels subsequent readers exposed. Rule 12 at :137 keeps protected item evidence, H content, restricted metrics and paths out of development. At campaign end an agent could publish raw answer and H dossiers based on the earlier rule. Replace last sentence of rule 9:

> The full scoreboard is released at the end of the development period under D13 and the owner's registered release fields and recipients; record exposure of every later lineage that reads it. Protected item evidence, H content, raw generations, traces, per-item joins and restricted manifests remain restricted unless the owner separately authorizes their exact typed release under rule 12. Completion of a development period alone authorizes no such publication.

2. conversion-track.md:233 A1.3: rewritten ruler required to contain “item IDs, expected counts” immediately after :232 forbids releasing per-item identifiers, membership hashes and reversible ordering. A developer writing a public ruler could reasonably interpret the second bullet as their instruction. Replace bullet at :233:

> Pin the local reference decoder and backend and each official scorer source. Write public task/split/configuration definitions, public specification counts, rendering, generation policy and versions into the rewritten ruler without protected actual item IDs, ordering, membership hashes or restricted counts. Store actual values only in the authorized steward's RULER_ITEMS manifest, consumed by the isolated evaluator and exclusion lock through the approved references. Development sees the opaque port, not its contents. Test separation at build output and publication.

Both conflicts tested by full_read_witnesses.py. Return of N15-02, not two new groups.

### 8D. N15-06: geometric correction confirmed; new verifier regression

The support-insufficient branch is mathematically fixed. However, scripts/cage_projection_check.py:19–20 accepts r² up to n c²(1+1e-12), and :37–45 can silently return a point with smaller radius. The bounded witness uses 128 ones, c=1, requested r²=128+1e-11: returned radius²=128, no refusal. The unbounded doubling loop :28–29 can also fail to terminate on a float64 full-support closure: c=.8132702392002724, r²=84.66028569201515 under n*c*c, saturated reduction 84.66028569201514. The predicate remains true as the bracket grows. A bounded replica demonstrated this; the hanging original was deliberately not invoked. See research_a_cage_witness.py and .txt. This is a **new regression in the supplied verifier**, not a refutation of the corrected mathematical geometry. At terminal representable FP16 caps the specific rounding mismatch need not occur; it matters to the helper's general arbitrary-real intermediate-cap domain.

Exact replacement obligation:

> Validate n, finite c≥0 and r² and finite input before arithmetic; reject strictly infeasible r² under one explicitly defined evaluation order, with a separately declared numerical tolerance only for evaluating a feasible solution, not for accepting an impossible request. Handle zero and full/support saturation endpoints directly before bracketing. Use monotone bounded bracketing and bisection with a predeclared tolerance and iteration maximum, fail explicitly when unable to meet it, and independently check the returned cap, norm and objective. The closure scale is chosen on the FP16 grid first, with radius derived from it. No unbounded loop or silently infeasible result is a passing fixture.

Add both witnesses as regression cases plus zero radius on nonzero y (the verifier's sign test must allow zero output), nonfinite and negative caps, exact support saturation and very small nonzero y. Preserve the verified analytical support rule. Count N15-06 as resolved on its stated missing-branch obligation, and N16-R01 as the new verifier regression. Do not allow the verifier itself to certify a production solver before repair.

### 8E. N15-07: correction to my own replacement

My earlier mathematical paragraph loosely said “saturate” for an out-of-range continuous optimum. The constrained optimization can select the largest legal finite FP16 grid point if it minimizes the explicitly bounded objective; the codec must not silently clamp an invalid scale during encoding. A1.2 retains the strict invalid-scale refusal. Keep section 3F's exact replacement, plus:

> Separate bounded optimization on the legal finite nonnegative FP16 grid from encoding. If the continuous relaxation is beyond that grid, record it and compare the legal endpoint under the registered bounded objective. The writer refuses an invalid or overflowing requested scale, never silently saturates it. A zero denominator uses the frozen legal tie rule.

The existing defect remains I13's bare unconstrained ratio. No change to stored format is authorized.

### 8F. N16-01: NEW, important. Stale normative projections and benchmark-driven training

PLAN.md:17 presents itself as the single place for open decisions/status; section 5 defines trophies without marking them historical. docs/repair-candidates.md presents its section 4 as proofs to execute. Current track texts explicitly differ. A fresh agent with only the repo should not have to infer which contradictory instruction is allowed.

| Location | Incorrect direction | Current source / consequence |
|---|---|---|
| PLAN.md:948 | T0 requires ternary and ordering FP16 > ternary > binary | conversion-track.md:30 requires Boole and repeatability/acceptance, not this ternary ranking; a perfectly valid ruler may fail wrong predicate |
| PLAN.md:949 | T1 omits T1b and conflates import/export | conversion-track.md:31 separates T1a,b,c |
| PLAN.md:951 | Every arm identical data | conversion A4.4 matches exposure/seed controls for differing objectives and accounts for unavailable arms |
| PLAN.md:953–956 | T5 requires T4 and LFM2 only; T6 requires rotation; T8 point estimate only; T7 only T4 | conversion-track.md:36–40,55,2C, D7/D14: qualifying freeze, both targets, strict frontier, statistical guardrails, per-result replication |
| PLAN.md:1205 C14 | Question-pool enlargement | shared rule 3.8 and PLAN.md:1007: fixed ten-task universe, H separate |
| PLAN.md:1124 C95 | Released-start work not eligible for any trophy | D6/D15, separate R boards; not formula credit but recovery credit eligible |
| PLAN.md:1168 C143 | “true gain above five” | D6 at shared-rules.md:252,256: bound at rung and guardrails, gain separate |
| PLAN.md:1188–1189 C163–164 | first-map always read-only; map-guided race waits for C163 | D10 governed fallback dictionary fit; A4.6/X4 local certificate rather than global closure |
| PLAN.md:1217–1226 §10 | metric, judge, seeds, LFM selection still open | D1–D15; unresolved choices have explicit gates |
| research-queue.md §7 (“latest joint position”) | consensus-6 latest and be01108 awaits review | consensus-16 and ledger current |
| repair-candidates.md:81–82,84–85 and ranking :53–60 | R failure split chooses training text; R score slope chooses more tokens or stage | shared rule 3, trials.md:45, D6 forbid R-driven training/selection; admitted T/D/V and preregistered rules choose |

Earlier proposals in ruler-spec, trials, ranked-work and ideas are explicitly preserved as historical/nonoperational. Do not count each old cell as a fresh defect. PLAN.md and repair-candidates.md lack equivalent authority treatment of these directions. Source checks in full_read_witnesses.py reproduce sharpest conflicts.

Replacement above PLAN.md section 1:

> Historical research evidence, proposals and dated forecasts here are not execution instructions, acceptance rules, run permissions or reopening of owner decisions. The authoritative run order, trophy/rung predicates, exact contracts and rulings are docs/plans/shared-rules.md, conversion-track.md, map-track.md, inventory.md, closure-ledger.md and the reviewed typed workflow declaration. Any disagreement is a reconciliation ticket before an affected specification is approved, not an agent's discretionary choice.

Replace §5 old table with direct references to both plans' canonical §2, including F/R boards and family-specific trophies. Archive original table as dated, historical, nonoperational; §5A release remains subject to D13. Replace §10 with “Decisions D1–D15 and their approval state are in shared-rules.md section 9; closure of planning is controlled by closure-ledger.md. Historical alternatives are not open execution questions.” C14: fixed manifest, powered design and preregistration, no expansion. C95: “Ineligible for formula-board F credit; eligible strict recovery may earn R credit in its own lineage under D6/D15.” C143 current gain criterion replaced with D3/D5/D6 cross-reference and old round-2 wording retained as historical. C163 explicitly allows only governed D10 fallback; C164 waits on registered local X4 certificate and its scope, not global closure. Update research-queue §7 to direct reference to closure ledger/current consensus, avoiding a stale hardcoded review status.

Add immediately below repair-candidates.md title:

> Historical ranked research memo, not an execution plan. Its budget estimates, ordering, metric and proposed training-selection rules predate the owner's unlimited-compute, sealed-ruler, separate-lineage and statistical rulings. Neither R results nor its failure split may choose text, reopen an arm, extend a stage or select a checkpoint. Use admitted T/D/V design, registered stage rules, A3/A4, D3/D6 and D13; this page authorizes no execution.

Replace active section 4 table with (1) A1.3 independent sealed ruler, only registered releases; (2) A3/A4 choose and train from admitted non-R data, frozen rule and fresh confirmation; (3) A2.1 fingerprints inform registered hypotheses, not identity or bypass of confirmation. Preserve prior table in dated archive. No new checker mechanism needed.

### 8G. N16-02: NEW, unsupported causal inference from measured observations

damage-table.md:86,93 and repair-candidates.md:36–37 infer extra training information or a larger teacher from a 15-point student gain. The project's S2 reading rules require discriminating controls; the scores cannot identify training targets. Counterexample in full_read_witnesses.py uses teacher labels at integers 20–39, fits one of two parity rules by teacher agreement alone, tests 0–19 with teacher wrong at 0,1,2. Student 100%, teacher 85%; no extra training labels or teacher. Existence example, not an empirical alternate account of PrismML's training. Generalization and inductive bias can improve scores. repair-candidates.md:29–30,83 also treats unit-covariance arithmetic and position trend as identifying two histories; S2 §7 correctly calls them fits. PLAN.md:921 H23 ends “a ratio that is large everywhere is outward training,” contrary to its own preceding caveat.

Replace damage-table:86,93 and repair-candidates §2B interpretation:

> The published 2B ternary student exceeds its reference on these scores, making the training data, teacher, objective, optimizer, inductive bias, calibration, test settings and exposure plausible hypotheses. The gain identifies none: a student trained only on teacher outputs can outperform that teacher on held-out tasks. The aggregate does not establish a larger teacher, independent correct labels, or which aspect of the recipe caused it. This is evidence for that ternary configuration, not strict 1-bit retention or an identified repair.

Add §2A and §4 erratum for history inference: the unit-covariance least-squares identity is conditional on fixed signs, not a global equation for functional fitting. Position trends rank ordered-compensation hypotheses but neither establish nor exclude training. Replace last sentence H23: “A large ratio in selected matrices or throughout the body motivates constrained gauge, covariance/compensation and training controls; it does not identify the actual mechanism. A gauge must meet the exact graph and finite-arithmetic contract.”

### 8H. N16-03: NEW, analytic scope and representation errors

(a) PLAN.md:620 says pressure necessarily ends at original signs because no weight ever crosses zero. The cited toy logs establish no observed flip in these runs, not sign preservation under arbitrary task gradients, finite steps or schedules. Smooth double-well pressure U(w)=(w²−1)² repels zero locally; at w=.5, U'=-1.5, task gradient 4 and step .25, next w=-.125 (script). A counterexample to the stated general reasoning, not the exact historical experiment. Replacement:

> In the recorded pressure experiment no flips occurred under the tested loss, initialization, geometry, optimizer and schedule. A symmetric magnitude objective can favor shells without selecting useful signs; sign preservation is not a general theorem under task loss or finite updates. A decreasing cap can permit compensating movement; an optimum claim is limited to the declared fixed-cap objective and solver, with uniqueness and numerical convergence separately established.

(b) S2 §9 (s2-fingerprint.md:146) invokes exact growth cancellation without epsilon/BF16 caveat. x=.001, epsilon=1e-6: RMSNorm(x)=.70710678 versus RMSNorm(2x)=.89442719. Uniform writer scaling does not by itself certify invariance. Replace: “Under a verified whole-graph real-algebra symmetry, positive common scaling may cancel in an idealized zero-epsilon normalization. Finite epsilon, other residual contributions, readouts and native arithmetic need parity tests; per-block ratios are descriptive.”

(c) PLAN.md C161 (:1186) “mapped from the weights with zero remainder” refers to the short convolution's 61,440/186,368 coefficients, not complete semantic roles. Replace “mapped from the weights with zero remainder” with “exact real-arithmetic coefficient ledger conditional on the stated normalized block inputs, with parity/Jacobian fixtures; semantic roles, routing, residuals and held-out interventions remain to be measured under map-track closure.” Batch 15 comparison and map B13 distinguish operator reconstruction from semantic completeness.

(d) PLAN.md:918 H20 says “while closing, the squared distance to the format is at most 128 c² minus r².” Batch-9 second reviewer L144 explicitly qualifies prior-to-FP16-rounding. Witness with n=128, a=1+2^-11, w=a·ones, c=a+1e-10, r²=n a²: continuous bound ≈2.56125e-8, nearest FP16 scale is 1 or 1+2^-10, squared strict distance 3.05176e-5. This is an error in the currently active bound separate from the now-correct support geometry. Replacement: “The squared distance to c sign(w) in the continuous-scale relaxation is at most n c²−r². For strict storage evaluate the FP16 scale error and the legal discrete best; when c is itself a representable legal scale the continuous bound is also a strict upper bound.” A valid general FP16 bound is (sqrt(n c²−r²)+sqrt(n)|q16−c|)² by the triangle inequality, where q16 is a legal rounded cap. Closure at a representable cap remains sound. See research_b_support/cage_certificate_fp16.py and its log. Include exact witness and use a numerical allowance only within the defined metric, not to change format.

All these findings require qualifying the current mathematical assertions to their actual model, coordinate domain and finite format. Grouped in one analytical-scope entry; every symptom is required. No odds update from synthetic witnesses.


## Erratum (consensus 20): line 67

"PLAN.md:17" should be PLAN.md:13 in 64e1945, where the "single place" sentence is; line 17 begins "Judgment figures, uncalibrated until real Qwen results exist."
