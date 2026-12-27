e4632b6ae1df55ef8be16dfafb10557e13de1deb

# 1 Bit Summit: independent closure audit, consensus 14

## 1. Verdict and scope

**Defects found. Planning remains open.** The archive is the exact commit requested; I did not consult the moving main branch. The archive supplied to this session is named `1-bit-summit-e4632b6 2.zip`; its ZIP comment is the full hash above, its 535 entries pass the ZIP integrity check, and its SHA-256 is `090c6c770931d600d90ab36a1a99b6585c17fcccbaf2fee9cd71ca5fe7f38f65`. Archive identity is from the supplied archive, not a separate cryptographic verification against GitHub.

There is real progress: the canonical initializer substitution attacks are now rejected, the bounded fixture map types are checked, the opaque lock is narrowed, the GPQA diagnostic stratum is correctly separated, and the S4 mathematical error is fixed. Nevertheless, two newly constructed map-dependency mutants pass the entire checker, and the unmodified simulator accepts the wrong recipe as the selected/frozen recipe. A smaller collection of checks passing a set of bad examples is not proof of correctness.

I agree with the owner's existing closure rule and the shared-rules distinction between declaring a plan and enforcing its actual run identities. I do not propose reopening the agreed scientific goals or adding a new authorization-engine project. The needed changes are local: represent the already-promised recipe sequence and selector identity, exhaustively account for the declared plain routes, bind the actual comparison subjects, and bring the prose into agreement with the release and fixture contracts. Counted results are not to be weakened.

Evidence in this review is primary repository text or static/synthetic calculations performed on the supplied archive. A reported PASS means a checker or fixture PASS, not a model run, proof of production isolation, or evidence about retention. No model loaded, trained or evaluated. No credentials or access forms. Section and line references are to e4632b6 unless stated otherwise.

## 1A. Closure ledger

| Field | Result |
|---|---|
| Previous defects resolved | **4 of 9:** P2-03, N11-02, N12-01, S-10 |
| Previous defects remaining | **5 of 9:** P1-08, INV, N10-03, N11-01, S-09 |
| Regressions introduced | **0 additional independent ledger groups established.** Some newly introduced repair mechanisms have defects (recipe keys and composites); those are counted against P1-08 and INV, not counted twice. |
| Newly discovered defects | **2:** proposed N13-01 (CLI schema handling), N13-02 (S4 fit estimand unspecified). Both are independently actionable. |
| Total outstanding | **7 blocking groups** (5 carried forward plus 2 new). Multiple counterexamples within a single group do not inflate this count. |
| Full-read compliance | **Not full-commit compliant.** I read the named initial documents in full within the requested scope (consensus-13, closure-ledger, S4 sections 2C, 3C, 6, 8; replay README and every one of its three scripts), the new tables and changed declaration rows, the relevant original plan/ruling passages and prior-commit differences. I did not reread every unchanged line of the plans, the entire 3,644-line checker or all 655 signatures, and did not read every historical research file in this 535-entry archive. See section 7. No closure certification is given. |

Nine awaiting confirmation last round, seven outstanding now: a net reduction of two blocking groups under the same grouping convention. This is progress, not a promise that seven is the complete latent-defect count. There is no evidence yet of closure, and none of this changes the scientific odds.

## 1B. Evidence and reproducibility

Run from the review package root; `REPO` is the extracted e4632b6 directory. Each script works on declarations or synthetic data, not model weights. The support directory includes logs, row register and catalogue diff. The several scripts that import the checker use its exact public Python test entry points and do not modify the reviewed repository. Whole-suite mutations are isolated temporary copies. Commands:

```sh
python3 -I -B "$REPO/docs/plans/workflow.py" > workflow.log
cmp workflow.log "$REPO/docs/plans/workflow_check.txt"
python3 -I -B "$REPO/docs/research/consensus-13-replay/first_reviewer_fresh_attacks_v8.py" "$REPO"
python3 -I -B "$REPO/docs/research/consensus-13-replay/old_audit_port_v7.py" "$REPO"
python3 -I -B "$REPO/docs/research/consensus-13-replay/whole_suite_mutants_v8.py" "$REPO"
python3 -I -B support/fresh_e463.py "$REPO"
python3 -I -B support/whole_fresh.py "$REPO"
python3 -I -B support/map_route_case.py "$REPO"
python3 -I -B support/race_disposition.py "$REPO"
python3 -I -B support/s4_check.py
python3 -I -B support/catalogue_schema.py "$REPO"
python3 -I -B support/row_register.py "$REPO" "$PREVIOUS_EB08246_REPO" row_register.tsv
```

The shipped checker printed 340 checks, 340 passed; its output compared byte for byte to workflow_check.txt. The fresh replay reported **0 misses**; the older port's only acceptance of a deliberately bad frozen-contract example after regeneration is M23, the known expected case specified in the replay README (the frozen snapshot rejects it). All 16 shipped full-suite replay mutants returned nonzero and each printed a summary; no mutant passed or lacked a summary. The exact whole-suite replay results are in support/whole_suite_mutants_v8.log. No claim that all old scripts from every prior batch were run: this round ran the scripts supplied in the named replay directory, including its full-suite set.

New whole-suite tests (support/whole_fresh.py and .log):

| Case | Mutation | Unmodified suite result |
|---|---|---|
| J16 | A3.3early waits for B8.all; regenerate snapshot, leave catalogue and oracle intact | **Exit 0, 340/340 pass** |
| J17 | A4.3 waits for B8.all; same procedure | Exit 1, 332/340; static checker alone misses it; eight schedule failures detect it |
| J18 | A4.4audit waits for B8.all; same procedure | **Exit 0, 340/340 pass** |
| J19 | Set N[B1].kind to a list | Exit 1, TypeError before summary |
| J20 | Set DECL[B1].ops to None | Exit 1, TypeError before summary |

J16/J18 are graph-only attacks with the snapshot regenerated in the approved test threat model. J19/J20 do not pass the suite; they demonstrate a narrower but real contract defect: a malformed declaration is not given a named rejection, and may be rendered first. All other J-cases cited below are direct static or fixture tests, not whole-suite passes. The distinction matters.

## 2. Previous fixes adjudicated

