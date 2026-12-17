0d7387dd0b8944a8b09f67b8a55589ce0513bc1e

# 1 Bit Summit: second-reviewer adversarial audit of 0d7387d

17 December 2026

## 1. Verdict and scope

**DEFECTS FOUND. PLAN_CLOSED must remain false.** The checker is substantially improved, but the new request state machine can close an unfinished transfer, the declared information-flow policy contradicts the isolation requirements, and the supposedly frozen obligation catalogue allows removal of critical pass edges. These are not objections to the scientific goals, and do not depend on time, compute or training costs. No model was loaded, trained, evaluated or scored; all executions here were standard-library Python on static repository artifacts and synthetic statuses. No repository changes were made to the reviewed source other than the checker regenerating its own workflow.json in the extracted working copy.

The submitted archive identifies the full hash above in its Git archive comment. SHA-256 of the submitted ZIP: `ee6a348a111310a3a406d65a8c3a345d05455ef0a542984d8ec4c746f30580d8`. Contract SHA-256: `05f2389ccb18664f6f9d786d85114a45f82c9de6a98461880d20a2763487e871`. These verify reviewed bytes, not independently authenticated Git authorship.

**Challenge to the brief:** the unit of approval must be the actual obligation and evidence interface, not the number of negative examples a checker rejects. Two reviews with no detected defects are a governance condition, not proof of absence. A mechanically generated catalogue may capture a mistake as readily as a requirement. The checker must not purport to prove arbitrary model-executing programs correct. Keep the scientific architecture and testable boundaries; do not turn a schedule approximation into an authorization engine. I retain the owner's closure rule.

### 1A. Reading and verification record

All source references below are relative to the submitted snapshot, commit 0d7387dd0b8944a8b09f67b8a55589ce0513bc1e. W means docs/plans/workflow.py; C means docs/plans/contract.py; S means docs/plans/shared-rules.md; A means docs/plans/conversion-track.md; B means docs/plans/map-track.md; I means docs/plans/inventory.md. Line numbers are for this snapshot, not proposed amendments.

- Read in full: W (1,676 lines), C (all hand-written rules; all generated entries in normalized form), consensus-9.md (66 lines), contract.sha256 and workflow_check.txt. C's generated node entries were rendered one row per entry with original line references, operation, role, family, lineage, campaign, output and floor. I examined all 449 rows, not just a count or a sample. The separate ledger renders every generated entry, including all 82 inputs, 61 edge policies, 30 declassifiers, 3 receipts, 4 crossings and 81 kind-owner entries. The ledger is a reading aid, not a sign-off that each contract entry is correct.
- Read in part: S, A and B, every changed passage against the previous snapshot (included as three changed-text files), and the cited operative sections and comparison rulings. I did not independently reread every unchanged line in these three large documents. The earlier round's reading is not represented as a new complete read.
- Read in part: PLAN.md, ideas.md, trials.md, ranked-work.md, ruler-spec.md, inventory.md, S1/S2/S3/S4 specifications and earlier rulings, at the changed passages and relevant rules cited below. Pinned external model bytes, external papers and the complete lengthy historical source register were not re-acquired. This is a plan/checker audit, not a fresh scientific-literature review. I cannot certify every historical numerical assertion or every untouched inventory row. The exact changed-file list and local content hashes are in changed_files.tsv. The prior archived audit script uses the earlier API; the new audit is written against the current API instead of claiming the old one ran unchanged. The ported 28 earlier mutations ran in the shipped baseline. The archived arithmetic did rerun unchanged and matched its archived output.
- Limitation against your full-read condition: the newly changed plan and historical register files were reviewed at their complete changed passages and relevant surrounding sections, not fully reread line by line in their entirety. This is not a clean full-coverage clearance. The counterexamples are independently sufficient to reject closure; they are not a substitute for the outstanding complete reading requirement. No external source failure is asserted here; the submitted source itself was accessible.
- All evidence used for the checker defects is the primary submitted code and plan, not the first reviewer's description of it. Every computation cited has a script and log. No live asset-release or availability claim follows from this report.

### 1B. Baseline and fresh attacks

I executed the requested `python3 docs/plans/workflow.py` in the extracted snapshot. Its output matches the delivered workflow_check.txt byte for byte (baseline.txt). It reports 449 nodes, 1,549 dependencies and 146/146 checks passed.

My independent audit tests 23 fresh mutations under three conditions: original frozen tables, the repository's own derive(), and regeneration of all seven named topology tables (while retaining authored field and status policies when their edges still exist). It also exercises eight baseline failure schedules, role exposure, raw-only training, an unavailable anchor and instance helpers. See audit.py and audit.txt. An incidental exception is explicitly not counted as a named rejection. M09, M17 and M20 are useful negative controls; the checker does reject those variants. M19 causes an exception rather than the promised named schema error. M21 is a stronger version of M09.

I separately ran the actual full shipped suite on seven new altered copies (full_suite_mutations.py and its individual logs). Six passed 146/146 despite the deliberate defect. M14 was rejected by one existing mutation, not the static check.

| Mutation | Full suite | Meaning |
|---|---:|---|
| M01 | 146/146 | T1 no longer needs actual generation |
| M02 | 146/146 | Actual layout no longer needs the byte inventory |
| M05 | 146/146 | Receipt's release field list contains recipe identity |
| M06 | 146/146 | Disposition waits on a trophy as well as its request |
| M11 | 146/146 | T4 may consume TECH instead of valid scientific evidence |
| M13 | 146/146 | Early recovery is held by unrelated proxy pilots |
| M14 | 145/146 | Static closure check becomes vacuous when OPEN is emptied; an existing mutation catches this particular amendment |

The six are full-suite escapes, not merely hypothetical defects. Other fresh mutations below were tested with full_check(), not claimed to have passed the whole suite. The synthetic simulator optimistically assigns PASS to runnable predicates; a synthetic PASS is not an actual trophy awarded by a real evaluator. Where I use it, it is a counterexample to a promised dependency or state invariant.

## 2. Severity 0: execution integrity and information isolation

### P0-01. The disposition authority closes an unfinished second request

**Change.** W88-94, 1042-1091; C366-371 (receipt contracts); S61; A628-632.

Baseline schedule with A5.lfm2.score=TECH produces DISP.lfm2=OPERATIONAL, RECEIPT.lfm2=PASS, DISP.lfm3=OPERATIONAL, RECEIPT.lfm3=PASS, and subsequently A5.lfm3.score=PASS and T5b=PASS. The second disposition was already terminal before the second scorer became eligible. It never changes back. Both comparator and floor scoring can be released on an invalid terminal envelope. This contradicts the independent disposition, retry and ordering contract, not just the desire for better scheduling.

Root cause: W1077-1084 marks **all** requested dispositions operational at one global quiescence, before processing any new receipts or optional completions. Quiescence is not evidence of permanent block. Even a single indefinitely pending owner approval is indistinguishable from exhaustion. Forcing RA_eval=FAIL emits REQ.a45=PASS, DISP.a45=OPERATIONAL and a receipt, with no authority evidence or exhaustion proof. With REQ.lfm2=FAIL the primary scorer still runs, because request registration is not its prerequisite. M06 adds T4 as a prerequisite of DISP.a45 and passes the whole suite, allowing an unrelated award to hold the receipt.

**Replacement for S61 / W request model:**

> A request record is an immutable instance capability, with the target or frozen construction rule, scoring protocol, owner-authorized attempt and retry policy, and scheduled release slot. A primary scorer accepts only the exact live request. A disposition consumes either a valid terminal scored-record certificate of that exact request or an independently authorized terminal operational certificate, whose fault, remaining permitted attempts, prerequisite states and stop authority are verified in the restricted context. WAITING_FOR_APPROVAL, WAITING_FOR_RECEIPT, RETRY_PENDING and temporary quiescence are not terminal. A disposition is set exactly once; no scorer or retry may start after terminal disposition. A receipt is emitted at the registered release slot from that disposition only. LFM3 waits for LFM2's receipt at its primary score, not its conversion, and its own disposition must not be awarded merely because it is waiting for LFM2. No request consumes another's scientific outcome.

Graph: keep REQ as a registration task, but add a per-request public opaque registration capability for the exact training/score submission (registration must not itself disclose result status), signed terminal-control certificate, and scoped attempt state. For LFM3 use its own request as a scorer input plus the LFM2 receipt. Split scheduling from observed evidence: outcome edges are nonblocking observations and must not be included in blocking topological ancestry. Enforce exact allowed deps for DISP and receipt, not merely presence of the two required edges.

State transition oracle:

```
REGISTERED -> AUTHORIZED -> RUNNING -> VALID_SCIENTIFIC -> TERMINAL_SCIENTIFIC
                          -> RETRY_PENDING -> AUTHORIZED
REGISTERED/AUTHORIZED/RETRY_PENDING -> TERMINAL_OPERATIONAL
    only with valid disposition-authority certificate and no lawful pending route
TERMINAL_* -> RECEIPT_AT_LOCKED_SLOT
```

