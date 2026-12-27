# 1 Bit Summit: independent closure audit of eb08246

Commit identified by the ZIP comment: **eb0824664ed54af7dde431addbac2398cadd9d7a**. Archive SHA-256: `f1dd7db5f9a62fda3833e59cf6a5e37374eb3f112834dd66d1457b038c973616`. The attached archive, not main, was the authority. No model was loaded, trained, or evaluated. All executions were of the planning checker and synthetic arithmetic. No plan files were edited.

## 1. Ruling and closure ledger

**Defects remain. Do not close planning.** The scientific strategy is not the problem in this round. The failures concern the correspondence between declared dependencies, exact start certificates, executable recipe variants, evidence releases, and one diagnostic estimand.

The original checker passed 300/300 and matched its committed output byte for byte. Four new graph-only mutations still pass **all 300** checks, with the independent catalogue untouched and the snapshot regenerated. The review includes complete original and mutant logs rather than counting only static checks.

| Field required by closure ledger | Result |
|---|---|
| Previous defects resolved | **4/11:** P1-04, P1-06, S-03, N10-01, within their registered scope |
| Previous defects remaining | **7/11:** P1-08, P2-03, INV, N10-03, N11-01, N11-02, S-09 |
| Regressions introduced | **0 separately proven.** Some new witnesses expose defects in the latest attempted repairs; counted under the still-open original IDs, not double-counted. |
| Newly discovered defects | **1:** N12-01, cancellation of the S4 letter-bias correction under the specified balanced rotations |
| Total known outstanding | **8** (7 remaining plus 1 new); not a claim that the undiscovered remainder is zero |
| Full-read compliance | Required first files read in full, including all four replay scripts. New catalogue tables inspected row by row/grouped identical templates; all catalogue entries enumerated and mechanically compared. Plans and checker read in relevant sections and changed declarations, not a full human reread of every unchanged line, nor independent semantic validation of every expanded signature/interface. **Full-commit closure condition not met.** See section 8. |

The numbers compare against the 11 FIXED IDs in this commit, not against the historical total of all ledger rows. The four closed IDs should be marked CONFIRMED; the seven returned IDs stay OPEN until their fixes and tests pass. N12-01 is separate because it is a mathematical problem with an estimand, not merely an overconfident reading of an observation under P2-03.

**Convergence:** there is forward movement: 4 of 11 pending IDs can be closed, and only one genuinely new defect group is identified here. The four surviving graph mutants fall in two existing groups, rather than four new requirements. Do not infer a probability of closure from these counts. They are conditional on this review's coverage.

### 1A. Reading and reproduction conventions

References below are to the files in the supplied snapshot. A = docs/plans/conversion-track.md, B = docs/plans/map-track.md, S = docs/plans/shared-rules.md, W = docs/plans/workflow.py, C = docs/plans/catalogue.py, I = docs/plans/inventory.md, Dmg = docs/specs/s4-damage-map.md, S1 = docs/specs/s1-tool-data-screen.md. Line numbers refer to eb08246, not to previous rounds. Context and source authority are the plan/rulings, not the graph's generated descriptions. Test IDs E01-E36 are in support/fresh_eb.py and its output. Reading-based findings identify their lines; arithmetic is in E29.

## 2. Each FIXED entry

| ID | Ruling | Evidence and test |
|---|---|---|
| P1-04 | **CONFIRM** | W333-337 and W431-433, C corresponding signatures: interv and B3 now present for A2.3, A2.3.boole and A4.1Lf. A370 and A455 require preflight and the actual floor. Dmg19-22 binds RTN and exact-rebuild parity. Baseline X05/X06/X07/F40; replay X05 rejected. The distinct missing RTN subject in the forward ladder is under INV, not evidence that these three operation declarations remain absent. |
| P1-06 | **CONFIRM** | W2090-2120 compares full signatures and typed interface reader edge kinds; C signatures include family, lineage and exact outputs. Replay Y01/Y02/Y03/Y16/Y18 and complete Y01/Y02/Y16 suites reject changed lineage/family/unknown output. This closes the named type-erasure defect, not the semantic correctness of every asset classification, addressed by INV. |
| P1-08 | **REJECT** | W1485-1499, 1988-2002, 2175-2183, 2325-2374; C1516-1549 and A519, A536, A560-562, A572/574/610/636. E03-E05/E08-E09 expose wrong pilot and unbound objective; E30 and E31 substitute another valid initializer and still pass the complete suite. E15 confirms failure of the actual INIT.conf blocks its pure on-policy run on unmutated graph. F1 below. |
| P2-03 | **REJECT** | Most new language is sound: A359,365-370, Dmg9,19-22,157-159,190-196. A398 still asserts S4 locates call damage; A361 and Dmg184 (section 8) say the trial runs only on MMLU without optional GPQA despite Dmg30-37 requiring other strata. Text tests: exact clauses and incompatible required panel; F5 below. |
| INV | **REJECT** | W2145-2186 checks existence, parent ancestry, state and class membership; C1523-24/1527, C1781, C1748/1810/1818/1867/1869, and I16-51/57-73. E18/E19/E27/E28 and row register. Real start and subject omissions in F3. Canonical crosswalk equality passes F26; this is not proof of semantic correctness. |
| S-03 | **CONFIRM** | W1597-1699 checks graph/snapshot row types before sets and walks; W2260 accepts a default only for None. Y09-Y15/Y17 and X14 replay reject; E21-E26 newly reject by named schema errors, including non-string graph keys, a non-string field, bad nested DEPS pair, null INPUTS row, empty contract. Fixture validation is a different defect (N10-03). |
| N10-01 | **CONFIRM** | W1085-1087 EXCLUSIVE, W2360-2381 and W2422-2427; separate H_REG_R and H_REG_ONLY ports by family and endpoint predicate (W676-689). F08/F19 and N10-01 five scenarios; E14: H_ONLY registration yields H_CONFIRM and HONLY_CLAIM, **not** H_REG_R. Actual claim instance binding and no-R eligibility remain gate tests as agreed. |
| N10-03 | **REJECT** | Real fixes: E16 technical source + exhausted certificate closes OPERATIONAL; E17 blocked source stays open; terminal-first previous scenarios and F20/F21 pass. But E06 receipt TECH ignored, E07 conflicting exhaustion silently becomes SCIENTIFIC, E10/E11/E13 malformed fixtures raise TypeError. W2340-2356, 2380-2387, 2405-2440. F4. |
| N11-01 | **REJECT** | W1088-1091/1502-1520/2050-2057 and A314/549/610. Y19/F05 reject their named direct-path case, but E01 and E02 each pass all 300 tests with wrong blocking dependency on B8.all. F2. |
| N11-02 | **REJECT narrowly** | A232 and S123 now specify opaque_id only; W959 and N11-02 reject count on the port. S123 final sentence still says the lock exposes permitted identity **and coverage receipts**. No such receipt exists in current port. Text not yet closed; F6. |
| S-09 | **REJECT narrowly** | S1 purpose and output policy at 9 and 105 are fixed, but S1 135 still promises approved aggregate receipts; port W955 only permits admission_id, manifest_hash, kept_bytes_handle. S1 71 and 99 still describe restricted uncertain matches/ledger as BFCL-only despite 15/54 all-ten matching. F6. |

