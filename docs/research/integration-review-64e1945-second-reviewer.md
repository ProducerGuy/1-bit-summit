# 64e1945: Complete independent adversarial review, consensus 16 (fresh full-archive reread)

Commit: `64e1945036266a437ff4b3d3b9ad72ce60928f68`

Archive SHA-256: `a6fcd7eec53da59cb52e6e908b98a54853b2db875f6f67094bab4ee4829ed2e3`. ZIP CRC check passes. Source throughout this review is this specific archive, not main. No language model was loaded for inference, trained or evaluated. No internet request or credentials. All execution is static or on synthetic values.

## 1. Owner's decision summary

**Converging, but planning remains open.** Ten entries awaited confirmation. Six are resolved and four remain. One independent verifier regression and three newly discovered defect groups bring the total outstanding to eight. The first reviewer's extensive work made real progress: the cut and terminal-evidence rules have meaningful exhaustive small matrices, the first-qualification value survives delayed pins, and several mathematical issues were fixed. But recipe identity, exact operands, protected evidence and legal scale instructions are not yet sound. The fresh review found additional discrepancies in the older operative documents and mathematical claims.

| Closure ledger | Result |
|---|---:|
| Previous defects resolved | 6 |
| Previous defects remaining | 4 |
| Additional independent regressions | 1 |
| Newly discovered defects | 3 |
| **Total outstanding** | **8** |
| Full-commit reading compliance | **Complete: 682/682 files** |

The six confirmed prior defects are N15-01, N15-03, N15-04, N15-05, N15-06 (its original geometry obligation) and N15-08. P1-08, INV, N15-02 and N15-07 remain. New independent regression N16-R01 is the defective cage-projection verifier; new groups N16-01 to N16-03 concern stale operative instructions, unsupported causal identification and analytical scope. Every individual symptom is blocking until resolved; related witnesses under an existing requirement are not counted as independent groups. See section 8 for the new evidence and replacements.

This report supersedes the earlier incremental review of the same commit. My earlier seven-resolved/three-outstanding result was incomplete and understated the outstanding defects. A fresh team read now covers all 682 files, 118,064 lines and 11,891,503 bytes from the exact archive, including unchanged historical material and generated declarations. Seven reviewers took nonoverlapping file assignments. See full_read/coverage_verification.log, the per-reviewer assignments, inspected-range ledgers and notes. The verifier confirms exact archive bytes and complete nonoverlapping declared line coverage. Repeated generated entries were inspected in lossless compact views with reconstruction checks. No coverage count is inferred merely from an unchanged hash. These are full repository reads, not a new full reread of every external source cited by the repository.

## 2. Disposition of each ledger entry

All source references are relative to the verified archive. Read consensus-16.md and closure-ledger.md first. Ledger entries are at docs/plans/closure-ledger.md:26,36,60-67.