| ID | Ruling | Exact evidence and test |
|---|---|---|
| P1-08 | **RETURN** | workflow 1092-1135, 1223-1232, 2516-2547, 2620-2627; conversion A3.1/A3.2/A3.3/A3.4, A4.4/A4.5/A4.7, A6; J01-J05, J07-J10, J21, J23-J25, J27; race_disposition. The direct initializer check itself holds, but objective and selection identity do not. See 3A. |
| P2-03 | **CONFIRM** | Conversion 361, 398; S4 185 and 82-86; controlled substitution is no longer identification, and unavailable outside-Diamond items skip only the optional stratum after the protected reference is held. Text comparison against S4, map B4 and shared exclusion rule, not a model test. See 4. |
| INV | **RETURN** | Inventory 18-24, 51, 57; catalogue 1751, 1756-1759, 1778-1779, 1870-1871, 1965-1994; crosswalk 413; workflow 2231-2303. Actual comparison rows lack required model subjects; selected-set and H composites overstate membership. J11-J15 and the actual shipped row/partial-subject tests. See 3C. |
| N10-03 | **RETURN, narrow remainder** | workflow 2444-2476, 2554-2565, 2603-2618; shared 70. The 24 added malformed maps are all named refusals, the original E06/E07/E10-E13 replay holds and a technical attempt can validly exhaust. However J26 rejects a legal terminal-first cancellation precisely because its scorer is BLOCKED (not an attempt). Distinguish a delay from a competing terminal outcome. See 3D. |
| N11-01 | **RETURN** | workflow 1143-1152, 3545-3564; shared 64, 68; conversion 388, 428, 561. J16 and J18 pass 340/340 despite illegal dependencies. J17 static misses it but schedule catches it. See 3B. |
| N11-02 | **CONFIRM** | shared 124; workflow 981 and 993. The current opaque_lock port has exactly opaque_id and explicitly no coverage/count receipt. This is the lock itself, not admission exports; S-09 remains distinct. Read source and checked PORT_SCHEMA. |
| S-09 | **RETURN, narrow remainder** | S1 105, 109, 135 and shared 122-124. The detailed export prohibition is right, but “returns opaque exclusions only” and “returns an exclusion decision and opaque IDs” are still broader than the current release port when read as returns to development. Text audit; exact replacement in 3E. |
| N12-01 | **CONFIRM** | S4 45-46, 66-72, 156. The algebra and 10,000 independent synthetic trials reproduce the invariance; per-presentation recovery can change. Separate unresolved fit specification N13-02, not a reason to retain the old mathematical defect. |
| S-10 | **CONFIRM** | Ideas I23 (ideas 31, 90), conversion 416 and A4.4; workflow 1098, 1105, 1112 and 1116. kl_raw is again a registered profile with both components, and permitted for stage-2 recovery and race. Port equality is checked. Full recipe-chain semantics still P1-08; no claim this treatment works empirically. |

## 3. Defects, ranked by severity

### 3A. P1-08, severe: recipe completion and identity are not preserved

The correction now has sensible direct initializer declarations and an objective registry. Keep those. Its failing cases are not a demand to put actual tensor hashes into a static planner. They are legal/illegal declared instances that the checker can and should distinguish without reading a model. The same issues would make the build specification ambiguous.

**3A1. A continuation is not its last objective.**

Source: shared 65-67 specifically says the confirmation runs the selected complete recipe, stage 1 needs only its own input, stage 2 starts on the certified prior checkpoint. Conversion 388, 408-428, 546-553, 561 and 575-577 require this. workflow 1127 and 2516-2535 represent a continuation by a set including its last-stage profile; kl_then_onpol is optionally added if one other template's objective happens to be kl. The previous stage's success, actual checkpoint and arm identity are absent.

- J02: A4.4arm0=kl, A4.4armN=onpol, selected A4.4armN, confirmation=onpol. The latter starts fresh under INIT.conf, not at the prior selected checkpoint; it drops the first stage. Confirmation, scoring, QUAL, F2 and both transfers PASS.
- J03: A3.2=kl_raw, selected A3.3late, confirmation=onpol. A3.2 itself starts from the selected A3.1 checkpoint. The entire surrounding recovery chain disappears in the fresh confirmation. It PASSes.
- J23: force A4.4arm0=FAIL, choose A4.4armN=onpol, confirm kl_then_onpol. ARM_CKPT can be satisfied by a different producer; recipes_of nevertheless assigns kl_then_onpol from the unsuccessful arm0's declared objective. Confirmation and freeze PASS.
- J09: a KL+raw first stage followed by on-policy has no full staged recipe representation; confirmation offered kl_then_onpol is refused, and onpol alone can be accepted. The text explicitly admits kl_raw and extensions from a named checkpoint.
- J01: the raw-only arm cannot continue at a later registered exposure as raw. The late-stage template already reads conditional raw data, but its profiles are _ARM + onpol without raw. The text applies chronological stages and the extension rule to registered arms, not only teacher/verified arms.

Pure early on-policy is legal and J22 confirms it from its own original start. The defect is confusing that legitimate recipe with a continuation.

**Exact replacement to shared 2C item 9, Recipe identity and Training data (replace the staged-identity shorthand in both):**

> A training objective profile names the data and operations of one stage, not the identity of a whole candidate. A candidate's complete recipe is the immutable ordered start procedure and list of stages, including each stage's objective, coefficients, trainable mask, update and checkpoint policy, optimizer, data-exposure rule and stopping rule. A continuation certificate names the exact passed predecessor stage certificate and emitted checkpoint for this arm, not any checkpoint of the same kind. The selector binds that complete recipe plus the selected endpoint. A fresh confirmation reproduces the complete sequence from its original declared start, in order, with new preregistered seeds; its later stages wait for their own previous certified checkpoint and their own admitted data. A single-stage on-policy recipe is distinct from a recipe that reaches on-policy after one or more preceding training stages. The planning fixture represents each ordered stage explicitly, including its predecessor and outcome; component equality is per stage, not the union across its stages at the first update. No last-stage objective, matching template name or failed predecessor can stand for the complete recipe. An admitted raw arm has a raw continuation profile wherever the frozen stage design permits extension.

Implementation boundary: do not enumerate the cross-product of all stage sequences as new global scalar objective names. Retain the existing single-stage OBJECTIVES/instance_ops, add a small bounded ordered-stage fixture with named predecessor (or use two explicit stage instances for the tests). Validate the certificate chain and successful endpoint. Real exact content hashes, run and checkpoint provenance remain production-gate checks. Positive regression: KL phase can run while its future on-policy batch is unavailable, but the combined recipe cannot yet finish. Negative: J02, J03, J23. Positive: J01 with valid raw continuation, J09 with KL+raw then on-policy (and the actual earlier stages retained). Requiring every stage's data before stage 1 creates a new false dependency; do not implement that.

**3A2. Candidate pool membership is not a selector's decision.**

Source: conversion 575, 388, 611; shared 66. workflow 1121-1125 pools and 2620-2627 post-check verify the training template PASSes, but never verify the candidate's own selector emitted the selection. RECIPE_SEL can come from A4.4, A4.6sel or A4.7sel. J07: block A4.6sel, allow plain A4.4, explicitly select A4.6, confirmation and F2 PASS. J24: block A4.4, select A4.4arm0 while a different producer supplies RECIPE_SEL, confirmation and F2 PASS. Both borrow another mechanism's certificate.

**Exact replacement to shared 2C Recipe identity:**