## 3. Blocking findings, ranked by consequence

### F1. High: P1-08. Exact direct initializer, objective permission and recipe identity are different things

**F1a. Initializer substitution survives the whole checker.**

W1992 checks whether any pass predecessor's name begins INIT.; W2177 allows any ancestor as subject and W2183 requires any INIT-prefixed subject rather than the actual direct edge. C1794 says confirmation starts from INIT.conf; C1787 says the first generic race arm uses INIT.race.arm0. S66 and A562/574 require the exact certificate.

- E30 changes only the direct pass edge A4.5train -> INIT.conf into A4.5train -> INIT.race.arm0. INIT.conf still appears in ancestry through the conditional on-policy port. Full check reports no error even after snapshot regeneration. Entire suite: 300/300.
- E31 changes only A4.4arm0's direct INIT.race.arm0 edge to INIT.race.armRaw. The original initializer remains reachable through CKPT.race. Entire suite: 300/300.
- E18 changes the reviewed TASK_ASSETS entry for A4.5train to the wrong race start, which is an ancestor. Catalogue rule itself accepts the amended row. This is not a graph-only mutation; it illustrates the specific semantic check omitted, not a demand that a catalogue be immune to arbitrary edits.
- E32-E34 tested wrong stage-1 recovery, engineering and verification initializers; those were rejected because the old initializer ceased to be an ancestor. The checker is catching some wrong-start cases, not all.

**Replacement in W catalogue_rules**, before accepting any model-task training row (existing graph schema already checks edge shape):

```python
if trains:
    required_init = [x for x in subj if x.startswith("INIT.")]
    direct_init = [(d["on"], d["need"]) for d in G[k]["deps"]
                   if d["on"].startswith("INIT.")]
    if len(required_init) != 1 or direct_init != [(required_init[0], P)]:
        bad.append("catalogue: %s must use exactly its declared direct initializer %r, got %r"
                   % (k, required_init, direct_init))
```

This rejects a missing one, extra one, wrong one, wrong edge and an ancestor-only one. Because TASK_ASSETS is the reviewed exact record, no additional duplicate table is needed. The stand-alone proposed relation was executed against every training row and the fresh cases (support/check_local_fix.py): zero baseline errors, rejects both swaps, an extra initializer and a missing initializer. This is a local correctness check, not a fully integrated patch. Add E30/31 and an extra-INIT case in both mutation layers. For an actual producer/consumer version match, keep S66 and the gate's existing identity tests. **Do not turn the checker into an optimizer or production authority.**

**F1b. The fixed reference pilot is not a freely selectable objective.**

A519 expressly fixes plain STE, decoded binary forward, forward KL to the original parent. W440-442 provides both raw and teacher conditional components. W1485 sees raw, kl and teacher_answer_ce as equally permitted for A4.4pilot (E03). In E04, with A1.5desc FAIL, the static teacher port is absent, yet the raw-objective pilot is PASS and confirmation succeeds. The supplied F24 and built-in W3270 even explicitly force the pilot to raw to report a teacher-cache-independent verified-only recipe. It is a scenario that contradicts the declared experiment, not validation of it.

A536 and S65 independently require verified-answer-only work to run when teacher generation is unavailable. Simply making teacher mandatory on the KL pilot and retaining A4.4arm0's required pilot (W460-462) breaks that other requirement. A560 explicitly grants only the raw arm independence, while S65 grants it to verified-only too. Under a cache failure the verified-only training template has no lawful route that both respects the fixed KL pilot and runs independently.

**Paste in A4.4 (after common baseline paragraph; replace conflicting dependency language in A560/562):**

> The common reference KL pilot is one fixed registered experiment; its loss is forward KL to the pinned parent. It is never satisfied by raw or verified-answer CE and its failure or unavailable teacher targets are recorded under its own precommitted disposition. The objective-neutral optimizer and codec fixture is a distinct static/synthetic readiness record. First-stage raw and independently verified-answer arms rest on that neutral readiness, their own exact initializer and their own admitted input components; they do not rest on the teacher KL pilot or its targets. Any arm whose mechanism requires the KL pilot waits for it. The full race design explicitly requires the reference experiment or its preapproved infeasibility record; it cannot award a completed experiment that did not run. If the registered design permits choosing a candidate while a reference comparison is unavailable, the result is a selection from that declared reduced design, not evidence of the missing comparison. The teacher-only pilot's prerequisites are mandatory for that pilot. A4.4's approved stage and selection rules, matched exposure, and independent confirmation otherwise remain unchanged.

Represent separate first-stage alternatives or a typed objective-to-prerequisites relation, with catalogue readers scoped to the exact alternatives. Test both a genuine KL pilot without raw and raw/verified arms without teacher cache, **without forcing a KL pilot to raw**, and a required design element unresolved. This is a local scheduling correction rather than a new loss family.

**F1c. Objective same-as-recipe is not established by current fixture.**

W1071-1083 profiles by component set. W1485 permission is derived from available ports, not the permitted experiment's loss. W1495 instance_ops accepts a KL objective on raw-only A4.4armRaw, E08. W2325 documents the default as every component, and W2293-2298 enforces every optional component if no variant is named. E09: confirmation's default union is {raw, teacher, verified, onpol}, not any of the seven registered objectives. E05 explicitly assigns KL to every offered ordinary/guided/further race arm, raw to the raw arm, and verified_ce to confirmation: all those tasks, the selection certificate and the confirmed transfer still PASS. This is a false-positive fixture about frozen identity, not proof that the actual gate would approve the job. S65, A549/574 require exact recipe and version selection.

