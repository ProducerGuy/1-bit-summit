2b435e99ad8289bb1905d1c7dbcbf343e9710828

# 1 Bit Summit: independent adversarial closure review, consensus 14

## 1. Ruling and convergence

**Defects found. Planning remains open.** Four of seven entries are confirmed and three returned. I reviewed the exact attached archive, not main. Archive SHA-256: d1d3b33a3fe45e63e94470a0c5bf1f120652f8dae0f9a5bbbc3ecc1ad4b36e45. ZIP comment contains the full commit hash above; its CRC test found no corruption. I did not independently retrieve a Git object signature.

No model was loaded, trained, inferred on or scored. Every executable check here is static or synthetic, not a production authorization test.

### 1A. The ledger's six fields

| Field | Independent ruling |
|---|---|
| Previous defects resolved | **4/7**: N10-03, N11-01, S-09, N13-02 |
| Previous defects remaining | **3/7**: P1-08, INV, N13-01 |
| Regressions introduced | Within these returned IDs: the new earlier-schedule and continuation resolver rejects legal histories and fails to preserve inherited records; the new cut can close while a stage is pending or has a checkpoint; the new composite group shape defeats the named schema error. Exact introduction of every subcase is not proved. These are not additional IDs counted twice. |
| Newly discovered defects | Eight grouped failure modes (sections 3A-3H), including three whole-suite survivors, within those same three IDs. No separate new ledger ID is necessary: they are violations of already-open recipe binding, model-subject and schema obligations. All subcases remain blocking. |
| Total outstanding | **3 ledger IDs, 8 grouped failure modes**; every failing test below must be repaired. Not an exhaustive count of unknown bugs. |
| Full-read compliance | **Not met for closure**. Read consensus-14 and closure-ledger in full first, audited the requested tables entry by entry, read the S1 and S4 specs and relevant source passages, and ran the tests. Did not reread the whole 569-entry archive, every unchanged signature, all historical primary sources or every line of the 4,111-line checker. See section 7. |

The defect trend has narrowed: last round returned five of nine and added two, this round four of seven are confirmable and three return, without a new independent ID. That is real progress, not proof of convergence. The persistent difficulty is that template identity, a current attempt's status, and an earlier immutable certificate are being treated as one name. The other root cause is general ancestry being used as evidence of a particular missing input. Fix those two relations and the exact-subject obligation, rather than expanding the planning checker into an authorization engine.

### 1B. Baseline and independent attacks

The unmodified script produced **417 checks, 417 passed**, byte-for-byte equal to docs/plans/workflow_check.txt (cmp exit 0; both SHA-256 3225a93ccfffb47505ceee56c89a679e6049bf7e20a3c3c8c5798a67e3077d98). Fresh whole-suite attacks ran the actual full CLI in temporary copies:

| Attack | Deliberate change relative to unchanged plans | Actual result |
|---|---|---|
| W1 | RECIPE_KEYS['A6.replay.T4']='T8' | exit 0, **417/417** |
| W2 | RECIPE_KEYS['A6.replay.T5a']='A5.lfm3.conv' | exit 0, **417/417** |
| W3 | COMPOSITES['CHILD.lfm2.struct'] reduced to its parent, canonical crosswalk re-rendered | exit 0, **417/417** |
| W4 | List instead of string as COMPOSITES group membership | exit 1, no workflow.json, generic TypeError rather than named row-specific failure |

W1-W3 mutate the reviewed registries, not just graph edges. Their purpose is to determine whether the checker detects a wrong declaration against the stated plan even after the corresponding rendered document is consistent with the declaration. The shipped rows themselves are correct. None of these is a demonstrated production-gate exploit.

## 2. Each FIXED entry