| ID | Ruling | Source and independent check |
|---|---|---|
| P1-08 | RETURN | workflow.py:1280-85, 2803-04, 2835-54, 2860-69, 3104-10, 3295-3321, 4691-4702. `fresh_interactions.py` exposes wrong issued F2 handle, previously issued legal history rejected, changed semantic policy accepted; M6 malformed key gives generic exception instead of named row. |
| INV | RETURN | inventory.md:51-53; catalogue.py:1779,1781,1803,1843; workflow.py:1051-62, 2515-58. `fresh_interactions.py`, `extra_operand_cases.py`, whole-suite M1/M2/M3. Parent-only selector, score of wrong object, omission of parent paths, same-family wrong-lineage score and admission mislabel. |
| N15-01 | CONFIRM | conversion-track.md:140,563; map-track.md:202. `ordering_witness.py` replays both cases: A4.2 and both forward ladders blocked, or F1s failed, yet A4.4pilot and both initial arms pass; RACE_COMPLETE and final selection correctly wait. No page-order veto remains in the corrected passages. |
| N15-02 | RETURN | PLAN.md:944 and ruler-spec.md:107,118,124 contain the corrected predicates, but shared-rules.md:134 and conversion-track.md:233 still permit conflicting public releases. Fresh full_read_witnesses.py checks both contradictions. Section 8C. |
| N15-03 | CONFIRM | docs/specs/s3-grouping-ceiling.md:1,9,23-25,47-50,65-76,79-92,107-109 and conversion A2.2, trials S3. `grouping_counterexample.py`: energy 1280; SSE stored 128, sorted zero, best possible fixed-order column-factor fit at least 128 (two groups, each residual eigenvalue 64). Neither finite search nor weight error is a functional ceiling. Null now independent adaptive search, not presumed zero; reading rules prioritize further testing rather than close I1. |
| N15-04 | CONFIRM | PLAN.md:158, scripts/cage_zero_check.py; pressure_range logs (historical outputs inspected, not newly rerun). New inverse returns zero for L1 <= 1, verified six named cases, 2000/2000 random round trips, grouped/per-group agreement 0, first weight 0 vs historical -2.34375. The historical obsolete toy is explicitly marked; all three recorded pressure reruns stay outside the zero region (minimum L1 about 1.07). Keep original measured outcomes, never use that old map in a new executable recipe. |
| N15-05 | CONFIRM | PLAN.md:1179; errata in batch-14-comparison.md, batch-14-findings.md and batch-15-findings.md. The other configuration's between-packing spread is no longer treated as S191's measurement noise or a ceiling on the project's choices. Source here is the project's own transcribed records, not a fresh external S191 read. |
| N15-06 | CONFIRM | PLAN.md:918, scripts/cage_projection_check.py. Partial support (1,0) with cap 1 and r²=2 gives (1,1), not impossible closure; zero vector, signed and full-support fixtures, radius feasibility and FP16-at-closure verified. Fine grid agrees with the analytical optimum on the tested cases. Original missing branch fixed; a separate new verifier defect N16-R01 remains (section 8D). |
| N15-07 | RETURN | ideas.md:21, I13; scripts/flip_price_check.py; batch-9-comparison.md erratum. New primary reduction correctly uses positive-part r and the PSD-null tie. But a later sentence of the same row still says the unconstrained activation-weighted mean is the refitted scale. `flip_edge.py` and the first reviewer's own padded 128 case give a strict contradiction. See 3F. |
| N15-08 | CONFIRM | PLAN.md:159, batch-10-figures-comparison.md erratum and scripts/kurtosis_replicate_check.py. Replicate heterogeneous pattern of 50 up to 50,000 entries: maximum discrepancy remains 23.7336 vs 23.7486 at 50, ratio 0.999; limit 23.7335, not 1/p. Two-valued pattern ratio 0.459 vs predicted 0.001. Finite differences verify actual derivative; no claim about all real layers. |

## 3. Defects and replacements, in severity order

### 3A. P1-08, important: F2 can point at a record that was never issued

Source: conversion section 2B (FIRST_QUAL / F2), A5 line 633; shared-rules.md:66 (recipe identity); workflow.py:3104-10 and 3304-11. Existing first-qualification value is now preserved correctly, but value equality is not certificate identity.

Witness `fresh_interactions.py`: v1 qualifies KL, LFM2 pin blocked, F2 absent. v2 selects prior A4.7 RAW as its new confirmation; both target pins hold, so v2 issues F2 from v1's first qualification (KL). Both transfer recipes use KL. However both bindings are (`F2`, `v1`), and the v1 history actually has F2=None. v3 correctly points to v2. The inconsistent handle is not a hypothetical concern: the in-suite L1 assertion at line 4699 explicitly requires the wrong v1 handle. This is an oracle error, not merely missing coverage.