Forbid all transitions out of terminal other than its fixed receipt. A permanently blocked upstream request may be closed only by its rule and scoped authority. Simulate explicit events and enumerate both completion orders; never manufacture an operational terminal at a global fixed point. Test a temporarily unavailable optional producer, pending authorization, technical retry, LFM3 waiting then scoring successfully, two simultaneous requests of the same template and stale receipt ID. The expected LFM2=operational/LFM3=scientific state is distinct from both operational and from LFM2 scientific failure.

### P0-02. Award-triggered replication is not isolated

**Change.** A636, S64, S100 and S124-127; W487-507, 718-730, 1613-1633; C556-571 (replication declassifiers), C1522-1617 (replication role entries), C32-48.

A6 explicitly says that the replication target releases only to a separately isolated replicator, not development. Yet every A6 replay/fresh training node is dev, and its output enters the open strict-file catalogue. The most direct witness is in audit.txt: changing T4 from PASS to FAIL makes A6.replay.T4 and A6.fresh.T4 disappear; on PASS they run in dev. Neither outcome is meant to select a development action. An award's existence, recipe identity, versions, seeds, named cohorts, and execution patterns are all result-dependent. The current model excludes trophies from its noninterference subjects by kind, and exempts any descendant reached via a non-receipt declassifier, so it cannot test this rule.

**Replacement for A6 and C:**

> Create an isolated replication role and namespace, distinct from open development and the scoring account. Each awarded claim uses a uniquely typed private award certificate, with only the replay or fresh-replication worker as the recipient. It receives no per-item outcomes or original score except where the isolated adjudicator needs them for T7. Replica artifacts, timing, manifests and statuses are restricted until the applicable release and exposure decision. The map of a replica may start in a separately approved isolated map context; no result-conditioned replica publication enters open X2 or X4 before release. No fresh agent is provided information beyond the approved package, environment and frozen protocol.

Set all A6 replay/fresh tasks' roles to replicator, add per-claim private X2/archive classes or an authorized release port, and add exact information-flow and award-kind rules. T7's scope remains T4, T8, T5a, T5b. The solution is not to hide the job name while granting the same development account access.

### P0-03. V_audit is admitted in the development context; new selection has no fresh admitted data

**Change.** S101, 116; A264, 560, 610; W227-239, 385-388, 404-410; C57-72, 1738, 4141 and ADMIT_VFINAL declassifier.

W explicitly puts A1.4draw and V_READY in dev. Both V_select and V_audit are allocated through a single ADMIT_VFINAL and its combined membership hash, which is then used by development. S101 says Track A may read V for selection only, while A264 and A560 require independent V_audit unavailable to the selector. A separate scorer role does not protect a panel already generated or allocated in development. There is no distinct reserve-audit admission, independent authoring or panel manifest. W404-405 calls A4.7vdraw a fresh draw and admission, but it just depends on the old ADMIT_VFINAL; F1s.v2 and selVfresh do not require a new admission. The checker cannot distinguish a copied exhausted V panel from a genuinely independent one.

**Replacement:**

> After V_pilot, approve a sampling design without candidate outcomes. Separate generators, memberships, manifests and authorities produce ADMIT_VSELECT.{version} and ADMIT_VAUDIT.{version}. Development receives only the selection panel and its query ledger. The independent reserve-authoring and auditing contexts receive the audit panel; development sees neither its content, IDs, membership digest usable for probing, sampling seed nor result. A selection version binds its exact admitted panel and immutable query schedule. A4.7 draws, screens, admits and locks a different selection panel before its first evaluation, with no overlap with any previously queried selection or audit panel. If an independent regret claim is made for the new selector, give it a new independent audit panel too. A same-panel repeat is explicitly a reused/exposed evaluation, not evidence of independence.

C needs distinct operation and consumption rules for selection, audit, purpose-specific allocation, and query-version locks. ADMIT_VAUDIT must not have any dev consumer. A4.4audit consumes immutable selected candidate inventory and its private panel, never V_READY with both splits. Replace the S101 readership cell accordingly and make F1s.v2 require a version-matched new ADMIT_VSELECT. Test a new version offering v1's data hash and the same-panel seed under a different ID.

### P0-04. H author and overlap steward are collapsed; the broad-claim join can use the wrong lineage

**Change.** S126; W519-535; C32-48, 3032-3127, 320-330, INPUTS CLAIM_CAND.qwen.

H_ALLOC, H_ADMIT and H_CONFIRM share the H role. H_ALLOC has a direct dependency on the private exclusion lock; FLOW permits unrestricted steward_priv -> H. S126 requires independent authoring separate from the sole overlap steward who can read protected universes. A common account role and broad flow grant do not enforce it. This is a baseline defect, not merely M04's edited flow (that mutation also shows H can be made to reach evaluator without violating the closure check).

Second defect: CLAIM_CAND.qwen accepts formula or either recovery confirmation, but BROAD_CLAIM.qwen always joins A4.5score, a formula-only score. When A4.5train=FAIL the recovery confirmation and H confirmation run, and its broad claim cannot even become reachable. When both are present, a bare same-family join cannot ensure the R score corresponds to the H cohort. The plan explicitly requires the same cohort. No need to infer this from external science.

**Replacement for S126:**

> The independent H author receives only a registered endpoint specification, safe task-format definition, power parameters and authoring authorization, never R, candidate outputs, or other protected item universes. A separate steward-private H-screen job receives the authored candidate panel and protected exclusion histories, applies its registered controls and emits a scoped private H admission certificate to the H evaluator. The H evaluator receives the admitted H panel, registered candidate and reference, exact H scoring protocol and independent authorization, never the protected overlap evidence. An H confirmation emits a typed H_RESULT keyed by claim ID, family, lineage, cohort, reference, protocol, panel version and analysis plan. The adjudicator joins this with exactly the required R_SCORE and other evidence types named in that claim registration, on matching identity fields. A claim not requiring R names that fact before data; it cannot accidentally inherit a formula score. Authoring, screening and scoring model subjobs each have their own authorized operations; an optional static author is not permission to use a model.

Use separate H_AUTHOR, H_SCREEN, H_EVAL roles and contracts, and a claim-keyed R_SCORE input with A4.5score, A3.score.prism, A3.score.boole or target scorer legal only for its exact claim class. Add tests with both Qwen lineages present, swapped cohort, no formula cohort, wrong parent, stale H panel, and H author unable to read protected match records. H preserved as a fresh claim-specific assessment, never a tuning panel.

### P0-05. A frozen port's field and scope policy can silently expand

**Change.** S59, 64-65; W808-1010, 1136-1139, 1613-1633; C32-50, RECEIPTS and DECLASSIFY (372-570).

M05 appends recipe_identity to RECEIPT.a45's declassifier fields. The contract's independent RECEIPTS entry still lists only request_id, slot. All 146 tests pass. W991-994 checks only membership in RELEASABLE_FIELDS, not equality with the receipt schema. In the synthetic test receipt_view returns hard-coded fields, irrespective of the actual contract, so the test is not testing the mutated release policy. M23 adds a nonexistent use to F2's recipient list; the frozen check accepts it as there is no reverse exact recipient validation. M16 adds an unrelated recipient and passes on regenerated topology tables. M04 adds forbidden H->evaluator and a consuming edge, and passes after regenerating topology. Closure checks restricted-to-open reachability only; they do not verify that one restricted context cannot read another's protected records.

**Answer to consensus-9 section 4 item 2:** node contracts can represent typed ports *if* the implementation enforces individual output capabilities on each edge, including field-level source, field type, allowed value transformation, purpose, exact recipient instance, release timing and permitted exposure. A node label plus a list of field names is not enough. I reject the current implementation, not the node representation. Never declassify a raw ancestor record or a whole process because one output is approved.

**Replacement code contract:**

```
PortContract = (source_kind, field_schema, transform, recipient_kind,
                consumer_operation, request_scope, release_trigger,
                allowed_observable_trace, disclosure_class)
```

One record per actual exported field or fixed-schema envelope; use enumerated typed transformations, not arbitrary string fields. Cross-check RECEIPT_FIELDS exactly with all receipt export ports, validate recipient equality both ways and forbid source access by recipients. For receipts use a random preallocated opaque identifier and externally fixed release schedule, not a score-dependent ID, content digest or release timing. No receipt can release recipe identity. Admission receipts may grant access only to exact authorized kept bytes; private exclusion identities, rejected membership and protected test-item hashes must not be exposed. For F2, the recipe identity is intentionally result-dependent: only transfer execution receives it under the specific transfer scope and exposure record, never unrelated Qwen recipe selection. Distinguish explicitly the permitted public projection from each restricted source. Matrix constraints include exact H, auditor, reserve, family and replicator read domains, not only whether dev can be reached.

### P0-06. The noninterference check does not establish its own weaker status claim

**Change.** W1612-1634, C34-48, S65; consensus-9 §4 item 3.