Also RECIPE_BOUND globally equates all formula confirmation, transfer and T4/T8 replication templates in W1081-1083/2366-2374. A572, A610, A636 expressly allow later independently locked recipe versions, and T7 reproduces the **awarded** claim, not every other award. A first transfer's recipe may be KL while a later 99% confirmation is verified CE. Requiring equality across unrelated awarded instances rejects a lawful case and still fails to demand equality with the actual selected candidate. Recovery's REC_SEL must similarly bind its own selected recipe, not the formula identity.

**Replace S65's objective paragraph and W fixture contract (retain the seven current component profiles):**

> A component profile controls data and teacher-operation permissions; the recipe additionally fixes the exact loss, coefficients, update order and stage schedule. A training template has an explicit approved profile set for its actual experiment. No training fixture may silently take the union of components of several alternatives. A scenario that tests lawful instance execution names the registered objective/profile (or a named existential route with its chosen profile); a stage fixture records the selected candidate/stage and recipe version. The selection fixture names one eligible actual producer and its recipe identity and profile; confirmation consumes that selection, transfer consumes the exact first-qualified version fixed by F2, and each replay and fresh replication consumes the exact award it reproduces. Recovery and later recipe versions have independent identity keys. Equality is checked within a key, never across unrelated versions. Stage 1 of a staged loss requires only its own inputs, and advancement to an on-policy stage needs the certified previous checkpoint and its own admitted batch. The production gate still verifies actual hashes and authorization; the abstract fixture need only reject declared impossible joins, not simulate real weight or byte identities.

Patch instance_ops to refuse if k has no registered profile or if obj not in permitted approved profiles for k. Add explicit tests: no selected candidate with requested objective (E05), mismatched profile under same claim key, two distinct legal version keys with different losses, raw and verified no teacher ops, staged first stage without the later batch, missing prior-stage checkpoint. Rename W's test wording at about 3152 that calls kl_verified a raw-and-teacher objective. The current objective list is a useful finite restriction; no new raw+KL objective is proposed.

**Why it matters:** incorrect start or loss can turn a confirmation into a different conversion experiment. A status simulator that claims it tested frozen-recipe sameness while never binding selection is not evidence for that rule.

### F2. High: N11-01. Universal objective routes, but existential start/producer alternatives

W1502-1520 uses a union across objective components and intersection across every typed input's producers. That is correct for a capability all producers guarantee or an existence-only schedule. It is insufficient for S64's every registered plain route promise. A549 requires all eligible starts to get their own comparison; the legal start generators list includes A4.startgen. A610 permits further plain candidates after a receipt. A314 says a plain recipe never waits for the map. W1089-1091 omits the start producers and A4.7 itself from PLAIN_ROUTES.

- E01 adds pass dependency B8.all to A4.startgen, then regenerates snapshot. No static error. With B8.all FAIL, A4.startgen never runs, while A4.4 and A4.5train PASS. Complete unchanged suite: **300/300**.
- E02 makes the same dependency on A4.7. No static error, and complete suite: **300/300**. The later plain campaign becomes map-dependent. This is not the legitimate map-guided alternative.
- Prior Y19 and F05 remain rejected, so this is a different missing quantifier rather than a reappearance of their exact edge.

**Replace S64's independence sentences:**

> Guaranteed ancestry is the intersection over a typed input's permitted producers, for capabilities shared by every valid route. For a plain-map independence obligation, check each registered plain route separately: each applicable objective/stage and each declared plain producer of its chosen start, checkpoint, candidate and recipe. Failure of a different producer must not mask a map prerequisite on that route. START_CAND's registered plain generators, every eligible plain race stage and every plain further-campaign version are covered; map-guided producer alternatives that explicitly consume X4 are excluded from the plain route, not from the inventory. Required complete-design joins do not become existential because a single start was available. A separately named existence-only service may use an intersection over alternatives only when the plan explicitly requires any one, rather than the ability to run each.

For the minimal immediate patch expand PLAIN_ROUTES to include RTN, A4.1cov, A4.2, A4.startgen, A4.startP6 and A4.7 (and the corresponding plain initializer and selected-stage paths where relevant); name the individual route and blocked dependency in the error. For the structural correction, test a route with its explicit producer, not blindly union across all RECIPE_SEL and CKPT.race alternatives, which would incorrectly make map-guided work unlawful. The user does not need a second general-purpose scheduler. This is a finite per-route oracle, with tests E01/E02, existing Y19/F05 and positive map-guided cases. In the complete-design case test that a missing required start (unless a valid precommitted disposition exists) prevents the design's complete result. Do not treat the optimistic status of a single producer as every source's actual record.

### F3. High: INV. Missing or mismatched entries in the new asset tables

The catalogue is stronger than in 2f69277. There are 32 STARTS, 193 OUTPUT_CLASSES and 216 TASK_ASSETS entries; the exact value of each is in the TSV register, along with all 654 signatures, 176 typed interfaces and 99 releases. I accept the independent-catalogue approach, not every current row.

**Definite omissions** (the plan explicitly calls for these; whether a composite is used must be recorded):