Replacement for key resolution: keep the issued FIRST_QUAL source and F2 issuance separate. For an existing F2, return its own issuance version. For a newly issued F2, return the current version, never the FIRST_QUAL version. Only use FIRST_QUAL's recipe to construct the new F2; its version is stored solely as F2_source. If the key is requested by a consumer, require an actual passed F2 record; when computing that record, use a separate helper rather than resolving an as-yet nonexistent F2 through its own consumer key.

Concrete implementation shape, using existing state:

```python
if key == "F2":
    if f2_issued is not None:
        return f2_issued[1], "v%d" % (f2_issued[0] + 1)
    if st.get("F2") != "PASS":
        return None
    source_recipe = fq_issued[1] if fq_issued is not None else variants.get("A4.5train")
    return (source_recipe, "current") if source_recipe else None
```

This is proposed code, not patched or run. If your implementation resolves against F2 before entering PASS, separate the actual emission routine and the consumer lookup rather than weakening the requirement. At end-of-version normalize "current" to its issued version when persisting a handle, or document exactly how it resolves. Test L1, delayed individual pins, and three or more versions. For **every** binding resolve the record by its name and issuance version, require that the record actually exists, and require that its recipe equals the run's recipe. Keep F2_source=v1 when issuance=v2. A test that compares only recipe tuples cannot detect this bug.

### 3B. P1-08, important: a policy change can keep the same history identity

Source: workflow.py:1293 (TERMINAL_REASONS),1335 (CONDITIONAL),2803-04 (status domains),2835-54 (identity),2895 onward (simulator inputs). Consensus-16 section 3 claims an identity covering every semantic policy table, but the enumerated list at 2850-53 omits policy consumed by schedule execution.

Witness `fresh_interactions.py`: issue v1; append unapproved_control to TERMINAL_REASONS. The policy hash stays equal; a later version accepts v1 and closes DISP.a45 with the added reason. Restoring it, add D1 to CONDITIONAL; same identity, yet NOT_APPLICABLE becomes legal on D1. Both accepted the earlier schedule. The required identity was unchanged although the accepted event language changed. This is not a claim that an actual production gate can be bypassed; it falsifies the checker contract.

Replacement: put every mutable semantic table the simulator reads in a single closed, immutable policy value; build its identity from a typed canonical representation plus graph, catalogue, contract and the simulator semantic version or trusted code digest. At minimum repair the missing TERMINAL_REASONS, CONDITIONAL, decision and forced status domains, valid-status and edge semantics. Verify registered policy before issuance as well as continuation. No ambient mutable table may affect simulation while outside that identity. Avoid serializing semantically distinct values to the same JSON representation. Test each live policy table individually by mutation between versions and with interacting event eligibility. Handle edits to permitted vocabulary as a separate reviewed schema amendment, not a convenient way to resume an old history.

### 3C. P1-08, important: an issued lawful prior is rejected by its own validator

Source: workflow.py:2804, 2860-69, 3295-3321. _issued_shape validates all graph statuses using a single vocabulary which omits legitimate decision statuses.

Witness `fresh_interactions.py`: simulate(decisions={"D8":"NOT_APPLICABLE"}) issues a legal Schedule. _issued_shape reports its statuses are not issued status words; passing exactly that unaltered object as prior raises ValueError. D12=BLOCKED and D1=BLOCKED also reproduce. A pending ruling cannot become a new version after it is resolved, despite legitimate issuance and no alteration. This directly contradicts the plan's earlier-schedule contract.

Replacement: base the admissible status vocabulary on the declared node kind and event registration. A decision uses DECISION_VALUES, with NOT_APPLICABLE limited to registered conditionals. Task, input, receipt and disposition each use their own actually emitted status language; do not allow a decision-only status on a model execution node. Inherited values must satisfy the rules for their specific certificate type. Validate every freshly constructed Schedule, including history schema, before registering and returning it; a simulation which legally emits a status must be usable as an unaltered prior. Do not simply ignore the validator's error at issuance. Test all legal decision states with a new later version, changed pins, and both qualified and unqualified outcomes. Reject an altered schedule with the same allowed value via the existing issued-value comparison. Test for the correct identity, not only the presence of PASS.

