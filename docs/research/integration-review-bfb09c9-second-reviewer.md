# 1 Bit Summit: independent closure audit, bfb09c9

Commit in the supplied Git archive: `bfb09c9d8826dbe27f8d808a563d3887cafae4d3`  
Archive SHA-256: `0420a8b8325109339a10091006d837cee5802617bc51ead84964376f6658103b`

## 1. Ruling and convergence ledger

**Defects found. Planning remains open.** The science plan remains the agreed plan. The approved separation of planning validation from production enforcement remains correct. I am not asking for another general-purpose checker rewrite.

| Required field | Independent finding |
|---|---|
| Previous defects resolved | **20 of 29**: 17 of the 24 earlier entries, and 3 of the 5 first-reviewer entries. The individual verdicts below identify them. Resolution means the previous defect's specific repair is accepted at the planning level, not that its eventual runtime implementation has passed. |
| Previous defects remaining | **9**: P0-05, P1-04, P1-05, P1-06, P1-08, P2-03, INV, S-03, S-04. |
| Regressions introduced | **1 additional**: N10-01, the newly stated H-only claim option has no corresponding execution route, and the new claim-registration rule contradicts the retained allocation rule. Deficiencies introduced as part of a still-open repair are counted with that repair, not again here. |
| Newly discovered defects | **7 additional**: N10-02 through N10-08. Their IDs and evidence are below. These include old defects newly identified, not necessarily introduced by this commit. |
| Total outstanding | **17**: 9 remaining + 1 regression + 7 newly found. These are remediation groups, not counts of individual failing lines, and are not a count of all possible bugs. |
| Full-read compliance | Read the named changed plan texts, spec, ledger, consensus and workflow source in full, with I44 and its crosswalk as the requested scope in ideas.md. Parsed and compared every generated contract entry. Did not manually reread every entry of generated tables as independent semantic evidence, every unrelated changed PLAN.md line, or the entire unchanged repository/research backlog. Thus I do **not** certify the stronger whole-commit full-read condition for PLAN_CLOSED. See section 6. |

There is genuine convergence: the previous full-suite failure witnesses now fail the shipped suite, the baseline scheduling repair removed the global quiescence bug, the scientific and private role dispatch design improved, and twenty explicit defects have confirmed repairs. But 190 passing checks are not a sufficient certificate. Three independent, concretely broken versions of this new checker also produce 190/190 and exit zero.

The 29 ledger entries are the denominator this round. Do not compare 17 outstanding groups directly to the previous review's counts by severity, which used a different grouping. Track the same IDs and retain aliases for new regression tests. There is no permission to disregard a defect because its severity is lower.

No training, inference, model evaluation, model download, score inspection beyond existing public research fixtures, or external credentials were used. All executions were static or synthetic Python tests.

## 2. Reproduction and limits of the evidence

Source paths in this report refer to the supplied commit, not HEAD. Abbreviations for line citations: W = `docs/plans/workflow.py`; S = `docs/plans/shared-rules.md`; A = `docs/plans/conversion-track.md`; B = `docs/plans/map-track.md`; I = `docs/plans/inventory.md`; Dmg = `docs/specs/s4-damage-map.md`; L = `docs/plans/closure-ledger.md`; C = `docs/research/consensus-10.md`. Every link or citation is to repository evidence; no new external paper is treated as read for this audit.

### 2A. Baseline and prior attacks

- Executed `python3 docs/plans/workflow.py` from the extracted repository; exit 0. Captured `support/baseline.txt`; byte comparison with `docs/plans/workflow_check.txt` succeeded.
- It reports 533 nodes, 1,788 dependencies, 456 requirements, 144 mutations in the two-layer scheme, and 190/190 checks.
- Replayed unmodified prior scripts. `arithmetic.py` exits zero and reproduces its prior log byte-for-byte. The unmodified old `audit.py` and `catalogue.py` do not complete on the new API: derive now needs the contract argument, older rule-table names were removed or moved, and CROSS_SCOPE is absent from the old catalogue's assumed set. These are adapter problems, not accepted attacks. The failure logs and original scripts are included.
- Ported the old audit to the current API, retaining attacks on their original intent. The old audit now rejects M01 through M22 both as submitted and with regenerated snapshots; M23 is rejected as submitted and erased by intentional regeneration, as it should be. The port includes changes for shifted table locations and the role-table attack (M17); it is not a claim that only the old helper was touched. Exact script and log included.
- Ran the old full-suite mutation program on this commit, unmodified. All seven previously problematic full checker invocations exit nonzero. M01: 187/190; M02: 188/190; M05: 189/190; M06: 189/190; M11: 188/190; M13: 188/190; M14: 95/190. Its wrapper exits zero because it prints its outcomes rather than propagating each deliberately broken subprocess's exit. The individual logs are preserved.
- Regenerated and compared all seven present generated snapshot tables: NODES 533; DEPS 533; INPUTS 114; KIND_OWNER 114; EDGE_POLICY 74; DECLASSIFY 50; RECEIPTS 3. All match the submitted snapshots. The full tabulation of entries and source lines is attached. This verifies generation/conformance, **not independent semantic approval of every row**.

C19-21 is substantially supported by these replays. I accept C41's correction: the earlier all-topology M19 path failed in my adapter, not in the target checker. It was not valid named-rejection evidence. C42 is also correct about my prior full-read limitation. C28's assertion that the hand-written rules cannot be weakened by a contract edit or re-declaration is too strong, as the new examples establish.

### 2B. New attacks, results measured rather than assumed

The `fresh_attacks.py` script tests each mutation with the frozen snapshot and then with the shipped derive function regenerating the snapshot tables. Zero errors means accepted by full_check, not a successful actual model run. `supplemental.py` adds direct simulator probes.

| Attack | Deliberate defect | Frozen errors | Regenerated errors |
|---|---|---:|---:|
| X01 | Bind RECEIPT.a45 to the freeze release schema | 0 | 0 |
| X02 | Give the private audit panel an extra alias under a general admission port | 6 | 0 |
| X03 | Qwen confirmation uses the race training-data port | 4 | 0 |
| X04 | T4 fresh replication uses T8 replication data | 4 | 0 |
| X05 | Remove score operation and direct run authorization from A4.5score | 3 | 0 |
| X06 | Remove D1 and D2 from RA_ref | 2 | 1 |
| X07 | Remove role-test floor and the corresponding mutable operation-rule floor requirements | 1 | 0 |
| X08 | Unknown B1 node kind and no closure edge | 3 | 1 |
| X09 | Register full-precision parent score as an emitter of candidate R evidence | 2 | 0 |
| X10 | Remove all nonrecursive producers from confirmation data | 4 | 0 |
| X11 | Narrow legitimate T2 scientific-record statuses to PASS | 0 | 0 |
| X12 | Extend control's flow row to H | 0 | 0 |
| X13 | Add F2 as an otherwise unrelated fingerprint consumer's prerequisite | 3 | 0 |
| X14 | Add orphan DEPS, INPUTS and KIND_OWNER rows | 0 | 0 |
| X15 | Replace B1's empty operation-list snapshot with null | 0 | 0 |
| X16 | Remove D1's empty DEPS row | 0 | 0 |
| X17 | Change B1's kind to an unregistered kind alone | not tested | 0 |