| ID | Ruling | Sources at 2b435e9 | Test and outcome |
|---|---|---|---|
| P1-08 | **Return** | workflow.py 1132-1171,1263-1276,2695-2759,2779-2893; shared-rules 2C item 9, 62-70; conversion A3.1 396, A4.4 520,550-563, A4.5 575-576, A4.7 610-611, A6 637 | Ported J01-J27 and direct H tests pass, but C1/C2/C2b legal paths refused, C3 inherited records lost, C4/C6/C6b/C9 invalid infeasibility, C7/C8 invalid prior. W1/W2 pass the full suite. |
| INV | **Return** | workflow.py 963-995,2238-2267,2345-2371,2397-2447; catalogue 1594-1596,1756-1784,1875-1876,1912-1925,1970-1999; inventory 51-53; map B11 441-445; shared rule 11 136 | Actual amended rows correct; I4 correctly rejects missing released-child counterpart. I1-I3 invalid subjects accepted, W3 passes whole suite. |
| N10-03 | **Confirm** | workflow.py 2767-2782,2794-2807,2816-2828; shared 63,70; conversion A4.5 576, A5 629 | J26 blocked scorer plus owner stop gives operational disposition, one receipt, no score. Conflicts with all four scorer outcomes refused. Old race_disposition.py rerun corroborates both orders and exhausted technical attempt. |
| N11-01 | **Confirm** | workflow.py 1180-1192,1630-1648,2202-2213; shared 64,68 | H21/H22, old map_route_case.py: J16-J18 now yield named plain-route errors after snapshot regeneration, while clean routes run with the map failed. |
| S-09 | **Confirm** | S1 71-72,105,109,135; shared rule 5; workflow.py 1008,1020 | Text review confirms the three repairs. No excluded ID, aggregate, protected matching record or unrestricted adjudication exported; fixed admission fields and admitted bytes only. |
| N13-01 | **Return** | workflow.py 2238-2267,2943-2955 | Five previous null cases named correctly; early CLI stop works. I5/W4 malformed composite membership new TypeError does not name affected table and row. |
| N13-02 | **Confirm** | S4 43-46,68-73,157 | Rerun s4_check.py: 10,000 synthetic four-rotation items, 0 changed rotated choices, 6,628 changed individual presentations, max arithmetic discrepancy 2.842170943040401e-14. Target, fit and estimands corrected. |

## 3. Findings ranked by severity and proposed repairs

### 3A. High, P1-08a: later candidate after first request fails or stops cannot qualify

Source: conversion-track.md A4.7 610-611 requires the prior receipt, explicitly not a successful score or trophy. A4.5 575 accepts selected A4.7 candidate. Shared-rules 66,70 distinguish frozen and later recipes. workflow.py 2720-2725 checks the earlier candidate and selector, but 2739-2740 rejects every prior schedule without F2.

C2b is decisive: call simulate(terminal_first={"DISP.a45":"owner_stop"}). This earlier schedule has A4.7 PASS, A4.7sel PASS, no score, no QUAL, no F2. Now call simulate(prior=earlier, selected={"A4.5train":"A4.7"}). ValueError: "an earlier schedule supplies the frozen version only if its F2 passed". C2 also tests nonqualification.

The later candidate can legally be produced but cannot be confirmed before an initial successful qualification. That negates the purpose of further campaigns.

**Replacement text, shared 2C Recipe identity/Tests and simulator contract:**

> A previous simulated campaign may supply a passed, selected further candidate even when it contains no qualifying confirmation or F2. An F2 key exists only after the first valid qualification and is carried forward unchanged once issued. A currently qualifying confirmation creates that key if and only if it has not already been issued. Failure, technical invalidity or a terminal operational disposition of a previous confirmation never creates F2 and never prevents a subsequently selected candidate's own confirmation. Replication keys exist only for actual awards, independently of F2.

Remove unconditional 2739-2740 rejection. Do not substitute unconditional acceptance of a missing freeze. Separate the optional earlier selected candidate from the optional issued earlier F2. Only emit F2 after qualification. Recipe-key consumers wait on actual issued evidence. Test C2b and a three-version chain: first request stops or fails, second qualifies, third blocked or fails. Freeze remains the second's. Do not require the first campaign to pass to exercise this positive witness.

### 3B. High, P1-08b: earlier records disappear, fabricated history accepted

Sources: consensus-14 3A3; shared-rules 66,67,70; workflow.py Schedule 2604-2607, prior validation 2657-2658, 2720-2759, status reconstruction 2779-2815, output 2890-2893.

