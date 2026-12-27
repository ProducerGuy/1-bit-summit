# d47cbc866654ff3f0ac5ea0ea3ea51032ef27b9c

# 1 Bit Summit: independent adversarial integration review (consensus 8)

## 1. Verdict and scope

**Planning is not closed.** I accept the separation into scheduling, capability and information-flow relations. I reject the claim that the current implementation adequately checks those relations. There are real defects on the unmodified graph, before deliberately corrupting it. The new parent guardrail on QUAL changes the scientific objective and is not derived from the previous ruling.

I reviewed the supplied immutable archive, rather than today's main branch. Archive SHA-256: `ebc5a36c853fe875d9973bfc7038050b6723ee8bb5166336562e847d5427fcd1`. Its ZIP comment names this full commit. This is a check of the supplied snapshot, not a cryptographic verification of the Git object against a remote. Nothing was trained, loaded for inference, scored or installed. No specification was drafted. All results below are file inspections, archival arithmetic or synthetic schedule tests.

**Result of the checks:** the shipped graph, JSON and log reproduce byte for byte. The shipped tests reject their 39 mutations. I tested 28 additional mutations, independently constructing a fresh graph and running the original main-test suite unchanged for each. **27 pass the static checker; 20 also pass its entire suite.** Seven static escapes do not pass the whole suite, including failures caused by the existing mutation harness operating on an already-modified registry. One mutation was correctly rejected statically. Do not count incidental exceptions as successful validation. The 20 full passes are counterexamples to the present checker, NOT proof that a real ML job has executed or leaked data.

The central problem is now **semantic scope and obligations**, not another missing transitive dependency. The simulator has one status per node, and the registries' kinds lack the values that decide whether two concrete instances can lawfully join. Several new contract clauses are right but are not represented by the claimed executable specification. I identify those differences separately from unimplemented production controls. No result here establishes that a production gate (which does not exist yet) is vulnerable in practice.

Your prompt is well aimed. The word "separate" for registries is ambiguous: separate dictionaries populated from the same call are not independent constraints. A mutation can alter the source of truth and its check together. A checker can prove a graph conforms to a distinct approved contract, not that the contract itself is scientifically correct. The independent adversarial pass must therefore include the contract and its actual paths. Neither increasing the count of mutations nor an impressive-looking graph is a trophy.

### 1A. Reading ledger and reproduction

- Full primary local file read: `docs/plans/workflow.py` (through its final test), `docs/research/consensus-8.md`, previous review's `audit.py` and `arithmetic.py`. Ran the graph in a temporary directory, compared its log and JSON with the archive; read the actual script's implementation, not only its comments.
- Plans: checked the shared rules' reproducibility, separation, handoffs, day-0 and decision clauses; conversion sections 2, A1.2, A1.4, A3, A4.1 and A4.4–A6; map levels/checks and B4–B13. Read the relevant revised passages and crosschecked them with the graph; these are targeted reads, not a fresh full read of all historical plan material. Checked changed and adjacent cells of PLAN section 6, ruler §§5–12, trials, ideas, ranked-work, inventory, and the S2/S4 draft specifications. Checked the applicable sections of the archived comparison rulings and patent/damage records; I do not certify a fresh full read of every source in the bibliography, every inventory card or every unmodified row. There is no live publisher re-verification in this round. Findings refer to the source checked, not to assumed current upstream content. This limitation matters especially for assertions of availability and exact provenance.
- Previous eighteen mutations: the original `audit.py` targets the old API and node names; the unmodified replay is retained as `prior_api_replay.txt`. The current file's port of the eighteen is explicitly the block beginning with the comment "the second reviewer's eighteen" (workflow.py:993 onward); I ran it as part of the original suite. These are the carried-over tests, not 18 fresh findings.
- `audit.py` / `audit.txt`: all new mutation expressions, exact static findings, full-harness exit codes, and baseline schedules. Run `python3 audit.py /path/to/1-bit-summit-d47cbc8`. No source files are changed.
- `arithmetic.py` / `arithmetic.txt`: recalculation of both prior and additional math; `python3 arithmetic.py /path/to/1-bit-summit-d47cbc8`. The old arithmetic is repeated so numbers have one reproducible record.
- Source references below use the archive's file paths relative to its root and **one-based lines**. Short names: W = docs/plans/workflow.py; S = docs/plans/shared-rules.md; A = docs/plans/conversion-track.md; B = docs/plans/map-track.md; I = docs/plans/inventory.md. A line reference is to this exact snapshot unless another commit is stated.

## 2. Critical findings, with failing cases and proposed changes

### C1. A technical disposition cannot be emitted if the scoring task is blocked; LFM3 can be held indefinitely

**Change.** W:403–420, 906–945, 1130–1140; A:627–632; S:50, 60, 62. This is a baseline defect, not merely a hypothetical mutation.

Run witness `invalid denominator, source score cannot run` in the audit. Force FAM_INTEGRITY.lfm2=FAIL and A5.lfm2.score=TECHNICAL_DISPOSITION. Actual states: LFM2 score UNREACHED, LFM2 receipt UNREACHED, LFM3 conversion PASS, **LFM3 score UNREACHED**. Same problem if LFM2 conversion fails. The simulator checks dependencies before applying forced state to a node, so the TECH state is never reached when its prerequisites fail. The shipped case named "LFM3 goes on" only tests LFM3's conversion, not its score, and the separate TECH test injects TECH into a scorer whose prerequisites already pass. Neither covers the promised path.

A4.5 has the same problem: A4.5train FAIL plus A4.5score TECH leaves A4.5.done and A4.7 UNREACHED. A recipe that fails to produce a file or cannot be validly scored must not require the evaluator to manufacture a score status to permit further independent development.

Mutations 01 and 03: deleting the LFM2 receipt edge from LFM3 score and deleting all dependencies of A4.5.done each pass the entire harness. Mutation 02 makes T5a (an award predicate) the receipt source; static accepts it, the full suite rejects it only via the preexisting TECH scenario. A type named disp and a fixed-schema comment do not enforce the actual receipt sources. Mutation 25 adds H outcome to the receipt, and the full suite passes.

**Exact replacement for S §2C item 9 receipt/disposition sentences, applied in A5 and A4.5/A4.7:**

> Each registered confirmation or primary transfer request has an immutable request ID, frozen cohort or artifact target, reserved release slot, independently authorized evaluation and disposition authority, and preregistered operational retry policy. Its restricted request-state machine records valid scientific evidence or an explicit terminal operational disposition after the permitted attempts have ended, including a blocked prerequisite, invalid denominator, unusable artifact, unavailable asset, exhausted retry or owner stop. A blocked scorer does not run and does not emit a score. The request adjudicator can record the operational disposition without a score task's PASS or terminal science record. A receipt endpoint consumes only the exact registered request's terminal disposition record, never a trophy, a different request, a score-derived branch, or H. The externally visible receipt is an opaque ID and the same fixed status-free schema at the registered release slot for every request, without scientific or technical category. Technical diagnosis stays with the restricted authorized repair role; any result-dependent disclosure is logged as exposure. No scientific predicate treats operational disposition as a scored failure or a PASS. LFM3's primary evaluation needs the scheduled LFM2 request receipt and its own valid inputs, not LFM2's score or integrity. A4.7 likewise needs its own prior registered request receipt, not a successful scorer. Schedules explicitly test an unavailable parent denominator, failed conversion, exhausted technical retries, invalid artifacts and owner cancellation separately.

Graph change request: introduce explicit `REQUEST_{id}`, `DISPOSITION_{id}`, `RECEIPT_{id}` instances, with `DISPOSITION` a control-plane outcome (not model execution). Add an independently approved exact receipt table containing request type, source schema, endpoint, recipient and allowed release time. Require exactly that source and edge kind; disallow extra dependencies. Include legitimate administrative terminal paths without requiring blocked job dispatch. Do not confuse TERMINAL scientific results with TECH (which isn't in S:50's acceptance-state list). Dispatch at most the fixed authorized branches; a cancelled owner campaign doesn't give permission to start another one.

**Why it matters:** the project could successfully earn an LFM3 result even if the LFM2 denominator is invalid; the joint claim would stay open. The present graph converts the first family's scoring defect into the second family's prerequisite.

### C2. Default-deny is not implemented across roles; registered declassifiers are unrestricted bypasses

**Change.** W:639–645, 691–704, 803–841, 1106–1117; S:62, 98, 108–125, 309. Source checked: the code, and the actual role/data admission policy.

The checker stops traversal at any name in DECLASSIFY, and tests only consumers whose ROLE is "dev" or "steward". The registry values are prose strings. No validation of each declassifier's exact permitted inputs, fields, recipients, uses or timing. No check that every role belongs to the closed set. No policy on H->evaluator, evaluator->auditor beyond open-role exclusion, or steward protected payload->dev. The project's own rules require those distinctions.