> A candidate selection fixture binds the registered selector instance, the candidate endpoint it actually selected, that endpoint's valid complete recipe and the selector's successful record. Plain race candidates are selected only by A4.4, enhanced candidates only by A4.6sel, later campaign candidates only by their own A4.7sel version, and recovery candidates only by A3.sel of their own lineage. A different selector passing cannot supply the candidate's selection certificate. An existential fixture may choose one complete eligible route with its actual successful selector and exact recipe; it may not combine the successes of different routes.

Change SELECTION_POOLS from candidate-only lists to candidate-to-selector pairs. The current pool membership is broadly right; the certifying source is missing. Test both directions J07 and J24 with the other selector available. Keep all existing positive plain/guided/recovery cases.

**3A3. The frozen key can be invented; independent awards are still collapsed.**

Source: conversion A5 617 (exact first qualified Qwen recipe), 633; A6 637-643 (per awarded claim), A4.7 611; shared 66. workflow 1130-1135 and 2538-2547. Here the key value `frozen` is a free objective string rather than a previously passed qualifying instance. The displayed positive F1c (3576-3579) supplies an arbitrary earlier objective label; it does not construct a previously successful qualifying record. Both Qwen award replica types point to the same A4.5train, although the two trophies can be held by different versions.

- J04: frozen=kl_then_onpol, A4.4armN unavailable, A4.7 and both enhanced candidates blocked, no successful such chain selected, current formula confirmation KL. QUAL and F2 PASS, both LFM conversions PASS under the free frozen value.
- J25: a valid design in which T4 belongs to KL and T8 to a later verified-only recipe is refused, since both replication keys are the current A4.5train.
- J27: selecting A4.7 in the first confirmation's fixture is rightly refused (it is a successor). But there is no fixture for its own later confirmation. The advertised version test cannot test the very case in A4.7 611. This does not mean all later recipes in production are impossible; it means the declared synthetic version test is incomplete.

**Exact replacement as one small identity contract (not a new global state machine):**

> The family transfer key is FIRST_QUAL's exact successfully scored qualification instance, frozen in F2. F2's fixture binds a named prior qualifying instance and its selected complete recipe; a free objective or an unscored candidate cannot supply it. A later A4.5 instance has its own recipe key, selector, request and receipt and cannot overwrite F2. The T4 replay and fresh replication use the T4 award instance from REPL_TARGET.T4, and T8 replay and fresh replication the T8 award instance from REPL_TARGET.T8, independently; for T5a and T5b use their respective frozen transfer award instances. A bounded two-version test constructs actual prior selection, confirmation, valid score, qualification and F2 evidence, then a distinct later selection and confirmation; it demonstrates different Qwen award recipes and the unchanged original F2 recipe in both family runs. No equality is imposed between unrelated award records.

Bind the rows of RECIPE_KEYS accordingly. The family replica relation is right in intent, but its source must be the award, not an arbitrary current template instance. The negative J04 must refuse or leave F2 open, and the bounded concrete version of J25 must pass. Do not “fix” this by forcing all recipes to be equal, or by writing a free string called prior_version. Hash equality belongs in the gate; successful abstract record identity belongs here.

**3A4. A mandatory source-backed control cannot be dispatched.**

Conversion 393-400 requires the label-only control in A3.1; A3.4 434-436 explicitly runs A3.1 and A3.2's arms on the projected Boole start. Trials M2 (15, 36, 63) and research/batch-10-followup-comparison.md 81 give the reason: a label-only control on the same data and settings as distillation tests the role of teacher distribution targets. This is an experimental control, not a belief that it will work at 1 bit. workflow 1104 permits only kl in both A3.1 and A3.4; J05 refuses teacher_answer_ce. The recovery confirmations also omit that objective. An independent verified answer objective is not a drop-in substitute for the source's same-data control.

**Replacement to A3.1 item 2 and profiles:**

> Run a hard-label-only control on the same screened prompt/response examples, initialization, mask, optimizer, exposures and seed blocks as the corresponding teacher-distribution distillation arm, using the admitted teacher answer tokens as labels and no distribution-matching term. Record the target origin and use exactly the registered teacher-answer CE profile; a separately oracle-verified answer experiment uses its own verified-answer profile and is not this matched control. A3.4 runs the same control from its admitted Boole start. If a control is separately eligible for recipe selection, the lineage's fresh confirmation takes its exact complete selected recipe, including this objective; if registered as control only, its ineligibility is locked before data and recorded.

Permit teacher_answer_ce for A3.1 and A3.4 and for selectable recovery recipes; retain kl. Add the corresponding profile and data/operation tests. Since teacher answer text is an admitted teacher-derived data component, do not require a fresh live teacher comparison merely to execute cached hard-label CE unless its registered stage actually queries that teacher. Conversely don't call teacher labels independently verified answers. This is a local correction to a required arm.

**3A5. A reduced design is a selection, not all of T3.**

Conversion 33 requires every arm in the published T3 design under matched rules; 520 and 561 explicitly distinguish an infeasibility record from a completed comparison. workflow OPTIONAL 1223-1232 lacks A4.4armRaw, despite 561 allowing any arm whose objective data cannot be admitted to close with registered UNAVAILABLE. J21 (RAW_ASM FAIL, raw arm UNAVAILABLE) is refused. A valid teacher-dependent candidate can consequently be held up by absent raw data, even though its own admission is complete. Conversely race_disposition demonstrates A1.5desc FAIL, KL pilot=UNAVAILABLE, later stage=UNAVAILABLE, verified-only candidate: RACE_COMPLETE, A4.4, A4.4audit, **T3** all PASS. This takes the completed-design record to mean all required comparisons ran, which the plan explicitly forbids. The same test with teacher targets apparently valid and the pilot declared unavailable also returns T3 PASS; unavailability needs an evidence reason, not merely a named optional node.

**Replacement to A4.4 and the predicates:**

> Every registered design element, raw-text arms included, has its preapproved eligibility, attempted, valid-cut and infeasibility record. An element with its objective data not admitted may be closed UNAVAILABLE only with its registered reason and the failed or unavailable admission evidence. Such a disposition closes the design accounting of that element; it is not a completed matched comparison. RACE_COMPLETE accounts for every required element and permits a preregistered reduced-design selector on eligible records. T3 separately requires a valid audit of the actual compared set and proof that every required comparison and control of its locked T3 design was performed or ended at a valid precommitted scientific cut; it is not awarded for an absent mandatory comparison. A formally reduced design is labelled by its own design ID and scope, never retrospectively substituted for the original T3. No missing raw or teacher-derived component blocks a different eligible training arm merely to satisfy the trophy.

Register A4.4armRaw disposition (and per-stage applicable records); explicitly test J21 with failed admission, plus the reduced-design case with selection/confirmation reachable and the original T3 not awarded. If the registered pilot is scientifically infeasible for a reason other than unavailable teacher targets, that needs its own approved reason before execution, not a silent label. An optional pilot record must not assert actual comparison completion.