The loop varies only restricted tasks and predicates, excluding trophies, requests, dispositions and receipts as appropriate subjects or transitions. When status differs it suppresses the finding if *any* non-receipt declassifier is a common ancestor on a graph walk. Existence of an allowed path does not validate the value or event on a different path. It compares terminal statuses only, not their sequence or existence by time, and simulates all other outcomes as optimistic PASS. M14 makes OPEN empty, yielding a vacuous static check, although the complete suite's N18 mutation catches that specific edit.

**Replace the test claim:**

> Static check establishes allowed named routing at declared field interfaces. The schedule test compares the low-observable projection of a finite event trace for pairs with identical public inputs and authorized release values, varying each high-side outcome, award and disposition, allowed producer identity, arrival order and alternative pending state, including simultaneous high events. Every difference is rejected unless it is the exact authorized release event and fields at its registered scope. A declassifier does not exempt its descendants; after the permitted projection, subsequent low behavior must still agree. Compare within the same release schedule; intentionally released information is explicitly classified as exposure. The production gate separately executes negative tests against actual access and side-channel boundaries with synthetic records. Neither bounded test proves OS isolation.

I accept the division between abstract checker and production-gate trace tests **only** with this restricted claim and a concrete gate acceptance obligation. The static role graph should cover projections and authority at the policy level; the production gate must actually honor them. The current status test is useful regression coverage, not evidence of noninterference. A separate machine or principal for sensitive contexts is a design requirement, not just a role name.

## 3. Severity 1: the checker accepts scientifically or operationally invalid plans

### P1-01. Frozen obligations omit precisely the pass edges that award trophies

**Change.** W177-183, 808-884, 1003-1009; C107-154, 840-848, 3955; S59.

M01 deletes T1 -> A1.2c; the unchanged frozen catalogue accepts it, the full suite passes, and with A1.2c=FAIL T1 is reachable. M02 deletes A1.2layout -> B1, also passes all 146. A31 and A190-202 are unambiguous: T1 needs all three predicates, T1b uses real X0. M22 duplicate pass edge is accepted. W829-832 uses get() and set coercion rather than a canonical required schema. M19 missing lin crashes instead of a named validation error. M18 changes the graph input-kind declaration of PILOT_PAIR while the frozen contract still specifies legal_fixed_file; it passes frozen conformance because W894-920 uses the contract kind without checking DECL's ikind.

**Replacement:**

> The reviewed contract contains the complete normalized dependency set per node (target, relation, evidence kind/scope and requirement ID), not only non-pass edges. Compare graph and contract keys exactly, reject missing, duplicate or unknown fields and edges, and compare actual input kind to registered kind. All mandatory trophy clauses and independent blocking rules have independently authored requirement IDs and tests, not merely a generated edge snapshot. No inference equivalent to a null or empty default may satisfy a missing required field.

Minimum immediate independent rules: T1 requires A1.2import.prism AND A1.2layout AND A1.2c; layout requires B1 AND A1.2build. For every trophy build a truth table with **each** indispensable evidence component missing or invalid and all other components present. The exact contract stores constraints of conjunction and typed sets, not just a list of reachable capabilities.

### P1-02. The mutation replay does not regenerate every generated table

**Change.** C7-17; S59,65; W1141-1151, 1450-1474; consensus-9 §2 item 4.

derive() returns precisely NODES, INPUTS, KIND_OWNER, three tables. It does not regenerate EDGE_POLICY, DECLASSIFY, RECEIPTS or CROSS_SCOPE topology. W1463 consequently preserves original rows that can reject a deletion independently of the purported handwritten invariant. M07 removes required raw-arm evidence, M08 removes the LFM2 receipt from LFM3 score, M16 introduces an unrelated receipt recipient, and M21 swaps both Qwen replication award producers. All are rejected by at least one preserved table or its associated lookup, but accepted after all topology-derived entries follow the amended graph. M07 then allows T3 to be reached with raw arm BLOCKED. M08 allows LFM3 scoring with no LFM2 receipt. M21 preserves the global kind-emitter union while swapping specific claim types.

There is a framing conflict: C14-17 says receipt contracts and releasable fields are written by hand; S59 and the brief say receipt contracts are generated. A field policy and allowed endpoints should be independently authored, not derived from an untrusted proposed graph.

**Replacement for C header, S65 and W mutation test:**

> Report separate mutation layers: (i) original frozen declarations and complete edge table, (ii) all mechanically derived structural tables regenerated, with independently authored policy fields, exact mandatory edge requirements, allowed endpoint identities, role partitions and typed schemas unchanged, (iii) independently authored policy mutation tested against owner/ruling requirement oracles. List the generation provenance of every table or field. A graph-derived topology equality check is not an independent rejection. A thrown exception is not a named rule failure. A malformed table must fail with a named schema error. For a new edge with no authored policy, default deny rather than inventing a valid policy.

The audit's all-topology mode intentionally gives broken edges plausible policy entries to demonstrate a worst-case amendment, not to propose that this is a lawful production update. Require a second negative suite in which each owner requirement is independently applied to the candidate plan. Do not claim an oracle can prove the correctness of arbitrary simultaneous edits to itself and the policy. The approved contract hash binds actual reviewed bytes, rather than an in-memory object; the current test API intentionally permits changed in-memory CT and compares the file hash, which cannot authenticate that object. Label those runs simulations of candidate amendments.

### P1-03. A TECH outcome can be declared valid done evidence

**Change.** C238-351; W868-884, 1029-1031, 1459-1471; S60,72.

M11 appends TECH to EDGE_POLICY[T4,A4.5score]. All 146 checks pass. The simulated T4 is reachable when A4.5score=TECH; the shipped checker never validates the policy's allowed statuses or its reasons against a closed terminal-state taxonomy. This is not an accusation that a real scorer has awarded a trophy. It is an unhandled policy mutation that contradicts the explicit no-invalid-score rule.

Replace with validation independent of the editable edge list:

```
valid_done = {PASS, FAIL, INCONCLUSIVE}
optional_done = valid_done | {UNAVAILABLE}
assert statuses and set(statuses) <= valid_done_or_named_optional
assert policy.reason_id in approved_requirement_ids
assert source.kind is authorized_scientific_evidence_producer
```

UNAVAILABLE requires an explicitly applicable optional-disposition certificate, and never gives the evidence a required scientific predicate needs. No done edge into an approval, admission or lock even if a table row is added. Retain a separate valid-record flag and artifact/evidence payload, not a status that callers choose. Change the synthetic harness to exercise these rules. A scorer that ran correctly and found poor quality emits valid evidence, not TECH. In the baseline A1.3rel.prism=FAIL still makes RULER_INTEGRITY/T0 reachable; this can be correct for a valid low score but not for a failed integrity test. Define the distinction explicitly at the record level.

### P1-04. Operations and campaigns can be simultaneously re-declared against the rules

**Change.** C57-100, 193-226; W936-970, 1183-1212; S62 and D2 at S204.

M03 swaps A1.2c's RA_ref for RA_data and regenerates NODES; accepted. M12 removes the core integrity requirement from the score rule and from the A1.3tern edge; even the frozen node table accepts it, and scoring is reachable with RULER_INTEGRITY_CORE=FAIL. No per-operation campaign contract exists beyond the declaration being compared. MODEL_OPS is derived from OP_RULES; removal from both sets or reclassification must not silently deauthorize a real model operation. OP_ROLE constrains 17 of 45 operations, but does not assign a role to replication training or separate protected generation/authoring. Scope declarations also use null as a wildcard (see P1-06).

**Replacement:**

> Declare primitive operations from reviewed work, not from whichever prerequisites already exist. Each primitive specifies whether it loads, runs, trains or evaluates a model, allowed execution principal, exact campaign type, allowed asset classes, inputs, outputs and required capabilities. A composite task is the union of its real mandatory primitives, with explicit alternative subtemplates for optional actions. Its campaign authorization must match the operation and the instance, not merely any authorization node. A catalogued rule cannot be weakened without a cited owner requirement change or an independently checked correction.

Separate model executions of a local byte-only codec from fwdFix, teacher generation, student generation, teacher target scoring, rule-based answer verification, fitting, intervention, scoring and annotation. Independently pin exact RA per operation/template (A1.2c RA_ref, not RA_data). Add the production gate's actual approval, environment and toolchain capability as a direct registered execution requirement. Do not award execution permission by model-task count.

### P1-05. A same-family floor is not the same artifact floor

**Change.** C205-208; W1180-1187, 664-710; B443-444; S70.

M10 replaces CHILD.qwen.sites's floor with B3 and adds B3 as an ancestor. Regenerated frozen node table accepts it because the floor is registered for qwen. The plan says each child map uses its own exact artifact's floor, never its parent's. A same-family wrong child poses the same problem. There is no distinction between subject-of-measurement and parent reference at the checker floor layer.

**Replacement:**

> Floor capabilities name (subject artifact hash, effective graph hash, dtype and execution mode, data split and version, reconstruction procedure, numerical tolerances, protocol version), and the floor kind (parent, child, comparison). For a child intervention, require that exact child's floor and compatible hook identity; a parent floor is a separate required reference when the comparison needs it. Floors cannot be interchanged by family, shape, label or hash alone. A role-specific measurement never validates another coordinate basis.