| C row(s) / W declaration | Required source and failing case | Replacement |
|---|---|---|
| C1523/1781; W318/431 | A445-448 requires both RTN and covariance legal floor files for the bottleneck ladder. Current A4.1Lf subject is only A4.1cov and initializer A4.1Lr only A4.1cov. E27. A comparison can omit the registered RTN ladder start and still claim the ladder. | A4.1Lf subjects explicitly include RTN and A4.1cov, or register the two per-floor template instances and a complete pair of evidence. A4.1Lr's initializer selects one exact registered legal floor/control treatment from the corresponding approved manifest. Preserve independent per-floor work; do not require both to start an individual probe. |
| C1524/1785; W321/434-436 | A495-496 and I72-73 require exact admitted pinned proxy model, distinct from earlier proxy. F1p only locks pilot protocol (W270); INIT.A4.3 currently has no exact proxy artifact prerequisite. PROXY_ADMIT is data (I38/W193), not weights. | Register a static verified proxy model admission certificate as an explicit initializer input, names model and revision/hash, configuration, tokenizer, graph and permitted proxy variant; separate PROXY_ADMIT for the pilot corpus. Add to STARTS and the inventory. |
| C1527/1803; W322/567 | A618 and I71 require exact LFM2-350M engineering model; F2 binds LFM2-1.2B and LFM3-1.7B, not that 350M artifact (W563-566). ADMIT_ENG is data. E28. | Register an explicit verified LFM2-350M model/pin certificate distinct from either confirmatory parent, bound under F2's permitted engineering check, with its own configuration/fixture proof. Add dependency to INIT.A5.check350, leave ADMIT_ENG as independent engineering dataset; use no engineering target result to qualify the formula. |
| C1748,1869; W213-216 | A144-158, B3 and I57: B1's exact candidate parent is the subject of A1.1 and B3.parity. Rows name only FIXTURE, a data asset, as model subject. | Subject = B1 raw exact parent checkpoint manifest; FIXTURE stays an input, not model weight. |
| C1810,1818; W560 | I58-59 and A5 pins / B13: target parent pin executes on family's actual parent bytes. Only FIXTURE listed. | Add outside-port subject IDs for the two pinned external parent checkpoint assets, exact family and revision. These are registered inventory model subjects, not free string exceptions. Same policy for pre-acquisition pin jobs: verified file manifest precedes inference. |
| C1867; W208-209 | B2's screen embeds candidate D records and controls; B1 is parent byte inventory, not the source batch. | Subject = candidate D source batch and admitted screening model; retain B1 as needed scope/parent context, not as the text source. |
| C1852,1860,1876,1886,1892,1898,1904,1910 (all model label routes); W712-713/778-780/860-862 | B6, B13 and I41 require an optional dedicated label model. The TASK_ASSETS row only names the primary model or structure. LABEL_TOOL is a capability/task, not a typed model-subject port. | Include the exact admitted LABEL_TOOL model identity in each model-assisted label invocation, either in the row or a single explicit scope rule requiring it when labelModel is invoked. Native route excludes it. |
| C1633-1634 | I section 3 and A1.2 import audit: released comparator storage exceptions verified per exact file; Boole has the distinct tied-projection case. A generic release kind must not itself predetermine the conclusion of that file's strict audit. | Use subtype “released comparator; format status recorded by import/codec evidence” for both. Verified in-/out-of-format verdict is a required separate field. This is not a claim that either file passes strict all-weight accounting. |
| C1635-1640 | I43,45,47 distinguish packed weights/checkpoints, score artifacts and replication *inputs*. Outputs presently use the input-only class “Replication replay and independent cohort input.” | Class replica_file_* as Model weights / restricted replica packed file, replica_archive_* as Score artifacts / restricted replica score archive. Keep REPL_TARGET award packages as replication input. Alternatively amend I47 explicitly to admit separately typed output classes with the requisite weight/score fields and cross-references, not an undifferentiated replication class. |

Two other details to clarify in the manifest rule: rows for B11 and paired S4 work use a compound pointer to the child's structure/preflight and parent atlas, not always the actual parent and child weights. I18 permits registered composites, so this can be valid; write the exact model identities the composite resolves (paired model, control, effective parent, both parity/floor identities where applicable) rather than asking implementers to infer it from an ancestor. H_CONFIRM and T6_CMP similarly use registered candidate/cohort/comparator pointers; do not label them false simply because a manifest, rather than a naked weight path, names their concrete subject. Model configuration/tokenizer/device/principal requirements may appear once where every invocation is bound to exact versions.

**Checker repair, bounded:** F1a's direct initializer equality is the appropriate deterministic check. E19 changes strict_file to the wrong subtype “parent checkpoint” under the valid Model weights class, and E35 changes it to the wrong valid class Calibration T. Both are accepted by catalogue_rules: any known leading class with arbitrary nonempty subtype is accepted. A corrupted class row and regenerated crosswalk are changes to the approved catalogue, not graph-only faults. Do not duplicate every semantic class into another hard-coded table for security theater. Instead make class/subtype vocabulary an approved inventory 1A enum, with a per-class required field schema and composite definitions. Reject unknown subtype, and require independently reviewed kind-to-class associations as part of the catalogue amendment. The concrete association defects above demonstrate why human approval must be against the plans, not only agreement with a generated rendering.

**Replacement inventory 1A addendum:**

> A model subject is an exact verified model/checkpoint manifest, an explicitly registered composite resolving its weight/configuration/tokenizer constituents, or an exact inventory identity for a pre-pin job. A data fixture, admission receipt, graph lock, or an arbitrary ancestor is not a model subject. Every training task lists exactly its own directly required initializer. An initializer binds an admitted start artifact of its declared class and model-identity domain, including distinct proxy and engineering model identities. Required fields for proof objects, local tools, and model manifests are class/subtype specific; the subtype vocabulary is closed and reviewed against the producer and every consumer's purpose. Replica input packages, packed outputs and scorer records retain their distinct schemas. Optional auxiliaries are required if the selected operation invokes them, with explicit identity and scope. All these requirements are checked before execution, and a missing subject or unverified substitute is an admission failure, not a permitted assumption.

Do not approve INV until the entries have been amended and the gate acceptance list adds wrong-but-valid-class identity, wrong model of same family, and two distinct eligible floor/initializer manifests. The current acceptance tests on I51 are sound as far as they go.

### F4. High: N10-03. Impossible fixture events can appear successful

S69 requires conflicting events to be named errors. W2340-2356 validates forced states but does not distinguish receipt/request state dictionaries from scientific task outcomes. W2426 overwrites any receipt outcome with PASS. E06 forces RECEIPT.lfm2 TECH, gets PASS and LFM3 scorer runs. A receipt is an authorized projection of a disposition, not an independently forceable scientific/technical score. E07 forces DISP.a45 OPERATIONAL without source TECH; default source PASS and scientific disposition silently win, contradicting the forced event instead of rejecting it. Explicit TECH + forced OPERATIONAL closes only after the attempt; unattempted source/blocked training remains open, as E16/E17 prove. No objection to that corrected behavior.

E10/E11/E13 also give TypeError for an unhashable forced value, non-string unknown node and unhashable terminal reason. S69 promises named fixture errors, not crashes. Contrast the successful type-first repair for the graph/snapshot under S-03.

**Replacement fixture rule in S69:**