X06 and X08 are controls: current independent rules detect those particular attacks after regeneration. X12 is a policy-surface probe, not proof that the actual added edge has leaked a protected value. I do not count it as a standalone new defect. X10 is a structural mutation; the baseline also has the conditional bootstrap defect described under P1-08.

Executed the **entire shipped checker and test suite** in fresh temporary copies for four new attacks, preserving the source repository untouched. X03, X05 and X14 each exited 0 with **190 checks, 190 passed**. X01 exited 1 with 189/190: the changed port makes one existing mutation expectation fail. Thus X01 is an oracle/static-check counterexample, not a fourth broken full-suite pass. This distinction is important. Logs: `fresh_full_suite.txt` and `X*_full_suite.txt`. The other cases are full_check results, not whole-suite executions.

No counterexample relies on an exception in my own helper. The old M19 adapter correction remains noted.

## 3. Every closure-ledger entry

Each row below is an explicit acceptance or rejection of its submitted repair. For a rejection, section 4 gives the failing case, source and precise replacement. For an acceptance, the evidence is the stated static or synthetic test and textual contract, not the still-unbuilt production gate.

| Ledger ID | Verdict | Source and test |
|---|---|---|
| P0-01 | CONFIRM | S2C.9 request rules; W73-81, 1463-1491, 1750-1800; A4.5/A5. Five P0-01 scenarios, W2253-2280, passed. A waiting request is no longer terminated by quiescence; LFM3's scorer awaits LFM2 receipt. Remaining simulator input/event-order gap is N10-03, not the old global-quiescence bug. |
| P0-02 | CONFIRM | A6; S67,73; W1669-1670, P0-02 scenarios W2290 onward; old T4 PASS/FAIL/TECH/BLOCKED replay. Replicator is isolated and replica artifacts are distinct from open strict-file inputs. Context-specific data-port defect remains under P1-08. |
| P0-03 | CONFIRM original topology repair | A264,549; S67,96 and V row; W421-449, 1233-1238. Private separated allocation, first audit panel and new A4.7 selection panel are present; F30/F31 pass. The additional audit-panel alias protection is rejected separately under S-04. |
| P0-04 | CONFIRM original role separation | S134; I209; W575-595. H author, steward, evaluator and adjudicator are distinct. The recovery-only H scenario passes and text requires exact claim/cohort/lineage joins. R emitter eligibility is still insufficient, counted under P1-06; H-only route under N10-01. |
| P0-05 | REJECT | W823-846,1463-1491,1596-1622, S67; X01, X02, X13. Port policy pinned by name but not bound independently to the actual releasing node/purpose. |
| P0-06 | CONFIRM | S68,99; final shipped status regression across 183 protected nodes; explicitly described as regression coverage, not a proof. Status fixture and production acceptance loophole separately reported below. |
| P1-01 | CONFIRM | W1390-1407; contract DEPS; 533 entries independently enumerated; old M01/M02 full-suite failures. Ordinary dependency deletions no longer evade snapshot detection. Missing/orphan row shape belongs to S-03. |
| P1-02 | CONFIRM | W1803 onward; `catalogue_port.py` checks all seven snapshot tables; old 23-case port and shipped two-layer mutations. New cases show insufficient independent obligations, not incomplete snapshot regeneration. |
| P1-03 | CONFIRM specific TECH repair | W819,1444-1459,1732-1747; F18, G11, old M11 entire suite fails. TECH is not valid done evidence. A distinct narrowing attack on valid outcomes is N10-02. |
| P1-04 | REJECT | W391-393,862-909,1530-1584,1640-1670; X05, full-suite X05, actual P6 progressive-training declaration versus A516/549. Rule guards only declared operations; a task can under-declare. |
| P1-05 | REJECT | W1018 onward,1554-1559,1650-1656; B11 and S73 correctly require two floors; X07 bypasses mandatory floor by nulling it and changing its operation rules. |
| P1-06 | REJECT | W575-595,1496-1521; S71,134; X09 allows the parent score to issue the candidate score kind. Enum labels and internally consistent kind owners are not producer-purpose constraints. |
| P1-07 | CONFIRM | A2A T6 comparators, A5 request member exclusion; S95,98; W1133-1134 and F25; P1-07 scenario W2333. No registry = no T6, but confirmation continues. Plan preserves isolation and comparator pre-registration. |
| P1-08 | REJECT | S65,124-128; A388,549 and A4.5/A5/A6; W82-108,383-455, per-family and replica train_port calls; X03, X04, X10; standalone raw-unavailable and no-initial-data cases. |
| P1-09 | CONFIRM | A370, S73; B4/B11; W599-616,747-749,1160-1161; P1-09 scenarios W2323-2328 and G17. Both release child parity and basis are needed by their respective views; no gauge on failed preflight. |
| P1-10 | CONFIRM planning requirement | S73,75,290; B374-376 plus B9/B11/B13; W1154,1158,1162-1165, complete-set nodes. Native site inventory, distinct site IDs, contribution universe and common version are explicitly required. Truth tables pass for missing declared components. The actual manifest/duplicate/omission tests still belong to the production gate. |
| P1-11 | CONFIRM | A55 and 2B; D14 S327; W1123-1128 and P1-11 scenario W2319. T8 direct score can be measured on confirmation; award/qualification waits for valid anchor/predecessor; first qualifying version is submission-ordered. |
| P1-12 | CONFIRM | S94-100; W120-130,1218 onward,1583-1584,2284,2356-2357. Old M13 whole suite rejects; early recovery runs despite pending proxy, and no model task runs in the GATE_READY=FAIL fixture. X05 independently demonstrates a declaration can be removed, assigned to P1-04, not failure of the new gate node itself. |
| P2-01 | CONFIRM | S100 and V row S109; text distinguishes plan review, draft, approved static build and model authorization. No specification/build before PLAN_CLOSED. |
| P2-02 | CONFIRM | I58-59 and release rows: F2 recipe freeze without LFM quality exposure. Supplemental table column scan, 121 inventory table rows, zero inconsistent counts. |
| P2-03 | REJECT | Dmg7-12,50,92-93,97,138-163,184,191. Section 6 disclaimer improves the diagnosis but contradictory older prose remains. |
| P2-04 | CONFIRM original novelty repair | I44 in ideas.md52 and crosswalk111: no novelty or unique footprint claimed, matched controls named. Minor wording improvement in section 5 does not reverse meaningful fix. |
| P2-05 | CONFIRM | I5-24, asset rows and 6B; independent discovery, acquisition, verification and per-scope admission. The exhaustive class crosswalk is a separate requirement under INV. |
| INV | REJECT | I18-24,26-51 explicitly requires expansion to every port before PLAN_CLOSED; no such independently reviewed complete crosswalk included. Catalogue is not that crosswalk. |
| S-01 | CONFIRM | W1673-1692, missing obligation endpoint checked; old attacks and shipped missing-node scenario. |
| S-02 | CONFIRM original cycle-exception repair | W1256 onward,1495,1708 onward. Shipped registered/nonregistered recursion attacks pass with named checks; unresolved bootstrap belongs to P1-08. |
| S-03 | REJECT | W1331-1412,1517-1521; X14-X17. Schema allows orphan rows, null-as-empty, missing empty row, and unknown kind. Full-suite X14 passes. |
| S-04 | REJECT | W1233-1238,1517-1521,1596-1622,1684-1689; X02. Exact readers of the named node are enforced, but a separately named alias of the same protected asset escapes. |
| S-05 | CONFIRM | Scan of the actual old node names across S/A/B/I found no stale exact references from L41. The current B10parent dependency uses PARENT_ARCHIVE.qwen, B11.relprism and B11.relboole are separate, D12_ROLE/SITE/PATH are locks' graph IDs, fresh selection and family descendants use the current IDs. |