Encode exact subject-dependent floor rules in the independently authored catalogue. All per-file B11s need both validated references; all child discovery, closure and path proofs rest on exact child parity and floor. M10 must be rejected even when its node table is regenerated.

### P1-06. Claim, lineage and version types are still too coarse

**Change.** W894-931, 1094-1134, 417-434, 487-507, 519-535; C INPUTS, KIND_OWNER, RECURSIVE, 2860, 3386-3409, 3634-3658; S68-72, D15; A55, A636.

M21 swaps REPL_TARGET.T4 and REPL_TARGET.T8's two producer alternatives, retaining T4 and T8 pass prerequisites and updating topology. The regenerated checker accepts because both produce awarded_qwen and every emitter still appears somewhere. A claim reference must not get another award's identity. M09, swapping just one, is correctly rejected by the union check; this is why the two-way mutation matters.

join_ok returns True for a wrong artifact and cohort, and for two empty records. complete_set accepts a duplicate universe and a FAIL certificate; version_chain accepts two roots in one lineage and two successors at the same version. Those are runnable helper witnesses, not allegations about an unbuilt production gate. The helper omits required fields and checks the consumer's voluntary subset. It cannot stand in for the plan's actual typed joins.

PRED_F and both PRED_R inputs allow the current scoring template as a producer. There is no previous-instance or pre-score registration rule in RECURSIVE (it registers ARM_CKPT and RECIPE_SEL only). In the instance data, current candidate score could masquerade as predecessor unless the gate enforces D15. Folded lineage and many formula packing jobs use lin=null, which does not reject a wrong explicit lineage when one side is absent. The text already specifies strict separation, but the catalogue must make it executable.

**Replacement:**

> Each certificate kind has a closed required-field schema, version and subject type. Required scope fields cannot be omitted and null is permitted only for a specifically enumerated neutral asset or multi-scope gateway. A replication-claim certificate has a unique claim ID and award kind (not awarded_qwen for two distinct claims). An evidence join checks exact claim, family, effective parent, file hash, lineage, split, cohort, recipe/map version, required lock, authorization and producer-instance identity for that kind. The sealed predecessor is a previously registered immutable evidence ID or the lineage anchor; the current cohort and any post-score reassignment are inadmissible. An explicit variant of a folded anchor has its own lineage. A branch has a distinct branch identity; it cannot create two roots or two records at the same branch/version index. Reject unresolved evidence, duplicates or missing members using an independently constructed universe and the expected outcome type. A certificate's status does not replace its payload.

Test duplicate universe, empty universe when prohibited, wrong artifact and cohort even with matching shape, wrong branch root, colliding version, same-current-score as predecessor, replay against wrong claim, and explicitly neutral vs unknown scope. Use a version-aware instance DAG rather than skipping recursive producer edges unless the induction base and registered predecessor requirements have been established. If branching is desired, make its ancestry a DAG over unique branch/recipe IDs; do not simply forbid scientific branching.

### P1-07. Family-independent requests are not enough; comparator registration and audit scoring order have holes

**Change.** A43, 616-632; W425-428, 463-484, 509-517; S61 and D14.

T6's registry must be dated and frozen before any challenger score. With T6_REG=BLOCKED, A4.5score passes. The graph offers no pre-score eligibility certificate and T6 may later be made reachable when registry and comparator score exist. T6 registration must not block unrelated confirmation, but a comparison registered after challenger score is not the original T6 hypothesis. The correct rule is timestamp precedence and a pre-registered comparator population, not a new dependency that holds every A4.5 score hostage.

The same baseline with REQ.lfm2=FAIL shows AUDITSCORE.lfm3 reachable even though the primary LFM3 scorer cannot run. Audit-only scoring is expressly permitted of an otherwise unscored artifact. The current inputs admit every strict-file producer, including A5.lfm3.conv. A child audit can thus score the identical primary artifact before the primary transfer attempt is legally released. It need not leak to development to invalidate the literal scoring-order claim. S61/A632 explicitly distinguish early *parent* audit from primary score, not an earlier score of the same converted primary member. This is a scope ambiguity with a concrete bypass path; it needs resolution before closure.

**Replacement:**

> At submission, declare T6 eligibility by a dated comparator registry certificate or NO_REGISTERED_COMPARATOR. The latter permits unrelated scoring and never awards T6. No challenger already scored before the valid registry is retrospectively eligible for confirmatory T6. Comparator retrospective analyses remain explicitly descriptive. For audit-only evaluations, the evaluator checks artifact/cohort identity and a separate scope: a primary cohort member is not eligible for an audit-only score before its primary request's lawful terminal disposition and applicable order. A parent generation under the D14 exception is not a student score. An audit-only score never becomes a counted score simply by matching the file bytes; canonical archive reuse requires the exact frozen score protocol and applicable preregistration.

Require F2 and typed family lock/claim IDs at every applicable target scoring contract; preserve the ability for LFM3 to execute independently of LFM2's quality once the real receipt exists. Do not require T6 success, LFM2 score success or family-map closure for that.

### P1-08. Raw-text and on-policy recipes are not faithfully representable end to end

**Change.** S116-120; A426, 541-562, 569-576, 610, 624-628, 636; W261-314, 350-378, 411-415, 449-462, 499-505; C64-66, 193-208.

The raw objective exists explicitly, including a legal admission path with no generated targets. Yet ADMIT_TGEN is mandatory by train's operation rule and A4.4armRaw requires A4.4pilot, which itself requires ADMIT_TGEN/A1.5. Baseline with A1.5desc=FAIL: ADMIT_TRAW=PASS, ADMIT_TGEN absent, A4.4armRaw absent. A4.4armN always reads the generic teacher-target data, so an extended raw objective cannot consume its own declared raw admission through that template. A4.5train and all replication and transfer training always require generated targets, regardless of the selected recipe's objective. A winner chosen on raw text may not be silently converted to a different loss or admitted corpus in confirmation.

On-policy recovery's text calls for the current student's generated prefixes, pinned teacher's target scoring, screen and then backward. W265-277 and 295-307 register the original initializer or selected A3.2 checkpoint, a generic gen operation and teacherQ; the screen is only declared embed. This has no explicit typed per-update current-student predecessor chain and no teacher-on-exact-prefix scoring event, unless gen is being asked to silently mean both. If each training batch uses the previous student's output, the prior checkpoint cannot be the original initializer indefinitely. Fresh confirmation of an on-policy recipe must regenerate the same declared process, not reuse arbitrary cached rollouts. The graph also lacks a corresponding explicit formula-side on-policy loop when such an objective wins the race.

**Replacement:**

> A recipe's frozen objective and schedule expands into a registered typed sequence of primitive run templates before any training. Raw text, teacher-distribution distillation, verified-answer supervision, and on-policy distillation have distinct admission and operation requirements. Use an objective-neutral baseline specification and synthetic sanity checks; teacher-dependent pilots cannot be prerequisites of a raw-only route. At every on-policy iteration, a frozen current-student checkpoint and admitted prompts generate a fresh batch; the batch is screened for protected descendants before it is reused or placed in a shared cache; the exact frozen teacher scores the approved prefixes and positions under its own authorized operation; a target certificate binds the teacher, student checkpoint, generation settings, prefix/position, cache and descendant admission. Training consumes only that batch and emits the next checkpoint under the locked update rule. The same objective-specific sequence applies in later stages, fresh confirmation, replication and target transfer. An unsupported objective on a target is a recorded operational failure, never a covert replacement.

The order of teacher scoring and screening must follow a frozen data-flow boundary; scoring before screen is permissible only inside the restricted quarantine with no protected descendant leaving it. Define the actual selected objective's schema, CF minimum legal data and model operations. Test raw-only admission independently, two sequential on-policy batches, rejected middle batch, wrong current-student hash, stale teacher prefix, and a winner whose confirmation uses the same objective. No need to train a model to test these contracts.

### P1-09. Full released-file gauge bypasses the required child parity

**Change.** B283, 290-291, 441-444; W539-550, 664-710; C1898-1938, 2243-2267.

The generic B11.rel correctly depends on CHILD.rel.struct, which supplies the exact child's floor; the special B11.rel.prism and .boole used to award MAP-GAUGE merely use ATLAS, A2.1cfg, D and B3. Their declared floor is B3. With both A2.3pre tasks forced FAIL, both special B11 and MAP-GAUGE remain reachable, although released-file runtime preflight failed. This violates B443's exact child parity and own student dictionary/intervention condition. It is distinct from M10, which changes a generic child's floor.

B4d and B4d.boole take B4p as done (including UNAVAILABLE) without BASIS or any exact parent-dictionary certificate. When B4.basis=FAIL, B4p is UNAVAILABLE while both B4d are reachable. B283 describes a frozen parent dictionary only; a missing basis cannot support that measurement.

**Replacement:**