> Each fixture map is type-checked before membership lookup, set construction or string formatting: string node keys, string enumerated values, exact registered subjects and event type. A request/receipt may be delayed by a BLOCKED fixture, not assigned a task score, scientific verdict or fabricated PASS. A disposition takes only an authorized terminal-first or exhausted-attempt control event. If a requested exhaustion conflicts with a source's valid scientific record, reject the fixture even when that record arises by the simulator's default schedule. A pending prerequisite or never-attempted source leaves an exhaustion attempt unfulfilled, not closed; a recorded TECH with the authorized exhaustion event can close it. No fixture value is silently erased or promoted.

W validation before all five loops: iterate only named dicts; for every entry require isinstance(k,str) and isinstance(value,str), with a ValueError naming map and row. Check request/receipt forced states are BLOCKED only. After optimistic schedule, for an explicitly forced OPERATIONAL event reject any associated source valid result (including implicit PASS) and report the conflict; do not suppress pending events. Preserve terminal-first no-score semantics. Production gate still verifies actual number and identity of attempts, spent permits and authorized reason. The simulator need not represent every retry record. Add tests E06/E07/E10/E11/E13, exhausted TECH, pending training, pending receipt, terminal-first before LFM2, and a positive valid scientific disposition.

### F5. Medium: P2-03. Two stale S4 instructions

1. A398 says “Add an arm on mid-network scales if S4 places the call damage there.” This contradicts the repaired causal caution in A359/369 and Dmg9. The test measures controlled substitutions on a co-adapted model, which can matter even when the original damage lies elsewhere.

Replace A398 with:

> Add a mid-network scale-repair arm if S4's controlled block substitutions provide evidence worth testing on that block group; use matched scale/sign and size-matched controls. A substitution measures recovery in its co-adapted context, not unique localization of the original loss.

2. A361 and Dmg section 8 say that without optional GPQA outside Diamond the trial runs on MMLU alone. Dmg30-37 also requires public text, facts, synthetic two-hop, mathematics/code and tool probes. A specification agent could delete all non-MMLU strata under that literal instruction.

Replace both sentences with:

> The all-ten exclusion lock still requires the protected Diamond reference in the steward context. Once that lock passes, GPQA outside Diamond is an optional science multiple-choice stratum; if it is unavailable, only that stratum is marked unavailable, and the MMLU multiple-choice stratum and every other registered S4 panel continue independently.

This is not permission to run D with an incomplete protected reference.

### F6. Medium: N11-02 and S-09. Finish the release-contract text

N11-02: the repaired A232 and S123 preceding sentences now name the exact random opaque ID and prohibit protected counts absent a separately adopted release. The final sentence of S123 still says “The lock exposes only permitted identity and coverage receipts.” W959 and the named N11-02 test are exact: opaque_lock = [opaque_id]. No approved coverage receipt exists. Rather than allow readers to interpret conditional future receipts as present, replace the final sentence:

> The current opaque_lock output is only its opaque random identity. There is no coverage or count receipt under this protocol. A future separately approved typed release is a plan amendment, not a field of this lock.

S-09: S1 9/105 properly disallow aggregates in the current admission release, but 135 promises “opaque IDs and approved aggregate receipts.” S1 uncertain clustering and exclusion ledger lines 67/99 refer only to nearest BFCL item rather than general protected reference. The all-ten directive at S1 15/54 is good; align these last lines.

Replace S1 section 7 screen bullet with:

> The screen runs only in the restricted steward context. The current admission port releases exactly admission_id, manifest_hash and kept_bytes_handle plus the authorized admitted bytes through that handle. No aggregate, exclusion ID, protected matching information or data-dependent recommendation is an additional field. Uncertain evidence is adjudicated only in the scoped restricted role. Any future additional release is a plan amendment.

Replace S1 section 3C clustered-match line and section 4 exclusion ledger description:

> Cluster uncertain candidates by the corresponding restricted reference domain and item or prohibited source identity, retaining all relevant matched fields. Report BFCL subsets for the BFCL-specific diagnostic, and task/split, detector, ancestry and matched field for every other protected reference in the private exclusion ledger. Do not release any of these records through admission.

A separately approved aggregate port is possible, but none has been adopted. The corrected text does not remove authority to amend the plan through the owner and reviewers.

### N12-01. Scientific blocking defect: a constant letter bias cannot change the four-rotation decision

Dmg45 defines an item's answer as the option with highest mean **log** probability over all four cyclic letter assignments. Dmg70-71 proposes fitting per-letter bias, then reports teacher-only items returned and both-right lost; Dmg155 says a three-number bias returning a quarter prioritizes a repair. Unless another estimand is supplied, that threshold is unattainable for the rotated item decision. The earlier correction that temperature after an additive bias does not change argmax is correct but incomplete.

Let z[r,l] be the logit/log-score for letter l in presentation r. Each option j is assigned to letter l(r,j), and each j traverses all four letters exactly once. A fixed bias b[l] and a positive common temperature t give mean log score

```
S_j(b,t) = (1/4) sum_r ((z[r,l(r,j)] + b[l(r,j)])/t - log Z_r(b,t))
         = S_j(0,1)/t + common(b,t).
```

The additive bias contribution is the mean of all four b[l], divided by t, common to every j. The normalization terms likewise do not depend on j. Thus for each pair j,k:

```
S_j(b,t) - S_k(b,t) = (S_j(0,1) - S_k(0,1))/t.
```

No argmax changes (apart from arithmetic/tie artifacts) if all four presentations exist and use the same fixed four score coordinates. This holds for full-vocabulary or letter-only renormalization when the normalization is common within a presentation. It does not automatically hold for a position-dependent bias, different temperatures per presentation, or a nonlinear structured multi-token sequence score; those are different predeclared estimands. E29 simulates 1,000 arbitrary four-by-four arrays and biases: zero changed choices; maximum pairwise numerical discrepancy 7.105427357601002e-15. This does not need a language model or an outside paper.

**Replace Dmg section 3C and its section 6 reading row:**

> Fit a constant per-letter additive bias on K, then bias plus one positive temperature, evaluate on L and exchange. Retain per-presentation normalized log likelihood, per-presentation accuracy, counts of recovered/lost individual presentations, and the predesignated single canonical presentation's item recovery (with its paired confidence interval); keep these separate from rotated item accuracy. Report the four-rotation score as a negative-control invariance test: a constant letter bias and one global positive temperature must not change complete balanced rotated choices except declared numerical ties. Report missing or unsupported presentations as skipped strata, not an unlabelled relaxation. Temperature is calibration-only under the fixed-bias order of operations. No corrected inference result is an eligible strict file or ruler trophy.

