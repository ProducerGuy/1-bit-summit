28f49cc99a7b5965b03eaa02674fc0f5c92357a8

# 1 Bit Summit: consensus-5 verification

14 December 2026. Independent second reviewer.

## 1. Release decision

**Accept the combined scientific strategy and the adopted corrections. Release B1, A1.2build and A1.3build for specification drafting now.** Each static build remains subject to its own approved specification and installed toolchain. No model job is authorized by this review.

The three new additions are sound in purpose. I recommend two localized changes to the F0 split and screening dependencies, and a correction to the declared producers of X2. None is a reason to stop day-zero work. The production gate is still a deliverable, not an implemented or certified security boundary. Do not commission another general plan review before starting these drafts.

## 1A. Evidence and scope

I opened the uploaded archive `1-bit-summit-28f49cc.zip`, checked every ZIP CRC, and compared its exact file contents with the supplied cc9c583 archive. The archive comment supplies the revision on line 1; this verifies the snapshot's declared identity, not the remote Git object. Ten existing files changed and seven were added; none was removed. The exact changed paths and replay evidence are in `support/checks.txt`.

Reading register:

| Source | Reading and verification |
|---|---|
| `docs/research/consensus-5.md` | Read in full, §§1–5. |
| `docs/plans/workflow.py`, `workflow.json`, `workflow_check.txt` | Reviewed the generator's node definitions, input types, readiness logic and all static/scenario checks; regenerated JSON and transcript in an isolated temporary directory. |
| `docs/plans/shared-rules.md` | Read affected clauses in §§1, 2C–2E, 3–5, 8 and D12–D15; compared every changed block with cc9c583. |
| `docs/plans/conversion-track.md` | Read in part: trophy table, foundations, recovery, floors, race, confirmation, transfer and replication passages affected by this integration. Compared all changed blocks. |
| `docs/plans/map-track.md` | Read in part: changed closure predicates, B1–B2, B4, B8–B13 and their dependencies; compared changed blocks. |
| `docs/plans/inventory.md` | Read in part: admission rules, model entries, training/screen entries and every changed row. |
| `docs/specs/s1-tool-data-screen.md` | Read all §§1–9, checked the protected reference set, controls, matching, outputs and admission rules. |
| `docs/research/integration-review-second-reviewer.md` and support | Rechecked prior relevant amendments, bootstrap questions, and reran the filed audit on cc9c583. |
| `PLAN.md`, `docs/research-queue.md` | Read the actual changed rows C165 and the research summary; no fresh exhaustive reread of the historical research. |

The work is a targeted integration review. No external paper or model bytes are newly certified. The two supplied snapshots establish the aggregate delta, not independent authorship or commit history. No language model, dictionary, embedding model, or benchmark was executed. The source archive was not modified.

## 2. Verification of the adopted corrections

The independently generated `workflow.json` and `workflow_check.txt` match their committed counterparts **byte for byte**. The filed cc9c583 `audit.py` output also matches its recorded `audit.txt` byte for byte.

| Check | Result |
|---|---:|
| Workflow nodes | 146 |
| Dependencies | 326 |
| Declared model tasks with direct run authorization and D1 | 57/57 |
| Forbidden dependency tests | 52/52 |
| Required dependency tests | 51/51 |
| Readiness tests | 10/10 |
| Failure scenarios | 22/22 |
| Graph cycles | 0 |

These tests establish the properties of the supplied simulator, not a proof that an implementation prevents unauthorized calls, stale evidence, or data exposure. Shared §2C item 9 correctly distinguishes the production gate. Keep that distinction in all reports.