C3: start with sim() (F2/T4/T8 all PASS); supply that prior, select A4.7, set both awards to prior, force the current A4.5train BLOCKED. Accepted, but F2, FIRST_QUAL, QUAL, T4, T8 and earlier A4.7sel disappear from returned statuses, including transfers dependent on F2. The strings in recipes survive. The code only refuses explicit forced writes on selected names, then recalculates the status map. It does not carry records.

C7: manually construct Schedule({"F2":"PASS"}), set recipes={"F2":("raw",)}, supply as prior. Accepted: current confirmation is KL while both transfers take a purported earlier raw freeze, with no actual earlier confirmation, QUAL, FIRST_QUAL or selector evidence. C8: same Schedule with recipes={} raises KeyError 'F2' instead of named ValueError. This is a malformed input on the documented synthetic fixture API, not a malicious Python sandbox exploit.

**Replacement text:**

> The schedule exposes current-attempt records separately from immutable inherited certificates. An inherited F2, award or prior candidate/selector is valid only from an earlier validated simulation under the same registered graph, with its issuing instance, required outcomes, exact recipe chain and identity. Unissued keys do not exist. A manually created, inconsistent, malformed or incompatible previous record is refused with a named fixture error. A blocked or failed new attempt never erases inherited certificates or grants new pass evidence. A later candidate is validated against its own earlier selector, not a later run's selector.

Code design: a small immutable history value from the simulator, or replay the prior validated fixture to obtain its records. Validate shape and ancestry before reading keys. Preserve separately issued records and use them only where a version-bound consumer names them. Do not copy all old PASS statuses into new templates; that would let new training or scoring inherit an old attempt. Test altered prior recipe, missing key, stale graph, C7/C8; positive C2b and C3 with prior evidence actually carried through a third version. Distinguish the historical award predicate from the current attempt's predicate; no arbitrary tuple granted as evidence.

### 3C. High, P1-08c: legal explicit recipe checked against speculative predecessor

Sources: workflow.py 2695-2732 defaults predecessor to arm0 and compares supplied recipe immediately, 2834-2840 resolves passed alternative only later. Shared 66 and consensus-14 3A1,5.10 require unnamed continuation resolved before selection. Conversion A4.4 550-563.

C1:
    sim(forced={"A4.4arm0":"FAIL"},
        variants={"A4.4armN":"raw","A4.5train":("raw","raw")},
        selected={"A4.5train":"A4.4armN"})

Rejected because the provisional recipe is ('kl','raw'), even though raw is the passing predecessor. Control: append predecessors={"A4.4armN":"A4.4armRaw"} and the identical experiment passes with the complete raw/raw recipe. K1's positive test did not supply the explicit complete recipe.

**Replacement:**

> Resolve each unnamed continuation on a registered eligible predecessor before binding the confirmation's recipe. Explicit recipe equality is checked against the actual resolved chain, not a provisional first candidate. An explicit predecessor is never substituted. If none has passed, the continuation remains pending or closes only on its registered terminal infeasibility certificate, and is not an eligible selection.

Evaluate complete candidate routes under actual allowed predecessor bindings; defer equality until resolved. Avoid validating a placeholder then trying to repair it through re-running. Tests C1, named raw control, old J23 with failed named predecessor, and both predecessors passed. Use deterministic first eligible ordering for a witness only, not for real recipe selection.

### 3D. High, P1-08d: arbitrary ancestor is not evidence of infeasibility

Sources: shared-rules 62,70 say TECH is not valid evidence and pending approval/decision is not terminal; conversion A4.4 520,561 requires the objective's failed admission or registered reason. workflow.py 2865-2889 defines definitive(x) as any negative status anywhere in ancestry(x), even an unrelated candidate alternative; TECH is included unconditionally.

C4:
    sim(forced={"A4.2":"FAIL","TDATA.race.teacher":"BLOCKED",
                "A4.4arm0":"UNAVAILABLE"})