> Replace the “quarter or more” row with: If a preregistered single-presentation letter-bias correction recovers at least a quarter of its teacher-only items with a net paired gain, it measures an encoding/letter-choice effect on that presentation, not an effect on the balanced rotated item decision. Test output-role calibration/scale repairs independently; a change in rotated decisions under the fixed correction is a fixture defect or a separately defined non-linear score, not recovery evidence.

Precommit the single orientation and denominator before looking; report all four orientations rather than select the best. This keeps the valuable diagnostic but removes an impossible threshold.


## 4. Catalogue review and entry register

The new tables should stay. Their role is to record the agreed declarations, not to certify that the graph's own declarations are correct merely because it generated their first draft.

### 4A. STARTS (all 32 entries)

The following dispositions cover the table at C1516-1549. Identical replay/family patterns are grouped, with every named row included. The actual prerequisites and line for each appear in starts.tsv. A conditional acceptance below means the static prerequisites correspond to the named plan template; it does not establish instance hashes or independently verify each external asset.

| Initializer(s) | Plan source | Disposition |
|---|---|---|
| INIT.A1.5; INIT.A1.7 | A268-295, A319-328, S66 | Accept parent/RTN choice as a compatible fixed diagnostic start, though these two plan steps do not expressly prescribe RTN. Record why that exact fixture/start is used and its required strict format. Do not represent these as general race candidates. |
| INIT.A3.1 | A395-402 | Accept named verified PrismML import, with its consumer's L_rec and effective parent; the certificate itself must use exact admitted file/roles. |
| INIT.A3.2 | A3.2 | Accept selected REC_CKPT1.prism version. |
| INIT.A3.4; INIT.A3.4b | A430-436 | Accept projected admitted artifact then selected Boole checkpoint, distinct lineage. |
| INIT.A4.1Lr | A445-455 | Change F3: both registered floor contexts, exact one per initializer. |
| INIT.A4.3 | A478-496 | Change F3: exact verified proxy model, not just F1p. |
| INIT.A4.4pilot | A519 | Change F1b: fixed KL pilot, no arbitrary objective. Start selection is a legal start, not a V-dependent choice. |
| INIT.A4.startP6 | A549 | Accept effective parent and exact parity prerequisite for a registered training-based start; actual training profile and design locked at its consuming job. |
| INIT.A5.check350 | A618, I71 | Change F3: exact separate engineering parent pin. |
| INIT.a47 | A610 | Accept separate post-receipt chain and selected start concept; F2 route check and F1c version-binding corrections apply. |
| INIT.conf | A574, S66 | Accept RECIPE_SEL and D6 as prerequisites. Reject the consumer substitution's survival under F1a, not this row's two prerequisite names. |
| INIT.early; INIT.late | A425-428 | Accept different initial and late checkpoint origins. First generation doesn't itself require static teacher cache; next update uses pinned teacher. |
| INIT.lfm2; INIT.lfm3 | A5, S66 | Accept each family's pin plus F2, with exact adapter identity in gate. |
| INIT.race.a46 | A599 | Accept selected start and design; X4 evidence is also an actual consumer requirement. |
| INIT.race.arm0; INIT.race.armRaw | A549/562 | Accept legal start and race design for each. Different instance identity required, F1a, and no assumption that a shared CKPT.race resolves to the right arm. |
| INIT.race.armN | A549/562 | Accept stage certificate and actual selected earlier checkpoint, not the previous start; exact stage binding in F1c. |
| INIT.race.einit | A599 | Accept treatment from START_CAND with X4/design. Exact registered treatment and matching controls, not a substituted START_SEL, verified by gate. |
| INIT.repfresh.T4; INIT.repfresh.T8; INIT.repreplay.T4; INIT.repreplay.T8 | A636, S66 | Accept own awarded REPL_TARGET plus Qwen parent. Correct per-award recipe rather than global cross-version equality (F1c). |
| INIT.repfresh.T5a; INIT.repreplay.T5a | A636, S66 | Accept own LFM2 award and LFM2 pin. |
| INIT.repfresh.T5b; INIT.repreplay.T5b | A636, S66 | Accept own LFM3 award and LFM3 pin. |

### 4B. OUTPUT_CLASSES (193)

All 193 row values and catalogue line numbers are supplied in output_classes.tsv. I reviewed all class/subtype names against the leading classes in I28-49. Semantic grouping:

- Model weight, tied import and strict-file classes: use the immutable model manifest and format-verification status; corrections F3 for released_binary_* as described.
- Parent archive/path versus per-item score: class distinction accords with I45-46; exact archived generations remain restricted, not ordinary D.
- Recovery, arm, student-checkpoint, selected recipe and stage certificates: the I43-44 classes are appropriate for those different objects; INIT certificates can be manifests pointing to a checkpoint, not training state already produced. The completed stage and starting artifact must refer to actual matching version identities.
- Admitted raw text, prompt batches, independent verified answers, teacher probability cache and on-policy descendant records: I33-35 permits the listed separate subtypes under common leading classes. Although the leading label “Teacher response cache” sounds teacher-only, I35 explicitly includes oracle-verified targets and on-policy rollout. This is not a missing class. Keep the subtypes distinct at validation and grant no teacher privilege to verified-only.
- H registration and result/reference paths: I40 permits claim-specific registration; the two alternative registrations stay different kinds.
- D, calibration, proxy/engineering corpus and selection/audit panel: I38-39 cover these as separate purpose/scope manifests, not a common text pool.
- Dictionary, hypothesis, role-test, atlas, wiring and parity: I41-42 cover these categories. A role hypothesis is not automatically a validated causal role.
- Award/replay package and replica outputs: F3 corrects I47's input-only class being used for actual packed and scored outputs.

The mechanical class coverage is complete and canonical equality passes. Subtype classification outside the concrete findings above is not an independently proven complete schema; actual required fields, known subtype vocabulary and concrete manifest contents remain to be audited. Do not mark INV confirmed on the strength of the rendered TSV or crosswalk.

### 4C. TASK_ASSETS (216)

The complete register records every exact row, its line, source category and review limitation. I checked the 216 row values and roles, common training-state and retention rules, and actual subject semantics for the changed training, initialization, generation, screen, parity and replica paths. F3 identifies explicit wrong or missing model subjects. Those subject requirements are outside the typed input ports, as required by I24; do not mistake a data-bearing port for a model manifest.