| Adopted area | Ruling |
|---|---|
| Model-execution coverage, instance binding, retry budget, fail-closed edge handling, owner stop/resume | ACCEPT. Shared §2C item 9 and workflow lines 278–297 now encode the intended rule. Production subjob checks remain necessary. |
| Day-zero status distinction and load-bearing-source doctrine | ACCEPT. Shared §2E item 8 and §8 item 1 resolve the earlier start/draft ambiguity. |
| D12 role, site and path locks | ACCEPT. Discovery stays independent. Pre-test chronology and family binding must be verified by the production gate, not simply by a later lock PASS. |
| D14 early sealed LFM parent audit exception | ACCEPT. Shared §1, D14, A1.6/F2, A5 and inventory reflect the exception; B13 item 7 supplies the family-specific audit lock. |
| D15 development incumbent vs sealed predecessor | ACCEPT. Do not pass a protected verdict back into optimization. The anchor-generator binding needs the per-scope F0 clarification below. |
| A1.2 build/import/layout separation and RTN native test | ACCEPT. The strict project codec remains independent of external container import. |
| A4.5 typed selection, map-guided route to confirmation, T8 on any qualifying confirmation | ACCEPT. RECIPE_SEL's producer list and T8's edge correct the earlier omissions. No need to wait for an extra A4.7 campaign. |
| Recovery selection and role-result certificate | ACCEPT architecture. Verify producer and cohort/role scope using actual immutable evidence. |
| MAP-GAUGE joins both releases, B11 file binding and powered null equivalence | ACCEPT. The actual file input needs additional eligible producers, §4. |
| T6 comparator registry, A3.2 estimands, E_init control, A1.6 precision, transfer wording, MAP-M4 and map §1B | ACCEPT. Retain these as written. |
| Inventory packaging and revision notes | ACCEPT. Do not treat the MLX algebra as proof of byte-identical storage or deduplicate Boole packages without hashes. |
| S1 full reference coverage, restricted adjudication and admission prose | ACCEPT in purpose. The old BFCL-only matching subsection needs explicit scope, and the new graph screen jobs need per-corpus evidence, §5. |

I do not reopen D1–D15 or any trophy standard. The changes below implement the already agreed independence and admission rules. They are not new scientific targets.

## 3. Addition 1: F0 split

**CHANGE, narrowly. Accept the split itself.**

### Evidence

Conversion A1.6 part a and workflow lines 113–119 separate F0 (parent core) from F0rel (release import and preflight). The new scenario at the end of workflow.py correctly verifies that A4.1 can construct parent-only strict floors without A1.2import. This is a good correction.

But the original principle also applies to valid scores that do not require the released comparator. The current chain is:

```
T2score -> RULER_INTEGRITY -> A1.3score -> F0rel -> A1.2import
A4.5    -> RULER_INTEGRITY -> A1.3score -> F0rel -> A1.2import
B10parent -> A1.3score -> F0rel -> A1.2import
```

The attached audit reproduces all three chains from the actual JSON. If the release import cannot be completed, the agent can produce strict floors but cannot score them, confirm a parent-derived rung, establish QUAL/T8, or trace the Qwen parent's benchmark paths. The historical-band-failure test is not the same scenario as an unavailable comparator. T0 and T4 legitimately require specific released-file evidence; the parent-only T2 and parent-relative claims do not. This is a real dependency error, not an objection to the idea of F0rel.

### Exact replacement

Replace A1.6 part a and the two-results paragraph of A1.3 with the following (maintain all existing scorer, isolation and statistical requirements):

> **F0, core lock.** Before any Qwen ruler generation, freeze the effective parent, canonical strict codec, the full ten-task scorer and data identities, access rules, parent baseline schedule, margins, error/retry rules and the parent-derived anchor generator. Register each released-lineage anchor generator and eligibility rule before relevant outcomes; its later resolved artifact hash is not a prerequisite to locking the unrelated parent core. Early LFM parent auditing remains governed by D14 and its own family audit lock. Parent-derived construction requires F0 and applicable calibration/admission evidence, not a released file.
>
> **Core scoring and release-specific locks.** Under F0 and the isolated evaluator, score the pinned parent twice under the repeatability contract and establish `RULER_INTEGRITY_CORE` from the complete ten-task coverage, synthetic scorer checks, native/reference parity and actual stored-form checks appropriate to that parent. Before scoring any other artifact, separately verify its actual stored form, approved runtime/graph, template, complete evaluation protocol and frozen input certificate. Each released comparator has its own `F0rel-{asset}` lock, requiring its pinned verified import/decode and S2 configuration/preflight. Score it under the same core ruler; record compatible result evidence or a blocked/failed comparator explicitly. A comparator problem that reveals a core ruler defect opens a new version and invalidates only affected evidence; no protocol is changed to improve historical comparability. A missing or unsupported comparator alone never changes the valid core ruler or blocks parent-only scoring.
>
> T0 requires all its original named baselines and integrity evidence, and D9's reporting. T4 and the Qwen T6 predicate require the exact measured PrismML or other registered comparator evidence as applicable. Recovery guardrails require their own immutable anchor and predecessor score evidence. T2, parent-relative formula rungs, QUAL and T8 require core integrity, exact candidate conformance and every applicable parent-derived anchor/guardrail record, not T0 or unrelated release evidence. B10parent uses the verified sealed parent generations and its existing audit approval and path lock. A missing comparator leaves its comparison predicates OPEN; it does not turn an unavailable comparison into a pass. The core and all comparator scores keep the same fixed ruler definition.