Full-suite escapes: 05 sets unused optional A2.4fp.opt's role to an unrecognized string, then makes it read A1.3parent; 06 adds REPL_TARGET to unrelated A2.4fp.opt; 07 gives A2.1 direct RULER_ITEMS; 08 makes A1.3tern consume H_CONFIRM; 25 makes a confirmation receipt depend on H. Removing ROLE entirely (22) passes static checking and dies at JSON export, not a named role violation. Adding an extra declassifier over A1.3parent (24) passes static and breaks a built-in mutation test, as the older test expects the source to be restricted. Neither is a suitable defensive test.

**Baseline** W:158–182: RULER_ITEMS and EXCLUSION_LOCK have role "steward", which is an OPEN_ROLE. Their internal contents are protected under S:112. The graph doesn't distinguish that internal object from its opaque identity receipt. F0 and FAM_LOCK consume the same node; a mutation can grant direct RULER_ITEMS access anywhere. SCREEN outputs may contain excluded/kept identities; S:112 explicitly forbids guessable hashes over small reference universes. A proper digest can belong in restricted integrity manifests; a random opaque ID belongs in development.

**Noninterference test:** flips only PASS/FAIL of restricted tasks/predicates. It omits trophies, typed inputs, TECH, blocked/invalid cases, verdict fields, model names, timing and payload values. It permits *any* declassifier that sits on some ancestry route, not the precise channel carrying the observation. Example: with the same schedule and status, a receipt field encoding the benchmark score is a perfect leak. Neither topology nor flipping PASS/FAIL can detect it. This is not a claim the current receipt actually encodes that field. It is a counterexample to sufficiency of the test and exactly the concern raised by S:62. Similarly, the output membership of an adaptive contamination screen can become a membership oracle for the protected benchmark; the control is limiting the allowed source/query manifests, not simply removing match excerpts.

**Exact replacement/addition for S §2C item 9 information and test paragraphs:**

> Each internal artifact field has a classification and purpose, including R reference content, R output, H reference and output, reserve-audit output, target-map output, technical diagnostics, ordinary development data and public metadata. Declare a closed role enum and an explicit source-output to recipient-operation permission matrix; any undefined role, field or flow is rejected. Partition steward private item/reference records from public opaque lock receipts and admitted corpus certificates. Separate family-parent audit, H steward, H evaluator, scorer, adjudicator, map-discovery and map-audit contexts. Each approved declassification has a distinct versioned contract specifying exact source schemas, allowed fields, allowed destination task/operation/family/scope, completed-request and timing rules, and what variation is permitted; arbitrary dependence on a declassifier never permits access to its private source. F2 releases only the authorized transfer recipe/protocol, REPL_TARGET only to the named replication context, and completion envelopes only to their registered consumers. No third context may import H results. Represent X5 and parent item traces as protected per-family archive contracts. Access to those records is never implicit in the ability to receive an admission or receipt. Control queries against R/H, including screening, are restricted to independently registered source batches and detector procedures; no adaptive membership probing or return of uncertain match excerpts.
>
> Test the exact allowed declassification contracts against a complete synthetic input/output record, not merely the presence of one ancestry path. At least vary scientific outcomes, validity/status, award choice, artifact ID, content field, terminal timing and producer alternative. Compare all development-observable events and outputs for traces with the same allowed disclosures; any difference outside the permitted schema and release law is a failure. The static graph verifies the declared flow and its scope; an independent runtime negative test verifies actual filesystem, account, subprocess, metadata and scheduling boundaries before trust. An exempt path authorizes neither another path nor another consumer.

Graph recommendation: use a directed typed port graph: public receipt for manifests, restricted reference store, per-admission certificate, restricted claim outcome. Do not declassify an entire node. `ROLE` exact key set and enum check, `DECLASSIFY` structured schemas and exact edges, not strings. NI is a useful regression test only after the domain and observed outputs are explicit. Fixed-schema receipt should not expose error class to development; correct R row at S:98 ("Agents receive a completion receipt and a technical error class") to "Agents receive only the registered status-free envelope; technical details remain inside the authorized repair context unless separately disclosed and logged." A genuine scientific failure belongs in the restricted evidence, not the externally visible schedule.

### C3. Untouched LFM transfer is still vulnerable to family-map measurement, which the graph labels development

**Change.** B:462, 481–485; S:108, 119, 147, 317; W:499–505, 542–568, 75–81. The new B13 text says "Target map results stay restricted from Track A until both first frozen transfers have finished, except approved structural interfaces that carry no quality and bug reports." Yet B13 family struct/discovery/role/atlas/close are ordinary dev-role nodes. Only B13.gen/.paths get evaluator/auditor. B11 is a dev task over PARENT_ATLAS, an input whose legal alternatives include both LFM atlases. B13's D-driven effects are learned target measurements, not merely shapes. The model-specific dictionaries, conditional roles, norms, long-sequence mechanisms, failed interventions, reconstruction difficulty and layer sensitivities can all shape Qwen development or F2's adapter choice without any R quality metric.

Concrete baseline case: an LFM3 atlas completes before Qwen QUAL. The only restriction in W is the restricted-role set; its contents may legally be received by any dev recipient whose named edge it has. The graph accepts cross-family admissions and family maps before qualification (see C5). A later bug report needs structural correctness evidence and a screened scope, not an unlabelled optimization suggestion. Exposure from target learning is not restricted to benchmark numbers.

**Replacement for B13 item 6 latter sentences and conversion A5 freeze clause:**

> Target structural facts obtained from the file, pinned architecture code, and preregistered correctness and parity fixtures may cross into the frozen graph adapter. Measurements of the target's learned features, activation distributions, sensitivity, D quality, convergence, causal effects or benchmark paths are separately classified family-map private and cannot enter Qwen selection or the primary transfer recipe, unless the exposure is declared and that version is not the untouched primary. A target input statistic may be recomputed by the exact algorithm registered before F2 on the named admitted data and for its declared purpose; the raw statistic and any diagnostic plot are not a discretionary tuning permission. Family map work and Track A's primary conversion use distinct contexts even before scoring, with separate registries and safe structural receipts. No family semantic result flows to Track A until both registered first transfer requests have terminal dispositions and the approved release rule applies. A change prompted by a correctness fault is a versioned correction tested on Qwen and both targets; no original result is overwritten. Later target-informed optimization is adaptation.

Separate `map_family_{f}` from open Qwen development, and keep family X3/X4 outputs restricted (or explicitly post-primary-exposed). Declare an architecture adapter by input schema and allowed structural operations, not a pre-release of target results. This does not prevent independent map work; it prevents using it to tune an allegedly independent transfer.

### C4. QUAL: reject the new parent guardrail as an interpretation of the rulings

**Reject the claim that it follows from D3 and D6; accept the no-substitution rule if the anchor is required.** S:208–214, 234, 238–244, 314–323; A:55; W:376–380. Primary project evidence: docs/research/rulings-2-comparison.md:192–206. D3 item 2 and D5 set the benchmark loss guardrail against predecessor and anchor. D6 applies this to steps with the first predecessor equal to the anchor (D15). D14 chooses the first recipe whose lower retention bound reaches 70 with "every guardrail"; it does not add a new reference. The parent is the denominator, not the lineage anchor. T8 has its own parent-comparison predicate and should not be used to alter QUAL by implication.

This is a large practical change, rather than phrasing. If mean parent score is P and every candidate benchmark point estimate is at least its parent's minus 3, macro student is at least P − 3, and observed retention is at least 100(1−3/P). With historical P=58.24, that is **94.8489%**, not 70%. The one-sided bounds make the new requirement stronger still. This calculation is a point-estimate implication, not a derivation of the joint CI. A simple ten-task synthetic example (in arithmetic.txt): parent 60 on each task, covariance floor 10, Qwen output 45. Retention is 75%, change versus anchor +35, change versus parent −15. With small uncertainty it qualifies under the original references and fails under the new reference. The owner chose early transfer specifically to avoid waiting for a much stronger T4 milestone. This proposal effectively replaces that decision with near-frontier transfer.

**Exact replacement for A:55's final QUAL paragraph; D14 should explicitly ratify it:**

> QUAL consumes the preregistered eligible strict parent-only Qwen cohort, the pinned parent's valid ruler denominator, the exact canonical formula anchor, and the predeclared predecessor for that lineage (the anchor on its first qualifying submission). It requires the one-sided retention lower bound at least 70% and the D3/D5 per-task noninferiority guardrails against the anchor and predecessor under its allocated error budget. The parent per-task contrasts are all reported, and are not a QUAL guardrail unless the owner makes a new explicit ruling. If the canonical anchor cannot be validly scored, QUAL and the affected rungs remain open under the predeclared retry policy; an RTN score, released-file result or weaker anchor never substitutes. Independent T4, T6, T8, training and scoring remain eligible. F2 consumes the first awarded QUAL by fixed submission order. T8 is separately measured by the approved parent comparison and its explicitly ruled guardrails.