Common pattern checks:

- Every training role's temporary state must be declared and directly bound to its own INIT (F1a improves the incomplete current test); static/scoring-only rows must not claim optimizer state.
- ONGEN.* points to its own current CKPT.* context; ONDESC.* points to its screen input and model. For shared race template, actual per-arm identity still needs S66's production-gate check. The gate must reject a batch from another arm, seed or stage, even within CKPT.race.
- Exact effective parent, released file, child map/structure and restricted archive manifests must resolve to the actual model subjects, not substitute the family's parent. In particular C1839-1849 are compound subject references: map/trace manifest content, not only its existence, binds paired weights and exact path output identities.
- Replication's separate contexts and restricted replica evidence rows are correct in principle, with the exact award identity preserved and the output class correction above. Evaluator evidence is restricted even when an isolated replicator has produced its own artifact.
- H_CONFIRM, H_SCREEN, T6 comparator scoring are restricted and use their exact cohort/admitted sources. They cannot borrow another claim's R evidence.
- Auxiliary label models need to be explicit outside-port subjects when labelModel is invoked (F3). Screen embedding subjects are recorded for SCREEN and ONDESC, but B2.screen's actual candidate batch is missing.
- No task outside the approved role may freely resolve a parent/child manifest to another file; a matching suffix is not identity.

The row register is **not** a substitute for a fully independent, human line-by-line verification of each expanded subject against every research and plan passage. It explicitly marks the remaining semantic certification limit. There is no defensible “all other rows proven correct” claim here.

### 4D. Changed signatures, interfaces and releases

I compared each entry of eb08246 to the supplied archive's predecessor 2f69277 (local previously supplied archive). Signature old-field projection: kind, role, operations, campaign, floor. Interface old-field projection: kind, producers, reader names. New signature fields family, lineage and output kinds, and every new reader's edge kind, were separately enumerated. See signatures.tsv, interfaces.tsv, releases.tsv: each gives exact current and previous row values and source group. Counts:

| Table | Old | Current | Added | Removed |
|---|---:|---:|---:|---:|
| Signatures | 609 | 654 | 46 | 1 |
| Interfaces | 153 | 176 | 23 | 0 |
| Releases | 83 | 99 | 16 | 0 |

The old-field signature changes are exactly A2.3, A2.3.boole, A4.1Lf (intervention/floor) and HONLY_CLAIM.qwen/lfm2/lfm3 (predicate). Accept those changes. INIT.race removed in favor of exact per-arm certificates (F1 qualifies the incomplete equality). Added H registrations and verified ports per family and context correspond to S65/66 and H rule 11. Added a47 chain corresponds to A610.

Interface producer/reader membership changes on existing rows are ADMIT_PROMPTS, ARM_CKPT, CKPT.race, REC_CKPT1.boole, REC_CKPT1.prism, REC_CKPT2.prism, STAGE_CERT, START_CAND, START_SEL, TDATA.race.raw, TDATA.race.teacher and TDATA.race.onpol. Their intended changes (per-arm/stage initializers and removing the further campaign from the race context) are supported by A549/562/599/610. Direct initializer use still admits the two demonstrated substitutions. The new a47 and verified ports are not equivalent to the old training family. A1.5's loss verification now lies on Qwen teacher-dependent component paths; correct conceptually, but the fixed reference pilot's false objective authorization and recipe selection binding remain.

F2's receipt/start data changes and RECEIPT.a45 reaching INIT.a47 implement A610; the typed release's fields are unchanged (request_id, slot). The new verified admission releases carry the existing admitted-data projection, not protected excluded IDs or oracle benchmark content; their actual answer-source ancestry must still pass the production gate. The EXCLUSION.pub reader changes remain opaque only. No new release privilege is proposed.

The exact both-way declaration comparison passes, including every entry's family/lineage/output/readers. That is a test of correspondence. It is not certification of every new semantic field against the research and every unchanged plan line; no closure is granted on that basis.

## 5. Four choices in consensus-12 section 4

1. **Outside-port record common header:** accept in principle. Repeating runtime/tokenizer/device/principal fields on 216 rows would be needless duplication if each invocation actually binds them and common constraints are versioned. But the exact model subject itself cannot be substituted with a fixture, unrelated ancestor or bare lock; F3 supplies concrete cases. The class's fields apply even to the auxiliary model, not only the primary. Choice accepted with that correction.
2. **Finite objective registry:** accept exclusion of unsourced raw-plus-KL. A524/536 reports KL and verified CE; the raw-only arm is separately named. A registry of data-access profiles does not itself freeze the full mathematical training recipe. F1 fixes wrong per-template permission, staged prerequisite and version identity, not the scientific choice of objectives.
3. **H:** accept nodes with exclusive branch choice at the abstract level. E14 and the named previous tests reproduce. The actual H registration and no-R certificate, exact claim/cohort, reference and independence remain enforced in the gate. Do not require a second production gate inside the checker.
4. **Y04 reports a failed scenario instead of crashing:** accept. The replay exited nonzero and emitted a summary (252 total, 250 passed on the mutant); it did not complete every later scenario after the refused fixture. This is sufficient to reject the mutant, not evidence that all unchanged scenario outcomes were computed. The baseline is 300/300 with no exception.

Consensus-12 section 5's own errors are consistent with the preceding 2f69277 record and the new declarations. In addition, the fixed KL pilot scenario now contains an invalid raw substitution; the attempted direct initializer equality only proves ancestry; the objective route check overlooks producer alternatives. These are substantive omissions in its repair, not disagreements with its scientific choices.

## 6. Reproduction and coverage of checks

The replay README and four scripts were read before the substantive checker review and each executed against eb08246. All supplied replay assertions pass their intended rejection tests. The two graphs mutated by E01/E02 and two initializer swaps E30/E31 are new and are not in their submitted list.