## 4. Outstanding defects, evidence and replacement contracts

The fixes below state the required invariants, failing witnesses and implementation boundaries. They are proposed amendments for the next reviewer to challenge, not executed changes to the supplied plan. Do not build a second production authorization engine inside workflow.py. A declaration checker can compare exact semantic routing, operation and typed-interface registries; the production gate must validate the actual instance, evidence, bytes, principal and execution effects.

### P0-05 and S-04 (critical release/panel boundary)

**P0-05.** W1468-1469 checks the two fields in RECEIPTS. W1610-1619 independently checks the list selected by DECLASSIFY's port name. Nothing requires the receipt node to use the receipt port. X01 changes only DECLASSIFY.RECEIPT.a45 to the valid freeze port and freeze field list. Both static layers accept that disagreement, even with unchanged RECEIPTS. The freeze port carries recipe_identity, recipe_version and target_specs, not merely request_id and slot. It is irrelevant that a correct production gate would refuse this; the contradictory declaration itself is accepted.

X13 adds F2 to A2.4fp.opt, resnapshots, and receives no static error. Its new reader has a permitted role for freeze, but isn't a task requiring the frozen transfer recipe. A role allowlist alone is too broad. X12 shows that the closure test is not an exact permission allowlist for every matrix row; no actual protected disclosure was demonstrated with that mutation and no extra defect ID is assigned.

**S-04.** X02 clones ADMIT_VAUDIT.1 under V_ALIAS, retaining the same underlying allocation and artifact kind, then binds the clone to the general admission port and adds it to A2.4fp.opt. W1684-1689 sees no additional direct reader of the *original name*. W1517-1521 checks an owner list regenerated from those very declarations. The mutation passes regenerated full_check. The baseline panels are in better roles; the exact reader invariant is still not established at the level of the protected asset class.

**Required replacement, S67 and W independent declaration catalogue:**

> A release declaration binds a fixed releasing template identity, source evidence class and producing role, port identity, exact permitted field schema, exact permitted recipient templates and permitted scope. The node's port and field list must equal that binding, not any other valid port having compatible roles. RECEIPTS and DECLASSIFY must agree on the two-field receipt envelope and the exact recipients and source class. A new port, node alias, recipient, source class, or scope is a plan amendment, not a regenerated snapshot. All admission ports distinguish selection, reserve audit, H, calibration, training and other protected uses; an asset cannot be reclassified through an alias or general admission. The reserved panel policy binds the immutable panel class and version, every emitter and authorized consumer template, and rejects alternate representations or aliases. The production gate validates actual panel identity, content and authorized reader, query count and exhaustion across all names. Freeze releases are restricted to the registered target and controlled transfer interfaces; other development jobs receive neither its fields nor its result-dependent availability. Control and all other roles receive only explicitly registered flows. Missing or conflicting port declarations fail planning validation.

Implement a small independently reviewed mapping of releasing node to port and lawful recipient template set, and protected panel kind to exact eligible producers/readers (not role alone). Check equality, not subset. Both are declaration registries, not runtime enforcement. Do not derive the independent expected mapping from the submitted graph. Preserve old G05/G05b/F19/F30/F31 and add X01, X02, X13. Production tests: wrong release port on an otherwise valid receipt; unregistered same-role consumer; forged alias of V_audit under a general admission; attempted reuse under a new name of the same V_select; every released field checked against the original approved source class and recipient scope.

### P1-04 (critical operation under-declaration)

W1548-1584 applies operation requirements and campaign checks only to the operations a node declares. X05 removes 'score' and RA_eval from A4.5score, regenerates the snapshot, leaves its score evidence and request/trophy semantics unchanged, and passes **190/190**. No real authorization was bypassed in this review; the declarative assertion that a scoring node must be authorized is nevertheless false.

There is also a baseline omission. A516 and A549 assign P6 progressive compensation to A4.startgen, adapting unconverted blocks and culminating in full strict training. W391-393 gives this generator only fwd, calT, teacherQ and pack. A training start is not a pure forward diagnostic and needs a declared training operation, admitted objective-specific training data, campaign and approval. Calling all of P2/P4/P5/P6 one template prevents the checker from knowing which operation is intended. This is not merely a theoretical adversarial alteration.

**Replacement, S2C.9 operations and A549:**

> Each declared task template has an independently reviewed minimum operation signature derived from its actual work and declared output class. A scored model result always requires its exact scoring operation, evaluator role and direct scoped authorization; every optimization/backward update requires its declared training operation, permitted objective-specific data and direct scoped authorization. Each model-executing operation also requires D1, D2 and the exact GATE_READY through pass-only authorization. Removing, renaming or splitting an operation cannot erase the minimum. Split the start generators by operation: the non-training starts use their registered static/forward/packing templates; P6 is a distinct progressive-compensation training template with its admitted data, fixed stage schedule, authorized updates, temporary artifact class and final verified strict publication. Add that publication to START_CAND and the strict-file catalogue only when its own format verifier passes. Any P2/P5 variant that in fact trains uses a training template; a covariance or analytic scale solve does not imply gradient training.

Checker: add a per-template minimum-signature table, or a closed mapping of independently named output classes to mandatory effects where unambiguous (score evidence, training checkpoint, role intervention). Do not infer it solely from declared ops. Check all model authorization templates independently for D1, D2, GATE_READY with pass paths. X05 must fail even after regeneration. Add a positive analytic start and negative P6 training start with absent data/signature. Production dispatch independently compares actual invoked operation against approved template and nested model calls. Unknown operation fails closed. Do not change the scientific training race.

### P1-05 (high, exact floor obligation can disappear)

W1650-1656 checks a floor only when it is non-null. W1554-1559 enforces a floor only for operation rules containing FLOOR. X07 removes the floor from B8.roletest and removes the FLOOR requirement from its current operations' mutable OP_RULES. Regenerated full_check accepts it. The baseline B11 child and parent floor split is correct; this is a distinct weakness in enforcing that the floor requirement exists at all.