Accepted. A4.2 is a failed alternative start. A1.5desc PASS, A1.5 PASS, A4.4pilot PASS, EXCLUSION.pub PASS. The teacher port is only delayed. A4.2 is in general ancestry through the pilot's possible START_CAND producers. There is no causal negative teacher-admission record.

C9: sim(forced={"A1.5desc":"TECH","A4.4pilot":"UNAVAILABLE"}) accepted. A bare technical failure of a screen attempt is not an authorized terminal admission denial; no exhausted-attempt evidence was supplied.

**Replacement to shared 2C Tests and A4.4:**

> A terminal infeasibility certificate names the exact unfulfilled required predicate, its instance, profile and permitted reason, with the actual terminal evidence that makes fulfillment impossible for that design. For an admission this is the scoped terminal failed or unavailable admission, not a failure on an unrelated optional ancestor or alternative producer. A producer alternative that can still lawfully supply the input, an otherwise satisfiable but delayed input, a pending approval or ruling, and a technical attempt without authorized terminal resolution are pending, not infeasible. Other required non-exempt predicates must pass. A continuation without a certified checkpoint may close only after its applicable predecessor or cut obligation is terminal under its registered rule.

Evaluate each exact predicate as passed, pending, or terminally unsatisfiable using its own edge semantics. For an alternative producer group require every still-applicable alternative ruled out, unless the chosen route already binds one exact producer. A failed predecessor on a done edge can satisfy, not block, the consumer. Do not search arbitrary ancestors or use bare TECH. Return a synthetic witness naming the terminal predicate/certificate; actual retry permissions/signatures belong to production. Add C4/C9 and a pending upstream approval behind failed alternatives; retain positive raw unavailability and verified-only controls.

### 3E. High, P1-08e: cut can close while first-stage arm is still pending or valid

Sources: OPTIONAL A4.4cut workflow.py 1267-1268; conversion A4.4 561 says every first-stage arm ended with no checkpoint; workflow.py 2887 general unavailability rule accepts any negative ancestor.

C6: forced={"A4.4arm0":"FAIL","A4.4armRaw":"BLOCKED","A4.4cut":"UNAVAILABLE"} accepted even though raw is pending. C6b: forced={"A4.4arm0":"FAIL","ARM_CKPT":"BLOCKED","A4.4cut":"UNAVAILABLE"} also accepted despite armRaw PASS. Delaying a checkpoint port does not erase the valid checkpoint. The separate cut_witness.py confirms A4.4cut=UNAVAILABLE in both cases. Neither example actually awards T3 or RACE_COMPLETE; the false cut record is the failure. Other valid map routes can still confirm, which is not itself a failure.

**Exact replacement:**

> A4.4cut may close its no-checkpoint accounting obligation only when every registered first-stage member of this design has a valid terminal failing/no-eligible-checkpoint record or a terminal evidenced unavailability record, no eligible stage checkpoint exists, and all ordinary non-checkpoint prerequisites of the cut hold. A pending stage, an issued but delayed checkpoint handle, a valid checkpoint awaiting selection, or a pending authorization is not absence. The record emits no stage certificate and is not model execution or a scientific comparison.

Enumerate the complete finite truth table for arm0 and armRaw in the fixture, with the actual design universe in production. Include one pending, one passed plus port delayed, both failed, both evidenced unavailable. Preserve user's matched T3 tests. No ongoing attempt can be closed by its sibling's fault.

### 3F. High, P1-08f: exact key binding mutation passes entire checker

Sources: workflow.py 1166-1171 actually has correct ten RECIPE_KEYS rows; 2752-2759 trusts its mapping. Shared 66 and conversion A6 637 require each exact awarded cohort and claim. W1/W2 replacing keys pass all 417 checks. H04 of the separate fresh-attacks script tests the two replays with differing tuples; the CLI suite misses W1. The LFM families deliberately share F2's objective tuple, making tuple-only tests unable to distinguish W2.

**Replacement:**

> Every recipe-key consumer has a reviewed exact key binding independent of its profile tuple value. Both family conversions bind F2. T5a replicas bind the LFM2 transfer, T5b replicas the LFM3 transfer, and each T4/T8 replica its own award. A missing, extra or differently scoped key fails static checking even when the two recipes happen to contain identical stages. Schedule validation binds the exact issued record's family, claim and version, not only equality of profile tuple values.