> Eliminate the duplicate B11 implementation for named publishers. MAP-GAUGE joins two B11.rel instances with explicit PrismML and Boole verified artifact IDs and the exact frozen denominator. Each passes child parity on that artifact and requires the applicable parent atlas and both floor/reference certificates, as any other B11 does. A missing coordinate or runtime check blocks only the affected artifact. For each B4 first-view site, require the matching frozen compatible parent BASIS and its measurement protocol. If the basis is absent, publish NATIVE_ONLY or UNAVAILABLE with the measured structural coverage, not a dictionary damage result. A distinct native first-view diagnostic may run and its label cannot satisfy dictionary coverage.

Do not require the parent's complete map; preserve all legitimate early diagnostics. If a common atlas is incomplete, show exact coverage and keep MAP-GAUGE open where its complete registered evidence is absent (S70). MAP-1BIT's registered coverage and partial audit labels must remain separate from MAP-CHILD closure.

### P1-10. Completion checks still combine templates instead of complete immutable universes

**Change.** A560; B375, 411-444, 486; W379-388, 574-600, 625-644, 688-715; C SITE_COUNT, PRESENT; S68-72.

M07 demonstrates loss of the raw-arm record once derived tables follow the graph. RACE_COMPLETE consumes six done templates, not a closed set of every registered arm, treatment, seed and stage under design version. A later-stage UNAVAILABLE is treated as a generic optional status even if a particular arm was required to continue. The graph has no typed complete design evidence kind. Analogous role-set, site-set and all-item joins have only template pass dependencies in the abstract graph. B13 and every child role set consume a closed *site* universe but lack an explicit independent closed *contribution/role obligation* inventory analogous to ROLE_INVENTORY on Qwen. MAP-FIRST's node only depends B4p and D10, without the independently frozen 56-site universe. SITES.qwen exists and can be made a prerequisite. A role or site may have many legitimate parts and an exact ledger needs structural components outside the nominal sites. A count alone cannot define them.

**Replacement:**

> Freeze the complete design, site, operation, contribution, path and claim obligation universes separately from the evidence submitted to satisfy them. Each enumerates expected IDs, required evidence type, matching scope and allowed disposition for that particular element. A complete-set receipt binds the universe hash and exact validated records; missing, extra, duplicate, invalid, wrong-version and unresolved required evidence rejects completion. Optional nonexecution is accepted only if that exact design element's registered cut or infeasibility rule authorizes it, never from a template-wide exception. RACE_COMPLETE, ROLE_SET.{subject}, ALLSITES.{subject}, PATH_COMPLETE.{subject}, MAP-FIRST and every full-map predicate consume these exact joins. A partial atlas is a different kind and cannot satisfy a complete-set predicate.

Use the existing plan's real-evidence doctrine, not a new burden to discover unknown semantic concepts in advance: freeze structural obligations and provisionally unresolved components, refine inventories under a new declared version, preserve the old inventory and all coverage denominators. A new discovery cannot erase an unresolved obligation by redefining the denominator. LFM and child inventories are architecture-specific, not 56 hard-coded entries.

### P1-11. Qualification, T8, fixed ordering and exact transfer certificates

**Accept the scientific correction; change implementation and one sentence.** A55, 608-609; S216,236,242-246,319,325; W417-444. Primary normative source: docs/research/rulings-2-comparison.md §9 (guardrail row); later D6 threshold ruling supersedes the earlier five-point-gain rule.

The round 2 ruling explicitly says anchor and predecessor, not full-precision parent, for the 3-point per-task safeguard. D14 sets the 70% floor. For the historical mean 58.24, imposing parent-minus-3 on each task gives at least (58.24-3)/58.24 = 94.8489% point retention before statistical bounds. The submitted prior arithmetic.py reruns exactly. A student with constant 75% retention and a very weak canonical floor can meet this threshold without being close to the parent on every category. That is the chosen first-transfer gate, not a claim of near preservation.

I accept lower confidence bound at 70%, anchor/predecessor guardrails, and no weaker substitute for an unscorable anchor. I also confirm T8 uses the same guardrail wording (A37 and A55). But A55 says T8 stays eligible meanwhile if the anchor is unscorable while W432-434 correctly requires ANCHOR_F and PRED_F for T8 award. Audit: covariance score TECH, A4.5score/T4/T6 reachable, QUAL/T8 not. "Eligible" must distinguish testing the direct contrast from a trophy award.

**Exact replacement for the two disputed sentences in A55:**

> T4, T6, candidate training and scoring remain eligible meanwhile. T8's direct contrast against the pinned parent is measured on any valid confirmation independently of the anchor; the T8 award remains OPEN until its separately required D3 item 2 anchor and predecessor guardrails are established. An absent anchor does not change the direct contrast or invalidate its report.

QUAL is a generic predicate with no declared output certificate kind; F2 consumes its PASS, with no typed first-awarded selection input or independent ordered-submission rule. M15 adds a T8 dependency to QUAL and passes frozen check. This violates D14's explicit no extra trophy prerequisite. Replace F2's input with `FIRST_QUALIFIED_FORMULA`, an immutable private adjudicator record containing the exact passed cohort and recipe, denominator, anchor, prior predecessor, allocated test error, ordered submission sequence and both target specifications. "First" means every earlier eligible request has reached a lawful terminal adjudication; a slow earlier unresolved candidate cannot be bypassed by a later finishing one. Predeclare operational disposition and slot policy; do not hide a skipped earlier candidate as a nonqualifier. Do not require T4, T6, T8 or the whole map. For a later version, use a separately typed request and never overwrite F2's primary record.

LFM scoring and qualification need the same exact frozen Qwen evidence, not only a family name or F2 status. At transfer test time join the Qwen cohort with the target cohort, its calibrated protocol and exact parent denominator; define whether uncertainty uses independent or common seeds and correlated item evidence. Retain not-worse, equivalent and better as distinct labels and the joint both-target claim as intersection-union with independently allocated individual claims. The historical power figures 34 and 27 runs for s=4 agree with the archived arithmetic but are planning approximations; actual design uses frozen estimator, pilot variance, alpha and correlation.

### P1-12. Scheduling freedom and actual run admission are not fully checked

**Change.** W99-116, 1154-1220; C155-188, 227-236; S63, 81-92, 204; A388.

M13 adds A4.3 as a pass prerequisite of early A3.1 and all 146 checks pass. A388 explicitly starts recovery from its own admitted start, locked training assets and campaign, independent of proxy pilots. SCHED_FREE scans Track B prefixes only. ABSENT does not name this unrelated Track A dependency. It is an unnecessary block and violates the owner's ability to win independent trophies by valid paths, not a resource objection.

Every simulated authorization is created from D1 and D2; S204 requires actual approved specification, owner launch, installed gate and scoped resource/seed/retry authority. S91 says no model job until that gate exists. PLAN C165 says the production gate is tracked as a named task, but W has no separate production-gate node; STEWARD_READY, EVALUATOR and AUDITOR_READY are narrower boundary checks. All RUN_AUTHORIZED templates need an explicit named GATE_READY for the approved plan, actual campaign-specific frozen specification and launch evidence. No model job is being run by this simulator, so this is a catalogue/text discrepancy rather than evidence of a real authorization leak.

**Replacement:**

> Maintain three orthogonal relations: mandatory successful capabilities, blocking scheduling prerequisites, and allowed information flows. Scheduling constraints cite a scientific or operational reason for each blocking edge. For independent branches, check the existence of valid schedules with the other branch absent as well as absence of prohibited paths. Distinguish a guaranteed prerequisite across all alternatives from a requirement that holds for a particular recipe or selected producer. Optional and diagnostic inputs must have explicitly lawful alternatives and terminal reasons, not a global quiescence heuristic. Preserve one independently reviewed production gate readiness certificate; every actual model invocation requires its exact approved version, concrete campaign SPEC_APPROVED and owner's launch authorization. Simulation readiness grants none of these.

Add absence cases for early recovery vs proxy/main race, raw vs generated data, each family vs unrelated release/other family, native map vs dictionary, and T1 independent of model quality. Do not make all dependencies optional merely to satisfy a scheduling test.

## 4. Severity 2: remaining contradictions and scientific reading rules

These corrections are not separate new scientific tracks. They make existing scope and acceptance rules internally consistent.

### P2-01. Permitted reading before PLAN_CLOSED, and the reserve table

**Change.** S92, 101; consensus-9 §1; S63 and D2. DAY0_DRAFT_READY currently permits writing build specifications. Consensus-9 expressly forbids that until PLAN_CLOSED. An agent reading the day-zero rule alone could start writing an executable specification before this adjudication. V's table authorizes only Track A selection; the separate V_audit context is specifically required to measure regret (A1.4; see P0-03).

Replace S92's first two sentences with:

> PLAN_REVIEW_READY permits reading, checking and correcting the planning repository, including adversarial synthetic tests of the planning contract. Before PLAN_CLOSED it permits neither a build specification nor execution of a build task. After PLAN_CLOSED, DAY0_DRAFT_READY permits drafting specifications and synthetic fixture design; DAY0_BUILD_AUTHORIZED additionally requires the exact build specification approved by both reviewers and the installed verified toolchain. The closure certificate binds the exact plan and contract version. An amendment reopens the affected approval, and cannot silently inherit an older closure.