Graph changes: split `A1.3score` into parent generation/integrity and release-specific score instances; preserve an explicit T0 join over the required three baseline identities. Route `T2score`, parent-only `A4.5` scoring, and `B10parent` to core integrity or the exact parent generation archive, as appropriate. T4/T6 and recovery rung predicates check their own comparator/anchor certificates. Keep the A4.5 output record complete for the tests actually authorized; a comparator-specific test that cannot be performed is explicitly open, not a failed conversion task. F2 still requires QUAL and D14, not T4. Do not change any threshold, retry policy or exposure rule.

Required regression tests:

1. PrismML import fails, Boole import passes, parent integrity passes: parent-only floor construction and scoring, parent confirmation and parent paths remain eligible; PrismML recovery/T1a/T4 and T0 remain open.
2. Core parent parity or ruler integrity fails: every affected Qwen counted score is blocked, even if comparator imports pass.
3. Candidate stored-form verification fails: its score is blocked, regardless of core integrity.
4. Historical comparison misses the published band: report it; apply D9, without tuning the ruler or blocking other valid scores.
5. One release's missing packaging does not invalidate an independently verified release from another publisher. Specifically, B11.boole and any Boole projection admission must depend on their own verified Boole file and applicable controls, not on an unrelated PrismML import. If S5 is a joint diagnostic, its unavailable portion stays open and reports missing coverage; do not imply a completed three-way comparison.

For A1.4's optional pilot inputs, refer to the packed A4.1 floor hash, not a required T2score or a released comparator. V remains disjoint and admitted. The pilot need not see R to use that file. No need to wait on F0rel.

## 4. Addition 2: typed input nodes

**ACCEPT the typed-join mechanism; CHANGE X2_FILE coverage and make the existing instance rule explicit in the production tests.**

The new input nodes are a much better representation of alternative successful producers than hard AND dependencies. In workflow.py lines 147–150, 168–171, 211–214 and 227–230, RECIPE_SEL, REC_SEL, ROLE_RESULT and X2_FILE have explicit allowed producers. The static test correctly checks that they do not depend on any individual producer. This permits an independently valid enhanced recipe to advance when the plain race fails.

The state-only `ready()` function still regards each input as locally ready when its ordinary prerequisite states are satisfied, even when no producer has run. I executed this exact scenario for all four types. This is **not** a new production exploit: the simulator explicitly states that it cannot bind certificates. It is a necessary negative fixture for the real gate. Inputs are records delivered by actual producers, not executable jobs that a scheduler can mark PASS by checking the static graph. Do not add mandatory edges to every possible producer to fix it.

The remaining concrete producer omission is X2_FILE. Shared §5 says each packed file is delivered as it exists, including files not scored yet. Its current allowed producers are only A3.score, A4.5, T2score and the two transfers. RTN, A4.1, A4.2, A4.4, A4.6, A4.7 and the actual recovery-producing jobs are absent. Under a literal allowlist, many legal files cannot receive their own map before protected scoring, including an early strict RTN or map-race checkpoint. This undermines the early map collaboration strategy. The file is produced by packing, not by the evaluator that later scores it.

### Exact replacement

Replace the typed-input definition and X2_FILE entry with:

> A typed input is an immutable certificate published by a registered producing task instance, not a dispatchable job. The gate resolves the exact certificate ID from its allowed producer type and terminal valid evidence. The input does not wait for other producer alternatives. An absent, invalid, stale, out-of-scope or unapproved certificate never becomes PASS by topology alone. Its fields include producer instance and evidence hashes, source/parent identities, recipe or atlas version, file hash where relevant, data ancestry and permitted use, exact lock and authorization IDs, and consumer scope. Validate the operation-specific payload, not merely a common status field. The allowed producer types include approved later instances of the named steps, not unregistered substitutes.
>
> X2_FILE accepts every registered eligible packed-artifact publication from Track A when the actual bytes have passed the applicable verifier, whether scored or unscored. Include RTN, A4.1/A4.2, actual packed outputs of A4.4pilot/A4.4/A4.6/A4.7, A3.1/A3.2/A3.3early/A3.3late/A3.4, A4.5 and each transfer, and any other explicitly approved packing subjob. A scoring task may reference an existing X2_FILE but does not create a new learned artifact merely by scoring it. Import-specific released-file certificates remain separately typed. Deduplicate identical physical hashes while retaining lineage/provenance and access-specific records. B11 resolves the validated parent inventory and hooks for the file's own family and declared version; a Qwen role certificate alone cannot validate an LFM inventory. A partial inventory is labelled, not promoted to MAP-GAUGE or full map closure.

The existing REC_SEL, RECIPE_SEL and ROLE_RESULT producer alternatives otherwise stand. Add the following negative tests to §2C item 9's required implementation tests (these do not require executing a model):

- Valid-looking input with all static prerequisites PASS but no actual producer evidence; wrong producer type; evidence from a different parent, lineage, map/recipe version, or obsolete scope. All rejected.
- RECIPE_SEL binds the exact approved V replay, winner configuration and fresh confirmation schedule. REC_SEL binds the selected recovery specification, anchor and registered independent run cohort; a best-seed artifact alone does not earn an R rung. Frozen selection must precede fresh confirmation. One file submission is an evaluation operation, not a replacement for a campaign's cohort predicate.
- ROLE_RESULT binds the role-test lock and independent panel that existed **before** the actual confirmatory intervention. Reject approval of a manifest after seeing the effect. Discovery B8.first/site can run before D12_ROLE_LOCK; the confirmatory role subjob cannot. No all-site or full-map dependency is added to X4.
- X2 accepts a verified unscored RTN and an approved training checkpoint, rejects an unverified/incorrect-codec file for the strict track, and rejects a wrong-family atlas. Existing hashes reused only within their permitted scope. A4.6 consumes a V-selected legal starting-artifact certificate for the shared-start arms, or the separately specified matched E_init treatment, plus the actual compatible X4 certificate. It never needs a winning plain race or sealed R score for that start.

These are precise implementation acceptance checks of the already agreed typed-input and lock rules. They do not amount to a request for a new graph design or extra scientific milestones. MAP-GAUGE's exact two named comparator join remains correct.

## 5. Addition 3: B2.screen and SCREEN

**CHANGE the completion/admission contract; ACCEPT the direct scoped model authorizations.**

The new nodes close the prior authorization classification issue: B2.screen and SCREEN are declared model-executing tasks with direct RA_data and D1/D2 through its template. Shared §2C item 9 correctly distinguishes static file matching, tokenizer-only operations, embeddings, generated controls and teacher generation. S1 now keeps protected match records, embeddings/restatements and review files in the enclave. Preserve all of that.

### Evidence

- Workflow lines 94–96: `B2.screen` needs B1 and RA_data; B2 needs its PASS. There is no exact protected-reference/exclusion index dependency. B2 prose item 2 permits static file-only operations and separately authorized model screening; the graph currently makes the model-assisted stage compulsory even in a scope where an approved complete admission protocol has no model call.
- Lines 120–123: SCREEN requires RA_data and A1.3build; A1.5 requires SCREEN on `done`, so a valid SCREEN FAIL satisfies the dependency. An unrelated source might pass independently; it is correct not to turn one rejected dataset into a permanent all-training block. But no typed admitted corpus is required by this graph. A failed screen must never substitute for a successful admission of actual text. A1.3build's synthetic acceptance does not pin the actual protected reference bytes.
- A1.5 items 1, 3, 5, 8–9 and its pass test require screened prompts, later generated descendants screened before reuse, and a full-target loss/gradient verification. A single SCREEN run cannot establish those properties for future teacher/student outputs. Shared §2C already requires a separately scoped backward verification authorization; the data-generation authorization alone is insufficient.
- A1.4 requires a screened V corpus before use but its graph dependencies do not name a screening/admission instance. The same general firewall applies to D, H and calibration/pilot material. This is a scope issue, not a demand that all sets share a model-assisted detector job.
- S1 §§2A and 5 correctly expand the protected corpus to all ten tasks and full BFCL. §3B still defines its numerical flag rules only against BFCL queries/tools and §3C still says nearest BFCL item. These can be retained for the historical BFCL diagnostic, but the admission check must have a defined all-task procedure, not assume those exact thresholds transfer to math, code, or multiple-turn examples.