Place the exact ten mappings in the reviewed declaration contract independently of the simulator's RECIPE_KEYS. Check both ways, never regenerate one from the other during mutation. Retain W1/W2 and enumerate opposite-key attacks on each replica, with both identical and different tuples. This is an exact declaration check, not a new authorization engine. Actual cohort/recipe hashes are production gate obligations.

### 3G. High, INV: independent composite membership and model-subject validation incomplete

The 13 changed TASK_ASSETS rows are correct. H_AUTHOR now emits an H candidate panel (catalogue 388-393,1594-1596). CLAIM_CAND.qwen and SELECTED_SET now name proper membership forms. Preserve these improvements.

The problem: workflow.py 2353 computes the default required group as ("all", set(parts)), from the catalogue row it is supposed to verify. COMPARISON_SUBJECTS 976-988 includes released-file structures and Qwen H but not the corresponding strict family/other H obligations. model_subject() 2430-2447 permits any ASSET_MODELS identity even inside a composite without nested family/purpose validation. 2408-2412 applies scope only to direct subject entries.

Fresh direct and whole-suite evidence:
- I1: replace COMPOSITES['CHILD.lfm2.struct'] with only A5.lfm2.pin. catalogue_rules returns []. W3 with canonical crosswalk rewritten passes 417/417. Map B11 441-445 and inventory 51 require exact child file, not parent-only structure.
- I2: H_SCREEN.lfm2 TASK_ASSETS only screen embedding model. Accepted. Shared rule 11 136 requires actual independently authored H candidate panel too. Qwen is protected; LFM counterpart missing.
- I3: CLAIM_CAND.lfm2 composite containing A5.lfm2.conv and external LFM3-1.7B parent checkpoint. Accepted, despite rule 11 and inventory 51 requiring exact same-family reference. Nested inventory identity bypass.
- I4: remove child from CHILD.relboole.struct composite. Correctly rejected by current required counterpart row. This demonstrates that the repaired rule works where actually declared.

**Replacement to inventory 1A:**

> Each registered composite has an exact required model-identity group structure and scope established by its corresponding task/claim contract. Validate every constituent's identity, membership mode, cardinality and family/purpose recursively against that independent requirement, including inventory identities nested inside a group. For every child structure, the composite binds both its effective parent and exact child file; for H screening, the candidate panel and admitted embedding model; for H confirmation, the exact registered candidate/reference cohort. Every needed non-model auxiliary is bound too. A model subject with a missing or incorrect required counterpart is not admissible. No required membership is inferred from the composite row under examination. The registered alternate, selected-set or registry modes permit only their explicitly stated membership rule and scoped resolved instances.

Minimum table additions: COMPARISON_SUBJECTS for CHILD.qwen.struct, CHILD.lfm2.struct, CHILD.lfm3.struct requiring X2_FILE, X2_FILE.lfm2, X2_FILE.lfm3 respectively; H_SCREEN.lfm2 and .lfm3 each requiring corresponding H_AUTHOR and screen embedding model; H_CONFIRM.lfm2 and .lfm3 requiring corresponding CLAIM_CAND. Explicit independent COMPOSITE_FORMS for CHILD.lfm2.struct = (("all", {"A5.lfm2.pin","X2_FILE.lfm2"}),), same for qwen, lfm3 and released children with respective IDs; CLAIM_CAND.lfm2 = (("all", {"A5.lfm2.conv","A5.lfm2.pin"}),) and lfm3 analog. Review and register all 28 exact composite forms, not only the three special ones. Keep direct task requirements distinct from composite membership (2365-2368 currently chooses composite when both exist). Remove the self-referential default. Validate nested inventory identity against its consumer's registered family/purpose; T6 registry resolves per family.

I1-I3/W3 and mirrors must fail; I4 stays a positive rejection control. No evidence the unmutated amended rows actually substitute a wrong artifact. INV is returned because the checker does not uphold the explicitly stated asset contract.