In S101 replace "Track A, for selection only" with "Track A may read only admitted V_pilot and V_select under their registered use and query rules; the independent reserve auditor alone reads V_audit and its results. The steward administers allocation and exclusion privately. No audit result enters selection." Neither change relaxes the isolation rule.

### P2-02. Inventory text still implies that the freeze releases quality

**Change.** I21-22 versus S100, D14 and A5. The phrase "No score visible to Track A until lock F2" implies the freeze permits visibility. It does not. The target parents' previously allowed audit and F2's controlled release of qualifying recipe identity are distinct.

Replace the first two sentences of the Notes cells of both rows:

> F2 authorizes the frozen transfer, not visibility of target quality. The separately authorized parent-path audit is the only pre-F2 target scoring exception. Score evidence stays in the evaluator and adjudicator; Track A receives only the prescribed opaque receipt and the authorized transfer recipe interface. A later separately authorized disclosure is logged as exposure and cannot preserve an untouched confirmatory lineage by assertion.

I28 has one extra table cell: the notes on no substitution, file identity and stored Q1_0 need a single Notes cell. Join the two note cells with a semicolon. This is a small defect but material for a prospective table parser.

### P2-03. Diagnosis is not identification

**Change.** docs/specs/s4-damage-map.md:130, 153-154. S4's runtime comparison threshold is a useful compatibility gate, not proof that a different artifact was loaded. A discrepancy can occur at the same bytes under different numeric policies. The existing row declaring that mean cosine under 0.5 proves layers "do not line up" is too strong; low aggregate cosine does not identify a cause, unique feature map or incompatible swap at every hook. A task-dependent decrease need not localize damage to ability-specific weights; co-adaptation, length and text mixture are confounders. S4's own earlier section 6 explicitly says a substitution is not a unique cause.

Replace line 130's final sentence:

> Below that gate the registered runtime-parity check fails and the probe stops pending diagnosis; compare raw artifact bytes, exact runtime revision, dtype and kernel policy, and matched token inputs. Do not infer a different artifact solely from numerical disagreement.

Replace the Reading cells of lines 153 and 154:

> Low aggregate agreement on the measured panel; test exact-hook and stratified coordinate compatibility before using hidden-state matching. The matching arm remains eligible.
>
> Observed domain-conditioned activation disagreement. Compare matched length, tokenization and prefix strata, then test the proposed depth by held-out controlled intervention. This prioritizes a diagnosis, not an established localization.

Accept the reworded line 152 and the numerical-policy diagnostic on line 155, subject to those limitations.

### P2-04. Sign-level novelty is not established

**Change.** docs/ideas.md:52 (I44). The new wording correctly distinguishes finite legal perturbations from uniquely owned weights and includes matched controls. The appended claim "which no full-precision study can produce" is not supported by the evidence cited in that row. A full-precision reference study can define counterfactual legal quantization interventions.

Replace that clause with:

> Recording the role response to a perturbation of a specified packed sign and scale policy measures sensitivity in that actual constrained representation. It may guide a registered training arm if it predicts repair better than matched controls; neither novelty over full-precision counterfactual analyses nor a uniquely assigned role is claimed.

### P2-05. Review status is not asset verification

**Change.** I5, I7, I11. The revision adds four distinct evidence axes in the introduction but step 1's single enumeration conflates them. An acquired, verified but quarantined dataset has more than one of those statuses at once. The same artifact can be admitted for structural inspection but not training.

Replace I11 with the schema in section 6 below. Retain I12-14: early acquisition does not mean admission, offline verification is required, substitution is prohibited. This is not a claim that any currently unverified external asset can or cannot be acquired today.

## 5. Independent catalogue dispositions and consensus-9 adjudication

### 5A. Catalogue entries

The separate file `contract_entry_ledger.tsv` records every generated entry, including its line and (NODES) actual direct dependencies, and `nodes_compact.txt` offers a readable view of the 449 nodes. `catalogue.py` recreates the generated-table ledger and handwritten-rule counts. No row should be deemed independently certified merely because it appears in that output; the generated ledger checks structure and makes the review auditable. A count or matching hash is not an independent source for the normative policy.

| Generated catalogue | Entries | Disposition |
|---|---:|---|
| NODES | 449 | Change: include direct mandatory pass edges from independently authorized obligations; P0-02 to P0-04 and P1-04, P1-05, P1-09 give role, operation, authorization and floor counterexamples in concrete rows. Do not re-freeze the table until those are corrected. |
| INPUTS | 82 | Change: per-purpose producer ports, admitted raw vs generated data, per-request and per-cohort binding, exact claim/role/site joins (P1-06, P1-08, P1-10). Exact input identity matters as much as owner kind. |
| EDGE_POLICY | 61 | Change: endpoint-specific allowed states and independently specified mandatory observations. P0-01 and P1-03. A generic terminal label is insufficient evidence. |
| DECLASSIFY | 30 | Change: each field contract needs type, origin, purpose, object scope, timing, who can read it, actual serialization, and negative release checks, P0-03 to P0-06. The admission and exclusion receipts deliberately do not declassify item references. |
| RECEIPTS | 3 | Accept intended two-field envelope and recipient design; reject terminal certification and unrestricted registry mutation, P0-01, P0-05. |
| CROSS_SCOPE | 4 | Change: explicit source and target artifact/claim instance, family/lineage, data field and reason rather than template crossing alone, P1-06/07. The deliberate Qwen-to-family recipe/structural adapter interface stays. |
| KIND_OWNER | 81 | Change: producer eligibility is not authority to satisfy an arbitrary same-kind input, P1-05/06/10. Match immutable binding, lineage and semantic purpose; exact role, file or panel identity is essential. |

This is a catalogue-wide review of obligations, not a claim that 449 detailed task-specific implementations exist or were validated. In particular, there is no justified positive independent certification of every unaffected template's semantics, or of the external source claims used by all of them.

### 5B. Hand-written normative rules

| Rule (C) | Checked against | Ruling |
|---|---|---|
| ROLES, OPEN, RESTRICTED, ALL, FLOW (32-48) | S2C.9, S3, D7, D13, D14, B13 | Change. Closed set is correct direction; add independent replication and hold-out allocation/overlap roles, reserve private allocation, scoped evaluator/audit principals and invariants that cannot disappear if OPEN or role partitions change. P0-02/03/04/06. |
| RELEASABLE_FIELDS (49-50) | S2C.9 and decision-specific release restrictions | Reject global allowlist as sufficient rule. Field names allowed for one port are not permissible for another. P0-05. |
| OP_RULES, DATA_OPS (56-95) | A1.1-5, A3-6; B3-13; S3 rule 5 | Keep teacher, admission, proxy, codec, calibration, family and scoring distinctions. Change empty fwd, generic floor, generic training/packing implications, H and audit locks, raw and generated objective alternatives, exact score protocol. P1-04/05/06/08/09. |
| MODEL_OPS, REQUIRE_EXCEPT (96-99) | D1, S2C.9, A1.3 | Keep isolated parent establishment exception; derive execution class from independent operation effects, not a mutable complement of pack. Explicit static raw-byte access only, actual code execution checked. P1-04/12. |
| CONDITIONAL (100) | D8 | Accept stipulated D8 effective-parent conditional purpose, subject to verifying the concrete terminal decision record. NOT_APPLICABLE is not generalized to other requirements. |
| RECURSIVE (102-104) | A4.4, A4.7 and S2C.9 | Accept both named later-version chains, with actual base, predecessor, monotonic version, cut/selection protocol and acyclic evidence ancestry. A later recipe must not consume its own unissued certificate, P1-06. |
| PRESENT (108-153), ABSENT (156-187) | A2-6, B1-13, D1-D15 | Keep the listed scientifically justified positive and negative obligations, except where they rely on an insufficient template proxy for the actual obligation. Add the mandatory and independence cases shown in P0-01, P1-01, P1-07/09/10/11/12; keep explicit blocking separate from observation/capability. |
| SITE_COUNT (189) | B2, B8, B13, D12 | Accept Qwen's 28+28 arithmetic; not sufficient for a complete set. Family and child inventories from exact graph, no global fixed count. P1-10. |
| CONSUME, CONSUME_EXEMPT (193-203) | S3 rule 5 and A3 | Keep separation between administrative handling and model content use, but handling is still role-bound. Define all direct and port-transitive reads and exact split; raw and on-policy alternatives, fresh panel admission P0-03, P1-08. |
| FLOOR_NODES (205-206) | D12, B3/B11/B13 | Change from same-family label to exact subject/implementation, hook, precision, cache and panel; P1-05/09. |
| OP_IMPLIES, OP_IMPLIES_EXEMPT (207-208) | A1.5, A1.7, A3-6 | Accept exceptions for verification and throughput which do not produce a candidate; enforce actual packing before use, not an assumption that all training operations yield one deployable file. |
| TRACK_B_PREFIX, TRACK_B_ALLOWED, SCHED_FREE (209-211, 227-228) | A3.1, A4.4-7, B5/B13 | Preserve independence of nonmap work. Prefixes are a convenience, not the authority. Add early recovery and independent family, native/dictionary and publisher branches; P1-12. |
| OP_ROLE and NODE_ROLE_PIN (213-225) | S3 and D7, D13/D14 | Correct many protected rules; missing replication and actual roles for allocation, port projection, H author/screener and typed child work. P0-02/04/05. |
| OPTIONAL (230-236) | B4/B6/B7, A4.1-4 | Accept intended optional branches, not blanket automatic UNAVAILABLE when globally quiescent. Apply particular registered alternative or scoped terminal disposition, P0-01, P1-09/10. A result that requires a missing basis or label is not a successful semantic closure. |