### 3D. INV, important: reference teacher is required, actual compared candidate is not

Sources: inventory.md:51-53 demands actual candidates beside parent, every counterpart, exact family and lineage, and no arbitrary ancestor. Conversion A3 and A4.7:602-612, map B10:396-412. Catalogue rows (1779,1781,1803,1843) are individually correct. The rule which ought to enforce them is not.

Whole-suite mutations M1 to M3 (`fresh_whole_suite.py`, isolated source copies, regenerate the derived snapshot and crosswalk as needed; no semantic catalogue minimum table altered):

| Mutation | Expected | Actual |
|---|---|---|
| A4.7sel names only A1.1 | Reject: actual later candidate A4.7 is missing | PASS, 557/557 |
| A3.score.boole names only A1.1 | Reject: recovery confirmation file is missing | PASS, 557/557 |
| B10model.lfm2 names PARENT_ATLAS.lfm2 and X5.lfm2, omits PARENT_PATHS.lfm2 | Reject: same-family parent path comparison omitted | PASS, 557/557 |

The direct checker also accepts A3.sel.boole with the teacher only; A4.7sel using RTN as the candidate; A3.score.boole with A1.2import.prism or A4.1cov. Those are same-family but wrong-lineage or wrong-purpose objects, not valid substitutes. See `extra_operand_cases.log`. workflow.py:2515-24 scope checks family only, :2532-38 checks only reference teacher presence, :2554 onward checks a limited list of subject minima. A known ancestor plus the right family is still not the operation's actual operand. Crosswalk byte equality cannot save this: it faithfully renders the bad declaration.

Replacement:

> Each operation's independent operand contract names both reference and task-specific subject identities (or an explicitly version-resolved typed composite). No subject role may be supplied by the reference alone unless the operation is exclusively on the reference. Every selector binds the registered candidate/checkpoint set for that selector and the correct selection-panel instance; every scoring task binds the precise admitted file or registered confirmation cohort, not simply a same-family artifact. Every path comparison binds the same-family parent atlas, the corresponding parent path records and the exact child archive with approved item/sample scope. Lineage and purpose are checked for direct and nested model operands; cross-lineage comparison is allowed only in explicitly declared, reviewed positions. Both missing required operands and unregistered replacements fail. Ports that name actual selected sets resolve members rather than requiring impossible alternatives.

Start by adding independently reviewed minima for all ten selectors (use their actual candidate subject declarations, not just reference teacher), all cohort scorers and each B10model variant, then review **every** model operation's own subject contract including those with no teacher or KL. Preserve exact existing catalogue rows; do not infer the oracle from the tested row. A concrete minimum for A4.7sel is A1.1 + A4.7, for A3.sel.boole A1.1 + REC_CAND.boole, for A3.score.boole A3.confirm.boole, for B10model.lfm2 PARENT_ATLAS.lfm2 + PARENT_PATHS.lfm2 + X5.lfm2. Mirror by family/lineage only where the plan actually does so. The gate still binds runtime file hashes; the planner now rejects incorrect required declarations. No demand to turn the planning checker into a production authorization engine.

Regression suite should independently remove each required counterpart while leaving every other valid one (a reference is a particularly strong witness); replace by a valid same-class wrong-lineage ancestor; replace by the right family's wrong stage artifact; remove a required archive. Resimulate after regenerating derived artifacts. Apply the same tests to all analogous rows; merely fixing the four sample rows is insufficient.

### 3E. INV, and P1-08 schema subfinding: role admission and malformed policy row