The anchor must be independent evidence. W:314–318, 366–369 combines both floors into T2score, whose PASS is ANCHOR_F. A valid scored covariance anchor should be consumable even if RTN cannot be scored; the T2 trophy remains open in that case. Conversely a successful RTN score cannot stand in for covariance. Split immutable `A4.1rtn` and `A4.1cov` artifact records (RTN can be reused exactly), their score records and canonical anchor certificate. T2 joins both. F0 freezes the solver/data policy before scores, and the manifest binds its admitted sampling before solving. Distinguish technical noncompletion from a covariance solver giving a scientifically poor but valid strict result: the latter *is* the anchor, not a reason to change it.

This is an owner-level scientific choice. If a stricter parent guardrail genuinely is desired, record the different threshold event as a new option with the arithmetic above and explicitly approve it. It is not jointly ruled merely by adopting an ambiguous interpretation. I do not unilaterally change D14. In §2B and D15 replace "only affected rung" with "affected rung and, where that exact anchor is required, QUAL; never unrelated scoring". No weaker substitute.

### C5. Family scope lost at typed joins; child maps and B11 can use the wrong family

**Change.** W:499–537, 542–576, 585–603; B:407, 436–439, 481–483; S:57, 66–70, 144–148. This is the same underlying issue at multiple interfaces. A typed input says an artifact has a kind, not that it is of the family/parent/map version a particular consumer needs.

Baseline: simulate QUAL FAIL. Both LFM conversions are UNREACHED (F2 absent); but RTN and shared X2_FILE PASS, **CHILD.lfm2.struct, CHILD.lfm3.struct and CHILD.lfm3.role PASS**. No LFM child packed artifact is available from conversion. The simulator treats any Qwen strict file as enough for any child's instance. Generic PARENT_ATLAS accepts Qwen, LFM2 and LFM3; PARENT_PATHS likewise. B11 explicitly uses Qwen ADMIT_D and defaults to Qwen B3 in FLOOR, even for the claimed LFM instance. B10model.lfm3 may accept the Qwen parent's path token. The shipped test "An LFM file is audited against its own family atlas" forces Qwen B8.roletest FAIL and asks whether the generic B11 runs: an untyped join passing is exactly what should not prove the claimed property. Mutation 11 changes a child's registered floor to PLAN_CLOSED and passes the full suite.

More: every child map asserts its own six-level finish but W:517–529 has only a single generic role result, a site-task PASS and joint PASS. B8.all on the parent must bind 56 distinct IDs; same obligation for child and family (32/48 or actual graph count). B13.close needs the explicit full inventory, validated wiring, all distinct sites, non-site residuals and widening, and B13.paths needs all-item certificates, not one tested role. Prose makes these requirements explicit; registry and synthetic test erase them. Do not infer that an actual typed gate would accept them solely from the schedule; rather the checker cannot prove what its comments claim.

**Exact replacement for B11 dependency and child template contract (retain the other work):**

> Instantiate all file, corpus, atlas, per-item path, role, site and numerical-floor inputs by family, effective-parent hash and map or file version. A child's file input is X2_FILE.{family}, or a separately registered released-file import for an explicitly allowed non-strict diagnostic, and must name the child's exact bytes. Each family has a B11.{family} template using ADMIT_D.{family}, its parent's own floor and parent atlas, and that exact file; B11's own student dictionary and interventions also require the child's numerical/graph parity certificate. An eligible incomplete atlas permits a named partial diagnostic only. MAP-1BIT and MAP-GAUGE require every role in the frozen covered inventory with the declared coverage evidence, all three views and powered controls. A child's own map needs that child's structural certificate, its own role-test inventory, validated wiring, all distinct required site closure certificates and all non-site evidence on one version, joint closure and widening, and its exact per-item score or separately authorized audit archive, with the same family's parent paths on matching semantic item IDs. A parent's complete map and another family's certificate never substitute. MAP-CHILD is open if any required evidence is missing.

Graph: family-specific PRODUCES/INPUT_KIND or a discriminated union with tested instance equality; explicit family readD, teacher, floor requirements on each family variant. Add `B11.qwen`, `B11.lfm2`, `B11.lfm3` and exact artifact/atlas/own-child-floor joins. Use closed typed `CHILD_SITE_SET` and `FAMILY_SITE_SET` predicates. Parent path generation X5 should join the evaluator's actual parent-generation archive (see C6); partial certificates are not complete M4 predicates. Test with only Qwen RTN present and no LFM strict publication; family child jobs must be absent. Test LFM2 file plus LFM3 atlas and same-family wrong parent/variant/dtype. Test duplicates and incomplete 55/56, 31/32 and 47/48 at the model-specific certified count. Distinguish a Qwen role proof from an LFM family role. A generic partial atlas can honestly exist but cannot be promoted to closure.

### C6. Path audit and replication evidence do not bind exact archive, family and claim

**Change.** W:427–449, 493–537, 568–578; B:403–407, 439; A:636; S:148 and D7.

(1) W:433–437 simulation witnesses: force T8, T5a, T5b FAIL, T4 remains PASS. REPL_TARGET, A6.train, A6.score, **both** LFM A6.score.* and T7 still PASS. A6.train declares only trainF, pack with F1p; no family-specific teacher, admitted corpus/target, lock or verification operations. A Qwen award is not a certificate authorizing two LFM replications. T7's only predecessor is Qwen A6.score, although it describes T7a and T7b and all claims. A6 training replay of a recorded checkpoint can have different input operations from a new independent replication, but exact scope cannot be assumed.

(2) B10parent has core integrity from A1.3parent but no typed parent-generation archive input with exact identity; core integrity is not the generations. Family paths have B13.gen (better) but W:502 PARENT_PATHS only says "same family" while producer list pools all families. B10model should consume item-specific paths that are valid, not require full parent MAP-M4. The first reviewer's correction about keeping parent paths was right in prose, but the join fails to encode the correction.

(3) X5 misses any archive producer for A5.{f}.floorscore (W:415–417, 568–569). No `binary_archive_{f}` emitted there despite strict eligible floor files by X2. A6 and every other real eligible score producer must be audited by exact artifact class. Released binary files are admitted via import paths not X2_FILE, so the child-map dependency on strict X2 alone cannot build the released non-strict diagnostic child that B:407 includes in per-item paths. If user actually wants six-level maps for every packed file, the current graph offers no separately authorized audit-only score path for otherwise unscored intermediate artifacts. Every file can get an unscored structural/gauge map; to get M4 it needs a sanctioned archive. Do not give routine intermediate training checkpoints free R reads to fix this. Such audit jobs have sealed outputs and named authorizations and are separate from counted confirmation.

**Replacement for A6 and X5 contracts:**

> REPL_TARGET.{family,claim} binds the exact awarded result, original parent and teacher, recipe and data manifest, archive hashes, reference and score protocol, claim-specific margin and seed/replication rule; the exact replay and fresh-replication jobs are distinct. Each job uses only the matching family, authorized replay inputs or independent seeds and admitted data, native teacher/cache policy, and exact output files. Each score consumes the matching replication cohort and family's valid integrity. T7a is an exact replay predicate and T7b an independently powered equivalence predicate for that named award, never a single common Qwen score. The public replication receipt releases only the authorized material to a separately isolated replicator, not development.
>
> Each eligible scoring operation emits a typed immutable per-artifact generation archive, including each scored strict floor, each binary released comparator and each valid member of a scored cohort. Archive pointers identify the canonical parent/archive by family, semantic item/sample/turn identity, evaluator and protocol, input and output hashes, and scoped audit authority. B10parent joins the actual parent archive, not integrity alone. For an eligible unscored artifact, structural and damage work is available immediately; a full child map needs a separately registered sealed benchmark audit request before M4. This request never makes the artifact a counted recipe or informs selection. For released files outside strict format, an expressly named import-class child/map audit uses those exact bytes and cannot award a strict conversion trophy.

Register explicit per-family and per-claim instances, and add family matching tests. Decide explicitly whether T7 includes T6 or a rung (A6 says "each claimed result" but allowed list T4/T8/T5a/T5b). If the original T7 promises reproduction of T4 only, keep it and name additional claim-specific replication waypoints; do not silently expand or narrow the trophy. The owner may authorize additional targets.

### C7. H can run against the wrong protocol and does not join the registered claim evidence

**Change.** W:78, 96, 440–449; S:100, 124; round-2 rulings:207. The new H policy is conceptually the right fix. Its graph is not the policy. H_CLAIM is dev static D3 only, while CLAIM_CAND pools Qwen formula, recovery and both LFM cohorts. H_CONFIRM uses Qwen SC for every family, not the relevant family integrity/protocol and registered reference; BROAD_CLAIM joins H_CONFIRM and H_CLAIM only, not the applicable R evidence or cohort binding. The typed candidate does not include the exact reference. It can be from an earlier or different lineage. A failing target parent denominator is not repaired by a valid H score, and an LFM H claim should not be blocked by unrelated Qwen ruler integrity. Conversely the Qwen core failure test blocks all H_CONFIRM by design. The H registration itself must be restricted when claim inventory is result-dependent.