**Replacement:**

> Each operation and task template whose scientific protocol requires a measured arithmetic floor has a non-optional floor obligation in the independent declaration catalogue. In particular the preregistered role, site, joint, path intervention and damage comparisons bind their exact subject's relevant floor certificate, and the applicable dictionary/label measurements bind their floor as specified. A null, unregistered, wrong-subject or obsolete floor is not a floor. Parent and child floors are separate mandatory comparisons wherever B11 requires both. For a template not defined by floor_of, either register its exact subject floor or reject the declaration; never treat an unrecognized subject as unrestricted.

Only specify floor obligations on actual operations for which the plan requires them. Structural inspection, static label text preparation and raw byte packing need not have a numerical comparison floor. Pin those exemptions. X07 plus an ordinary same-family wrong-child floor and a valid static native task should be regression cases. The eventual gate checks the actual graph, runtime, precision, hook, panel, floor version and measured record, not just the node name.

### P1-06 (high, wrong evidence producer)

W592-595 identifies R_SCORE.qwen as candidate ruler-score evidence from the eligible formula and recovery score jobs. X09 adds A1.3parent to its producers and adds that kind to the parent's out declaration. W1511-1516 allows the internally consistent declaration, including neutral scope. W1517-1521 only checks that every emitter is listed. With regeneration, an inappropriate producer is accepted. This is not a claim the baseline H adjudicator would misclassify a real parent record; it is a demonstrable declaration error.

**Replacement:**

> Eligibility for each typed evidence port is fixed independently by producer template, artifact/claim class, allowed family, lineage and role. Parent denominator/reference score, formula candidate cohort score, each recovery cohort score, family transfer cohort, audit-only file score, comparator score, qualification, award and replica evidence are distinct classes. R_SCORE.qwen accepts only the score class of the claim registered at H_CLAIM; it cannot accept A1.3parent or an arbitrary score whose declared kind has been rewritten. The family and recovery classes are distinct even if their runtime encoding or physical file is identical. Actual producer instance, exact cohort and reference, protocol, lineage, submitted claim ID and version are validated by the production gate. A neutral/shared scope is legal only for the explicitly registered shared artifact class; it is not wildcard evidence for a candidate claim.

Pin permissible producer roles and kinds for each decision-relevant port independently from declared emitters; **do not** implement per-run identity matching in the planning checker. X09 and prior award swapped-port attacks must fail even when snapshots are internally consistent. Gate accepts only correctly keyed valid score records, including same-family negative wrong-class, wrong-cohort, wrong-ruler and parent-as-candidate fixtures.

### P1-08 (critical execution design, not merely checker polish)

This repair is directionally correct. It makes a raw-only scenario reachable, separates the family and replication contexts by template names, and requires admitted on-policy descendants. It nevertheless leaves the following real gaps.

1. W401-403 uses TDATA.race for the raw-text arm. W442 registers A1.5desc, RAW_ASM and ONDESC.race as alternatives; W1794-1797 accepts any passing producer. In the baseline graph forced RAW_ASM=FAIL yields A1.5desc=PASS, TDATA.race=PASS, A4.4armRaw=PASS. It is falsely declared ready with no raw-text admission. The reverse substitution is equally dangerous: static raw text is not necessarily teacher targets for KL/verified-answer training. The original raw-only scenario tests only the easy direction.
2. X03 replaces TDATA.conf with TDATA.race in A4.5train. Full suite passes 190/190 after regeneration. X04 substitutes T8 data for T4 fresh replication. Regenerated full_check accepts it. W1641-1649 requires a string beginning TDATA.* or ONPOL.*, not the task's required context.
3. W94-108 and W452-455 make CKPT.conf depend on A4.5train as its only producer. Suppose a frozen recipe requires on-policy generation before its first optimizer update (not a static-target warm-up). TDATA.conf can receive ONDESC.conf only after ONGEN.conf obtains CKPT.conf, which can only exist after training requiring TDATA.conf. This is an initial-state cycle. The old no-data scenario correctly blocks training when neither usable static data nor a student exists; it does not test a valid admitted-prompt, initialized-student, on-policy-only objective. X10 removes nonrecursive producers and is even accepted as a declaration. On a valid raw or teacher warm-up objective the current template can advance, so this is not a claim all on-policy methods are impossible.
4. Race producers are pooled, and replica contexts include distinct runs/checkpoints within a claim. A shared template alone cannot authorize using another arm's or replica's current student. S65 and S71 require exact instance evidence. The current wording also gives generic subsequent stages teacher operations even where the registered objective is raw-only. A model operation conditional on the objective must be a distinct declared template/signature (or an enumerated conditional operation variant), not a discretionary extra for all arms.

**Replacement, S65 and training portions of A3, A4.4-7, A5 and A6:**

> For each approved training context, enumerate the objective's required inputs separately: admitted raw text for raw language modelling; exact teacher-generated response/cache for the registered supervised or distillation objective; independently verified answer target for the verified-answer term; and an admitted student-rollout batch plus the pinned teacher evaluated on that batch for on-policy distillation. Multiple simultaneously required inputs are AND requirements, not arbitrary alternatives. A raw objective has no required teacher-target producer or teacher-dependent pilot. A teacher-dependent objective cannot be satisfied by raw text alone. Each consuming training/cut/confirmation/transfer/replication template has its exact allowed objective variants and matching data-port names.
>
> Every training instance begins with an independently authorized and verified initializer certificate, obtained from the registered start, original admitted recovery artifact, or the corresponding frozen family initializer, before any optimizer update. For on-policy training its checkpoint version 0 can generate the first batch from admitted prompts. For version n, bind the exact campaign, claim, recipe, arm, lineage, family, run, seed, checkpoint hash and step to the generated rollout and screened admission; score the teacher on that exact prefix, then execute the registered update producing version n+1. No batch can certify itself or be sourced from another instance, objective, stage or teacher. Replication and confirmation create their own initializer and versions; replay and fresh-run identity are separate. All generated descendants pass the matching exclusion/admission protocol before use. A checkpoint produced by one stage is eligible for a later stage only with its registered predecessor certificate. No static-target warm-up is forced upon a pure on-policy objective.

Implement as a small typed interface enumeration: context × allowed registered objective variant × input purpose; explicit INIT.<context> emitter set; no generic OR among unlike input classes. Use the existing version-chain mechanism only for later versions, with an external base producer. Do not create an unbounded simulator loop. A template can describe the transition n to n+1, and the production gate's synthetic tests instantiate two or more versions.

Required tests include: raw arm blocked on failed raw admission despite valid generated targets; teacher-required arm blocked with raw only; pure on-policy with valid initializer and prompts starts with no static target; no initializer/no prompts/failed descendant never updates; two successive same-run versions work; wrong arm, seed, context, replica/claim, prefix or stale checkpoint rejected; raw objective end-to-end confirmation, both family transfers and fresh replication; all simultaneous objective components present where required. Retain P1-08 originals, add X03, X04 and X10. Gate must test actual model operation effects as P1-04.