### Exact replacement

Add to shared §3 rule 5, and reference from A1.5, A1.4 and B2:

> Before actual screening, the restricted steward pins an `EXCLUSION_LOCK` naming the exact ten-task reference revisions and full protected fields, separate H/source ancestry and cross-split manifests as applicable, canonicalization and versioned detector/control definitions, calibrated thresholds and approved sensitivity/coverage tests. It binds to the same item universe as the corresponding frozen scorer, without requiring a parent score or release import; a change to the item universe invalidates affected admission certificates until rescreened. The static scorer build and corpus-spec drafting use no protected content. Only the authorized steward reads protected bytes or derivatives. The lock exposes only permitted identity and coverage receipts.
>
> For each candidate source, split and generated descendant, register static screening work and every necessary separately scoped model-assisted screening, embedding, restatement or generation subjob. `SCREEN` and `B2.screen` are subjob templates, not global evidence of corpus admission. A complete admitted-corpus certificate names exact source and data hashes, exclusion lock, approved tests, rights and ancestry, kept IDs, cross-split checks and independent detector validation. A static-only path is allowed only if its full approved admission protocol is satisfied; it never waives a required semantic or structural check. A failed, underpowered or unknown-provenance screen keeps that candidate quarantined. Other independently admitted sources and generators remain eligible; a terminal failure can trigger a new candidate, but cannot authorize use of the failed candidate's bytes.
>
> Split prompt admission from teacher/student generation and descendant admission. Teacher generation takes an admitted prompt manifest; each derived batch is screened under the exact reference lock and cannot enter training, calibration, dictionary fitting or selection until admitted for its particular split and role. A1.5 final T evidence requires admitted text and target-cache evidence, plus its preregistered loss/gradient verification in the approved pilot/backward subjob, not a generic data-generation approval. B2's D and A1.4's V manifests likewise require their own admission certificates before model use; H is allocated and verified in its restricted steward context. No whole-project gate waits for a rejected optional corpus or an unneeded model call. Every new source and generated batch carries its actual authorization and evidence hashes. A missing certificate blocks only the operation that consumes it.

Graph representation: keep the authorized screen subjobs, add a static protected-reference lock and typed admitted-manifest input(s) for each consumer. Separate static preparation from execution as already required. Replace the global SCREEN-done prerequisite as an admission mechanism with exact per-prompt/per-corpus inputs; `done` remains useful for recorded rejection and independent fallback branching. Do not create a cycle in which T cannot be admitted until its teacher completions exist but teacher generation already requires the final T certificate.

Add to S1 §3B/3C:

> The thresholds and BFCL fields below define the BFCL-specific diagnostic, not the entire admission detector. Apply the independently calibrated all-ten exclusion procedure of §2A and §5 to every relevant field, including mathematical and code structure, reference answers/tests, multi-turn state, template variants, ancestry and generated descendants. Fix task-family matching and uncertain-case predicates before admission. Restricted uncertain records can refer to any protected benchmark or other prohibited split, not only BFCL. No old 0.9 threshold is presumed adequate for another detector or task. Whole-source rejection thresholds remain conservative triggers, never permitted overlap. Known or uncertain protected derivatives are excluded regardless of the count.