(i) Source crosswalk.md:313,401; workflow.py:1060-61; inventory 1A; S1 screen boundary and map B2. Both B2.screen and SCREEN label their input "candidate source batch (admitted data)". The candidate source data is being screened for admission, not already admitted as T/D/V. This is an incorrect declared role even if no actual data leak occurs. The role needed here is "candidate data" (quarantined screening input). The fixture role can remain admitted data. Add the closed role and explicitly scope it to the authorized screen/steward operation, with no permission to use it as admitted training/selection data. Test both the required candidate role and rejection of a training stage carrying it. Use the candidate role for other pre-admission panel inputs where applicable; retain subject/file roles for the model/derived artifact against which a test runs. See extra_operand_cases.py.

(ii) Source workflow.py:1280-85. Whole-suite M6 sets KEY_DOMAIN["A6.replay.T4"]=None. CLI exits 1 and writes no output; this part works. It reports generic "EXCEPTION TypeError: 'NoneType' object is not subscriptable", not the malformed row. The new key-domain schema indexes into an unvalidated row, against the same rule the last round repaired. Classify under P1-08 3E (not a duplicate independent group). Replace key_domain_schema with type-first validation: require mapping; every key a known string consumer; every row exactly a two-string tuple; first registered key, second registered direct handle; exact equality of key domains; then compare values and edges. On invalid row raise/report a named Static failure including KEY_DOMAIN and the consumer, before deriving/rendering/output. Test None, empty tuple, one element, integer, mixed-type key, unknown consumer, unregistered handle. The broad exception wrapper is a last-resort diagnostic, not proof of the schema contract.

### 3F. N15-07, mathematical inconsistency still present

Source ideas.md:21 (I13), final Batch 13 statement: "The scale can be re-fitted as an activation-weighted mean, (b^T H w)/(b^T H b), at no stored cost". Earlier in the same line the legal flip criterion is corrected using max(0,r). The remaining statement is unqualified and still directs an agent to an illegal negative scale when used as the refit itself. This is exactly the defect under review, not a new objection about a different algorithm.

For fixed signs b, positive semidefinite H, d=b^T H b, r=b^T H w:

E(a) = 0.5(w^T H w - 2 a r + a² d).

If d>0, a*=max(0,r/d) for the nonnegative continuous problem. The exact codec minimizer is the finite legal FP16 grid point nearest a*, with the frozen tie rule. If the continuous optimum exceeds the legal grid, explicitly optimize over the bounded grid, checking its endpoint; the codec must refuse invalid requested scales, never silently clamp them. If d=0, Hb=0 therefore r=0, all legal scales give the same error. Inverting all signs to make r positive changes the sign budget and is not free.

`flip_edge.py`: H=I128, w=(1,2,0,...), b=(+1,-1,+1,...). r=-1,d=128. Old instruction returns -0.0078125 and E=2.49609375; legal a=0 gives E=2.5. The difference is small in the padded case but the stored weight is invalid under the strict rule. The first reviewer's current verifier confirms 25,600 flips, 1,659 sign-crossings, max legal error 3.69e-18, unconstrained formula error 1.11e-3.

Exact replacement for the trailing sentence:

> Under fixed signs b and a positive semidefinite H, re-fit the strict nonnegative continuous scale as max(0,(b^T H w)/(b^T H b)) when the denominator is positive, then choose the least-loss finite nonnegative FP16 scale with the frozen tie rule; a zero denominator leaves the error independent of scale. The bare ratio is only the unconstrained relaxation. The fit adds no stored bits and does not waive any sign changes in the movement budget (docs/research/batch-13-comparison.md; scripts/flip_price_check.py).

The preceding corrected formula and historical measured facts stay. Add a test at both legal grid endpoints and a truly null direction before using this as executable production arithmetic. The synthetic verifier is not itself a quantizer implementation.

## 4. Entry-by-entry semantic table review

### 4A. KEY_DOMAIN (workflow.py:1270-76)

All ten static entries are right against conversion A5/A6 and shared recipe rules. All have the direct matching PASS edge, independently printed by operand_crosscheck.py. They are not sufficient for dynamic record identity (3A).