### 3H. Lower severity, still blocking, N13-01: unhashable membership gives generic exception

Sources: workflow.py 2254-2255 tests g[0] in MEMBERSHIP (a set) before checking it is a string. CLI 2946-2947 catches the error generically. I5 direct cat_schema path raises TypeError. W4 prints FAIL Static (EXCEPTION TypeError: unhashable type: 'list'), exits 1 and correctly writes no workflow.json; it fails to name catalogue COMPOSITES row CLAIM_CAND.qwen. Do not misstate it as a CLI traceback or output leak; it is a partial repair.

**Exact code replacement at 2254-2255:**

    "COMPOSITES": lambda r: isinstance(r, tuple) and bool(r) and all(
        isinstance(g, tuple) and len(g) == 2
        and isinstance(g[0], str) and g[0] in MEMBERSHIP
        and _strs(g[1]) and bool(g[1]) for g in r),

Validate duplicate/overlapping constituent identities separately against the group contract. Type check before membership. Add []/{} /None/integer/unknown string modes: each names table, row and field and exits with no output, no exception. The five previous NULL rows now fail properly and remain regression controls.

## 4. Entry-by-entry table review

The accompanying support/row_register.tsv has **149 individual entries**, source ranges and adjudications. Rows are generated from the shipped registries, but the source cross-references and verdicts are reviewer annotations, not a regenerated claim of independent correctness.

| Table | Rows | Finding |
|---|---:|---|
| SELECTORS | 12 candidate-to-selector | All actual bindings follow A3/A4.4/A4.6/A4.7. Resolver/history faulty. |
| CONTINUES | 5 alternatives across 4 templates | Correct predecessors, including raw arm option; C1 implementation bug. |
| RECIPE_KEYS | 10 | Correct shipped mappings; W1/W2 show absent exact checking. |
| MAP_GUIDED | 27 expanded entries | A4.6 arms/selector/ports, native and family/child role/map outputs, two S4 joins; legitimate exceptions. |
| COMPARISON_SUBJECTS | 19 | Actual rows justified. Family mirrors and compound counterparts missing from invariant. |
| COMPOSITE_FORMS | 3 | Qwen claim parent+one-of, plain selected set, T6 registry correct; default elsewhere wrong. |
| ASSET_MODELS | 7 | Parent per family, proxy SmolLM2-135M, LFM2-350M, screen embedding, comparator registry; correct rows, nested validation missing. |
| OPTIONAL | 19 | Actual permissions match relevant purposes; evidence rule invalid. |
| TASK_ASSETS | 13 changed | All amended parent/released/RTN/fixture/ladder/structure subjects accepted. |
| COMPOSITES | 28 | Changed typed groups reviewed per purpose; shipped membership accepted, validation incomplete. |
| OUTPUT_CLASSES | 3 | H authored panel H class and inventory 1B subtype correct. |
| SIGNATURES | 3 | H author outputs in correct family/private author role. |

For X5, distinguish a model-subject composite binding parent and child as audit references from what its actual child generation archive contains. Shared X5 160, map B10 408-412 and inventory 51 keep parent paths separate and prevent a child score job from issuing parent paths. No reason to remove parent from the audit's comparison subjects.

### 4A. N11-01 and the default-plain rule

Inversion is better than continuously lengthening a list of plain paths. Actual 27 reviewed exceptions have legitimate map dependencies; the ordinary A2.3 diagnostic remains independent even if the complete S4 join waits for the first map view. Previous J16-J18 now fail with named errors when their full-map dependencies are injected; unmutated branches still run with map failed. H21 removes a legitimate guided exception and is rejected; H22 adds a new plain task with full-map wait and is rejected. Stale exceptions are checked.

Qualification: MAP_TRACK uses a regex at line 1182. A purpose disguised by a name or a coordinated edit of reviewed policy and graph still requires independent code/plan review. No proof of the actual task's operations follows from its prefix. I would not return N11-01 just because one can edit all trusted policy sources to agree with a deliberately wrong graph. The current rule and results fix the recorded defect.

## 5. Text and scientific choices

### 5A. Recovery, race and selection