Synthetic gate cases: unpinned or incomplete reference index; stale index after dataset revision; one rejected source and a different admitted one; no admitted source; valid static screening path; required model screen missing authorization; generated descendant not yet screened; wrong-split or wrong-lineage admission; failed control sensitivity. In each case assert exact consumer eligibility, not just whether a screening process exited. The independent generators remain mandatory alternatives and can be drafted while external sources are held. No new owner data download is requested by this review.

## 6. Day-zero drafting: remaining questions

**No unresolved owner scientific decision prevents drafting B1, A1.2build or A1.3build.** The current §2E item 8 is sufficient to release them for draft work. Exact local assets, installations, and approved specs still have to exist before the corresponding build runs; they are inputs to execution, not questions that stop writing a specification.

| Task | Question or missing concrete record | Answer to use in its build specification |
|---|---|---|
| All three | Where are paths, toolchain versions, approval and fixture evidence? | Use the three SUMMIT configuration locations in §2E, a versioned schema and offline install receipt. Propose exact local command/tool versions in the draft; both reviewers approve the specification hash. Missing values are explicit until locally supplied; no personal path in the public record. |
| B1 | What if the real files are not staged, or the declared source differs? | Draft static reader and malformed fixtures now. Consume staged asset manifest at real-file branch; compare to intended Qwen revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`; no silent substitute. Record actual header facts and provisional loader policy, not invented effective runtime tying. D8 and parity resolve effective identity later. |
| A1.2build | Must the spec already know PrismML's exact downloaded filename/hash, or run cached decoding on a model? | No for generic build. The exact release artifact belongs to A1.2import's spec; actual Qwen layouts to A1.2layout. The build pins a project-owned container schema, FP16/bit order/zero fixtures, synthetic dot-product/cache arithmetic and negative cases. Real model/cache parity and T1c stay separately authorized. |
| A1.3build | How can the draft pin scorers and item identities without reading R? | Specify abstract scoring/aggregation interfaces and independent synthetic golden fixtures. Pin permitted scorer source and toolchain when staged; real item universe is resolved by the restricted steward and freeze. No protected content, model execution or trophy from dummy tests. |

Two small wording corrections prevent old combined-task requirements from being misread as draft blockers:

> In A1.2 item 6, exact staged PrismML filename, revision and expected hash are required by the A1.2import specification, not by A1.2build. For generic synthetic fixtures the real parent/Prism file is not an input. Report A1.2build, import, layout and native-run tests separately; T1 requires all literal predicates, no aggregate build PASS awards it.
>
> In A1.3's Inputs/Depends on, distinguish A1.3build's permitted pinned scorer code and synthetic fixtures from the actual model, dataset, tokenizer and reference-decoder inputs of later authorized scoring. Drafting may use a proposed toolchain and named unresolved pin fields; execution requires their approved exact values. D4 is settled. Actual protected reference lock and model-run approvals come later, without delaying synthetic ruler construction.

These are clarifications of already adopted §2E, not additional decisions for the owner. The agent can choose reasonable candidate tooling in its draft, but must not silently make scientific policy or install anything. Review load-bearing implementation details inside the corresponding specifications, not every research batch before drafting.

## 7. Final acceptance and next work

- All fifteen joint decisions, the combined conversion/map engineering strategy, and the three static draft releases remain accepted.
- The F0 split, typed joins and screening subjobs remain the correct architecture. Amend their narrowly identified dependency/evidence gaps before their dependent campaigns. Do not revert them or add broad global prerequisites.
- Dispatch the three build-spec drafts now. The reviewers' next responsibility is to check concrete specifications and their actual rejecting fixtures. Build once each spec is approved and its toolchain installed. The production gate, isolation tests and launched scoped campaigns precede every model job. No repeated design contest or new general research prerequisite.
- No scientific probability estimate changes. These are implementation improvements, not observed strict conversion or causal closure results. No trophy is awarded here.

## 7A. Reproduce

`python3 support/check_review.py /path/to/1-bit-summit-28f49cc.zip /path/to/cc9c583.zip`

The optional second archive enables exact replay of the filed earlier audit and the changed-path listing. `support/checks.txt` is the executed output. It documents the concrete import dependency chains, missing X2 producers, local status-only input behavior, screen prerequisites, and day-zero static statuses. A PASS in this audit is a verified graph property, not a model result or a production authorization. No repository files were edited by this review.