### P2-03 (scientific interpretation and contradictory S4 text)

Dmg138 is a sound new disclaimer; many readings there are good. But it does not neutralize contrary operational instructions:

- Dmg7-12 makes an unsupported universal negative about the literature and a false dichotomy, implying scale vs sign training follows necessarily from an observational diagnostic. Dmg143 identifies depth from rank 2 prevalence, which does not identify depth. Dmg147 mixes the effect of substituting the output matrix with the original cause and implies that its separate role can be tuned in the eventual tied format.
- Dmg50 calls low next-token letter mass non-answering despite Dmg151 correctly distinguishing that from free generated answers. Dmg92 says failure to copy a stated answer is a broken read-out, not missing knowledge, despite Dmg158 listing other explanations. Dmg97 calls an observational contrast separation of abilities. The same observation may change from parsing, instruction following, support retrieval, attention, or co-adapted representations. Dmg184 treats embedding cosine as coordinate equivalence despite Dmg76 and 152 saying it is only a screen.
- Dmg191 says mathematics, code and tool calls are measured only through hidden-state agreement. Dmg81,91,109-114 explicitly add token-class, opening, margin and call block-swap probes. Dmg93 asks for matrix-class breakdown of every 3D table; block hidden-state cosine has no inherent per-matrix decomposition without specified hooks or substitutions.
- Dmg18-21 and 130 describe one released-file preflight; A370 requires each release's own parity, and sections 3F/3G mention Boole. Dmg27-32 includes teacher generated responses from training splits; Dmg34 and A388 keep admitted D and T exclusive. Source datasets' public training splits may supply candidate D but never the project's admitted T or its descendants. Explicitly distinguish those concepts. S4's relative research paths in several paragraphs (e.g. Dmg91,93,188) omit the ../ required from docs/specs, creating misaddressed references.

**Paste replacement, Dmg1 and pertinent sections:**

> S4 is a paired diagnostic for each released file against its pinned effective parent and the registered strict RTN control. These are diagnostic data, not the ruler, and no model is trained. This trial estimates specified observational contrasts and controlled substitution effects. Ranking or recovery of individual answers is compatible with several mechanisms. These results prioritize independently preregistered scale, sign, calibration, text and other repair hypotheses; none establishes necessary training, uniquely locates loss, or eliminates a legal competing arm.

> Each released-file instance requires its own artifact identity, coordinate and template check, native-runtime numerical preflight under the registered protocol, and exact effective-parent match. The 99% top-token screen for PrismML is a diagnostic preflight, not exact arithmetic parity; Boole has its own pinned runtime and registered comparison rule. Missing evidence keeps that release's branch open, not the other one. Independent D sources and descendants are screened and split before use, and never overlap actual admitted T, V, R or H even if a source repository calls a split 'train'. Each table specifies the hook, context, item universe, reference and matched control. Block-level cosines are not decomposed into matrix-class effects without registered per-matrix hooks or controlled exchanges.

Replace Dmg50 with: "Share of presentations with under half the probability on the allowed letters. This is a forced-format diagnostic, not a free-generation answer failure." Replace Dmg92 and 97 causal wording with measured differences and candidate explanations; retain controlled copy, recall, composition and parser measures. Replace Dmg143 reading with "Broad ranking misses in this forced-choice probe; test scale and sign repairs with matched controls without inferring depth." Replace Dmg147 reading with "Output-role substitution recovered the registered fraction under these co-adapted contexts. A tied-matrix repair is a hypothesis; any untied substitution is a diagnostic and both roles stay tied in an eligible converted file." Replace Dmg184 with "S2 and embedding cosine are compatibility screens only. Exact-hook alignment, matched null, mask, cache and precision fixtures, plus a held-out causal control, are required before an exchange; otherwise report the unsupported stratum and skip the exchange without excluding the stratum from the intention-to-measure report." Replace Dmg191 with "The math, code and tool probes cover token class agreement, activation agreement and the registered response and decision-specific tests; those probes do not by themselves localize the original loss." Fix paths to ../research and ../trials.md wherever they refer to those siblings. Preserve reported source-dependent historical measurements, not new causal claims from them. Recheck A2.3, A3 and S4 together.

Source: the trial's own controlled-vs-observational semantics and parent's strict tied-matrix contract, A2.3 and S73. No external paper needed to establish these contradictions. I do not assert that the historical number at Dmg7 is independently verified in this audit.

### INV (required closure artifact absent)

I18-24 accurately describes a closed class schema and four independent state axes. I26-49 is a good broad class list. It does not actually enumerate, for every declared port, its concrete subtype, producer types, consumers, permitted roles and families, required-or-optional cardinality, fields, alternatives, and invalidation procedure. I24 explicitly acknowledges further work: the exact expansion must be generated and reviewed independently **before PLAN_CLOSED**. There is no such exhaustive independently reviewed artifact in the archive. A row such as "B4 to B8" is not an allowed-consumer whitelist. Generating a copy of current declarations also cannot establish the missing execution dependencies themselves.

**Replacement/addition, I24 and 51:**

> The minimum classes below do not yet complete the admission registry. PLAN_CLOSED requires a checked-in, independently reviewed asset/port crosswalk (one row per distinct template input and output purpose, including non-model tasks). Each row names class and subtype, authoritative allowed producer templates, consumer operation, role, family/lineage policy, required or optional cardinality, exact schema version, allowed alternatives, identity checks, verification/admission and invalidation dependencies. Required assets not represented in graph ports, including executable/transitive dependencies, hardware and service/principal identity, approvals, registered outcome evidence, initializers, replica outputs and temporary training state, are enumerated separately and attached to each relevant task template. No fields marked 'where applicable' bypass mandatory class-specific fields. Use class schemas to determine applicability. The crosswalk is validated in both directions against a separately reviewed task-work inventory; a missing, extra, or wrongly classified port is a planning defect, not postponed to an implementer's specification.

An independent static crosswalk test must detect missing rows, orphan assets, unexpected producer kinds and required items mislabeled optional. Synthetic admission tests listed in I51 remain mandatory; they test actual manifests and invalidation. The intended classes can be approved individually without closing INV. No owner download is needed to complete this schema; unknown generated hashes stay unknown until produced.

### S-03 (high, checker schema not fail-closed)

W1337-1363 checks table names and several row field-key sets but not exact domains and complete value types. W1398-1406 uses `w or ()` and DEPS.get(k,()) so null and absence equal a legitimate empty list. W1517-1521 silently ignores nonexistent input owners when no emitter exposes the defect. X14 introduces orphan rows and passes **all 190** tests. X15 null ops and X16 missing empty DEPS row each pass. X17 unknown node kind passes regenerated full_check, even though W1581 only applies PLAN_CLOSED to named kinds. X08 demonstrates the existing exact B1 closure requirement saves that particular combined attack, not that node kind is validated in general.

**Replacement code design, before all graph walks:**