The handwritten present/absent lists contain 160/119 pairs respectively, not a complete normative account of every positive/negative requirement. The difference between “listed requirements hold” and “every required fact is listed” explains why M01 and M02 pass despite the frozen catalogue. The registry and mutation tests require a source-of-authority review, not only a syntax review.

### 5C. Consensus-9 section 3, replacement text

| Area | Decision |
|---|---|
| Contract | Change. Retain separate independently reviewed obligations, but no shared omissions, unchecked rule modifications, or permissive generated field definitions. P1-01/02/04. |
| Requests and receipts | Change. Pin and enforce exact request state; no quiescence-as-terminal. P0-01/05. |
| Information flow | Change. P0-02 through P0-06. Keep the protected raw manifest in steward context and do not send reconstructable references to development. |
| Family map | Accept intended early isolated family work, no selection feed; change exact identity, label/role obligations and per-family ports, P1-05/06/07. |
| QUAL | Accept scientific correction to 70% lower bound and anchor/predecessor guardrails. Change certificate and T8 sentence, P1-11. |
| Family scope | Accept instantiation principle; family labels do not suffice for a concrete artifact join. P1-05/06. |
| Replication and archives | Accept per-claim replication and archive binding intent; change isolation and evidence interfaces. P0-02, P1-06. |
| H | Change. Separate allocation, exclusion, execution and claim adjudication; bind exact cohort, family and lineage. P0-04. |
| Admissions | Accept typed per-purpose evidence principle; implement raw-only route and fresh descendant and reserve versions as specified. P0-03, P1-08. |
| Race and reserve | Accept independent once-only reserve audit and fresh panel principle; change actual graph, regret denominator coverage and complete-design join. P0-03, P1-10. A common observed candidate set estimates regret only within that set, not regret across unscored arms. |
| Recovery | Accept separate lineage, anchor and predecessor intent; change exact certificate type and raw/on-policy reachability, P1-06/08. |
| Map | Accept exact ledger and separately named semantic uncertainty; change basis, parity, exact joins and I44. P1-09/10, P2-04. For detection-adjusted widening, a negative search bounds only the registered detectable missing mass, not the existence of all semantic features. |
| Optional steps | Accept attempt or legitimate unavailability, change quiescence handling and dependent diagnostics. P0-01, P1-09/10. |
| Registers and specifications | Accept historical non-operational precedence, disposable logs only, and newly qualified teacher and S4 reading text. Change remaining interpretations P2-03/04; this is not an independent reread of every historical evidence source. |
| Inventory | Change, section 6. |

### 5D. Consensus-9 section 4

1. **Yes, T8 guardrails.** The same D3 item 2 anchor and predecessor requirements apply; no invented parent-minus-3 rule for QUAL. The direct T8 parent contrast is different from the eligibility of the trophy award. See P1-11. This is supported by the actual ruling and not just the consensus description.
2. **Declassifier nodes: conditionally acceptable as representation, inadequate here as enforcement.** A node with independently fixed typed ports, exact schemas, per-recipient projection and runtime release enforcement can represent the same semantics as a port graph. One need not multiply all graph nodes merely to draw ports. In this implementation a node-level permitted relation and globally allowed field name do not enforce the port semantics; M05 and M23 demonstrate the gap. Keep nodes if their actual outputs are typed and enforced. P0-05.
3. **Noninterference split: accept only after correction.** Static/synthetic status equivalence in the repository and real content, identity and timing variation in the later production gate are suitable separate layers. I do not require the current planning-only script to run a real model, fabricate a filesystem isolation layer or certify physical timing security. Its own status comparison misses different observations and scopes; the stronger future tests cannot justify a misleading present pass. See P0-06. Specify exact low-event observables now.
4. **T7 scope: accept.** D7 and A6 restrict the claim families to T4, T8, T5a, T5b. Rungs and T6 are not silently added. Cross-platform numerical compatibility remains a separately named claim. P0-02 is an implementation contradiction, not a proposal to alter which trophies count.

### 5E. Consensus-9 section 5

I accept the listed previous errors as errors. The previous arithmetic reran unchanged, including the 94.8489% example. The old mutation scripts invoked a different API; this commit includes the 28 ported mutations and the new baseline really runs them, but I do not claim the port is a mathematically identical independent test of all previous observations. Verification of the present commit shows that the previous defects were not fully eliminated: disposition now exists but is prematurely terminal, floor fallback was removed but wrong same-family floor still passes, closed roles exist but replication and reserve authority remain misassigned, explicit producer ports exist but claim and cohort matching remains incomplete. The missing positive pass-edge obligations, missing regenerated field checks and overbroad optionality belong on the next defects ledger. This is more precise than restating an old allegation that the exact former buggy path still exists.

No change to retention or complete-map probabilities follows from these static checks. Scientific success and the ability to award it honestly are separate questions.

## 6. Inventory: proposed exhaustive asset-class and evidence schema

**Decision: change I5-14.** This is a closure prerequisite explicitly acknowledged in consensus-9 §6. It is not enough to append the names of several packages, or to choose precise training data, a hardware stack or a labelling model prematurely. The schema must be closed before the plan, while admissible concrete instances can be acquired and approved later. Separate the physical asset from the manifest, the authority to read it and the evidence that it was actually used.

Paste the following normative text after the inventory introduction:

> Every invocation declares an immutable manifest of its complete inputs and outputs, including transitive executable dependencies and non-file service or hardware identities. Resolve each input to a concrete asset of exactly one registered class and typed purpose (or a separately registered composite containing its constituent classes). The independent class registry enumerates required and alternative fields, permissible producers, concrete consuming task templates and operation ports, allowed role and family, required/optional cardinality, validation and invalidation rules. Unknown class, unknown field, unregistered consumer, wrong purpose or scope, unadmitted input, unvalidated executable dependency and unexplained substitute fail closed. An asset's acquisition, verification, admission and discovery status are independent; no single enum collapses them. Absence of a candidate is not a failure of an independent branch. A specification can choose an implementation inside an already registered interface; a new class or permission requires a planning amendment.
>
> Required universal fields: immutable asset-instance ID, class/schema version, producer and creation or upstream identity, provenance and ancestry, immutable content identity (hashes of files or a versioned manifest of exact constituent hashes), byte sizes and encodings where applicable, license/rights decision where applicable, family/architecture and lineage/split where applicable, operating scope, trust and quarantine state, approved read/execute operation, allowed roles, producing and consuming instance IDs, approval and verification evidence, and invalidation dependencies. For external assets use repository revision or release identity plus verified local hashes; for generated assets use exact producing invocation, input hashes, configuration and random-state identity. An expected hash not yet available is UNKNOWN, not verified; a generated output receives its hash after it exists, not in advance. Class-specific absence is represented explicitly, never by an unrestricted wildcard. Protected content and guessable hashes are stored privately; cross-boundary handles and manifests obey the field contract in S3 rule 12.
>
> Each asset records independent states: discovery/identity (unverified, evidenced, disputed); acquisition (not staged, staged, unavailable); verification (not verified, verified against declared evidence, failed); admission per purpose and scope (pending, admitted, denied, revoked). Quarantine is a custody condition, not an admission result. Verification does not grant use. Revocation invalidates dependent unexecuted authorizations and requires explicit adjudication of already produced evidence.

Minimum closed classes and mandatory extra fields below. The exact template expansion from this list to every declared consumer port must be generated and reviewed independently of the graph before PLAN_CLOSED; writing a family label does not finish that crosswalk. Some classes hold several files with one typed manifest; this does not make them interchangeable.