A4.startP6 under J10 can run on the static teacher port while the fixed KL pilot is marked unavailable. It is a *start generator*, and 519 allows parallel building of starts before starts are compared. I do not claim this is necessarily a contradiction: clarify the exception explicitly if the pilot gates comparison arms but not training a P6 start. If the intended rule is every teacher-dependent optimizer update, add the pilot prerequisite to P6 and check independence/cycles. Do not infer it from the word “arm.” Teacher operation per objective otherwise: the bulk profile/port equality checks and teacher-op subtraction tests reproduce; raw-only and independent verified-only arms do not acquire teacher operation permission merely because their template includes it.

### 3B. N11-01, severe: the plain route promise is still not checked for all routes

workflow 1143-1152 names a subset of plain tasks and uses MAP_TRACK to detect relevant upstream work. The earlier E01 and E02 attacks now fail. That is a genuine repair. But the list omits A3.3early and A4.4audit, among other concrete jobs. A4.4audit is not optional map work: it is the independent reserve audit of the plain comparison, conversion 551, 561. A3.3early must start before the race under its own pre-data lock, conversion 388 and 428, and shared 68 explicitly says early recovery does not wait for the race or proxy. The owner wants independently executable branches.

J16 and J18 add a direct pass edge from B8.all onto those tasks and regenerate the snapshot. Neither changes the independent catalogue, and both pass 340/340. The direct static API reports no errors for each. A separate scenario with B8.all blocked (map_route_case.py) shows baseline early recovery PASS versus mutant NOT_RUN, and baseline audit/T3 PASS versus mutant NOT_RUN. J17 similarly causes proxy wait; schedule tests catch that one, while static oracle misses it. There is no model uncertainty here.

**Exact replacement to shared 2C Capability and Scope:**

> The plain-route audit covers each registered concrete job that implements an independent non-map route, including early recovery and its initializer, prompts, on-policy data and update chain; static and proxy readiness; all plain start producers; stages, cuts and their actual plain producer routes; the plain selector and its independent reserve audit and T3 predicate; plain confirmation, scoring and qualification; and the further plain campaign and both transfers. A named map-enhanced branch may have its own map prerequisites but may not supply a hidden prerequisite to any independent plain instance. For each declared route and selected producer, the route's possible mandatory requirements exclude map work beyond B1/B2/B3 and their explicitly allowed screen/parity children. Different legal producers are tested independently, not only through intersection. Every new plain-route task or dependency must be classified in the reviewed route obligations before it can be accepted.

Add A3.3early and its specific auxiliary scopes, A4.3, A4.4audit and T3; check these directly, with a schedule in which B8.all fails and A3.3early, plain audit and T3 are independently runnable. Review other named producer routes in the existing catalogue; use a reviewed finite list of work packages and their route-specific exclusions rather than an ever-longer catch-all name regex. A legitimate selected guided recipe cannot be tested as a plain recipe; keep the separate guided route and source. No production-access proof is requested from this check. Tests J16/J18 must fail the full suite; J17 must fail the static check as well.

### 3C. INV, major: a model subject must be the actual comparison, not any convenient preceding model

There are two kinds of evidence here. Tests J11-J15 deliberately edit the trusted catalogue, not only the graph. They show that the generic model_subject test is a type/ancestry test, not a semantic review of catalogue content. They are not proof that an untrusted runtime can mutate the approved catalogue or bypass the production gate. The defects below also occur in the **shipped** table and therefore require correction even under a perfectly enforced production gate.

Source: inventory 18, 20, 24, 51; workflow 2231-2303; crosswalk 413. This says the task record names its exact subject(s), and a composite resolves exact model constituents. workflow only requires any one subject to have a recognized model class or registered composite, with membership in possible ancestry. It does not prove that it is the model the task is meant to compare. In the following cases, the reviewed rows themselves are wrong or incomplete.

| Task or composite | Shipped declaration, catalogue lines | Defect and required correction |
|---|---|---|
| A1.4 | 1751: A1.1 only | Conversion 254 measures discordance between two fixed files. Include A1.1 and PILOT_PAIR, binding the chosen legal fixed comparator instance (not all possible producers). |
| A2.3, A2.3.boole | 1756-1757: preflight + RTN | S4 sections 1, 2A and conversion A2.3 require actual effective parent, that released package and RTN; A2.3pre is a preflight task with no model output. A recognized RTN alone is not sufficient. |
| A2.3pre, A2.3pre.boole | 1758-1759: parent, configuration check, fixture | Preflight actually executes the release, not the config-check task's status. Name the exact A1.2import.prism or A1.2import.boole output, and retain matching config/parity dependencies and fixture. |
| B4d, B4d.boole | 1870-1871: preflight + RTN | map 283, 291: first damage view compares the same release as S4 with a frozen parent basis. Exact released model and parent are omitted in these rows. |
| A4.1Lf.cov, A4.1Lf.rtn | 1778-1779: one floor | Conversion 448, 455: restoration uses that specific floor and parent. Name both, never the other floor. The retraining counterpart retains its own direct initializer. |
| SELECTED_SET | 1987: arm0, armN, raw, A4.6 and A4.6einit | SELECTED_SET's sole producer is A4.4 (catalogue interface); workflow 499-503 and conversion 551, 561 restrict it to the actual plain compared set. Optional map candidates may not have run. J-partial explicitly has both map candidates absent, A4.4audit/T3 PASS. If construed as all constituents required, the manifest cannot be fulfilled. |
| CLAIM_CAND.qwen | 1978: parent + A3.confirm.boole + A3.confirm.prism + A4.5train | Three alternative claims, not three required model subjects. Workflow's actual port accepts any one candidate producer and shared rule 11 requires claim-specific cohort. With both recovery confirmations blocked, the formula H confirmation PASSes. A conjunctive composite conflicts with the declared independence. |

J11 (RTN alone for B4d), J12 (F0rel.prism redefined as parent only), J14 (LFM2 pin assigned LFM3 inventory asset) and J15 (screen uses LFM3 as its screening embedding identity) all return no catalogue_rules errors. J13 reaffirms the actual A1.4 omission; it writes the same row, not a new mutation. No claim that a synchronized catalogue change is supposed to be detected by the graph-only comparator. These are additional reasons to verify a catalogue row against its task, not just its class.

**Exact replacement rows** (keep existing retention/value flags):
```python
'A1.4': (('A1.1', 'PILOT_PAIR'), False, 'development evidence'),
'A2.3': (('A1.1', 'A1.2import.prism', 'RTN'), False, 'development evidence'),
'A2.3.boole': (('A1.1', 'A1.2import.boole', 'RTN'), False, 'development evidence'),
'A2.3pre': (('A1.1', 'A1.2import.prism', 'FIXTURE'), False, 'development evidence'),
'A2.3pre.boole': (('A1.1', 'A1.2import.boole', 'FIXTURE'), False, 'development evidence'),
'B4d': (('A1.1', 'A1.2import.prism', 'RTN'), False, 'development evidence'),
'B4d.boole': (('A1.1', 'A1.2import.boole', 'RTN'), False, 'development evidence'),
'A4.1Lf.rtn': (('A1.1', 'RTN'), False, 'development evidence'),
'A4.1Lf.cov': (('A1.1', 'A4.1cov'), False, 'development evidence'),
```
The preflight and coordinate checks are still graph dependencies. Where a released artifact crosses an exact lineage boundary, maintain its existing per-release scoped approval; listing it as subject is not an extra flow grant.