```python
# Executable design sketch for replacing the incomplete schema pass.
# Define schemas from the reviewed declaration contract, not the input data.
assert set(CT["NODES"]) == set(G)
assert set(CT["DEPS"]) == set(G)
assert set(DL) == set(G)
input_nodes = {k for k, v in G.items() if v["kind"] == "input"}
assert set(CT["INPUTS"]) == input_nodes
assert every_node_kind_is_registered(G)
assert exact_value_types_and_unique_members(CT, G, DL)
assert exact_kind_owner_relation(CT["KIND_OWNER"], G, DL)
assert exact_release_and_receipt_node_domains(CT, G, DL)
```

The helpers in this sketch are required interfaces, not implemented functions and not claimed executable against the current commit. Implement with named failures rather than Python asserts inside the actual checker. For all tables check mapping/list/string/enum types, complete key domains, duplicate entries and references, and allow null only in fields where null is explicitly legal. ROLE/FLOW, OP_RULES and remaining constraints need the same type and domain rule. Compare exact canonical values after validation, without defaults for missing rows. Every graph node kind, graph record and edge type must be from the closed reviewed schema, and every non-input graph node must have no producer list unless its type expressly permits it. Known standalone output kinds without a typed-input consumer are registered as such, not invented dynamically. Malformed structure returns named schema failures before capability/flow/traversal. Require X14-X17 and malformed literal-value cases to fail. This aligns with the existing no-defaults policy rather than enlarging the checker into execution enforcement.

## 4A. Additional regression and newly discovered defects

### N10-01 (introduced, high): H-only registration has no path and stale role authority

S134 newly states that a claim requiring no R may declare that requirement before data. W594-595 always requires R_SCORE.<family> for BROAD_CLAIM.<family>; W1147 independently insists on it. With all formula and recovery candidate scorer statuses TECH, supplemental scenario puts H_CONFIRM.qwen at PASS but leaves R_SCORE.qwen and BROAD_CLAIM.qwen unreached. This scenario alone does not establish that every possible claim is allowed without R; the counterexample is precisely the newly permitted claim with no required R. Such a claim still cannot pass because the template cannot distinguish it. S132 simultaneously says an H steward keeps the claim registry and allocates panels; S134 gives the registry to the adjudicator and authorship to the independent H author.

**Replacement S132/H rule and graph:** "The adjudicator alone holds the restricted claim registry; the H author authors from the safe endpoint specification; the steward screens and admits but does not author, select endpoints, or inspect claim outcomes. Each broad-claim class has a frozen evidence requirement: H plus exact nonempty required R-class records, or H plus an explicit preregistered no-R certificate. A claim that requires R cannot switch to the no-R branch after an unavailable or failed score. H-only evidence supports only the separately stated endpoint and never a ruler retention, rung or transfer trophy." Implement a closed conditional claim kind (H_R or H_ONLY) with exact required evidence class; update the oracle to match. Preserve protocol-integrity prerequisites. If the reviewers instead conclude H-only generalization is not a valid claim class, withdraw those words explicitly rather than leave an impossible route. Gate tests both positive and negative cases, including attempted post-outcome no-R downgrade. Group stale authority text with this change.

### N10-02 (new, high): narrowing valid scientific outcomes can block evidence-only trophies

W1444-1459 requires a nonempty *subset* of VALID, not the outcomes that the stated consumer accepts. X11 changes T2 done policy to PASS alone while retaining reason VALID_RECORD. No graph edit or regenerated policy is necessary. It is accepted in both static checks. T2 is a measurement, not a success threshold (A2A T2). A scientifically weak but valid score is a valid record; a TECH failure is not. W1739-1740 would then reject FAIL/INCONCLUSIVE at that done edge. The repaired P1-03 correctly forbids TECH but a mutable narrowed set introduces a different invalid rule.

Observed from `supplemental.py`: original T2score.cov statuses ['FAIL', 'INCONCLUSIVE', 'PASS']; altered ['PASS']; full_check returns []. A second synthetic simulation forces the covariance score to valid FAIL and the rounding score to PASS: the original policy makes T2 PASS, the narrowed policy leaves T2 UNREACHED. Both conditions are asserted in supplemental.py. No actual score was run. **Replacement:** "Each nonpass edge binds its independently reviewed reason, exact permitted terminal statuses and the required evidence class. VALID_RECORD measurement dependencies accept all and only valid scientific outcomes; a criterion requiring positive evidence has a pass edge or an expressly approved narrower predicate. An optional UNAVAILABLE outcome requires its registered optional disposition. No regenerated policy may widen or narrow this domain without a ruling." Test X11, prior TECH addition and evidence-only valid FAIL with every prerequisite present; T2 is reachable under the original measurement semantics.

### N10-03 (new, high): event fixtures don't faithfully model request transition variants

W1750-1765 validates UNAVAILABLE and OPERATIONAL in two special cases but accepts arbitrary forced outcome strings and unregistered decisions. S02 forces A5.lfm2.score=BANANA and simulate records BANANA rather than rejecting the fixture. No scoring or actual authorization result was involved. W1774-1798 scans deterministic topo order; a source's valid record wins before forced OPERATIONAL if both are available on that pass. Supplemental forced DISP.a45=OPERATIONAL with otherwise ready scorer yields SCIENTIFIC. That is a valid *score-first* trace, not evidence that a *terminal-control-first* trace works. S68 labels the simulator lawful-schedule testing and owner stop is explicit. It needs a fixture that distinguishes those two orderings, plus the existing wait/no disposition.

**Replacement, S68 and simulator fixture API:** "A synthetic schedule uses only declared node-kind outcome enums and explicit registered event targets. Unknown node, wrong event type, invalid or incompatible decision, or unregistered terminal certificate fixture is a named test failure. The request state-machine truth table covers explicit event order: request absent, request registered/pending, valid score first, authorized terminal-control first, technical attempt with retry remaining, exhausted retry with signed terminal control, and later score/stop after terminal. Pending LFM3 may not be closed merely by waiting for LFM2. A disposition is terminal and single-assignment; a terminal-first trace never starts or accepts a new source score afterward." A small event-transition fixture suffices; the planning simulator does not need to model real processes, sockets or all scheduling. The production gate tests actual event serialization, concurrency, retry count and signatures.

### N10-04 (new, high): logged unintended exposure cannot be gate acceptance

S99 says development observation traces must match except authorized release, but concludes "A difference is a defect or a logged exposure." S130 permits declared exposed scientific lineages; S94 makes the production gate passing required before any model job, and S95-99 are its synthetic acceptance checks. As written, an implementer could log a forbidden leak and still pass the boundary test under a sealed claim. The second sentence is a valid incident-handling rule but not a gate acceptance alternative. Concrete failing fixture: vary private scorer result with identical authorized receipts, observe differing visible queue lengths, mark exposure and return PASS. The synthetic acceptance language does not unambiguously refuse this disposition.

**Replacement S99 final sentences:**