**Replacement for S rule 11:**

> Before allocation, a restricted claim-registration record fixes the exact family, candidate/cohort hash or preregistered cohort-construction procedure, reference and its family-specific protocol, endpoint, power, null, alternative, alpha and applicable R evidence class. A preallocated H panel may be generated before the candidate cohort exists; its eventual binding to the exact frozen cohort is validated before any H score. Independent authoring is separated from the overlap steward, who alone sees the protected item universes. H_ADMIT names the frozen comparison and sealed independent panel and its admission evidence. H_CONFIRM.{family} consumes a matching candidate and reference certificate, that family's admitted evaluation protocol and scope, H admission and its own authorization. A broad claim joins the exact registered H result and every R or other independent result required by that claim; H alone never replaces a failed prerequisite. Separate claim IDs handle exposed lineages and previously untouched ones. No H judge, annotator, authoring or screening model subjob runs without its own operation approval. H outputs stay in the adjudicator context; the developer cannot use H to tune future versions.

H size is still not a number to invent. Lock paired estimand, task mix, meaningful effect, power and explicit multiplicity before allocation; a claim about ability beyond fixed R requires an independently authored test distribution and report its scope. A fresh reserve is not an H. H must also be screened against authoring sources, candidate/teacher descendants, T/D/V history and protected R. If R was public, ordinary prior exposure to a benchmark is possible, so distinguish operational exclusion and proof of non-contamination as S:110 correctly does.

## 3. High severity: checker contract and dependencies

### H1. Campaign registry and operations declarations are not independent, can omit direct run approval

**Change.** W:56–95, 98–115, 788–832, 580–603; S:51–53, 61, 70. `run()` computes graph edges and CAMPAIGN from the same `ra` argument. So equality of direct authorization set and CAMPAIGN doesn't establish the correct or nonempty set.

Mutation 09 removes A4.1Lr's direct RA_race and its CAMPAIGN registration; D1/D2 inherited through the baseline pilot satisfy the other check. Full suite accepts, while A4.1Lr still declares model operations. Mutation 10 removes training/teacher/readT ops as well (retains pack); full passes. Mutation 27 turns B6 label fitting into a static task by dropping its ops + direct authorization; full passes. Mutation 26 removes all three pack declaration, strict output and X2 registration: static accepts; existing harness later crashes attempting to remove the absent producer. This last case isn't rejected for the correct reason. This directly refutes claims the registries are independent simply because there are several dictionaries.

**Replacement checker doctrine:**

> Maintain a separately reviewed immutable operation/consumer/authorization/producer obligation catalogue keyed by semantic template and version, not auto-filled by the graph-declaration call. The checker verifies the declared template set, operation set, exact input/output kinds and their scopes against that catalogue; model operations must have a nonempty exact direct-scoped campaign. Removing a task, operation, capability, output or registry row cannot make its obligation disappear. Changes to the catalogue are explicit plan amendments with separate evidence and review. Unknown or missing roles, kinds, operations, registry entries, family floors and edge schemas are named validation errors before traversal/export. Derived graph tables may be generated from the catalogue but are not independent validation of it. All actual inference/training dispatch below a mixed template is enumerated by the production operation gate, including nested calls and subprocesses.

No single mutable Python file can protect against wholesale semantic changes to code *and* its expected contract. The aim is detect accidental drift and falsifiable mismatches. Store an approved normative table independently from generation; edit operations in one source with evidence, and use a checker that consumes a separately reviewed obligations oracle and tests semantic instances. An explicit empty-requirements entry for legitimate fwd or pack operations is different from an accidental missing REQUIRES key. At present fallback `REQUIRES.get(op, [])` and `FLOOR.get(k,"B3")` silently allow missing rules. Qwen is not an acceptable default for an unknown family or child's floor.

### H2. Family requirements underdeclared in REQUIRES

**Change.** W:70–95, 394–420, 434–436. Mutations 12, 13, 14, 19 each pass the entire harness:
- drop ADMIT_PROMPTS.lfm3 from LFM3.gen; genF only needs F2.
- drop FAM_INTEGRITY.lfm3 from LFM3.score; score_f requires lock+evaluator only.
- drop FAM_INTEGRITY.lfm2 from T6_CMP.lfm2.
- drop LFM3 floor's CALIB_T and remove calT_lfm3 operation jointly.

Baseline has those edges, but checker doesn't enforce the universally worded policy. Additional PRESENT entries for selected examples are not equivalent to a rule across all family scorers. W:549 and 519 advertise "dictionaries, labels and discovery" without label and possibly intervention discovery operations. W:185–186 and 383–385 execute parity/parent pin on fixtures with no explicit admitted fixture scope. A2.3pre and Boole counterpart describe admitted non-R fixtures, but require no fixture admission, and A1.2c has none. Pure synthetic parity fixtures can bypass protected-data screening only under an explicit synthetic fixture certificate; they still need approved model forward. If they contain real text, admit it under the appropriate lock. A4.1Lf should name its diagnostic input exactly; A4.4cut and all selection steps that actually run KL have to declare the KL floor and relevant D or V reads. A6 as in C6 is an underdeclared model operation. B11, H as above.

**Exact per-operation rule:**

> Every family prompt-generation operation is registered as gen_{family} and requires the exact family effective teacher, F2 or explicitly approved audit-control exemption, and ADMIT_PROMPTS.{family}. Every family counted score operation requires its own protocol lock, evaluator and FAM_INTEGRITY.{family} PASS, except only the named parent scorer establishing that integrity, or its independently authorized audit protocol (which has its own integrity predicate). Every family calibration consumes its own admitted calibration manifest. Each training operation, including replication, declares its exact teacher, split/admitted targets, objective, recipe/version, fit or replay purpose, and campaign. A forward on fixtures needs the exact synthetic or screened fixture receipt; no generic "fwd" grants access to data. Label fitting, discovery interventions, dictionary fitting, generation and gradient checks each appear as declared operations when used. A family or child numerical operation uses its own explicit floor; a parent parity/calibration operation that establishes it has a named exception, not a fallback.

Do not demand a Qwen B3 floor of the LFM reference comparison that creates its own floor; scope the KL operation and its baseline. Do not add duplicate dependencies where the same exact record is guaranteed by lawful typed evidence; check the output identity.

### H3. DONE_OK, COND, receipt and administrative capabilities lack exact consumer binding

**Change.** W:605–633, 773–804, 939–944; S:60. DONE_OK registers a source with prose reason, not a source-consumer pair. For example mutation 18 makes recovery A3.1 wait for unrelated formula A4.3 done, passes suite. Mutation 21 adds a B12 done dependency to A4.4 and registers B12: the static ABSENT relation only rejects capability dependency, so the whole suite misses this potential scheduling hold when B12 is unavailable. The existing tests use B12 FAIL, which done accepts; they do not test blocked or never-run. Mutation 23 globally marks D12 conditional, accepted statically; harness complains because earlier test expects D12 not registered. Need an independent rule that D8 alone has that conditional oracle. Current `edge_ok(RC,"FAIL")` true since RC shares TERMINAL with done; actual receipt simulator always sets PASS, so invalid receipt state not exercised.

**Replacement:**

> Register a closed table of (consumer operation, predecessor kind and exact evidence type, allowed status and scope) for every non-pass edge. A done edge is permission to consume that specific terminal scientific evidence, not a portable permission attached to the producer. A cond edge must name the exact conditional decision and validated condition/absence oracle. A receipt edge requires a valid receipt record, never a generic scientific status. A disp edge belongs to the explicitly registered receipt authority only. An approval, lock, admission, certificate or integrity predicate cannot be downgraded to done, receipt or disp. Check schedule independence using all scheduling relationships and unavailable states, not merely capability ancestry; distinguish completed negative science from a never-run or invalid task.

For dependencies optional by plan, represent an explicit policy to attempt, record scientific outcome or close as unavailable/unsupported with reason; do not use FAIL to hide a technical or input absence. A4.3 proxy unavailable currently holds A4.4spec/A4.4; B4p BLOCKED_DEPENDENCY holds overlay and B13freeze despite B5native running. If a method test is load-bearing for transfer of the map procedure, identify the minimum valid native/synthetic alternative, not an invented dictionary result. If A4.3 catches a real implementation defect, affected arms should stop; if the optional proxy data or implementation cannot be acquired, Qwen-native baseline arms may proceed after their own valid paper/synthetic checks. If the reviewer intends the proxy to be mandatory even if inaccessible, state that explicitly and remove the conflicting "prioritizes only" inventory/scheduling language. This is not license to bypass correctness evidence.