| Class or distinct subtypes | Mandatory additional fields | producers and consumers / requiredness |
|---|---|---|
| Parent checkpoint, effective parent, released comparator, strict converted, strict recovered, ternary diagnostic, nonstrict diagnostic | architecture graph, exact shards, format, tensors and aliases, physical vs logical count, lineage anchor, runtime exceptions, parent effective hash, packer version; for strict artifact verified sign/scale contract | I model rows, B1/A1.1/A1.2import/A2.4adm, all native parent and packed file consumers; each named subject required for its own job, comparator optional only where plan says |
| Model configuration, tokenizer, vocabulary/special tokens, template, generation config | exact files, native graph semantics, template mode, hashes and parser, compatible parent | B1, A1.1/A5 pin, every tokenizing, generating, scoring and audit operation for that subject |
| Runtime source, codec, executable build, numeric/reference library, toolchain, dependency lock, kernel/device configuration | full source pin, patches, compiler flags and dependency DAG, ABI, dtype and kernel, OS/hardware identity, reproducibility test | B3/A1.2build/A1.3build, numerical, raw-code and model jobs; exact actual stack required, compatible alternatives only under scoped approval |
| Evaluator/harness/scorer, BFCL executor, parser and safe execution environment | dataset and scoring protocol, adapter, execution tools, isolation-policy test, timeouts and error policy, no external credentials in repo | steward and evaluator install/build, all R/H scoring, official vs diagnostic distinction |
| Protected R item universe and exclusion index | eligibility, split, extraction and representation, ordering, benchmark versions and pass rules, private full membership, protected detector/index | RULER_ITEMS, EXCLUSION_LOCK; all admission screens and scoring via restricted identities only |
| Source corpus and raw accepted text | source-level provenance and rights, documents and token intervals, source IDs, dedup/exclusion protocol, admitted membership | A1.5, SCREEN.static/SCREEN, raw objectives; independent of generated-target admission |
| Prompt pool and admitted prompt batches | source/author/generator, rights, template, purpose, exact prompts and split | A1.5, A5 prompts, D/V/H/engineering generation where specifically allowed |
| Teacher response cache, teacher probability/logit cache, independently verified answer target, on-policy student rollout | effective teacher and student identities as appropriate, exact prefixes/positions, sampling and seeds, tokenizer/template, independently verified answers and checker proof, generated descendant screening and batch admission | A1.5gen/desc, A3.3, A4 and A5 per admitted objective, never generic certificate |
| Data-generation recipe and template; verifier/oracle and model-assisted screen | source pin, algorithm and seed, callable interface, dependencies and evaluation data; oracle evidence of correctness and independence; detector version and sensitivity | own generators A1.5, verifier arm, SCREEN/B2.screen and D/H support; optional tools only with lawful validated alternative |
| Detector negative/positive controls, restatement/near-copy challenge and duplicate-index assets | expected labels, membership provenance, detector test and power, independently checked thresholds | S1 and stewardship, never training unless a distinct independently screened allowable split |
| Calibration T, engineering fixtures, proxy-small-model data, reserve pilot/select/audit | distinct admitted manifests, split/panel purpose, format strata, exact reference version, sample universe and draw rule, query budget; for selection audit privately allocated and single-use | A1.4/A4 calibration, A4.3/A5.check350, reserve contexts separately; no generic V or T substitutes |
| D map discovery, label-validation, effect-weight, causal, development, site/role/path-coverage and widening panels | explicit per-site/family/subject split, corpus strata and sampling law, detection sensitivity and disjointness, held-out manifest | B2-B13, permitted D development slice to A1.4, no training on D text |
| H private authored items, overlap screen, admitted H panel and claim-specific registration | private authorship context, reference lock, disjointness, exact claim/cohort and protocol, single-read ledger, restricted result output | H author/steward/evaluator/adjudicator independent; only broad claim and no selection |
| Dictionary/feature/transcoder asset, optional label-model asset, coordinate adapter | dictionary source/training split and model hash, exact hook and widths, basis/hypothesis identity, coordinate and coverage proof, label provenance | B4-B8, B11/B13 family and child paths; native route distinct when absent |
| Native rebuild, role/site universe, wiring/atlas, intervention/coverage certificate, floor/parity result | exact artifact, graph/hook, implementation and numerical policy, baseline panel and uncertainty, semantic status and expected obligation IDs | B1/B3/B5/B8/B9/B11/B13, MAP predicates, X4 only declared development-safe projection |
| Packed file/checkpoint plus restart artifacts | raw weight/scale hash, optimizer and sampler state, RNG, training counters, provenance, failure/continuation policy | A3/A4/A5/A6, stage and selection certificates; never cross-lineage by suffix alone |
| Experiment and recipe registry, cut/design obligations, selected recipe/version, confirmation cohort | immutable candidates and arms, data/configuration/code/seed manifest, selection and cut policy, independent seed streams, estimator and multiplicity | F1/A3/A4/A6, frozen family transfer; private award evidence not casually visible |
| Score artifacts, comparator registry, anchor/predecessor and request/disposition certificate | exact file/cohort/denominator, runner protocol, per-item evidence privately, uncertainty/margins, version and lineage, scoped attempt state; explicit allowed terminal control | evaluator/adjudicator, all trophy/rung/transfer predicates; receipt projection not a scientific result |
| Path replay/trace, residual-removal evidence and predicted interventions | exact archived output tokens/termination and prefix states, artifact/role/subject, protocol and coverage universe, isolated scope | B10 and family/child paths, no output to development dictionaries or effect weights |
| Replication replay and independent cohort input | exact awarded claim, approved checkpoint/recipe and protocol, isolated context, seed independence, replay vs fresh designation | A6 and T7a/T7b, no open development access |
| Actual campaign authorization, approved specifications, installation/production-gate readiness, signer/principal and launch record | plan/contract version, exact permitted operations and read/write scope, resources and seed policy, attempt/retry counter, stop authority, approval identities | every applicable invocation; static analysis authorization not model execution |
| Manifest, opaque release receipt, operational log and evidence retention record | schema and declassifier port, recipients and approved fields, fixed slot and exposure policy; retention classification and exact evidence references | all output ports; restricted evidence immutable under plan retention, disposable logs separate |

For final admission, require a validator to enumerate ALL declared input ports, not just model operations. A zero-input task still declares its executable stack and authority. Require positive cases for native-only mapping, unavailable optional comparator, independent raw-text source, per-family transfer, and generated descendant with a new immutable hash. Require negative cases for unknown class, missing executable dependency, alternate model silently substituting, same family wrong artifact, invalidated approvals, wrong operation/split, protected reference leakage, stale cache, unapproved raw weight load, a purported optional input hiding a required field, and an unverified upstream hash used by inference. Record which tests verify independent completeness of the schema rather than merely validating example manifests against themselves.

## 7. Questions, untested hypotheses, and scope

1. Which exact observation alphabet can an untrusted development job see (including scheduled launches, request queues, output artifact names, visible errors, exit codes, elapsed time and resource contention)? The abstract graph may ignore most of these but the plan needs a private release boundary and explicit guarantees. Fixed-slot release and independent owner decisions are not magic constant-time execution. P0-06's low trace policy should define the disclosure model before the production test is designed.
2. Are all optional training and map branches genuinely optional in their own context? In particular the family/child semantic discovery branch using LABEL_TOOL needs a documented alternative or an explicit open semantic result if the label model is not available. Native-only structural work should not wait on a label model. Do not equate missing label evidence with a closed semantic role.
3. Are error rates calibrated for every potential claim, not just per-test marginal power? The joint-power illustrations in the map are conservative sufficient allocations via the union bound: with m equally protected tests, marginal power 1 - .1/m suffices for at least .9 joint power. At m=56 this is .9982143, at m=32 .996875, at m=48 .9979167 (arithmetic.txt). The actual role/path count can be much larger; independence is not assumed, and conditional detection power does not prove semantic completeness. If the full family of claims cannot be enumerated, the completeness estimand must remain bounded to the registered measurable obligations.
4. What is a candidate's earliest qualifying *submission* when multiple campaigns finish out of order? P1-11 fixes the principle; implement a private ordered request ledger and registered adjudication of skipped, exhausted and withheld attempts, not an order determined by observed benchmark outcomes.
5. The static checker can validate declared capability/evidence invariants, not prove that a running model job obeys them. A production-ready installation must prevent undeclared reads, output channels or process execution and verify actual measured inputs. The user expressly forbids model runs here, so no operational isolation guarantee is claimed.

Hypotheses worth retaining: map-guided finite grouped-sign repairs might discover failure modes missed by output divergence; test against matched magnitude, curvature and random controls without promoting prior maps into test leakage. Unchanged high-level scientific odds are not evidence against trying. Typed ports and exact artifact claims are likely to improve auditability, but the implementation itself needs independent negative oracles, including mutations of handwritten assumptions, not an expanded count alone.

Blind spots: every changed passage was reviewed where it affected the issues above, but not all text of the long plan and historical registers was reread in full. I did not independently acquire every public asset or reverify every cite to outside research or candidate availability. The external registry is therefore not certified. This limitation fails the requested full-read standard; I report it rather than label the incomplete reading complete. All stated code counterexamples and their cited local rules are independently reproducible. A model run is neither required nor permitted to settle them. No claim that an untested tool will work, no cost-based exclusion, and no proposal to relax the owner's closure condition.

## 8. Ruling

**Defects found on 0d7387d.** Reject PLAN_CLOSED on this commit.

The review records six severity-0 groups, twelve severity-1 groups and five severity-2 groups; several groups contain multiple independently observable defects. The known inventory gap remains open. The exact archived baseline passes 146/146; six deliberately broken copies also pass 146/146. This proves that the passing baseline is insufficient evidence of convergence. Preserve the scientific decisions that survived review, correct the new defects, and require the same-commit independent review the owner ruled. This report grants no build-specification, execution or scoring authorization.