**Replacement to inventory 1A model subject rule, catalogue COMPOSITES documentation and crosswalk section 3:**

> A composite specifies whether each named constituent is mandatory, one member of an explicitly typed alternative set, or a member of the exact registered finite set for that instance. A conjunctive parent/child comparison binds both. CLAIM_CAND.qwen binds the effective parent and exactly one independently registered candidate cohort in that claim's lineage, not all alternative formula and recovery producers. SELECTED_SET binds the one plain selector version's actual compared candidate set, with each constituent's exact model and checkpoint certificate and the design's dispositions; an unrun optional enhanced candidate is not a constituent. Map-enhanced compared sets use their own selector and audit registration. A registry is not a model: T6 comparisons bind the exact family-specific admitted entries selected by the T6 registry. For every task that compares or intervenes on multiple models, all required counterpart subjects are listed, not just one valid ancestor. External inventory identities are scoped to their registered purpose and family. For an archive of a child, the archive identity is the exact child and generation; the separately consumed parent archive or paths carry the comparison parent. Gate validation resolves the declared required constituent set, never the union of all possible producers, and checks exact identity, lineage, and purpose before execution.

For CHILD.*.struct and F0rel.* the all-constituent interpretation is appropriate. For X5.* clarify in writing that parent and child path/archive evidence are distinct. The parent identity can be metadata on the sealed child archive; do not force a parent path to be produced by a child scoring job or force later parent paths to delay a child archive. I have not demonstrated a separate graph deadlock for X5, so record this as a clarification within INV. T6_REG is likewise a registry, not one weight set; exact family filtering is a gate obligation, and I do not assert an actual family leak. Use explicit selector/claim alternatives rather than attempting to prove the runtime's byte identity in the planning checker.

Required tests: missing release or parent cannot satisfy S4/B4d's subject schema; RTN cannot silently replace Prism/Boole; a plain-only compared set validates when map arms are missing, and an H-only or R-backed formula claim does not require either recovery lineage. Reject wrong-family pin and wrong-purpose screen identity under the approved subject contract. Treat independently reviewed rows as requirements, not a generated specification. These limited declarations are sufficient; no universal model-subject inference engine is needed.

### 3D. N10-03, minor but blocking: a blocked scorer is not a competing outcome

The original vulnerabilities around a valid scientific result and forced exhaustion, non-string maps, request/receipt/input outcomes, and exclusive H registrations are now materially fixed. Fresh map-type tests (24) all receive ValueError; original replay E06, E07 and E10-E13 hold. race_disposition TECH_AND_EXHAUSTED produces TECH plus OPERATIONAL plus receipt, no QUAL/F2. CANCEL_WITH_PENDING_TRAIN produces a valid owner stop without score. The remaining counterexample is small but the rule is stated broadly.

workflow 2450 defines BLOCKED as “never runs.” Shared 70 says a separately authorized stop may close a live request independently of its waiting. workflow 2561 rejects any forced scorer value alongside terminal_first, including BLOCKED. J26 / CANCEL_WITH_BLOCKED_SCORER forces A4.5score=BLOCKED and terminal_first DISP.a45=owner_stop. It raises ValueError “conflicting events” despite no score attempt or result. An authorized stop with a still-pending scorer is a legal scenario, not an illegal second verdict. This is a false refusal, not an improperly accepted early closure. I am not claiming a new LFM waiting-receipt bypass.

**Exact replacement rule (code change in the conflict check only):**

```python
if k in forced or forced.get(disp_src.get(k)) not in (None, BLOCKED):
    raise ValueError("conflicting events: a terminal-first control and another event on %s" % k)
```

Add J26 as a positive test: request live, scorer blocked, terminal control owner_stop, disposition OPERATIONAL, exactly one receipt, no scientific score or later retry. Keep the refusal when the source is forced PASS/FAIL/INCONCLUSIVE/TECH or the disposition has two explicit outcomes. If the project chooses a fixture vocabulary in which delay and cancellation cannot both be written, it must state that the fixture canonicalizes a pending scorer to omitted rather than silently misdescribe this as a conflict between outcomes. I prefer accepting the explicit blocked case. The exhaustive retry permit ledger and signed authority must still be production-gate tests; this bounded schedule checks ordering, not credentials or consumed retry counts.

### 3E. S-09, minor but blocking: the remaining contradictory return instruction

S1 105 and 135 are substantially correct: restricted records stay in scope; the admission port releases only ID, manifest hash and kept-bytes handle, never excluded identifiers or aggregates under the present contract. S1 109 still says the steward “returns opaque exclusions only.” Shared rule 5 at 122 says the screen returns an exclusion decision and opaque IDs. Neither says to whom, or whether the opaque exclusions are individual records. In a spec written for an execution agent, that is an alternate export instruction. E.g. a developer receives an opaque ID per excluded item; the identities still carry membership, counts and potentially ordering and are explicitly absent from the port. The stricter line wins in an implementation, but contradictory plan text is itself a defect.

Exact replacement of the relevant sentence at S1 109:

> The restricted data steward adjudicates uncertain clusters and records every exclusion decision and its opaque internal ID in restricted evidence. No exclusion record, individual exclusion ID, count or aggregate crosses to development. Only the already registered admission port releases its fixed fields and admitted bytes; failed or unresolved admission releases no training bytes.

Replace shared 122's first sentence:

> The screen runs in the data steward's restricted role; it records its exclusion decisions and opaque identities only in restricted evidence. Its registered releases carry only their fixed admission or opaque-lock fields; the current admission releases no exclusion IDs, match excerpts or protected aggregates.

Replace S1 135's ambiguous sentence about agent raw reads:

> Development agents write and test screen code on synthetic fixtures and never receive protected raw matching evidence. The authorized steward and independently approved restricted reviewers may inspect uncertain evidence within that scope, and retain their adjudication there.

The rest of 105/135 stands. Do not introduce an “opaque exclusions” field or add a public coverage receipt to EXCLUSION.pub. Recheck S1 and shared rule 5 for the distinction between internal IDs and public admission fields. Keep independently approved future release as a plan amendment, not a default.

### 3F. New N13-01, minor but blocking: the CLI uses invalid declarations before its type-first guard

Source: shared 70's type-first and named-failure contract, workflow 1663-1764, 2389-2414 and 2678-2697. The direct API full_check correctly rejects malformed kinds and operation sets by name. But the actual invocation the owner and agents are told to run sorts operation fields and writes workflow.json at 2679-2681 and uses kind as a dictionary key at 2689-2693 **before** calling full_check.