> For a sealed or untouched lineage any prohibited difference in the synthetic acceptance tests is FAIL, even if it is logged as exposure. GATE_READY cannot follow such a failure. In real execution an unintended difference is an incident: stop affected dispatch, retain private evidence, invalidate affected unexecuted permissions, classify every exposed lineage and require a repaired version to pass the tests before resuming. A separately preregistered intentionally exposed development mode has its own release policy, tests and claims; it cannot satisfy an untouched-lineage boundary test by logging a leak. The synthetic paired-trace suite is bounded coverage, not a proof of operating-system isolation.

Add named negative fixtures from the actual findings: wrong alternate release port, hidden panel alias, wrong training context and first-rollout base, wrong claim producer, late comparator registry, audit-only member, missing/duplicate/extra site evidence, native-only dictionary result offered to MAP-FIRST, earlier pending qualification and candidate offered as its own predecessor, terminal-control-first. Existing S75 already covers many scope/identity/retry tests; these additions make the unresolved exact predicates explicitly testable. Keep acceptance requirements mapped to source ruling IDs. No actual production gate exists yet, so these are requirements, not measured leakage or a claim of failing implemented enforcement.

### N10-05 (new, minor): structural certificate B7native requires and does not require measured coverage

B345 says structural B7native passes when conditioned edges carry measured share. B346 says its static certificate excludes measured coverage, B7cov is separate. B348 requires map run authorization for structural wiring, whereas W618 gives B7native only B5native (plus closure), W619-620 authorizes measured B7cov. Both statements cannot govern the same static step.

**Replacement B345-348:** "B7native passes when the exact factorized native graph enumerates every legal structural edge, including conditioned edge functions and zeros; measured coverage remains UNMEASURED. It executes no model and needs B5native and its approved static specification. B7cov separately measures conditioned-edge coverage on the admitted D panel with its own map run authorization. Semantic wiring uses B5overlay and the completed label-hypothesis record and identifies unresolved labels. MAP-WIRING requires the registered validated semantic proof and measured native coverage on the same graph version." No change to actual graph needed except any stale declaration source references.

### N10-06 (new, minor): B13 freeze wording contradicts its own early isolated evaluation exception

B467 starts "before either LFM model's quality is evaluated", then correctly permits isolated Track A scores the map team cannot access. D14 S327 freezes recipe exposure, and the B13 family procedure is independently versioned; the graph intentionally does not make family-map method freeze a prerequisite for primary Track A scoring. Concrete case: an approved isolated family score occurs before the map team sees any target measurement. Second part permits it, first sentence forbids it.

**Replacement B467 first sentence:** "Freeze the family-map procedure before its team can access any target measurement capable of shaping it, independently of Qwen semantic completion. A separately authorized, isolated scorer may execute earlier as provided by D14, with neither results nor result-dependent metadata exposed to this map procedure or Qwen selection." Preserve remainder of the paragraph and family-specific locks.

### N10-07 (new, high): the optional label model is mandatory for family and child semantic discovery

I41 labels the local model optional and explicitly distinguishes the native route; I192-193 requires a native rule-based baseline beside any proposed labels. B325,328 require a local model for every part. W616-617 makes LABEL_TOOL a hard prerequisite of B6; B6's UNAVAILABLE outcome can allow provisional Qwen discovery, but W676-678 and 755-757 make family/child discovery itself wait for LABEL_TOOL. Supplemental scenario LABEL_TOOL=FAIL, B6=UNAVAILABLE leaves B13.lfm2.struct PASS but both family disc and CHILD.relprism.disc unreached. It also leaves Qwen B7sem PASS. This violates the intended optional asset/fallback symmetry, not a claim that a native route can actually pass all semantic tests.

**Replacement B6, B13 and child discovery:** "For every family and child, register the native deterministic (or separately approved blind human) label-hypothesis route. A local labelling model is an optional separately admitted tool and its invocation has its own labelModel operation and authorization. If unavailable, the native route still emits candidate hypothesis records or explicitly unresolved entries, using the same independent validation. No optional-route UNAVAILABLE can by itself validate a role or close a site. Same role evidence, coverage and acceptance semantics apply to all families and children." Split model-assisted and native discovery variants; merge only actual registered hypothesis/coverage evidence, not the missing tool's status. If the owner instead wants the local model mandatory, amend I41 and the optional policy consistently and identify the resulting branch block. I recommend the native fallback, preserving the current owner-independent label checks. Gate and scheduling fixtures: no LABEL_TOOL, valid native hypothesis and no causal certificate = discovery can run, no closure; exact independent intervention certificate enables its normal next predicate.

### N10-08 (new, high): ruler manifest disclosure/reader contradictions

A232 and A234 allow development opaque expected item IDs and counts. S122 explicitly allows only opaque manifest identity and approved non-content coverage receipt; no per-item rows or reconstructable IDs. A234 also says only evaluator and steward read benchmark bytes, while S108/122 and B10 allow an authorized path-audit context to read scoped input/generation archives. These can be reconciled, but an agent should not choose between contradictory permissions. Concrete failure: development receives a table of opaque item IDs in stable benchmark order, intended only as count verification. With the public benchmark list it may reconstruct membership or correlate output; S122 forbids that table. No real leak observed.

**Replacement A232-234:** "The steward holds RULER_ITEMS with protected item IDs, selection, order and counts; the scorer and exclusion lock consume the same protected identity. Development receives only an opaque manifest handle and approved non-content aggregate coverage/count receipt, not rows, per-item identifiers, membership digests or mappings to public item order. The isolated evaluator reads its registered scoring inputs; the steward reads its registered exclusion inputs; a separate authorized path auditor reads only the scoped archived benchmark inputs and generations required by its approved B10 instance. No one of these permissions transfers to open development or map effect-weight training. Synthetic fixtures use no protected benchmark bytes." Keep S122 as the governing stricter rule. Test an ostensibly random but ordered ID list, guessable membership hash and unauthorized audit read, as well as positive aggregate receipt.

## 5. Further verification, decisions and improvement without scope creep

### 5A. Numerical and scientific rulings

The archived arithmetic script reproduces every earlier result on this commit. These are recalculations, not new model measurements. Representative checks: body-only vs all-binary SmolLM2 archival difference = 16.2202380952 - 14.3601190476 = 1.8601190476 percentage points, 1.9 rounded to one decimal. These are specific archived zero-step runs, not the pure tied-embedding effect under all possible settings; the arithmetic alone does not prove the causal attribution. Transfer planning sample calculations yield 34 and 27 for the stated equivalence/non-inferiority assumptions. Qwen matrix count, gain count, strict payload bytes and pair search arithmetic reproduce. Widening sample counts reproduce 3,744 (single test, assumed 0.001 prevalence and 0.8 detection) and 15,252 for the 10,000-opportunity adjustment under the stated model, not a proof of universal completeness. See old_arithmetic.txt and the source script for exact formulae. The mean near-lossless outcome cannot imply successful per-benchmark guards.

I accept current QUAL's anchor and predecessor interpretation in A55/S327 and D15, not a newly imposed parent guardrail. The parent is the retention denominator and its contrasts are reported. A poor but valid covariance floor is the anchor; lack of a valid floor leaves qualification open under its predeclared retry rules, with no substitution. T8's direct retention/parent contrast is measured, while award still needs the required guardrails. This protects the science from unplanned threshold changes. No probability update is justified by static tests.