A3.1 line 396 now matches control M2 (trials.md 36,63): identical screened examples, initializer, mask, optimizer, exposure and seed blocks, teacher's answer labels against distribution matching; separately oracle-verified CE is not that control. Both recovery lineages admit the profile in their fresh confirmations. A3.4 on Boole's admitted start remains a separate lineage. **Accept the ruling that the label-only control is eligible** if included in the locked candidates and same predeclared selection rule. Keep matched-effect interpretation separate from selecting a champion. The control does not waive strict format, recovery anchor, fresh confirmation or actual authority for a teacher query. Cached answer labels do not authorize a live call.

A4.4 520,550-563 separates fixed KL pilot, neutral spec, raw arm, later stage certificate, complete design and T3. Good. P6 is a training template with a static teacher component (workflow 468-471) not a pilot dependency; avoids a start/pilot cycle. T3 requires actual pilot and both first stages, whereas reduced-design accounting can permit a legitimate independent selection without T3. J21 and old race disposition replay support the distinction; do not loosen trophy criteria when fixing infeasibility.

**Existential default selection:** accept as a schedule witness only. Choose one eligible route with own selector and complete passed stage chain. This default is not the scientific winner selection rule, and must not manufacture an outcome if no eligible candidate passed. Record the candidate ID and the resolved predecessor in that witness, especially when two candidate recipes have the same profile tuple. C1 is precisely a failure to honor that semantics.

**One-node-per-instance abstraction:** defensible if PASS means completed instance, with stage-union data obligations used only for completion. H23 shows initial KL stage can complete while the later on-policy batch remains blocked. Inside any actual confirmed recipe, stage-local reads, checkpoint identity, teacher and admission order must be exact production gate tests; a raw first stage never needs permission to see future teacher data. Do not expand the entire production optimizer loop into the planning graph. Our state-machine repair separates versions without doing that.

### 5B. S4 fit and threshold

Reviewed S4 2C,3C,6. The target is now the gold correct option in each presentation; defined multiclass regularized NLL, sum-zero biases, common positive t, fixed bounds/regularization/weights/convergence before score, fit/test halves separated and original items grouped. Canonical teacher-only denominator fixed before correction and undefined if empty. Out-of-fold paired net accuracy on all eligible canonical items with its interval beside the conditional recovery fraction. A positive point estimate and one-quarter recovery are a prioritization rule only, not established ability recovery or strict-file result.

Derivation: in the four cyclic presentations, option k appears at letter l=(k+j) mod 4. Its corrected log probability is (q(j,l)+b(l))/t minus that presentation's common logsumexp. In the difference of two options' average log probabilities, normalization cancels; each option receives each bias exactly once, so the bias sums cancel. Difference = original mean log-score difference / t. With t positive, ordering is unchanged except numerical ties. Canonical ordering can change. At four equal logits the CE gradient is p minus gold one-hot: A => (-.75,.25,.25,.25), B => (.25,-.75,.25,.25). Different gold target gives different direction. The earlier ambiguity is gone.

Rerun of the prior seeded s4_check.py yields 0 changed rotated decisions across 10,000 synthetic items and 6,628 changed individual presentations, maximum residual 2.842170943040401e-14. This is mathematical verification, not evidence of real LLM improvement. Specific regularization coefficient and optimizer convergence parameter still need preregistered numeric fixtures, as text already requires. N13-02 confirmed.

### 5C. S1 exclusions

Read S1. Sections 3C, 5 and 7 now separate steward/restricted review adjudication from developer synthetic implementations; all exclusion decisions, even opaque internal IDs and aggregates stay restricted, and the already registered admission port releases exactly three fields plus admitted bytes. Section 4 detailed output is restricted, not an extra release. Shared 3 rule 5 consistent. A calibrated detector still cannot prove absence of all paraphrases; quarantine unknown provenance. S-09 confirmed, not the operational screen itself.

## 6. Accountability and convergence