J19 and J20 in whole_fresh show exactly what happens in a real checker invocation: a list kind raises unhashable list, and None operations raises not iterable. Both exit 1 without a summary. These are not broken graphs that passed; they are malformed fixtures for which the promised named refusal and trustworthy generated files fail. The same method-body ordering is present in eb08246, so I count this as newly discovered, not a proven newly introduced regression.

The catalogue itself has a related validation quality gap. support/catalogue_schema.py mutates malformed row shapes. full_check returns a generic string beginning EXCEPTION TypeError for None subjects, None STARTS, None INTERFACES and None output class, rather than naming the invalid row and expected type; the malformed F0 composite does get an appropriate named diagnostic. None passes. This is not a runtime crash or an additional ledger group. A trusted catalogue can contain a human editing error, too.

**Exact replacement to the CLI ordering:**

> Validate the closed schema of N, DECL, the contract and all reviewed catalogue tables before rendering, sorting, hashing regenerated output, walking, or running scenarios. On any schema error print the offending declaration/table, row, field and expected and actual type, mark the static check failed, return a nonzero status and leave previously valid generated output files unchanged. A schema failure is a named rejection, not a traceback or a late generic exception. Do not run schedule or mutation suites on the malformed baseline. Structural/semantic mutation tests on well-typed graphs continue as presently designed.

Minimal implementation shape: move schema(N, DECL, CT) and a type/arity guard for the seven CAT tables ahead of the first workflow.json write and the kinds counter. If invalid, print a failed Static line, a short failure summary and exit 1; otherwise preserve the existing baseline report format and run normal full_check. Reuse existing schema helpers; no new policy mechanism. Validate row types before unpacking or constructing sets. Check direct and CLI entry points on the same malformed examples. Tests: J19, J20 and the five catalogue row shapes; no stale or invalid JSON written, no traceback, named refusal.

### 3G. New N13-02, minor but blocking: S4's fit itself is unspecified

This is separate from N12-01, which is fixed. S4 70 says “fit to the 1-bit model's letter scores a constant additive bias per letter (three free numbers), then that bias and one positive temperature”; it does not name the fitted target or objective. Fitting gold option labels, teacher option distributions, teacher's chosen letter, or matching unconditional letter marginals are different diagnostic interventions. A held-out canonical accuracy of any one is not interchangeable with another. Both the reading row at 156 and the claim of a net paired gain depend on the selected intervention. The fit could even be ill-defined on perfectly separable observations with an unregularized temperature going to zero. The prior specification has the same ambiguity; this is not a regression attributable to correcting the rotation formula.

Computed illustration in s4_check: from four equal logits, cross-entropy has gradient (-.75,.25,.25,.25) if the fitting target is letter A and (.25,-.75,.25,.25) if it is letter B. Opposite fits are possible under the same initial scores. No model data needed to see that the target matters.

**Proposed exact addition after S4 70:**

> Register the fitting estimand before any score inspection: for the primary diagnostic, minimize regularized multiclass negative log-likelihood of the known correct option in each presentation, on the fitting half only, with all four presentations of an item kept together. Let q_l be the recorded four-letter log score, use (q_l + b_l)/tau, with sum_l b_l = 0, first tau = 1 and then a single positive tau shared across all presentations. Freeze finite regularization, bounds on log(tau), optimizer, convergence rule, weighting by item and subject, deterministic tie rule and missing-stratum policy on synthetic fixtures before fitting. Any teacher-distribution calibration is a separate registered contrast, not a replacement for the gold-label fit. The other half's items are never used to choose b, tau or the procedure. Report out-of-fold paired accuracy and log-likelihood for every presentation and the predeclared canonical one. The canonical teacher-only denominator consists of items for which the uncorrected parent is right and the uncorrected released model wrong on that same canonical presentation, fixed before applying the correction; report its size, recovered numerator, both-right and other losses, and paired net accuracy change over all eligible canonical items with a confidence interval. If the denominator is zero, the conditional recovery fraction is undefined, not passed. Resample or analyze paired original items, never the four rotations as independent items. Fit only on admitted D; neither fitted correction is applied to a ruler inference or counted file.

For the threshold at 156, keep the existing quarter and net paired gain decision as the registered diagnostic prioritization rule, not a statistical discovery claim. Define the net point contrast and interval explicitly; if the owners want a positive confidence lower bound rather than a positive point contrast, that is a preregistered threshold choice, not a silent change to the old criterion. Gold CE is my recommendation, not a statement that the original reviewers already chose it. The declared bounds, regularization and solver can be fixed in the trial's reviewed implementation specification within this now-explicit estimand. No need to choose a learning rate for a statistical calibration before seeing synthetic fixtures.

## 4. S4 mathematical correction, independent check

For original answer option k, let r=0..3 index the cyclic presentation and l(k,r)=(k+r) mod 4 its letter index. Write the uncorrected normalized letter log probability as q[r,l]. The correction in S4 70 applies a constant b[l] and a common positive tau. With per-presentation normalizer Z[r]:

```text
q'[r,l] = (q[r,l] + b[l])/tau - log Z[r]
M'[k] = (1/4)*sum_r q'[r,l(k,r)]
      = M[k]/tau + sum_l b[l]/(4*tau) - (1/4)*sum_r log Z[r].
M'[k] - M'[j] = (M[k] - M[j])/tau.
```

Every complete cyclic orbit visits each letter once. Both additive terms are common to all options; positive tau preserves order. Thus the balanced rotated argmax cannot change unless an implementation encounters a tie/numerical issue or violates the single-bias/single-temperature/full-rotation definition. No assumption about the actual logits is needed.

Independent calculation: support/s4_check.py uses 10,000 sets of four four-letter logit vectors with random biases and positive temperatures. Zero rotated choices change. 6,628 individual presentation choices change out of 40,000 (16.57%, purely synthetic, not an estimate of a model effect). Largest pair-difference residual 2.842170943040401e-14. In the explicit example canonical choice moves from option 1 to 0 under an A-letter correction while the rotated choice stays 0. This demonstrates that a nonzero canonical recovery is possible without violating the invariance.

I accept the new S4 3C text and section 6 row 156 on this point. Canonical accuracy is encoding-dependent; it is a diagnostic, not a repair proven to transfer to generative behavior. The cardinality of the protected GPQA Diamond manifest is a different question from availability of outside-Diamond diagnostic questions. Section 8, 185, and conversion 361 distinguish them correctly. Mid-network substitutions at conversion 398 have matched controls and no longer claim a unique lesion. Those confirm P2-03 and N12-01. Do not reopen their resolved portions to fix N13-02.

## 5. Declaration and vocabulary review