### H4. The simulator tests reachability with status strings, not the purported lawful schedule

**Change.** W:906–945, 1106–1117, 1132–1196. `simulate()` creates every decision PASS before checking its dependencies; mutation 20 adds D8 -> B1, whole suite passes, and the decision can be PASS even when B1 fails. `can_run()` checks only dependency edge status, not producers; `can_run({"EXCLUSION_LOCK":"PASS"},"ADMIT_T")` returns True with no producer. The actual simulator does check *some producer* has PASS; do not conflate these two functions. All tasks/predicates default PASS, even a trophy and a valid H comparison. This is optimistic existential reachability under assumptions, not evidence that an actual complete design exists or has satisfied claims. It never instantiates a version chain or distinct per-site records, models duplicate IDs, or consumes budgets.

**Replacement:**

> Describe the present uninstantiated graph schedule as optimistic abstract reachability, not production authorization or evidence. Add a small deterministic instance-level contract harness using synthetic certificates (no model): enumerate allowed payloads, artifact and producer IDs, operation scopes, version families, input bindings, site sets, applicable decision proofs and budgets. Every decision and authorization is either an explicit externally provided validated fixture or is derived after its actual dependency predicates; do not pre-pass derived decisions. An input is not dispatchable, and readiness for any typed consumer requires resolved matching producer evidence. A successful result must be an actual eligible record, not a default status. Simulate missing, blocked, invalid, rejected, exhausted and not-yet-produced alternatives, and separate positive and negative evidence from operational dispositions. Check each prohibited case for its exact validation reason. Report separately static declaration conformance, synthetic instance conformance and production runtime enforcement.

Version-chain test: supply one base candidate (version 0), create version 1 with the correctly preceding certificate, ensure it succeeds; repeat same ID, version 3 skipping version 2, wrong lineage, self dependency, cyclic alternative, and a stale prior approval; all must fail for the named reason. A producer intersection computes what all alternative producers need in an abstraction; it cannot prove version equality or exact data ancestry. The registry should explicitly mark recursive type arcs plus well-founded instance order. For PLAN_CLOSED, pass exact commit+both review signatures+owner acknowledgment, no generic decision inherited from previous commit. The comment at W:163–165 vicinity / 657 registry loop says inputs too; actual loop only adds task/authorization edges (W:652–655). Most typed inputs implicitly depend on producers, but the closure and admission record must be validated per instance. This is a comment discrepancy, not by itself a claim that a real task can launch while PLAN_CLOSED false.

### H5. Admission kinds and on-policy descendants

**Change.** S:110–118; W:162–181, 234–243, 279–300, 395–405; A:425–428, 536–538 and 606–610. Mutation 16 replaces ADMIT_D.lfm3 producers with Qwen B2.screen (all emit the same `admission` kind) and passes full suite. Mutation 17 lets static A2.2 emit a role hypothesis through a coordinated producer registry change; full suite passes. Baseline: force A1.5gen, A1.5desc and SCREEN FAIL; SCREEN.static PASS makes ADMIT_T, multiple family prompt, D, calibration and A1.5 nodes PASS. This could be a legitimate alternative raw-text path *if* the exact objective explicitly needs no teacher target, or if an already admitted target cache is supplied. It cannot certify a new teacher-generated descendant whose screen failed. The graph does not distinguish those cases. A raw admission and a generated target-cache admission cannot share a generic unconditional certificate kind.

Furthermore on-policy implementation A3.3early and A3.3late declares train+gen in one operation; no separate descendant screen/target cache admission in graph, despite S:118's explicit requirement. Same for formula and transfer on-policy choices when the chosen recipe uses student prefixes. One initial ADMIT_T is not an authorization for future generated continuations. W:236 and 397 consume generation via done, which is valid only if the produced batch has eligible bytes even on negative science. Train failure with no record/batch is not an input.

**Replacement (extend S rule 5 and A3.3):**

> Each source, split and purpose has its own manifest and producer interface. Raw text, prompt admission, generated-descendant text, teacher cache and independent verification panel are distinct typed certificates. Generated/adaptive batches carry exact source, prefix, position, family and effective-teacher IDs, admission and target-cache identity; no generic SCREEN PASS admits an arbitrary corpus. A static-only admission is legal only for the exact fully satisfied approved detector protocol and appropriate raw-text objective. Every on-policy training step registers a versioned batch sequence: admitted prompts, generation from the frozen current student, target scoring by the pinned teacher, restricted descendant admission of all consumed material, and then authorized loss/backward consumption. The ordering of screening versus teacher scoring is fixed to avoid derived protected material entering a shared cache. A rejected batch never reaches backward; a permitted resample gets a new ID under the frozen rule. Mixed jobs contain these separately scoped operation and evidence subjobs and cannot pass on the initial T admission alone.

Use one source-batch screen template with tagged artifact outputs, not one unrestricted global PASS; test wrong split, stale cache, teacher mismatch, same-family wrong model, failed generated-descendant admission, and an authorized raw objective that does not require generated targets. Independent static or synthetic corpus paths remain open.

### H6. Race completion, V_audit and future versions

**Change.** A:521–562, 569–576, 595–610; W:331–359. Good prose: stages separate fixed training and selectors, stage certificate; no hindsight from 250k into 100k; complete race must join every required arm. Actual A4.4 requires one ARM_CKPT successful input, A4.2 and A4.1Lf done, F1s/V_READY. No required design manifest or complete arm set. A single checkpoint can satisfy the input; T3 then consumes A4.4 and audit done. Same for A4.6sel with one guided candidate; it may select a recipe for confirmation but cannot thereby establish map causality. `A4.4audit` is ordinary dev role, so regret data is available to that selector's own context and possibly used to improve later versions; S:99 says never tuning and A:549 says no feedback into that selector version. These are inconsistent. A4.7sel says fresh V, but graph uses the original F1s+V_READY and unversioned input; nothing ensures freshness or query allowance. A stage cut on KL and top agreement + V needs protected V_select (allowed developer selection), not V_audit.

**Replacement:**

> Freeze a required design inventory before dispatch: starts, optimizer mechanisms, treatments, matched controls, seeds, stage exposures, budgeted queries, expected artifacts and valid cut/disposition rules. The final selection consumes a complete-design evidence join keyed by design version and explicitly records every required treatment, outcome or authorized cut; ONE eligible checkpoint is enough to start a comparison, never to pass T3. A matched map mechanism's advantage requires its own complete treatment/control join, separate from selection of an eligible candidate. No arm is excluded merely for cost or a discouraging proxy. V_audit runs in its own reserve-auditor context on the locked comparison set, once, produces restricted regret evidence, and may not feed any unlabelled version's selection. A later use is logged as reserve exposure, requires a new selector and fresh independent audit panel under its own query manifest, and never calls the old audit independent. A4.7's selector consumes a distinct fresh V certificate and version-specific F1s, advances the query and alpha ledgers and cannot reuse the exhausted V panel. T3 may report an unfavorable valid regret result, but never a nonexistent audit record.

Confirm training and score separately: update A:576 to specify A4.5train needs recipe+T+teacher+training run authorization, D6 and preregistered cohort, but not core R integrity/evaluator; A4.5score needs the exact frozen cohort and the core/evaluator. Same distinction in A3.1:402. A4.5 cannot be held on a release comparator; that fix is retained. A4.6's G_sign and E_init branches need appropriate stage/initializer contracts and matched search exposure; any single winning recipe needs fresh confirmation, not the inference that map-guided conversion is better solely from that selection.

### H7. Recovery checkpoint type too broad

**Change.** A:416–419, 425–436; W:285–300. Text now requires A3.2's start to be a named A3.1 artifact; A3.3late requires A3.2's named checkpoint. REC_CAND includes A3.1, A3.3early, A3.4, A3.2, A3.3late, A3.4b, and one REC_CKPT fed by a generic selector. An A3.3early or Boole checkpoint can be the only available REC_CAND and satisfy an A3.2 PrismML start. A3.4 text says reserve is required; graph correctly allows its stage 1 before reserve (selected stage 2 needs it). Adjust prose, not add delay. Negative control: exact same geometry and parent, different recovery lineage and origin step, rejected at join.

**Replacement:**

> REC_CAND and REC_CKPT are discriminated by recovery lineage, original imported or projected initializer, stage, checkpoint policy, frozen reserve selection version and actual artifact. A3.2 (PrismML stage 2) accepts only the selected eligible A3.1 record; A3.3early is its own initializer; A3.3late accepts the registered selected valid A3.2 record; Boole A3.4b accepts its own A3.4 stage-1 checkpoint. Alternative on-policy or extended stages need distinct registered recipes and predecessor policies. A3.4 first stage needs its projected hash, admission, recovery lock and teacher/data; its reserve-selected second stage additionally needs the proper F1s and checkpoint certificate. Final REC_SEL is per lineage and binds its exact recipe and independent cohort. Mere training or scoring a checkpoint never makes it an anchor or a predecessor.