| Consumer | Reviewed key / handle | Static ruling |
|---|---|---|
| A5.lfm2.conv | F2 / F2 | correct |
| A5.lfm3.conv | F2 / F2 | correct |
| A6.replay.T4 | T4 / REPL_TARGET.T4 | correct |
| A6.fresh.T4 | T4 / REPL_TARGET.T4 | correct |
| A6.replay.T8 | T8 / REPL_TARGET.T8 | correct |
| A6.fresh.T8 | T8 / REPL_TARGET.T8 | correct |
| A6.replay.T5a | A5.lfm2.conv / REPL_TARGET.T5a | correct |
| A6.fresh.T5a | A5.lfm2.conv / REPL_TARGET.T5a | correct |
| A6.replay.T5b | A5.lfm3.conv / REPL_TARGET.T5b | correct |
| A6.fresh.T5b | A5.lfm3.conv / REPL_TARGET.T5b | correct |

### 4B. SPECIAL_CLOSURES (1289) and DIRECT_OPERANDS (1008)

- A4.4cut: members A4.4arm0 and A4.4armRaw; absent input ARM_CKPT. Correct against A4.4. Both are the registered first-stage arms; later armN is not a first-stage checkpoint source. On normal route the checkpoint must exist; on the absent-input closure both first-stage routes must be terminal without checkpoints and all ordinary cut prerequisites satisfied. The cut matrix 450, template matrix 608 and history matrix 576 all reproduced with zero mismatches. No new concrete closure-rule failure found in those interactions. The evidence rule itself is now much stronger than the preceding version; do not replace it with simple quiescence detection.
- A4.2: A1.1, RTN, A4.1cov. Correct against conversion A4.2. All three are direct PASS dependencies, not reached only through each other or T2 scores. The independently printed pairs confirm. B3 floor and earlier project rules governing authorized D are unchanged. No objection.

### 4C. OPERAND_ROLES (1021-40)

The 22 explicit overrides reviewed by their operation, grouped below. Every named row was checked against its source and rendered role; the transcript lists all 218 model-asset rows, all 62 reference uses, and exact regeneration of crosswalk. These are actual plan roles, not claims that the checker proves every required subject.

| Row | Override(s) | Source and ruling |
|---|---|---|
| A1.4 | PILOT_PAIR comparison file | A1.4 pilot: correct |
| A2.3 | A1.2import.prism comparison file; RTN atlas or floor | A2.3 and S4 strict floor: correct |
| A2.3.boole | A1.2import.boole comparison file; RTN atlas or floor | Boole analogue: correct |
| A2.3pre | A1.2import.prism comparison file | A2.3 preflight: correct |
| A2.3pre.boole | A1.2import.boole comparison file | same: correct |
| B4d | A1.2import.prism comparison file; RTN atlas or floor | map B4d: correct |
| B4d.boole | A1.2import.boole comparison file; RTN atlas or floor | same: correct |
| A4.1Lf.rtn | RTN atlas or floor | own floor: correct |
| A4.1Lf.cov | A4.1cov atlas or floor | own floor: correct |
| A2.4 | A1.2import.boole comparison file | Boole projection: correct |
| A2.4swap | A1.2import.prism comparison file | released swap: correct |
| A4.2 | RTN and A4.1cov atlas or floor | P1: correct |
| B11.qwen | PARENT_ATLAS atlas or floor | B11: correct |
| B11.relprism | PARENT_ATLAS atlas or floor | B11: correct |
| B11.relboole | PARENT_ATLAS atlas or floor | B11: correct |
| B11.lfm2 | PARENT_ATLAS.lfm2 and B13.lfm2.struct atlas or floor | family B11: correct |
| B11.lfm3 | PARENT_ATLAS.lfm3 and B13.lfm3.struct atlas or floor | family B11: correct |
| B10model.qwen | PARENT_ATLAS atlas or floor | B10: correct |
| B10model.relprism | PARENT_ATLAS atlas or floor | B10: correct |
| B10model.relboole | PARENT_ATLAS atlas or floor | B10: correct |
| B10model.lfm2 | PARENT_ATLAS.lfm2 atlas or floor | B10/B13: correct, but separately require PARENT_PATHS |
| B10model.lfm3 | PARENT_ATLAS.lfm3 atlas or floor | B10/B13: same |