support/row_register.tsv is the row-level record with literal declarations, exact table/row identifiers, line references, ruling and plan source. It was built by enumerating the new archive's tables and diffing with eb08246, with explicit review decisions and grouped reasons written in the script. This is not a second independent generated authority or evidence that every historical unchanged row is correct. It includes 258 entries:
- all 29 template profiles, all 3 selection pools and all 10 recipe keys;
- the 33 current STARTS plus the removed aggregate initializer;
- all 28 composites;
- 13 changed output-class rows (11 current additions/reclassifications and 2 removals);
- 30 task-asset rows (23 changes/removals plus seven independently examined unchanged exact-subject rows);
- 18 changed signatures, 16 changed interfaces, 14 changed release declarations;
- all 63 inventory subtype rows, with their exact artifact kinds.

The combined sections below explain the substantive row rulings; the TSV retains per-entry details so the first reviewer can check them without guessing which entries were inspected. An “accept” on a declaration means its stated template obligation matches the quoted plan for the inspected purpose, not that a concrete artifact has been acquired/admitted, or that a future instance satisfies the gate.

### 5A. TEMPLATE_PROFILES, SELECTION_POOLS and RECIPE_KEYS

Accept A3.2 and A3.4b's kl and kl_raw for the specified M3 objectives subject to exact stage history; A3.3early and A3.3late's onpol as individual stages; both per-floor retraining KL profiles; A4.4pilot's fixed kl; P6 fixed KL as its written starting training objective, with the pilot-gating clarification above; A4.4arm0's existing teacher/verified profiles and A4.4armRaw's own raw profile; A4.6/A4.6einit's KL data component with separately registered map terms. These are profile labels, so equal component sets for KL and hard-label CE do not imply equal recipes.

Change A3.1/A3.4 (required label-only), recovery confirmations (label-only if eligible, and complete stage sequence), A4.4armN (raw continuation and exact predecessor), A4.5train/A4.7 and all A5/A6 training profiles when used for staged or versioned recipes: keep valid single-stage profiles, but don't equate their union with the selected sequence. All three pools require actual selector-instance binding. All ten RECIPE_KEYS consumers require exact instance sources. In particular the two family transfers share F2 and each family's replicas reproduce that transfer award; keep that intended relation. T4 and T8 replicas each use their own award package. These are corrections to the abstract recipe mechanism, not reasons to drop an existing objective. See 3A for runnable counterexamples.

### 5B. Initializers, subjects and composites

I accept the exact direct-initializer rule at workflow 2272-2277 and the per-floor split. E30, E30b, E30c, E31 and fresh replay validate wrong, extra, conditional and substituted direct edges. STARTS's 33 current rows have the correct *named prerequisite kinds and sources* for their registered jobs, including the separate RTN/cov retraining starts, the exact proxy PROXY_PIN and engineering ENG_PIN. The original released-file starts point to their own lineage and the continuation starts to checkpoint certificates. INIT.conf is the fresh selected-recipe start; INIT.a47 uses its own later context and receipt; replica starts have their own award packages. Do not remove or relax these declarations to repair recipe identity. The stage and award identity of actual instances needs the bounded fixture repair described in 3A, and actual hashes in the gate.

The new per-floor forward task assets now at least identify their own floor and the retraining assets name their own initializer. The forward tasks need the parent alongside the floor (3C). The proxy pin, engineering pin, parent B1 byte inventory reference, B3.parity's exact inventory, screening model auxiliary, and named local labelling routes match their intended operations. Screening's extra candidate source batch is a data subject, not the model; its named screen embedding model must be exact. The removed Boole on-policy generation and checkpoint context is appropriate, since no actual Boole on-policy recipe is registered. A later change to its recovery design would need an explicit new profile and context.

I accept the conjunctive composites for A2.4adm, family locks and structures, child structure pairs, F0 and F0rel per-release, and family parent archives. The two LFM claim-candidate rows bind the corresponding converted cohort and its own parent. Correct SELECTED_SET and CLAIM_CAND.qwen; clarify the T6 registry and X5 child archive relations as described. The parent archive remains family-specific. The crosswalk is necessary to establish what the plan is promising; its byte equality with a rendering never supplies independent semantic evidence.

### 5C. Output classes, signatures, interfaces and release fields

All changed OUTPUT_CLASSES classifications are reasonable at the lexical class/subtype level: byte inventory as exact parent checkpoint manifest, distinct pinned proxy and engineering model, released comparator (format status from import), and separate restricted replica file and sealed score archive, by family. The two unused Boole on-policy output kinds were removed. In particular a released comparator labelled as such is not thereby certified strict. The inventory 1B rows distinguish raw text, prompts, teacher targets, independent verified targets, unscreened and admitted on-policy batches, panels, H registration types, role/checkpoint/score records and scopes. I found no additional wrong lexical vocabulary pair in the new 63-row table; the actual subject semantics discussed in 3C are not solved by that vocabulary. For the table counts see the TSV. Merely replacing a recognized subtype with another recognized subtype is not semantically validated by set equality; this is why catalogue review remains separate from the vocabulary check.

Changed signature/typed-input/release rows correspond to the per-floor split, model pins, removal of nonexistent Boole on-policy route, A1.7 synthetic text change and specific data ports. A1.7 still measures a training step on the synthetic fixture, as conversion 321-328 requires; its teacher query derives synthetic targets, not access to admitted T. ADMIT_D/ADMIT_VPILOT/X2_FILE and FIXTURE include the split/pinned tasks, and the removed Boole context no longer receives prompt, checkpoint or on-policy admissions. TDATA.race.teacher/onpol gates consult the fixed reference pilot; raw and verified ports remain separately admitted. TDATA.race.raw's conditional link to armN is currently usable under kl_raw but not pure raw; correct the missing late raw profile. The new opaque_lock release exactly matches the present narrowed fields; the S1 conflicting prose must not be used to expand it.

I did not find a further changed row that grants the protected raw test universe to development. This is a scoped observation about the changed declarations, not a production information-flow audit. Exclusive H registration, the two independent H kinds and their one-kind-per-instance fixture tests hold in the supplied regression set. I did not test real role isolation or gate file identity, and the current simulator cannot prove either. The correct fix is to preserve the intended private/isolated contexts and require the production gate tests already written, not enlarge the planning checker into one.

## 6. Response to consensus-13 section 4 and accountability

1. **Direct-initializer and model-subject extension.** Accept the direct initializer fix. Partly reject the model-subject extension as implemented: one valid subject in an ancestor list is insufficient, and the shipped composites do not distinguish exact membership from alternatives (INV). The replacement above states the required identities and leaves instance hash and admission enforcement to the gate. I do not require the approval catalogue to be inferred from the graph.
2. **Per-floor ladders.** Accept the chosen split; the independent forward and retraining source distinction is correct. Do not make one wait for both floors. Add the effective parent as a counterpart to each forward subject record, not another floor.
3. **Vocabulary held in inventory 1B.** Accept the strategy. One reviewed vocabulary is better than two manually drifting copies. Equality of observed vocabulary pairs is a limited consistency check, not proof that a particular artifact uses the right pair, or that a composite resolves the proper model. No second duplicate hard-coded vocabulary requested. Correct the invalid subject semantics and validate row types.
4. **Default selection and existential fixtures.** Reject their current implementation, not the idea of using a default or a named existential. A default is fine for a single unambiguous legal schedule; an existential must choose a complete actual candidate+successful selector+full recipe route. J02/J03/J07/J23/J24 violate that. J04 shows the advertised later-version check can manufacture its first frozen version. The corrected finite fixture must witness the actual earlier qualification and the later confirmation separately.
5. **Restore KL plus next-token loss (I23).** Accept and take responsibility for accepting its removal previously. I23 is source-backed as a hypothesis; the change does not establish that PrismML employed the proposed exact objective or that it improves strict 1 bit. Keep KL+raw and test full stage histories. The separate label-only control source remains unimplemented as an objective in M2 and its Boole counterpart; that is P1-08, not a reason to remove I23 again.