No need to wait for a scored recovery anchor to train or score an independent cohort. D15 governs its counted rungs. W:305–309 generic ANCHOR_R/PRED_R also need lineage and exact predecessor identity, not any successful producer. Mutation 15 registers original Boole as projected anchor and static accepts; full suite has an incidental collision with previous mutation. Keep both Boole score classes distinct in the catalogue.

### H8. Map obligations, multiplicity and the native versus semantic finish

**Change.** B:91–150, 344–388; W:464–492, 545–565, 577–578. The repaired text correctly separates native wiring, provisional semantic wiring, role evidence, site closure, whole-model closure and the bounded certificate. Keep that separation. But the graph's VALID_WIRING requires only completed provisional wiring and one B8.role. ROLE_SET is a predicate on one B8.role, not a set-valued join. B8.all has one predecessor called MAP-L-sites, not an independently enumerated set of sites. B13.close conflates role, wiring, site and joint evidence into one task and MAP-LFM needs that and paths. These templates need typed artifact joins and quantified obligations, not merely names describing them. A validated label for layer 0's first MLP feature and a wiring file with 99% unresolved coverage cannot certify full wiring, let alone a role set for layer 27.

**Replacement:**

> Every map version enumerates a closed structural site universe independently from its actual evidence submissions, including all native operations outside the site list. Role-set, wiring, site-closure, joint-closure and path predicates consume exact inventory versions with explicit cardinalities and identity constraints. They reject missing, duplicate, incompatible and unresolved records where the predicate requires complete coverage. Partial graph evidence remains useful and may authorize its own local comparisons; it does not award MAP-WIRING as a complete wiring claim. Each family uses the same levels and per-site/disjoint-operation obligations with its own site and operator inventory. No task's PASS is a substitute for the constituent certificates. B13 and CHILD emit each stage's evidence separately even if one campaign implements several stages.

A second point: B:149 correctly gives the miss probability under explicit assumptions; the planting procedure does not establish a universal lower detection bound for unknown natural roles. Use it as a calibrated lower bound only for the preregistered role class for which representativeness has been justified. The literal finish remains open without an exact argument for unresolved roles. B:60 now says this explicitly and I accept the restoration. Do not move those roles into a structural identity term merely because the model is insensitive to them on the panel.

For multiple claims, define the target error event and power before tests, not one marginal 95% interval after another. A 90% *joint* power target, using a union bound on false negatives for 56 required tests, needs per-test power at least 0.998214 (32: 0.996875; 48: 0.997917). This is not a universal design requirement or a recommended Bonferroni confidence adjustment; it shows why powering one site at 90% does not imply adequate power for joint closure. An intersection-union claim that requires every individually valid component to pass can control its false-positive rate without Bonferroni across those components; that does not solve the joint-power or separately reported multiple-trophy problem. The script computes the illustrative bound.

### H9. Failed optional measurement, missing evidence, and scope of independence

**Change.** B:278–290, 315–317, 339–346, 462; W:452–469, 542. Baseline case in audit: B4p BLOCKED_DEPENDENCY yields B5native PASS but B5overlay and B13freeze UNREACHED. B4p FAIL yields B5overlay and B13freeze PASS. One B4 task combines optional published dictionary availability, local fallback training and all measurements. A terminal scientific failure can have useful evidence, but a technical absence can leave no usable basis at all. The graph holds the entire LFM structural adapter behind that task. Conversely, it permits an overlay on a failed B4 even if the failed measurement did not emit a compatible basis. Mutations 17 and 20 further illustrate generic producer and conditional scope weaknesses.

**Replacement:**

> Each B4 site has a separate compatibility result, eligible basis or native-only fallback, measurement evidence, and optional dictionary acquisition disposition. B5native and architecture-specific structural work do not require published dictionary coverage. B5overlay consumes a compatible basis certificate per affected site, not B4's completion status. B13's first structural method version rests on the native implementation's verified common interfaces and the separately approved structural adapter; record which B4 measurement evidence was available when semantic policies were frozen. A missing dictionary leaves its measurement or overlay open; it neither grants a reconstruction claim nor blocks a distinct family's native inventory. A subsequent semantic method revision carries its own exposure record.

This is not permission to redefine MAP-FIRST; D10 still defines which evidence counts.

### H10. Site audit and role discovery need separately scoped operation declarations

**Change.** B:323–330, 354–372, 479–483; W:464–478, 519–522, 549–552. B6 declares label, but LFM and child discovery say dictionaries, labels and discovery and declare only dict, fwd and readD. The first-site and per-site discovery loops include fitting residual dictionaries; their declarations omit dict. If a local labelling model is used, its own pinned tool admission, permission, text split and hook-specific authorization need to be checked; its absence cannot be disguised as an ordinary forward call. B7native may be purely static for exact linear paths; measuring conditioned coverage is a separate execution. B8.confirm also requires complete frozen role evidence, not only any tested role.

**Replacement:**

> Every mixed map stage is decomposed by actual operation: static byte/algebra work, activation collection, dictionary fit, local labelling-model calls, evidence-only label adjudication, causal intervention, and protected trace work. Declare and authorize each invoked operation and its precise asset class and role. A role hypothesis emitted during discovery is not a confirmed causal result. An exact native wiring build, without measured coverage, is a static structural certificate only; measurement and map validation consume the corresponding evidence joins.

This corrects a semantic omission in the existing graph, not just the checker mutation surface.

### H11. Real-format conformance, comparison and map artifact registry

**Change.** A:190–202, 244–245; B:436–439; W:496–510, 568–576, 585–601. The current prose accurately distinguishes a lossless importer from a canonical encoder, a file that physically stores extra high-precision gains from a strict result, and parent-only work from a release import. The graph input X2_FILE accepts only strict_file, whereas X5 deliberately accepts released binaries, including original Boole outside the strict format. B11 has two specific gauges, but the generic child-map path consumes X2_FILE only. A released binary comparator's archived generations could therefore enter a strict child's path obligation with unrelated strict bytes; the same file cannot legitimately complete that child's map if it is outside the strict-file registry. This is a design type mismatch, not a reason to grant a non-strict model a strict trophy.

**Replacement:**

> Keep a verified artifact catalogue with distinct strict-converted, strict-recovered, binary-comparator-outside-strict, ternary-comparator and other diagnostic classes. X2 strict files remain restricted to the first two classes; released binary comparators have a separate typed file input for map and path work. Every MAP-CHILD and B10model instance binds the identical verified artifact hash, class, parent, family and protocol throughout its own structural, causal and archive stages. The map trophy labels retain that class and never confer conversion-format compliance. A released-file import or a synthetic codec PASS is not an executable graph certificate; B11 and T1c consume their applicable coordinate, conformance and runtime parity evidence before drawing a causal or generation conclusion.

The claim that the map compares each packed file and every released 1-bit file is otherwise not implementable without either a silent exception or a new asset kind. This also answers the inventory's crosswalk question: packaging is not provenance, and graph parity is not implied by a catalogue entry.

## 4. Moderate defects and source checks

### M1. Reserve sample design and selector criterion

**Change.** A:253–266; S:99; docs/ruler-spec.md §§5–8. The corrected close-candidate discordance argument is right. The arithmetic script reproduces 10.5d/δ², examples 10,500 and 26,250 under the stated discordances, and the two published T4 SE figures under their different sidedness assumptions. These are normal approximations, not finite-sample guarantees for the weighted clustered ten-task mean. The formula cannot determine the query budget or detect a miscalibrated proxy. A:264 says the pilot pair reports regret; A:262 defines regret on an independent comparison of candidates, not the parent and RTN used to size the reserve. A pair can furnish an initial screen check, not validate a near-tie selection rule on a multi-recipe race.

Replacement for A:264 final sentence:

> On the pilot pair report screen validity and the initial paired discordance. Estimate candidate-selection regret only with the preregistered comparable candidate set and independent V_audit outcomes, including close-pair regret and uncertainty. Never infer selection validity from parent-versus-RTN separation. Insufficient resolution yields a declared tie or new version with unused evidence, not a forced ranking.

### M2. Source table language and the strict format

**Change.** docs/ideas.md:52–53, 110–111; B:176–178; A:195–202. The new active mapping rows are much better than the historical forward-looking claims. I44's original row still says each weight is a sign and asserts an exact footprint; a group scale is a learned quantity too, and a sign perturbation can interact with other signs and scales. I45's active correction correctly handles PSD, zero curvature and adjacent FP16 grid candidates. Its original row should not be read as a global optimality proof. B's description of short convolution as an exact gated polynomial applies to the specified branch expression, not automatically its norm, cache, bias and full block. B:479 already calls it an idealization; move the qualifier up to the empirical summary.

Exact edits:

> I44: finite legal packed-sign perturbations estimate a role's causal sensitivities under specified contexts and scale policy, not its uniquely owned weights. Compare equal-sized random, magnitude and curvature controls, including interaction tests.

> Map §4 item 6: The idealized linear tap accumulation with multiplicative branches has a native algebraic decomposition into channel/tap contributions. Counts 61,440 and 186,368 are kernel coefficients, not proven independent semantic roles. Actual block parity, operating precision, gates, norms, cache and completeness of roles remain independently tested.

The project already computed gains and matrix counts; the arithmetic script confirms the Qwen 1,720,574,976 effective weights and 241,955,856 strict payload bytes conditional on all groups being exact 128 and one logical tied matrix. Distinguish this conditional calculation from verified header bytes or a physically conforming upstream file.

### M3. S2 and S4 reading tables

**Accept the major corrections, change remaining overclaims.** docs/specs/s2-fingerprint.md reading table and gaps; docs/specs/s4-damage-map.md:145–191. S2's corrected all-zero-group handling and no claim to infer training provenance from flat trends are appropriate. S4 now separates a bias that shifts a decision from evidence of recovered knowledge, and a temperature that cannot change an argmax from a changed scoring rule. The arithmetic script checks temperature invariance for positive temperature and ordinary deterministic argmax. S4's output-role substitution and early-block exchanges remain diagnostic, potentially outside the format, never eligible packed conversions. The opening-agreement and copy/recall rows now use hypothesis language; retain this.

S4:152 still says a mean cosine threshold means 'The layers line up.' This is at best mean coordinate agreement; it does not validate equality of the subspace or causality of a swap. S4:155 directs a required training setting from arithmetic sensitivity, before a legal packed control shows that setting improves the output. S4:188 says circuit analysis is not used as a locator in this trial, consistent with S4's probes alone but distinguish it from the B11 companion.

Replacement rows:

> Mean cosine criterion met: compatible with aggregate activation agreement on the measured contexts. Test coordinate validity at the exact swap hook, stratified tail disagreement and a held-out causal swap control. Hidden-state matching is a candidate arm, not proven compatible solely by mean cosine.

> Width changes or large output score: freeze and verify the scoring backend's arithmetic and numerical stability before recording the file's quality. Prioritize the matched output-role training control; an inference change is not a strict conversion result. Do not promote a setting from this observation alone.

### M4. Inventory status and licence of evidence

**Accept the corrected historical discovery statuses; retain operational OPEN.** I:5, 32–40, 87, 110–116, 144–145. QAD FP32 provenance is correctly described as recorded publisher assertions with a separate staging revision, not a fresh byte match. LFM3 Base and the official LFM2 GGUF lead now cite appropriate retained earlier evidence. The target T6 comparator class is not registered. Boole-demo has conflicting historical discovery and API outcomes and must remain an open acquisition entry, not a current available loader. Quarantine of external prompt sources and the GPQA risk treatment are appropriate. I did not retrieve live repositories, dataset contents or the cited model bytes this round. No status of live accessibility has been certified here.

**Change the asset-class crosswalk before closure:** I:5 explicitly says multiple required classes are still to be registered, including verifier oracle, numerical packages, BFCL sandbox, tokenizer libraries, role and screen models and generated panels. This is an admitted planning gap, not evidence that agents can infer them from a filename.

> The plan's normative asset-class schema is exhaustive for every declared operation before PLAN_CLOSED. Each class has an explicit manifest schema, allowable producers and consumers, required/optional status and a fail-closed admission rule. Exact implementation choices may be supplied by the reviewed specification only within the approved class and interface. Unknown classes cannot be auto-created by a task. An optional unavailable asset never authorizes an unlisted substitute.

An exhaustive static schema is different from pinning future generated data before it exists.

### M5. Retain the evidence, prune only the disposable logs

**Change.** docs/ruler-spec.md:130–149; docs/specs/s4-damage-map.md:173; S §3 rule 12 and §2E. The older drafts say logs prune in three days. That is unsafe if the actual provenance, protected per-item traces, exceptions and mismatch records are considered logs. If the policy is only for transient machine logs, make every draft explicit.

> Only disposable diagnostic logs may expire. A registered result's reproducibility records, protected raw evidence, exact input and output manifests, evaluation traces, failure and retry history, adjudication decisions and immutable audit hashes follow the evidence-retention policy, not the three-day transient-log rule. Removal is logged with authority and impact; inability to reproduce a required record leaves its claim unverified.

Conversely, do not publicly retain protected evidence just because its path looks like a result folder; restricted storage and opaque public receipts remain mandatory.

### M6. Registers and historic versus active requirements

**Change.** docs/ideas.md §3; docs/trials.md; docs/ranked-work.md; PLAN.md §6; docs/ruler-spec.md:123–137, 149–167. Accept the corrected explicit rule that an F75–F95 or R75–R95 threshold need not be five points above the last observed score, the one-way isolation of R and H, the separate descriptive historical comparison, and the revised tiny-decoder tie-embedding and source status arithmetic. The later active companion tables in ideas are useful as planning declarations; historical columns still contain imperative phrases. Example I44's historical claim and active finite-flip correction, LFM QAD control hypothesis, and S4-derived required settings. A fresh agent must not parse these historic predictions as authorization or as pass criteria. The draft ruler specifies the same-size teacher answers as a general rule at line 135; A1.5 also allows independent verified answers and raw objectives. That old sentence is too absolute.

> Teacher distillation targets use the frozen same-family effective teacher unless a separately approved track explicitly changes the objective. Independently verified answer text and admitted raw-text objectives are separately labelled arms, each with the permitted source, verification, target and admission contract. The cited 1.58-bit comparison motivates an arm, not a blanket prohibition on those objectives.

Add a normative column or explicit non-operational marker to each historical row with a surviving imperative or conflicting numerical criterion. Active planning requirements take precedence only after reconciliation to the rulings; they must not silently override a scientific trophy. I checked the changed cells and relevant adjacent claims, not all historical research supporting every register cell. Therefore no assurance of full register clearance is given.

## 5. Consensus 8 section 4: review of my own errors

1. **Accept citation correction.** My earlier citation to batch-10-second-reviewer.md line 561 does not substantiate the LFM3 community release: it appears in the archival request list. The retained discovery is in batch-10-findings.md's community quantization section and batch-10-comparison.md. The revised inventory labels it a lead rather than an eligible T6 comparator. My source locator was wrong, even though the candidate identity was right.
2. **Accept I5 correction.** The original row's 'twin' language implied a controlled common start. I overstated the row if I attributed an explicit statement that each run starts near zero. The two figure captions, as recorded in batch-10-figures-comparison.md, describe distinct AdamW and SMD training durations; the initialization is unknown. I5 now explicitly avoids inventing a shared start. A sharp near-binary histogram at one layer is no ability result and no proof of successful conversion from a fixed parent. Do not turn the reported 15% magnitude-spread statistic into a claim that every magnitude is within 15% of its mean; the measured percentile information distinguishes those propositions.

The raw SmolLM2 records reproduce the earlier 1.86-point tied-embedding gap, rounded to 1.9, on the specified step-zero rows. It is a toy comparison, not a general tied-embedding cost. This arithmetic correction stands. B10model keeping the corresponding family's parent paths is also logically right; C5 and C6 are about missing concrete scope binding and false readiness, not about deleting that dependency.

## 6. Requested changes: disposition matrix

This is a summary of the rulings above, not additional findings.

| Area | Ruling | Reason / replacement |
|---|---|---|
| Three relations | Accept design, change implementation | C1–C3, H1–H4. Independent normative contract, typed instance/evidence joins, mandatory source and recipient policies |
| PLAN_CLOSED on all tasks; D2 timing | Accept | Preserve owner acknowledgment and no drafting until true closure; no authority inferred from status |
| Shared rules 3 and R read roles | Change enforcement | C2–C3. Separate steward, evaluator and audit contexts; exact allowed release schemas, no timing leak, exposure policy remains |
| Shared rule 5 | Accept substance, change joins | H5 and M4: per-corpus/split/descendant and per-use targets; no generic receipt |
| Shared rule 11 | Change | C7. Bind H to claim, exact cohort and proper endpoint; no broad PASS on done |
| Evidence storage rule 12 | Accept policy, change old text | M5 |
| Transfer A5 and technical disposition | Change | C1–C3, H2; request-level receipt, target-specific integrity, no guardrail substitution |
| QUAL parent guardrail | Reject as interpretation of existing D3/D6 | C4. Floor anchor needed; new parent threshold needs explicit owner ruling |
| Conversion §2B | Change | C4, H7: correct anchor, predecessor, identity; no unapproved extra requirement |
| A1.4 | Change | H6, M1. Correct conservative power planning, not gross-separation regret |
| A3 | Change | H5, H7. Exact phase/lineage checkpoint and independent confirmation |
| A4.4–A4.7 | Change | C1, H5–H6, H9: complete design join; reserve audit separate; fresh V; request terminal outcomes |
| A6 | Change | C6. Per-claim, family, cohort and replay/replication binding |
| B4–B8 | Change | H8–H10. Real compatible bases, separate discovery, role tests and site closure |
| B9 and MAP-CLOSED | Accept restored scientific finish, change enforcement | H8. All unresolved roles, non-site and joint evidence; no bounded substitution |
| B10 | Accept own-family paths, change enforcement | C3, C5–C6; item/trace/permission and hash binding |
| B11 and CHILD | Change | C5, H10–H11. Family-scoped floors and file/atlas/class identities |
| B12 | Change | C2–C3. Scoped role/effect certificate and allowed inputs only; no target/audit information |
| B13 | Change | C3, H8–H10. Target-local pre-freeze audit lane and separately typed levels |
| S2 and S4 | Change bounded wording | M3, preserve specified corrections |
| Trials, ideas and ranked-work | Change remaining normative ambiguity | M2, M6 |
| Ruler §§5–8 and relevant later clauses | Accept scientific corrections; change remaining rules | C4, M1, M5–M6 |
| PLAN §6 and inventory | Change operational crosswalk; corrected evidence statuses accepted | M4, M6 |
| Consensus 8 two corrections | Accept | §5 |