1. Consensus-14 3A3/5.10 says prior records are preserved and the continuation is resolved first. C2b/C3/C1 falsify those claims. The prior positive schedules had already qualified, and K1 omitted the explicit complete recipe.
2. Consensus-14 3A5 says infeasibility requires recorded negative evidence. C4/C9 and C6/C6b show generic ancestry is not sufficient and TECH alone is not terminal. Avoid patching individual dictionaries with exceptions.
3. Inconsistent recipe keys and incomplete composites can survive all 417 checks. The checker is still useful, but count is not a completeness proof. An exact reviewed binding is cheaper and stronger here than adding a generic semantic inference system.
4. The owner is right that symptoms must be fixed too. The only changed PLAN.md line since e4632b6 is C165 at line 1190, a historical account that explicitly keeps planning open pending review; read and compared, not an additional scientific claim. Every individual failing witness above remains a regression test. Grouping by existing IDs prevents double counting, not waiving cases.
5. Accept the two explicit scientific rulings with qualifications above, the inversion, and one-node completion abstraction. Do not change training science or trophy definitions because a synthetic declaration test failed.

Bound the next revision to the three outstanding obligations:
- P1-08: history and current attempt separated, actual route resolved once, exact terminal predicate/witness, all key bindings checked. Positive tests after prior stop/nonqualification, inherited prior freeze and awards during blocked later run; all four kinds of unavailable stage cut conditions; exact recipe under implicit and explicit predecessor. Negative C1-C9/W1-W2 as appropriate.
- INV: independent exact required groups, complete family mirrors, nested scope. Replay I1-I4/W3. Real manifests and authorizations remain production work.
- N13-01: type-first group modes, named row/field failure. I5/W4, all previous type tests.

No new broad mechanism or research detour is needed to address these. No work is authorized by this conclusion. Planning continues under the same closure standard.

## 7. Reading and replay accounting

Primary local files are the source of every claim here, at exact archive revision. Fully read: consensus-14, closure-ledger (first), replay README and four consensus-14 scripts in ranges, S1 and S4 specifications, named new tables and changed catalogue rows. Partial reading: workflow.py relevant graph, oracle/route/ancestry/schema/catalogue/fixture/main ranges and tests; catalogue.py changed rows and full composites, not all unchanged entries; shared-rules 2C 9, section 3 and pertinent rule context; conversion track A1.3/A1.4/A1.6, A2.3/A2.4, A3/A4/A5/A6 cited passages; map B2-B13 cited passages; inventory 1A/1B and external identity rows; trials M2/M3; crosswalk canonical equality and changed rows. Automated comparisons are not a reread of the whole repository. Historical academic sources not independently retrieved or reread this static round. I explicitly do not certify full-read compliance for closure. 

Baseline, supplied direct attacks, translated recipe cases, both seeded 1,000-fixture fuzz runs, prior catalogue/route/race direct replays and S4 arithmetic, plus four new whole-suite mutants were run. The unadapted prior fresh_e463.py still supplies removed free frozen parameters and stops at the newly refused bare unavailability; retained as an obsolete replay, not proof of current regression. Current translated recipe cases validate those intended tests. All 28 unique supplied whole-suite cases (25 graph/registry mutants and 3 malformed-schema cases) were independently executed across the original and split completion runs, with zero bad outcomes under the supplied replay predicate. See support/replay_status.md for the per-case record and separate older-corpus limitations; duplicate runs count once. The original cumulative runner was still running its duplicated tail when the split completion run finished; the complete union is recorded.

Scripts refer only to the local archive/extracted copy and intentionally mutate temporary static declarations or fixture values. They do not run models. Proposed repairs not applied to repository; first reviewer should validate them at the next exact commit. Blind spots: did not exhaust every possible event history, every malformed Python value or every unchanged declaration; the plan's profile tuples abstract away real model/checkpoint identities, which must remain checked by the production gate. The original parent bytes, data admission and real retention have not been measured in this review. No change in scientific odds claimed.

## 8. Final ruling

**Defects found on 2b435e9.** Return P1-08, INV and N13-01. Confirm N10-03, N11-01, S-09 and N13-02. Keep every concrete new witness as a regression test. Do not move to specifications or model execution. Planning closes only on two independent full defect-free reviews of the same commit and the owner's acknowledgment.