For other roles the generated assignment does not establish the declarative minimum. The exact crosswalk roles for candidate source batch in B2.screen and SCREEN need correction (3E); subject absence is the more consequential issue (3D). Teacher-output role on PARENT_PATHS is an acceptable name for a stored, scoped parent trace, not a fresh teacher query. A declaration with correct role names may still improperly name the teacher or a wrong candidate; this is why oracle equality needs independent task-specific requirements.

### 4D. REFERENCE_BY_OP and REFERENCE_BY_FAMILY (1013-15)

| Operation | Reference | Ruling |
|---|---|---|
| teacherQ | A1.1 | correct, D8 effective parent |
| genTeacher | A1.1 | correct, A1.5 |
| teacher_lfm2 | A5.lfm2.pin | correct, A5 native teacher |
| genTeacher_lfm2 | A5.lfm2.pin | correct |
| teacher_lfm3 | A5.lfm3.pin | correct |
| genTeacher_lfm3 | A5.lfm3.pin | correct |
| kl, qwen | A1.1 | correct, A1.4 |
| kl, lfm2 | A5.lfm2.pin | correct |
| kl, lfm3 | A5.lfm3.pin | correct |

All actual references checked in the complete emitted row listing, operand_crosscheck.log. I agree with extending the rule to teacher queries by training and replicas (consensus-16 section 4 point 1). The reserve outcome audit correctly no longer declares a teacher query. For objective-neutral raw training a teacher-capable template declaration must not imply authorization for an actual raw-stage query; retain the existing per-objective profile and production-gate constraints. The checker need not simulate teacher data itself.

## 5. Tests, replays and implications

Baseline: python3 docs/plans/workflow.py (normal extracted archive) exits 0, 557/557, 211 static mutations refused in its own suite, 655 nodes and 2153 dependencies. Output SHA-256 cfb660e21b7f776300c3df4f181a6cec6127d4b4abd5d3341165f37c04ba4728, byte-identical to workflow_check.txt.

Standalone replay results:
- cut_matrix 450/450, template_matrix 608/608, history_matrix 576/576; sum 1634.
- reviewer_cases_v10, first_reviewer_fresh_attacks_v10, recipe_cases_v10 exited successfully; first two reported zero bad/misses.
- fuzz_histories_v11 seeds 7 and 23, 100 each, no crashes or invariant failures in the reported accepted/refused cases.
- Independent witnesses for ordering and grouped SSE reproduce previous values; four current mathematical check scripts reproduced their asserted results. Pressure range source and its three recorded logs reviewed, not rerun. No external scientific source retrieval was necessary for the exact-commit question.
- Fresh whole-suite attacks and their literal command output are in fresh_whole_suite.log and M*.log; direct and interaction attacks in fresh_interactions.log and extra_operand_cases.log. A green initial suite was repeated on deliberately incorrect catalogue declarations, proving the gap is not solely a private-function concern.

Fresh whole-suite totals: four of six mutants pass all 557 checks (M1, M2, M3, M4). M5 is rejected, 556/557, by the hardcoded policy-identity attack on OPERAND_ROLES; it is a useful negative control and is not counted as another escape. M6 exits 1 without writing output, but the report identifies a generic TypeError rather than the row. Full logs are included.

The proof standard for closing entry P1-08 is not a larger fixture count. It is for any legal simulated schedule to be compatible with its own emitted value, and for every version-bound handle to resolve to the *named* issued record. Changed policy must either be rejected or be a different identity. The three matrices improve substantive coverage but miss these invariants. Exhaustion and stop scenarios tested in the supplied replay are consistent with the intended plan on the covered cases; no new independent cut defect found. For INV, do not add a new registry per counterexample: a closed per-operation required operand signature, reviewed separately from the catalogue row, with exact family/lineage/purpose restrictions and valid alternative resolution, is the general fix.