## 7. New mutation ledger

Every row below is run by the attached audit.py; static acceptance means the checker returned no violation. Full acceptance means the original script, including its own tests, exited zero in a fresh temporary directory with the mutation inserted before its main invocation. These are synthetic falsifications of asserted checker properties; they are not 28 independent scientific defects.

| ID | Change | Static | Whole suite | Finding |
|---|---|---|---|---|
| 01 | Remove second-transfer receipt | accepts | accepts | C1 |
| 02 | Trophy becomes receipt source | accepts | rejects | C1 |
| 03 | Receipt with no source | accepts | accepts | C1 |
| 04 | Capability edge in place of receipt | accepts | rejects | C2/H3 |
| 05 | Unknown role bypass | accepts | accepts | C2 |
| 06 | Unrelated dev gets declassifier | accepts | accepts | C2 |
| 07 | Dev directly imports protected item manifest | accepts | accepts | C2 |
| 08 | Evaluator gets H outcome | accepts | accepts | C2/C7 |
| 09 | Remove campaign registration and approval jointly | accepts | accepts | H1 |
| 10 | Erase training ops and auth together | accepts | accepts | H1 |
| 11 | Erase family floor and weaken registry | accepts | accepts | H2 |
| 12 | Drop LFM3 prompt admission | accepts | accepts | H5 |
| 13 | Drop LFM3 denominator | accepts | accepts | H2 |
| 14 | Drop LFM2 comparator denominator | accepts | accepts | H2 |
| 15 | Original Boole as projected anchor | accepts | rejects | H7 |
| 16 | Substitute Qwen admission for LFM3 | accepts | accepts | H5 |
| 17 | Fingerprint as role hypothesis | accepts | accepts | H8 |
| 18 | Recovery waits for unrelated proxy | accepts | accepts | H3 |
| 19 | Erase family calibration operation and dependency | accepts | accepts | H2 |
| 20 | Unconditional decision with ignored prerequisite | accepts | accepts | H3 |
| 21 | Forbidden dependency via done, not capability | accepts | accepts | H3 |
| 22 | Missing registry role | accepts | rejects | H1/C2 |
| 23 | False conditional registration | accepts | rejects | H3 |
| 24 | Arbitrary extra declassifier | accepts | rejects | C2 |
| 25 | Receipt depends on H | accepts | accepts | C1/C2 |
| 26 | Packing removed from all declarations and join | accepts | rejects | H1 |
| 27 | Model operation list made empty | accepts | accepts | H1 |
| 28 | Unregistered disposition edge | rejects | rejects | accepted protection |

See audit.txt for exact reason strings. Whole-suite failures of mutations 15, 22, 23, 24 and 26 include existing-test collisions or later exceptions, so their failed exit code is not evidence that the static invariant is enforced. I have not counted them as full escapes. Mutation 28 is a genuine named static rejection.

## 8. Questions that still become implementation gaps

1. Who issues an administrative terminal disposition for a request that could not launch, and what exact schema and release slot are allowed? Decide C1, including owner stop and exhaustion.
2. Which exact compartments may receive which schema or status, at which release time? Define the policy table independently of the graph. How do two versions of a role certificate cross the same boundary without allowing audit-derived effects?
3. Is the QUAL parent guardrail intentionally new? The scientific interpretation is not determined by the existing rulings. An explicit owner-backed choice is required before implementation. Do not count a new condition as a correction to a missing edge.
4. What is the closed universe of required race arms and valid cuts for each design version? Who sees V_audit and what freezes a new panel's independence? Is a result-driven request for a new candidate allowed only under a previously registered branch, or does it mark exposure?
5. What uniquely binds a run, its family, effective teacher, source partition, seed, recipe, checkpoint, final artifact, comparator, scored item manifest and claimed result? Define the identity schema and reject wrong-field joins even if all statuses are PASS.
6. Which evidence is needed for a literal complete map outside the 56 Qwen sites, including cache, embeddings, norms, gates and tool observations? Define site universes independently, and distinguish coverage tests from structural proofs. D12 must explicitly decide meaningful tolerances, role equivalence and incomplete detectors without weakening the finish.
7. Which claim and cohort is H confirming? What are protected reference IDs, allocation and query counts; what is the endpoint and decision statistic? H admission cannot be a one-time global PASS.
8. Which asset classes and evidence schemas does each operation accept? Define every class in the inventory before closure; version choices within approved classes can then be specified without inventing new policy.
9. How do the production gate and checker consume one approved contract, and how is each approved contract version authenticated? The simulator is not production isolation. Actual dispatch must be independently fail-closed at each process boundary, with exact artifact rights and a complete append-only run record.
10. How is a scientific FAIL distinguished from malformed evidence, and how do both differ from technical exhaustion, cancellation, and not applicable? Do not make one status string mean all five. A complete valid negative evidence record may advance an authorized diagnostic without granting a trophy.

These questions are gaps in the plan, not requests that the owner fetch files or run experiments. Proposed answers are the replacement clauses in the findings; C4 and the remaining genuinely scientific policy choices require both reviewers and the owner where the existing rules do not resolve them.

## 9. Accountability and blind spots

The largest untested assumption is that the project's static checker can derive a unique legal schedule from a single status per template. The project now explicitly recognizes scope and versioning; represent them as finite synthetic instances with varied identities and model the corresponding predicates at that level. Validate both permitted independence and rejected substitution. Include separate evidence-quality, branch and information-flow contracts, with default-deny across role pairs. Apply mutation tests to the schema, evaluator, gate and contract separately, rather than permitting an altered graph to redefine its own oracle. No number of successful mutations proves the research design is correct.

A second assumption is that protected-result isolation can be proved by flipping terminal result labels while sharing all timings, result-derived manifests and typed input presence. The test is useful but covers only the observations it models. Include trace equivalence for allowed low-observable fields, failed jobs, omitted branches, receipt presence and scheduling, not just the ready task set. It remains a bounded model check, not an information-theoretic guarantee about the owner, agents or the operating system.

A third assumption is that sparse dictionaries, causal tests and finite discovery widening can certify every role. I accept the literal trophy as the owner's target; the evidence supports incremental waypoints and scoped proofs, not an assurance that the literal target is attainable. A negative result is a valid research outcome, never grounds to call the map complete.

My own review is bounded: I checked the supplied source, the requested changed clauses and relevant retained research; I did not independently reacquire every public publication or prove all original benchmark or model-data assertions. I ran synthetic graph and arithmetic checks, not an executable production gate. Some findings are template-vs-contract mismatches and some are genuine baseline schedule counterexamples; they are distinguished above. A mutation count is not a count of independent failures. A future reviewer should attack the proposed replacements as well as the code, rather than adopt my wording automatically.

**Final ruling: defects found on d47cbc8. Planning remains open.** No move to build specifications is recommended. Preserve the successful changes while correcting these findings, and audit the resulting exact same commit independently. No scientific trophy or probability changes from these static tests alone.


## Erratum (consensus 20): two citations of the d47cbc8 checker

In the d47cbc8 `docs/plans/workflow.py` (SHA-256 10f7cb38..., the hash `audit.txt` prints):

- Line 21: the block beginning with the comment "the second reviewer's eighteen" starts at line 1010, not 993; the mutation list opens at line 987, and line 993 lies inside the first reviewer's eleven.
- Line 182: the comment "Every executable node, and every authorization and input, rests on planning closure" is at line 640, and the loop that adds the PLAN_CLOSED edge only to tasks and authorizations is lines 641 to 643, not W:163-165, 652-655 or 657. The finding itself (inputs do not get the edge) stands.