The I44 novelty correction is accepted. One small wording improvement: ideas.md52 final test says "flip the signs a part's footprint names"; I prefer "flip candidate signs ranked by the preregistered finite perturbation/sensitivity method, compare with matched random, magnitude and curvature controls under the specified scale policy". This avoids an implied uniquely owned footprint, consistent with that same row and line111. It is not counted as an additional defect because the row already explicitly rejects uniqueness; implement the precise experiment as written in the corrected hypothesis.

### 5B. The ORACLE is not a guarantee on its own

The independent layer is essential because freezing generated declarations validates consistency with the previous snapshot, not scientific correctness. But W OP_ORACLE, panel readers and PORT_SCHEMA are implications from mutable declarations, not independent total constraints on them. The tests above show that a broken graph can satisfy the independent layer after resnapshotting, and that some malformed contract-only data pass without regeneration.

The approved architecture is still right:

1. **Planning:** check closed schemas, explicit typed contracts, exact declarations and semantic interface bindings, dependency ordering, allowed independence, actual mandatory operation signatures, closed universes at template level and role routing. Narrow independent requirements must be derived from the reviewed plans and rulings, not regenerated from the submitted graph.
2. **Production gate:** check concrete instance manifests, data custody, execution operations and effects, identity and scope, physical/hash/lineage evidence, complete obligation instances, transitions, principals, releases, noninterference and stop/retry behavior.
3. **Experiments:** only these can test training methods and map hypotheses. A perfectly consistent graph cannot prove feasibility or win a model-quality trophy.

I do not recommend building a universal inference engine that tries to prove any malicious future Python program cannot weaken its own checker. No finite test set proves that. The independent declaration catalogue is a reviewed specification and amendments to it must be explicit. Every mutation we rely on gets one corresponding requirement and expected result. A new checker mechanism is warranted only for a demonstrated uncovered requirement or class of counterexample. In particular, no need to replace the three relations, receipt state machine or the entire scheduler. Fix interfaces and test named cases above.

### 5C. Closure procedure and feedback for the first reviewer

I agree with the approved convergence strategy and C5. I disagree that all 29 fixes were complete on this commit. The closure ledger should mark 20 CONFIRMED and 9 OPEN, and add the eight N10 entries, including the H policy regression. Retain the 29 original IDs even if related findings are repaired together. For example P0-05 and S-04 share the release/panel registry work; P1-04 and P1-08 share operation variants. The counts measure groups and should not punish jointly fixing a root cause.

Before the next round:

- Fix each remaining defect and the eight additional defects, then retain the old and fresh tests.
- Require that each new mutation that changes a declaration fails as submitted; if the intended defect survives regeneration, require a named independent rule to reject the regenerated version. Contract-only rows that derive intentionally removes are judged as submitted. Don't call a test failed-to-reject if the regenerated graph is no longer defective.
- Add positive tests alongside negative ones: lawful raw-only, pure on-policy initialized, correctly scoped replication, native-only label discovery, scientific FAIL measurement, independent branches, correct receipt in both event orders, optional asset absent. This guards against 'fixes' that merely block the science.
- Run the full original and added suite, not just the newly named attack in isolation. X03/X05/X14 must no longer yield a clean full-suite invocation.
- Produce the actual inventory crosswalk and an explicit gate acceptance matrix from obligations to tests, with occurrence and scope fields, and no implementation claim until the runtime tests have actually run.
- Both reviewers must fulfill the same full-read standard and agree on the same commit before asking the owner to acknowledge closure. A partial source read must not be relabelled as complete.

I accept the first reviewer's account of his own earlier errors in C46-52. The new omission classes should be added, rather than treated as evidence that the previous review was mistaken. The adapter flaw in my old M19 test and my prior full-read limitation were both real and have been explicitly acknowledged. I did not find evidence that changes the agreed goals, transfer rule, strict storage, trophies or research strategy.

## 6. Source and read ledger

Read status for the requested primary files at this exact uploaded commit:

| File | Coverage |
|---|---|
| docs/research/consensus-10.md | Full 1-67; read first with closure ledger. |
| docs/plans/closure-ledger.md | Full 1-47; all 29 entries adjudicated here. |
| docs/plans/shared-rules.md | Full 1-333, including gate and policy/owner rulings. |
| docs/plans/conversion-track.md | Full 1-679, including all stage and trophy definitions. |
| docs/plans/map-track.md | Full 1-517, including family and child procedures. |
| docs/plans/inventory.md | Full 1-212, including asset schema, row notes, optional and admission policy. |
| docs/specs/s4-damage-map.md | Full 1-191. |
| docs/ideas.md | Requested I44 entry line52 and crosswalk111 read in full; remainder not certified as a fresh whole-file read. |
| docs/plans/workflow.py | Full 1-2394, including declarations, independent rules, simulator, mutation and scenario suite. |
| docs/plans/contract.py | Hand-written policy read; generated table entries exhaustively parsed, enumerated with source lines and mechanically compared; not a fresh manual semantic read of each generated row. |
| workflow_check.txt, contract.sha256 | Byte comparison and checker verification; whole suite log included. |
| PLAN.md | Changed C165 passage, and cited relevant cross-references; not whole 311 kB file reread. |
| docs/research/integration-review-0d7387d-second-reviewer.md and support | Read relevant prior findings and replayed the archived programs; not a fresh full read of the archived report's entire 86 kB or all research sources cited by it. |
| workflow.json | Generated output, not independently line-by-line certified; graph evaluated from its defining Python and snapshot. |

No retrieval failure in the supplied archive. All source references used for the findings are local primary plan/code or project records. The requested scoped human readings were performed, but the closure language L3/S69 is stronger than merely reading the changed-file list. I do not claim that generated enumeration, previous reads, or a focused read of I44 is equivalent to a full manual semantic read of every file in the commit. Under that stronger interpretation, full-read compliance remains open. This is independent of the defects.

Blind spots: no installed gate or OS isolation proof, no real data rights/contamination or artifact identity validation, no model result, no full external-paper re-audit, finite mutation coverage, and no proof the next revision is defect-free. In particular the status simulator does not model timing, resources, content, races or actual optimizer state. Keep those obligations in production acceptance; never cite a synthetic schedule as empirical evidence of training success. The contribution of pure on-policy objectives, actual map-guided improvements, valid native labels and achievable closure remains unknown, not decided by this review.

## 7. Final ruling

**Defects found on bfb09c9.** Twenty of the 29 prior ledger entries have confirmed planning-level repairs; seventeen remediation groups remain outstanding including the eight additional findings. The direction is now visibly better, but the remaining counterexamples are real. Both tracks still follow the agreed scientific plan. Repair these concrete gaps, preserve every prior verified fix, and keep planning open until both reviewers satisfy the actual closure rule on one commit and the owner acknowledges it.