## 6. Consensus-16 departures and accountability

1. Accept extension of teacher-reference checks beyond my ten selectors. My earlier suggested scope was too narrow. This is the right direction but the subject minimum is equally important.
2. Accept a distinct role for admitted data / fixtures. Reject classifying a pre-admission source as admitted; 3E gives the precise fix. My original list should have expressly distinguished quarantined candidates.
3. Accept dropping the teacher operation from the A1.4 outcome-only regret audit instead of adding a fictitious parent query.
4. Accept keeping the S3 filename for existing links. The new title and interpretation correctly avoid the ceiling claim, and the synthetic example supports it.
5. Confirm the errors the first reviewer admits in section 5 as previously reported. Add the current defects to that record: F2 version provenance, incomplete semantic identity, legal issued-decision states rejected, required subject omissions and wrong lineage, mislabelled pre-admission input, type-first KEY_DOMAIN row failure and residual I13 sentence.

The first-qualification separation is sound; the emitted version binding is not. Whole-issued-value comparison is sound in conception; its validation and covered semantic inputs are incomplete. The terminal-evidence change is preferable to the earlier permissive rule. The plan/production-gate split remains correct. Exact operand signatures do not require building a second runtime gate; they stop an incorrect declaration before the real gate is designed.

The prompt itself is well scoped to the open defects, but its descriptions imply guarantees that have not yet been demonstrated. "All semantic policy tables" needs a closed verified identity, and "every operand has one role" is weaker than "every required operand is present". Neither a test count nor a regenerated crosswalk is independent specification. The current baseline passes a test explicitly requiring a wrong certificate. Add semantic invariants independent of the implementation and tests where the original assertion would be wrong, rather than another collection of examples that repeat the implementation's assumption.

Blind spots and limits: tested fixture space is finite; the planner is a simulator and its PASS denotes a synthetic control outcome, never a research/trophy result. Static graph declarations do not prove actual byte-identical files, calibrated statistical inference, process isolation, or complete interpretability. Those remain production-gate and evidence obligations. No actual transfer, 90%, 99% or map completion probability is updated on the basis of these checks. I did not rerun every historical research script or re-read primary scientific PDFs in this review; no new scientific claim relies on them. The initial incremental read has been superseded by the fresh whole-archive read documented in section 8. The external primary sources are not part of this archive and are not newly certified as read.

## 7. Full-read compliance and evidence

All seven assigned readers completed their file partitions. The exact coverage counts and byte identity were independently checked with full_read/verify_full_read.py. Their notes identify historical evidence, present instructions and actual contradictions separately. The fresh pass does not grant the planning checker authority to execute or prove any real model result. It corrects the earlier report's reading deficiency without silently altering the project's evidence.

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


## 9. Final ruling

**Defects found on 64e1945. Planning remains open.** Six prior defects confirmed resolved, four remain, one independent regression and three newly found groups: eight outstanding. This is reduction from ten, but only by two after reading everything, rather than by seven as my incomplete review implied. The repairs have substantive value; they are not sufficient for closure. The owner has not acknowledged closure and both reviewers have not found zero defects on this commit. No model job ran, no trophy was awarded, and none of these replacement proposals has been implemented or accepted in the repository by me.


## Erratum (consensus 20): line 297

Line 297 (also `integration-review-64e1945-second-reviewer-support/full_read/full_read_findings.md`, line 67) cites "PLAN.md:17" for the sentence presenting that section as the single place for odds, open problems, the work queue and owner needs. In 64e1945 that sentence is PLAN.md line 13; line 17 begins "Judgment figures, uncalibrated until real Qwen results exist."