Consensus-13 section 5 acknowledges substantive previous defects. The earlier initializer, profile, recipe-key, map-route and fixture issues were real; the new tests show which of their repairs remain incomplete. I do not find the claim that all *supplied* replay mutants are rejected to be false. The new J16 and J18 were not in that replay. It would be an error to equate the prior replay's complete coverage of the supplied cases with the plan's complete coverage of all required routes.

**Challenge to the prompt:** Asking for “every changed row” is reasonable for the finite tables but is not the same as rereading an entire commit. The obligation catalogue is a reviewed requirement source, not an unquestionable oracle. It is important not to measure convergence with newly added test counts. A schema checker that aborts on malformed data has not passed it; a synthetic schedule that says PASS without a correct instance identity is not a successful experiment. I will neither give a false no-defect verdict nor widen this project by inventing general-purpose formal verification requirements. The problems identified here have consequences under the already agreed plan and finite tests.

**Blind spots:** the generic composite/class schema has no proof of all future concrete asset identities, and the real production gate is not built; the planning review cannot establish privacy or semantic contamination detection. A model's actual freeze, version and checkpoint bytes cannot be verified before generation. The simulation here treats allowed scientific FAIL/INCONCLUSIVE dispositions as valid records only where registered, and uses synthetic PASS defaults as abstracts; none is retention evidence. The exact choice of canonical S4 calibration objective had not been decided by the project. I propose gold-label CE, with teacher-distribution fitting separate. I have not established that these diagnostics predict actual 1-bit repairs or that the full map can be closed. No odds changed.

## 7. Reading ledger and limits

| Source | Reading |
|---|---|
| docs/research/consensus-13.md | Read in full from the supplied archive before testing |
| docs/plans/closure-ledger.md | Read in full from the supplied archive before testing; compared all nine FIXED groups |
| docs/specs/s4-damage-map.md | Requested 2C, 3C, 6 and 8 read in full; also related purpose, models, controls, and relevant 3D, 7 and 9 passages; not a new complete independent reread of all sections |
| docs/research/consensus-13-replay/README.md and all three .py scripts | Read in full and all three scripts executed |
| docs/plans/catalogue.py | Read all requested changed rows, all STARTS and COMPOSITES, diff with preceding archive; not a new line-by-line reread of all unchanged rows |
| docs/plans/workflow.py | Read declarations, registry and relevant checker/fixture implementation in context (including direct initializer, model-subject, profile, selection, recipe key, schema and replay logic); executed whole checker. Not a full reread of every unchanged function and scenario |
| docs/plans/inventory.md | Sections 1A and 1B in full; relevant inventory entries for proxy, engineering and GPQA in context. Not a full reread of all external asset entries |
| docs/plans/shared-rules.md | Relevant 2C item 9, 3 rule 5, claim/role/transfer and source/retention clauses; not full document |
| docs/plans/conversion-track.md | Relevant A1.4/A1.7, A2.3, A3, A4.1, A4.3-A4.7, A5, A6 and trophy/identity clauses; not full document |
| docs/plans/map-track.md, crosswalk.md | Relevant B4, B6, B10/B11/B13, composite and interface passages and rendering; not full documents |
| docs/specs/s1-tool-data-screen.md | 3C through 8 and relevant earlier context, not entire document |
| docs/trials.md, docs/ideas.md, docs/research/batch-10-followup-comparison.md | Relevant M2/M3, S4, I23 and label-only source passage; not full documents |
| Prior eb08246 archive | Catalogue and exact source comparisons for relevant differences; not a full new reread |

All required new rows are captured in the row register; the other documents were consulted as sources of the stated obligations rather than treated as if they had all been reread from beginning to end. Under the project's stringent full-commit closure rule, this is not a complete closure read. That fact independently prevents a no-defect certification, but the demonstrated blocking defects are sufficient to keep planning open. No external paper results were newly relied on; citations to historical research above are to the repository's written rationale and controls, not claims to have reread the original papers this round.

## 8. Convergence instructions for the next correction

Preserve every confirmed repair. Reopen only P1-08, INV, N10-03, N11-01, S-09, and add N13-01/N13-02 as proposed IDs. Fix every subcase rather than declaring an entire group solved because the prior regression is green. The closure review of the changed commit should:
1. Replay every existing script and both new whole-suite map-dependency counterexamples with a fixed catalogue.
2. Demonstrate the bounded two-version and full-stage selection witness, including opposite selector failures, failed predecessor and distinct T4/T8 award identity. Do not add a free objective field standing for a completed prior recipe.
3. Exercise the small subject-contract changes against actual comparison rows and one-of/actual-set membership cases, not just generic class membership.
4. Exercise the unavailable raw/teacher pilot case with reduced-design selection and no unearned full-design T3; verify the required label-only recovery control can be dispatched.
5. Run the blocked-scorer owner-stop case, and malformed-CLI cases with named failure and no invalid output writes.
6. Read the corrected S1 and S4 exact text against its named release and estimand. Retain the now-correct mathematical rotation result.
7. Each reviewer records the six fields and full-read status, with no closure if any defect survives.

These are local fixes to a finite set of already adopted requirements. Do not drop them to make the count smaller. Equally, do not create a new simulation engine to make every hypothetical circumstance “proved” before a specification exists; use the smallest explicit witness for the distinctions the plan itself promises. All seven groups remain blocking, irrespective of severity.

**Final ruling: defects found on e4632b6. PLAN_CLOSED remains unearned.**


## Erratum (consensus 20): checker length and the catalogue schema log

- Line 24: the e4632b6 `docs/plans/workflow.py` has 3,641 lines, not 3,644. The 3,644 is the length of the whole_fresh mutant copy, which inserts three lines (`whole_fresh.log` reports its traceback at line 3644).
- `catalogue_schema.py`, line 18, prints NAMED for any non-empty result, including the checker's generic `EXCEPTION ...` wrapper. So `catalogue_schema.log` labels four of its five cases (NULL_SUBJECT, NULL_START, NULL_INTERFACE, NULL_OUTPUT_CLASS) NAMED for exactly the unnamed TypeError the review reports as a defect at line 236. Read those four as generic exceptions; only NULL_COMPOSITE is refused by a named catalogue error.