| Execution | Result | Evidence file |
|---|---|---|
| Unmodified checker and cmp | exit 0, 300/300, byte-identical | support/baseline.txt, baseline_status.txt |
| first_reviewer_fresh_attacks_v7.py | 0 misses (including iterations under all seven profiles) | support/replay/fresh_v7.txt |
| whole_suite_mutants_v7.py | 10/10 corrupted copies rejected; Y04 stopped with failed scenario and summary; each exit 1 | support/replay/whole_suite_mutants_v7.txt |
| fsm_v6_p7.py | 7/7 rejected, M14 122/300, each exit 1 | support/replay/fsm_v6_p7.txt and seven logs |
| ffs_v6_p7.py | 4/4 rejected, each exit 1 | support/replay/ffs_v6_p7.txt and four logs |
| Fresh abstract, schema and arithmetic tests E01-E36 | see full per-test output | support/fresh_eb.py, fresh_eb.txt |
| Full mutant E01 | exit 0, **300/300** | support/full_mutants/E01.txt |
| Full mutant E02 | exit 0, **300/300** | support/full_mutants/E02.txt |
| Full mutant E30 | exit 0, **300/300** | support/full_mutants/E30.txt |
| Full mutant E31 | exit 0, **300/300** | support/full_mutants/E31.txt |
| Class / changed row enumeration | every catalogue row enumerated with actual value and source group; baseline equality separately tested | support/catalogue_rows.py, catalogue_rows/*.tsv |
| Proposed exact-direct-initializer relation | Baseline clean; both swaps, extra and missing initializers rejected | support/check_local_fix.py, check_local_fix.txt |
| Balanced-rotation calculation E29 | 1,000 synthetic items; 0 changed argmax; max error 7.1054e-15 | support/fresh_eb.txt |

Fresh tests intentionally include reassuring controls, not just failures. E36, with several actual map role/site stages forced FAIL, still reaches plain KL confirmation and LFM2 scoring on the original graph. The shipped scenario description “with every map site failed” in W3262-3265 actually forces only B8.all FAIL; correct its label to “with the B8.all conclusion failed”, or add explicit stage/site failure fixtures like E36. This is part of N11-01's test repair; there is no need to count it again.

Each full-suite mutant was written into a fresh temporary copy with the original catalogue/crosswalk/inventory; graph-only cases regenerate all snapshot tables via derive. The source archive is not edited. No mutated catalogue case is counted as a graph-only 300/300 survivor. E10/11/13 report exceptions as exceptions, not successful named rejection. E19/E35 are direct tests of the catalogue validator on an amended row; the existing crosswalk would also have to be updated to match the approved amendment. They show why known-class membership does not establish semantic correspondence.

## 7. Bound the remaining work without allowing holes

The approved separation between planning declarations and execution enforcement remains right. The new failures are not reasons to design another general authorization engine. They are concrete holes in the declarations or claims about the synthetic checker, and one numerical measurement design error. Patch the symptoms as well as the shared causes.

For the next integration, keep these small regression families:

1. exact mandatory predecessor equality for every trainer's declared initializer, and explicit legal model subjects and selected floor(s);
2. per-template objective permission and per-version selection identity, with an actually executable verified-only route consistent with the fixed KL pilot;
3. per-plain-route producer coverage, plus complete-design evidence, with map-guided choices preserved independently;
4. type-first fixture validation and terminal control conflict rejection; keep the retry manifest enforcement in the production gate;
5. source-text parity of release fields, matrix intervention interpretations and diagnostic panel scope; S4 balanced-rotation invariance as a numerical fixture.

Every old and newly identified defect remains blocking independent of severity. These fixes are bounded, directly testable and do not alter the target format, ruler, map closure requirements, or trophy definitions. They should close the identified families rather than introduce a third snapshot/catalogue. Do not transplant the replacement prose verbatim without checking its exact edge and instance consequences in the full plan; this includes my own code patch.

### 7A. Prompt and blind spots

Asking for every entry and all changed signatures/interfaces is the right framing, but the expansion of signature fields across 654 nodes makes it especially important to distinguish structural equality from independent semantic validation. A first draft generated from the graph is acceptable as a convenience only if its content is checked back to the actual plan and rulings. A byte-identical crosswalk proves that it renders that draft, not that its subject references or scientific estimands are correct. Avoid substituting another machine-derived table for the independent source review.

The simulator is deliberately a status-level model, not proof of artifact integrity, permitted operations inside an executable, timing noninterference or a correct training implementation. Exact per-instance and per-version artifact identity is a production-gate obligation already present in the plans. My proposed synthetic additions test declared relations and fixture consistency only. They do not require reading actual model weights, actual H/R records or scoring anything.

Unknown: whether the generation, archival and actual runtime identities will satisfy the gate; whether the teacher cache can be generated/admitted; whether the map damage causes are predictive; whether the actual strict model succeeds. None is tested in planning. No probabilities updated from code-only checks.

## 8. Full-read statement, source provenance and delivery

- Read first in full from the local supplied archive: docs/research/consensus-12.md, docs/plans/closure-ledger.md, docs/specs/s4-damage-map.md, the README and all four Python scripts in docs/research/consensus-12-replay/.
- Read the S1 spec and inspected all sections of the new catalogue tables STARTS, OUTPUT_CLASSES, TASK_ASSETS. Each row was enumerated with its exact values. Reviewed their source groups, changes and specific findings as above. I did not independently certify every semantic correspondence for every task.
- Read in part: shared-rules.md, conversion-track.md, map-track.md, inventory.md (section 1A full and relevant external model rows), workflow.py (declarations, objective/initializer/route checks, schema, catalogue checks, simulator and scenarios/related rules), catalogue.py (three new complete tables, expanded/changed rows and interfaces), crosswalk.md (canonical test rather than full human reread), and relevant source clauses in trials.md. Every named finding cites the actual source line inspected, as opposed to the prior review's description of it.
- Prior 2f69277 catalogue used solely for the machine comparison of changed fields; the prior research record is not substituted for eb08246.
- No external URL required to retrieve the source: archive available locally. No credentials, no model inference, no training. Full-commit reading and independent semantic coverage of every unchanged line, every outside research source, and all expanded signature/interface semantics have **not** been completed. Entire-repository closure is therefore independently blocked by coverage in addition to the reproduced defects. This is an audit with established defects, not a declaration that the rest of the ship has no holes.

**Final ruling: defects found on eb08246. Planning remains open.** The closure ledger now has eight known outstanding defect groups subject to the stated coverage limits.


## Erratum (consensus 20): section 4A omits two initializers

Section 4A is headed "STARTS (all 32 entries)" and says every named row is included, but its table names 30 initializers. INIT.recconf.boole and INIT.recconf.prism get no disposition, although `integration-review-eb08246-second-reviewer-support/catalogue_rows/starts.tsv` lists all 32 and gives both the generic note. The register therefore records a review that section 4A does not give for these two rows. The current reviewed operand register derives them anew.
