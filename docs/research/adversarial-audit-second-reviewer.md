51673e6a1ab7cc6be793a1141a91642d98b0cdf8

# Independent adversarial plan audit

## 0. Disposition and evidence boundary

**Planning remains open.** I found substantive defects in the current commit, not just preferences or unanswered implementation details. I agree with the other reviewer's requirement for a defect-free round on the same commit. I do not recommend moving to specifications. In particular, I withdraw any earlier implication that drafting specifications was the appropriate substitute for correcting defects in the plan.

The nine groups of repairs are real improvements. Several are incomplete, and the new verification method still misses entire classes of dependencies. The most consequential remaining problems are (i) family-specific map evidence, (ii) the missing score evidence for lineage anchors and transfer comparators, (iii) selections whose declared producers cannot make the certificates they promise, (iv) protected evaluation and hold-out boundaries, (v) old trial specifications that direct agents to do precisely what the current plan forbids, and (vi) the distinction between graph-level readiness and run-instance authorization. This is a source audit, not a rejection of either scientific goal.

I used the supplied ZIP, not a floating main branch. Its ZIP comment is the full commit above, and its SHA-256 is `4613ca98387f67aff0197d4fb0a99de377d4f8a728aedb96525db3531d0d73d2`. That authenticates the reviewed bytes against this supplied archive, not independently against GitHub. No repository file was edited. No language model was loaded, trained or evaluated. All computations are on the plan's stated numbers, synthetic state or algebra. The accompanying `audit.py` and `checks.txt` reproduce the graph tests and counterexamples.

Reading labels:
- Read in full from the supplied primary repository files: `docs/plans/shared-rules.md`, `conversion-track.md`, `map-track.md`, `inventory.md`, `workflow.py`; `docs/research/first-reviewer-audit-be01108.md`, `consensus-6.md`, `batch-15-comparison.md`; `docs/specs/s1-tool-data-screen.md`, `s2-fingerprint.md`, `s3-grouping-ceiling.md`, `s4-damage-map.md`; `docs/ruler-spec.md`, `docs/damage-table.md`, `docs/trials.md`; batch-15 supporting count script and its output.
- Read in part: `PLAN.md` (current checklist, relevant architecture, proxy experiments, arithmetic, conversion and map rules, and cited source entries); `docs/ideas.md` (rows audited below; output truncations prevented certification of every word); research comparisons and individual findings cited below (specific passages and tables, not all historical research files). Numerical provenance in this review means checked against these repository records and recomputed where possible, not a fresh replication of the external study.
- Not read in this round: unrelated archived papers/code and external model/dataset bytes. Inventory names and relationships are checked against the current plan, not certified as presently downloadable or correctly licensed. No direct public file verification was necessary for the graph defects; no external route failed because I did not attempt one. Full independent verification of all historical numerical source claims and all idea prose remains outstanding, and rules out a clean-audit declaration.

Citations below refer to paths inside this exact archive. For graph evidence, the node name uniquely identifies its declaration in `docs/plans/workflow.py`; all tests refer to the current version unless explicitly labelled mutation. Replacement texts are proposed amendments for joint reviewer approval, not decisions made on the owner's behalf.

## 1. Rulings on the nine repairs

### 1A. Frozen effective teacher (repair 1): ACCEPT, with a complementary correction

The added A1.1 ancestry of A1.5, A3.1 and A3.3early is real. The simulator's new guarantee checks reproduce it. D8 and conversion A1.5 item 3 require precisely this. Removing the dependency on A1.1 would break provenance even if ADMIT_T passes. The other reviewer's critique of our previous graph was right.

The remaining hole is not part of that repair: admitting a corpus is not admitting every target cache. A1.5gen has an effective teacher dependency, but later on-policy student-generated targets have no individually bound descendant admission in the recovery/race loop. A valid T from one parent or prefix must not authorize another target.

Add to shared section 3 rule 5:

> Every teacher target or student-generated descendant consumed by a training or calibration attempt must carry the frozen effective-teacher hash, native tokenizer and template hash, exact prefix and position manifest, source and split ancestry, generation authorization, descendant-screen receipt, sampling law, cache version and admitted-use purpose. A generic T certificate is insufficient. Static raw-text admission is allowed without generated targets where the declared objective does not use them. For on-policy work, admission is rechecked for each consumed batch; an unsuccessful screen never authorizes reuse. Target checks and resampling can be bound subjobs of the campaign, not necessarily a global prerequisite for the first batch.

### 1B. Static ruler item manifest (repair 2): ACCEPT separation; CHANGE its access contract

Workflow RULER_ITEMS now depends on D4 alone; EXCLUSION_LOCK no longer waits for A1.3build. That is the correct split. It avoids forcing corpus admission through the finished scorer. Evidence: shared section 3 rule 5, conversion A1.3 item 5, graph lines 94-101.

Remaining contradictions: rule 5 says only the steward reads protected bytes, whereas the table and D13 require the evaluator and independent audit lane to read their own authorized bytes. Inventory section 5 says only evaluator reads the benchmark; it omits the steward and audit roles. RULER_ITEMS also needs an exact non-content public receipt distinct from the protected item manifest. Guessable item IDs or hashes over a small public universe are not confidentiality controls.

Replace the sentence "Only the authorized steward reads protected bytes or their derivatives" and inventory section 5 opening:

> Only the restricted steward reads protected reference content for screening. The isolated evaluator and authorized benchmark-path audit context may read their separately approved evaluation and audit inputs under D13/D14. Development receives an opaque manifest identity and approved non-content coverage receipt only; no item rows, reconstructable IDs, near matches, or content-derived samples. The protected RULER_ITEMS record names dataset commits, split, eligibility and ordering, complete protected representations, and extraction version. The scorer and exclusion lock consume the same protected item-universe identity. A universe change invalidates only dependent admissions, scores and claims and requires a versioned reconciliation.

### 1C. Parity separate from floor (repair 3): ACCEPT split; CHANGE effective-parent ordering

B3.parity no longer requires B2 and A1.1 no longer requires B2. This is independently verified. The old X1 dependency was a real unnecessary wait, and I missed it in earlier reviews. B3's fixtures need no D corpus. But B3.parity currently precedes A1.1 and D8 effective-teacher resolution; B3 itself does not rest on a final effective-parent certificate. A1.2layout is static and should stay independent of A1.1, but must not claim to have resolved the actual head choice before that evidence exists.

Replace map B3 inputs/pass test and conversion A1.1/X1 description:

> B1 records both stored tensors, exact bytes and candidate loader behavior. Before any runtime parity, register the reference loader version, graph, dtype and D8's conditional head policy. If the stored tensors differ or the effective head is unresolved, establish parity separately on every candidate graph needed by D8; never conflate their outputs. B3.parity delivers the fixture-level evidence per candidate without D. A1.1 consumes the relevant parity evidence and D8 disposition and emits the unique frozen effective-parent certificate. The production B3 floor consumes that exact certificate and admitted D; if parity already proves the same effective graph this is a hash binding, not a duplicate job. A1.2layout validates legal layouts and both relevant alias policies statically, while RTN and every actual packed conversion consume the resolved effective-parent certificate. No production teacher, floor or score rests on a provisional graph.

Add B3 -> A1.1 (direct pass after A1.1 -> B3.parity); A1.1 still does not depend on B3 itself. Mark candidate graph fixture evidence separate from counted effective teacher. This avoids reintroducing the original cycle.

### 1D. A1.4 directly depends on the floor (repair 4): ACCEPT edge; CHANGE pilot inputs

A1.4 -> B3 exists. It repairs floor ancestry. But the required two fixed files in conversion A1.4 item 2 have no corresponding input. The graph admits A1.4 when RTN and released files do not exist (counterexample in checks.txt). Its text says independent of A1.2, yet the default strict comparison always needs a valid codec or a verified released import. There is another timing problem: V is sized after the pilot, while ADMIT_V appears to admit the whole V before sizing.

Replace A1.4 dependencies/outputs:

> A1.4write creates independent V_pilot and candidate reserve source manifests. Admit V_pilot before use. Bind a typed PILOT_PAIR to the frozen effective parent and one legal content-hashed fixed comparator: the parent's RTN artifact is the default; a verified released artifact may be a specified additional comparison. Neither a counted score nor F0rel is needed. The pair's protocol and admitted D development manifest are fixed by F1p. The pilot estimates discordance and screen behavior. It then freezes the required V_select/V_audit sample design, draws independently seeded panels, admits their actual hashes, and emits V_READY. F1s consumes V_READY and the approved selection/branch rules before any recipe choice. V_audit is allocated independently and is unavailable to the selector; only the registered one-use regret report leaves it. No candidate quality is used to choose which reserve items to keep.

Graph: split ADMIT_V into role-specific PILOT and FINAL certificates; typed PILOT_PAIR producers RTN/verified optional import, with compatible parent evidence. F1s needs final admission and pilot. Allow independent preparation rather than require optional release.

### 1E. X5 has typed provenance (repair 5): CHANGE

Correct idea, incomplete producers and permissions. Graph X5 lists T2score, A3.score, A4.5, A5.lfm2, A5.lfm3, A6. It omits A1.3rel.prism and A1.3rel.boole, despite X2 and B10's intent to map the released files. B10parent accepts A1.3parent terminal FAIL without core integrity. B10model waits for B10parent done (Qwen all benchmark paths), which is not required to trace a different file; it has no requirement for that file's role inventory. X5 is described in shared section 5 as including a frozen recipe, impossible for a published file with unknown recipe or the no-training floor.

Replace X5 row and B10 model dependency:

> X5 is an immutable, typed archive for one exact evaluated artifact, target family, effective graph, scorer version, frozen artifact or recipe identity, item and generation hashes, integrity receipt and separately scoped audit permission. Every eligible score producer, including each released comparator, can emit it; a parent archive uses the same evidence contract in its family context. The archive refers to actual valid generations, not merely a completed task. Benchmark-path work consumes the artifact's own verified ledger and atlas version, validated role coverage sufficient for the asserted paths, its family's path lock, and authorized protected X5. It never needs unrelated complete Qwen paths. Provisional trace attempts are labelled and cannot win a path trophy. Keep prohibited data in restricted storage, and place only opaque receipts in the development repository.

Add parent core integrity or equivalent valid same-protocol archive to B10parent. Add X5 release producers, family-specific audit scopes; separate score tasks and artifact producers so packed files may be handed off before scoring.

### 1F. Boole's first damage view (repair 6): CHANGE

B4d.boole exists. Unlike B4d (Prism), it depends on F0rel.boole, which depends on F0 and A1.3build. This is exactly the new inappropriate scorer-build dependency the other reviewer removed elsewhere. The actual readiness need is exact Boole decoding, coordinate/runtime preflight and the same admitted D scope. Map B4 and trials S4 require both named files. Conversion A2.3 graph still lacks either B4d input, and A2.4 says required S5 core but depends only on Boole import, not Prism. See checks.txt and inventory 3A.

Replace B4 release dependencies and A2.3/S5 integration:

> First parent dictionary measurements run independently of both releases. For each released file, perform its own import, coordinate and runtime preflight on admitted non-R fixtures, then the first damage view against its pinned effective parent and fixed RTN/control artifact on the same immutable D diagnostic subset. Neither release needs a counted ruler build or a different release. S4 has a per-file valid-evidence predicate combining that file's first damage view with its paired diagnostic records; missing comparator evidence leaves that branch open. S5's required core joins the verified Prism and Boole fingerprints in common coordinates; each individual fingerprint can finish independently. Optional S5 tiers never block the core. Boole projection is a separate admission predicate with its own loss and format evidence; it does not depend on the optional fingerprint tiers or Prism import.

Graph add A2.3pre.boole analog of preflight, remove F0rel.boole from B4d.boole, per-release S4 and S5 nodes and explicit typed X3a join. Keep F0rel only for counted baseline scores.

### 1G. LFM item lock (repair 7): ACCEPT, with family protocol correction

Both B13.lfm*.lock depend on RULER_ITEMS and scorer build, not Qwen qualifying transfer. Correct. D14 permits sealed parent audit. But A5.lfm2/3 do not consume the family lock or a separate transfer scoring equivalent; B13 paths use Qwen D12_PATH. A good LFM audit denominator is not automatically a good transfer denominator. Implement the family lock and archive binding in 2A and 3C below. In particular, Track A's conversion should not wait for Track B's semantic mapping.

### 1H. START_SEL and role lock (repair 8): CHANGE

D12_ROLE now has B3 ancestry, correct. START_SEL is present, but its producer set is A4.1 and A4.2. Neither is a reserve selection job. A4.1 makes floors before V, and A4.2 makes a compensating start. A typed input with F1s dependency cannot turn an earlier candidate producer into a later V-selected certificate. A similar defect exists in REC_SEL: A3.1/A3.3early can finish before F1s and before a selection is legal. Shared 2C item 9 already explicitly requires REC_SEL's fresh cohort and ROLE_RESULT's pre-intervention lock; accept those written rules. The defect is that the graph's declared producers/operations do not ensure them. An approved exact subjob could implement this, but the template must distinguish discovery, selection and confirmatory operation rather than count the later consumer's lock as proof of the earlier run. B8.role depends on D12_ROLE after the attempt, but B8.first/site itself can execute the confirmatory role intervention before the lock. The production gate must bind the approval before the intervention, not retroactively at certification.

Replace A4.6 input and recovery selection text:

> A4.1/A4.2 emit immutable legal start candidates, not selection certificates. An authorized A4.start_select instance compares the registered starts on V_select after F1s; its valid replayed result emits START_SEL with exact file hash, allowed lineage, protocol, panel, alternatives and tie rule. A4.6 consumes that certificate for the shared-start controls; the explicitly independently generated map-weighted initialization is a separate contrast with its matched initialization control. Earlier candidate creation carries no selection permission.
>
> Recovery candidates emit only packed candidate artifacts and their training records. A per-lineage recovery selector after F1s names the chosen frozen recipe/checkpoint policy in REC_SEL; a registered independent confirmation cohort is then trained fresh from the original admitted release or projection, evaluated by the isolated scorer, and compared to that lineage's fixed scored anchor. Candidate rankings and counted evidence are distinct. A combined selector and confirmation campaign is permissible only with the same explicit locks and fresh runs.

Replace B8 role certification clause:

> Discovery may run before D12_ROLE_LOCK; an intervention that is intended as confirmatory role evidence may not. A separate B8.role_test instance binds the exact preregistered intervention and independently admitted panel, family, atlas, role and site, the lock and run authorization before executing. Only that valid attempt can emit ROLE_RESULT. B8.role is the predicate on those records, not retroactive approval. B8.confirm binds the site lock and compatible role certificates before its fresh site test; joint closure binds all site versions and coverage.

### 1I. Stale text corrections (repair 9): CHANGE; not finished

The A3 preamble and A4.5 now refer to core rather than full integrity; D14 and A1.6 distinguish sealed LFM parent audits from first student quality; those corrections stand. The rest of the documents still contain incompatible instructions. Most importantly:
- Conversion A2.1 still says part S2 runs before F0; core F0 no longer needs S2 or release import. State: "The release coordinate/configuration check precedes its own F0rel, not core F0; remaining fingerprints run independently."
- A1.2's build/import/layout split needs separate dependencies in all pass tests. State: "Generic build and synthetic pass use no actual model; each import needs its own staged admitted file and passing generic codec; layout needs X0, not any release; actual packed artifacts require the resolved effective teacher. T1a, T1b and T1c remain separate predicates."
- A1.3's ternary correlation C55 has no graph job. Give the preregistered variance-only diagnostic its own optional scored-artifact job after core integrity; never use its result to choose or tune a recipe, and do not require it for unrelated scores. T0 needs valid repeatability evidence for its named comparators, not merely all tasks terminating.
- A1.6's dependency line should name per-lock prerequisites rather than imply every decision and score precedes every lock. Use: "F0 fixes core protocol and all anchor generators; each F0rel binds that comparator's own evidence; F1p precedes each data-dependent pilot; F1s fixes admitted selection panels and branch rules; L_rec precedes recovery training; F2 binds the first qualifying Qwen recipe and both target specifications. The instance's locks are joined by exact hashes, not one global pass."
- S1, S2, S3 and S4 specifications and the old trials register retain instructions that contradict the active plan. Section 4 gives exact replacements.

## 2. LFM certificate, the open question

### 2A. Ruling: CHANGE to a family certificate, not a wait for closure

The open issue is genuine: B11 currently takes X2_FILE and B8.role, and B8.role is a Qwen role predicate. B13.struct/close/paths do not emit a role-level result. Shared 2C item 9 prohibits cross-family evidence substitution. Worse, B13.lfm2.paths can be ready with no LFM role evidence; checks.txt demonstrates this. Current B13 item 6 says finish the LFM parent before mapping its 1-bit children, while D11 and B11 intend per-file audit without full parent closure. Waiting for closure would unnecessarily make the conversion diagnostic hostage to the map's hardest trophy.

Proposed replacement for B13 work items 6-7 and B11 input:

> For each family, freeze an architecture adapter and independent effective-parent certificate, byte inventory, parity fixtures, tokenizer, native ledger, admitted D split, floor and family site inventory. Separately freeze role, site and path-test locks from that family's own pilot under D12. Use the same declared method and acceptance semantics; no Qwen certificate or Qwen numerical floor validates LFM computations. A family role-test campaign emits FAMILY_ROLE_RESULT before a FAMILY_ROLE predicate is considered. A family atlas receipt enumerates exact validated roles and connections, unresolved parts, coverage denominators, parent/graph/site/panel/version hashes and effect controls. Partial family certificates can be emitted as soon as they pass, without waiting for site or whole-model closure. A single validated role permits only that role's restricted comparison.
>
> B11 accepts a typed parent-atlas certificate and a candidate artifact for the same exact family, parent identity, effective graph, corresponding hook contract and audit scope. Run the three-view diagnostic as each eligible file arrives; explicitly report uncovered roles and unresolved sites, and never infer map completeness from successful partial comparisons. MAP-1BIT-{file} retains D11's own required coverage and three-view evidence; full closed child maps are distinct, later predicates. On mismatched lineage, data, family or atlas version, reject the join. A family map can progress while Track A does not qualify or while any Qwen site is open.
>
> For each family, independently authorize parent-generation archives and protected benchmark-path interventions, with its own protocol, repeatability evidence and FAMILY_PATH_LOCK. A complete paths predicate requires validated role coverage for the claimed traces and the exact generation archive; a partial trace is not that predicate. MAP-LFM requires the compatible full six-level evidence, joint closure and paths. No LFM quality, path-derived repair or timing signal leaves the audit lane during the frozen transfer period, except the explicitly permitted structural interface and versioned technical corrections.

Suggested graph contract, not a drop-in implementation:
- For each family f: B13.f.static -> effective structural manifest -> parity -> admitted D_f floor -> B13.f.role_lock/site_lock/path_lock; discovery may run earlier on admitted development split. Family-specific mutable role/atlas producers emit typed evidence before certification.
- PARENT_ATLAS(f,parent,version,scope) joins Qwen B8 or LFM B13 actual evidence; require the matching key with X2_FILE. B11(f,file,atlas,scope); no new global Qwen prerequisite. B11 for a released Qwen uses the same typed binding.
- B13.f.paths joins its valid parent archive, FAMILY_ATLAS for claimed scope, FAMILY_PATH_LOCK and an exact audit authorization. B13.f.close is a separate full-coverage gate.
- B10model consumes candidate atlas and X5 for the same artifact. No mandatory unrelated B10parent completion. Family paths and conversion can run independently; family-specific scorer contract is shared without requiring a full semantic map.

This preserves the owner's hard endpoint. It does not rename partial mapping a complete map.

## 3. Full graph and plan adversarial findings

### 3A. Verification logic: CHANGE the new checks, not discard them

The original simulator output matches its filed output line for line: 164 nodes, 373 dependencies, 67 forbidden and 72 required checks, plus 45 passing tests. The new guaranteed-ancestry traversal is useful for necessary dependencies. Its intersection over interchangeable producers is the correct mathematical operation for a guaranteed prerequisite. It is not the correct operation for forbidding a prohibited route.

For alternatives P1 and P2, where P1 reads R and P2 does not, intersection excludes R; the first producer is still unsafe. In workflow.py, `guaranteed` intersects producer ancestry, and the forbidden checks and score-use property then apply to that same intersection. This is a real coverage defect. Some forbidden checks are actually independence requirements ("must be possible without T4"), where intersection is appropriate. Others prohibit the information path in any alternative. Those are different predicates.

I ran four independent mutations of temporary copies, never of the supplied source:

| Deliberately invalid variant | Result | Consequence |
|---|---|---|
| SCREEN.static has a counted-parent-score prerequisite | Tests still pass | One alternative leaks counted information while the other hides it from intersection |
| A4.7 waits for T4 verdict instead of only a completion receipt | Tests still pass | The explicitly exempt task can become result-dependent |
| A5.lfm3 run authorization edge accepts terminal completion instead of PASS | Tests still pass | A failed authorization is treated as sufficient by the simulator |
| A4.2 removed from X2_FILE producer set | Tests still pass | A legal packed compensating start is silently excluded from mapping |

These are test mutations, **not** claims that the actual four mutations are present in 51673e6. The actual defects are the missing bindings in this report and the inability of the checks to reject such variants. The graph is a planning simulator, not a production gate. The test demonstrates its limitations, not a real unauthorized model execution.

The recursive-producer handling also skips a producer if it can reach the same input; that breaks the graph cycle but does not prove an approved decreasing version reference. A recursive chain could conceal a newly introduced dependency. Versioning is semantically required, not a license to ignore edges. Also, classifying jobs by authorization type and detecting KL use by whether A1.4 is already an ancestor are circular coverage tests: a newly added KL job with no A1.4 edge will not be selected for checking. The same applies to selection inferred from the existence of F1s.

Replace the checker doctrine in shared section 2C item 9:

> Each executable template declares operation purposes, allowed split and information class, artifact and family scope, required evidence schemas and direct positive run authorization. Validate these declarations against its work list independently of the dependency edges. Compute guaranteed ancestry for every mandatory prerequisite and possible ancestry for prohibited information/control routes through every alternative producer. Model a result-blind completion receipt as a distinct typed information class; do not equate it with scientific verdict. For independence requirements verify that at least one complete lawful schedule exists without the named optional prerequisite. For recursive producers, require a strictly decreasing registered predecessor version and same valid lineage, validate the base case and inductive dependencies, and reject self-reference or unbounded inheritance. Check exact producer coverage against the plan's registered artifact classes, not simply that the listed producer exists. Every direct authorization edge must require valid PASS for the same task instance, operation, file, data manifest and campaign, never terminal completion. Exercise each producer alternative and negative instance, including mismatched family, same template wrong version, missing producer, failed authorization, aliased roles, invalid archive, exhausted retries, and a forbidden score path through only one alternative. A schema-level summary is not proof of execution safety.

Keep the eight original properties but strengthen them as follows:

| Property | Verdict | Required additional test |
|---|---|---|
| Effective Qwen teacher | Accept necessary-ancestry test | Family-specific effective identity on each actual manifest; verify cache keys; separately classify teacher-using jobs |
| Counted Qwen score | Change | Every scored artifact has a verified stored form, exact scorer protocol, valid parent denominator and per-family reference; exclude parent score itself explicitly |
| Admitted T | Change | Split/purpose/cache and descendant identity, including new batches and every actual training/calibration job; don't classify a job solely by RA_race |
| Admitted D | Change | Require family and split identity, not simply any Qwen D ancestor; check every D reader including RA_diag |
| KL floor | Change | Declare KL operation, require matching floor before each use; not inferred from A1.4 ancestry |
| V selection | Change | Declare every selection operation, require actual V_select certificate and query allowance before selection; separate V_audit |
| No development R result | Change | Possible prohibited data/control ancestry and typed result-blind receipts, including static nodes, map outputs, A4.7, and scheduling |
| D1/D2/RA | Change | Verify positive direct edge, campaign and instance scope, revocation, operation and evidence identity; presence alone is not approval |

Maintain a test manifest mapping every claim to source clause, positive case, negative case and mutation. Re-run after the entire amendment set, not one change at a time without a whole-graph check.

### 3B. Anchor and confirmation flow (critical)

Evidence: D6/D15, conversion sections 2B, 4, A3, A4.5; graph T2score, A3.score, A4.5, R-rungs, F-rungs. A4.5 is reachable without T2score. A3.score is reachable without the released Prism score, and only some recovery producers have the Boole projection. It is appropriate to train without waiting for baseline quality. It is not appropriate to AWARD a rung without the exact scored anchor and predecessor. A task terminal status also cannot supply a fresh cohort. The current graph conflates result production and predicate application. D15 correctly forbids a convenient new anchor.

Replace rung pass rule:

> Every candidate can be generated, confirmed and scored independent of unrelated comparator imports. F/R rung adjudication, separately from scoring the candidate, joins a typed valid anchor-score record for the precommitted generator/artifact of its exact lineage, a typed predecessor-score record, and the registered fresh candidate cohort and paired item records from the same frozen ruler. The first predecessor is the anchor. Formula's canonical anchor is the covariance-solved A4.1 strict floor; Prism's is its exact imported release; Boole's is its exact admitted tied projection, whose score is distinct from the original unprojected Boole baseline. No formula or recovery rung is issued from a candidate alone. These joins do not block training or unrelated score predicates; an absent or invalid anchor leaves only the affected rung open. Awarding one rung is never a receipt that can select training text or candidate settings.

Graph additions: ANCHOR_SCORE and PREDECESSOR_SCORE typed per lineage, produced by T2score, relevant released comparator score, or new projected-Boole anchor evaluator task; per-version incumbent record restricted to adjudication. Bind A3.score to confirmation cohort as in 1H. Keep T4/T6/T8 separately adjudicable from R/F rungs; none should silently gain an anchor dependency not required by its own definition.

T6_REG additionally promises same-ruler scoring evidence while called a static registry frozen before the race. Separate eligibility and actual score evidence. To avoid comparing to a conveniently poor candidate, fix a finite dated registry, mode, bit-width and eligibility, whether best is chosen by held-out or same-ruler score, and simultaneous/selection-aware test before challenger scores. Require a valid matched full comparator record in each T6 predicate. A missing eligible artifact leaves frontier open. Do not require transfer success to report a frontier result. The inventory currently contains no named LFM frontier comparators; that is a missing admission dependency, not grounds to use a floor instead.

### 3C. Transfer contract and scoring

A5 currently combines conversion and counting in one task and has no family scoring lock, exact target admission, or family comparator producer. The prose pins targets both in F2 (D14) and after F2 (A5). It also says engineering check on LFM2-350M before transfer but the graph has no separately authorized check. A failed LFM2 scientific result should not prevent LFM3; a correctness failure affecting both adapters must stop only its affected operations. No target-specific changes are permissible on the primary transfer.

Replace A5 dependencies and work order:

> Before F2, pin both target snapshots, effective-parent/tie policy, tokenizer and native thinking-off rendering, exact family adapter, allowed shape-derived operations, frozen Qwen recipe and seed schedule, target data-generation/admission rule, format contract, and each target's scorer protocol. Structural preparation and the separately authorized LFM2-350M engineering check may occur without reading target quality; a candidate-specific correctness fix becomes a new version with evidence. The 350M check is format, finite loss, operator and cache only, never quality selection. Fix both primary designs in F2. For each family, the isolated evaluator verifies its native parent denominator and repeatability under the corresponding protocol. A pre-F2 sealed parent archive may be reused only under D14's exact identity match. Otherwise produce a new independently authorized parent record. Convert LFM2 and emit its packed file before its score; complete the first primary LFM2 scored attempt (including a valid scientific failure) before scoring any LFM3 primary conversion outcome. LFM3 structural and training preparation can proceed without inspecting either outcome. A technical inability to score is a registered terminal disposition only under the preregistered rule; do not treat it as a valid scientific failure. Repeat the same procedure for LFM3 from the same F2 recipe. Compare each with the frozen Qwen cohort using its own parent denominator and run/item uncertainty. Adaptation and later frozen versions receive separate IDs and never rewrite primary records.

Add explicit target data admission/cache/authorization and family effective-parent score predicates. The 350M engineering check also must precede the primary target's use of the frozen conversion implementation; the present floors-before-code-check order in A5 items 3-4 does not guarantee that. Use a static family scoring-protocol lock not obliged to await Track B causal work. A5 conversion artifacts must be available to X2 immediately when packed, not only after evaluator returns scores. If LFM floors or public comparator scores are also measured, preregister their order and keep them sealed; neither decides recipe or target order. Add optional LFM2.5 and LFM3 Base controls after the primary freeze under a separately reported diagnostic arm, not part of the primary transfer.

Transfer test: report not-worse and equivalence separately. Define "better" as lower one-sided bound above +5 (or the specified lower end of the 90% two-sided interval), not an unspecified interval. Report near-chance flags and separately the predeclared chance-corrected sensitivity for eligible tasks, never replace the raw macro. Claiming both individual successes and a joint claim requires the frozen hypothesis family and alpha rule; intersection-union for the joint conjunction is distinct from optional selective target claims. Set the error allocation explicitly rather than letting "both pass" stand for arbitrary multiplicity correction.

### 3D. Unread H and R isolation

H is in shared section 3, inventory generated assets, and the prior rulings. There is no H allocation, admission, score or claim node in the graph. A fresh H panel is also explicitly required for the exposure rule. Thus the current plan cannot deliver all its broad-claim and exposed-lineage evidence. H is not just another R and not a source of map labels.

Add to shared section 3 and graph:

> H steward allocates, before claim scoring, an independently authored panel from a separate context, versioned by claim and target family. H is screened against R and T/V/D and all other protected panels using appropriate private manifests. No selection, training, dictionary or feature-label operation receives H prompts or results. Freeze item's eligibility, scorer, independent unit, power and error allocation, candidate and reference identities before unsealing. H_CONFIRM is an authorized isolated confirmation service instance; it returns only a fixed non-informative receipt to development. A panel consumed for a claim cannot independently confirm a revised claim chosen using it. An exposed lineage can report descriptive R results plus independent H, never silently reclaim independent R. Any broad claim requiring H stays open without its registered H record.

Repair X3/X4 and evidence storage: all hand-offs carry hashes; only nonprotected manifests and receipts enter the development repository. Shared section 5's universal "file in the repository" and trophy evidence-file rule must explicitly permit restricted evidence plus safe content-addressed receipt. No per-item R/X5, H content, restricted metrics, failure counts, hidden file paths or result-dependent branch names in shared Git history. Reviewers who inspect R are excluded from subsequent selection in that lineage unless exposure is declared. Define D effect weights on admitted D only; no map parameters or labels are updated from benchmark paths and sent back. The owner's adjudicator may inspect verdicts but not choose new optimizer settings; if he communicates a result-dependent task, log the exposure.

### 3E. Map levels, evidence and trophies

- B11 requires a typed family atlas as in section 2. D11 says what MAP-1BIT certifies; do not expand it to full closure. Conversely, the owner's goal includes mapping each child completely. Add separate per-artifact M0/M1/native/role/site/wiring/joint/paths closure predicates; a three-view damage report alone is not a full child map. Preserve MAP-1BIT's present threshold.
- B10parent currently permits core failure; fix as 1E. B10model cannot use an unrelated Qwen path completion as a substitute for its own ledger. MAP-M4 is not "one random intervention somewhere in a trace." Replace B10 acceptance: "For each registered item and generated token, replay exact matching trace under the fixed archive, record causal support and unexplained branches, and preregister one material predicted intervention per item. A deterministic replay verifies the exact item prediction; population claims about an intervention require independent contexts and controls under D12. Report every missing, failed or underpowered path; complete requires the full coverage and residual predicates. Frozen outputs are not evidence of semantic completeness merely because the answer stayed unchanged."
- B7sem is allowed after B6 terminal completion, including failed labels. Structural wiring can legitimately be complete for native parts with unresolved semantic roles. Change MAP-WIRING: "Native graph wiring is a structural waypoint; a semantic wiring claim binds validated role IDs, exact linear/bilinear terms or explicitly conditioned nonlinear routes and unresolved coverage, not provisional labels. Whole-map semantic completion never counts an unresolved edge as proven." This preserves useful intermediate work.
- B8.all is a 56-item compatible version join. Require every applicable role, all non-site operations and cross-site interactions in B9; do not remove the 56 site trophies. A layer can pass output-null while unexplained computation remains (redundancy or inactive downstream). Require exact ledger, held-out magnitude, role checks and joint residual test, not output KL alone. Scope closure to the admitted input domain and declared equivalences; extrapolation requires widening. Full input-universal semantic proof is not implied by a finite panel.
- Map section 3B: specify zero denominators in relative metrics, no clipping negative recovery or ratios above one, report absolute numerator, denominator, sample unit and coverage; distinguish FVU about held-out mean from uncentered energy. Define what happens where parent/student reference gap is indistinguishable from the numerical floor (undefined normalized recovery, report absolute equivalence instead).
- Section 3E: dose-response and hard negatives must refer to separately frozen material effect, with uncertainty. Tolerance expressed as a fraction of parent effect uses independent pilot or a joint paired estimate, never a post hoc label-specific tolerance. If the measured role is below the smallest effect of interest, no material role claim; document it. Section 3C reports both zero and mean replacement; do not allow choosing the favorable one after seeing outcomes.
- B13 freeze may depend on Qwen B4p completing the *method test* but not any Qwen site closing. Freeze a version of method/adapter, not a Qwen concept vocabulary claimed universal. Independently frozen LFM dictionaries are permissible under D10 with no target quality in Track A. Use matching raw textual spans or semantic tasks rather than token IDs across tokenizer families.
- MAP-CLOSED still has its original hard conditions. No relaxation from audit statistical power calculations. Distinguish "no detected material residual under frozen tests" from "proved zero for all possible language inputs." Both can coexist as separate claims; don't misprint them as the same trophy.

### 3F. Additional contract and execution defects

1. **Codec and parity.** Independent inventory and generic codec tests can proceed without model inference, but layout contracts need exact policies for zeros, all-zero group, signed zero scale, NaN/Inf, representable FP16, endian, logical row, alias, unique learned values and graph fold. Shared D3 special short vectors and per-tap channels must bind both gather and inverse scatter. A released byte-preserving import does not establish strict parity; byte identity may include opaque metadata, whose provenance cannot substitute for an independent decode. T1c remains open if upstream cannot run strict small tensors; no fallback secretly leaves them floating. Test exact finite-precision reparameterization separately from real-arithmetic identities.
2. **A4.3 proxy geometry.** Inventory names `HuggingFaceTB/SmolLM2-135M`; PLAN 2K/C81 used `SmolLM2-135M-Instruct` packaged as Q4_1 and width 576. 576 is not divisible by 128. The graph has generic strict codec but no declared separate proxy layout/admitted pilot corpus. Replace: "Pin exact pilot model and data, distinguish original Instruct GGUF proxy from a new base-model run, explicitly label non-strict 96-wide or otherwise declared tail geometry and true storage. Never claim strict Qwen parity from it. Use a compatible small model or synthetic strict layout for codec paths. A valid pilot informs priority only, not elimination." Add pilot fixture, T/other approved pilot data identity, and F1p. A4.4spec already names a common optimizer fixture; retain it, and require each alternative optimizer's own paper/synthetic check before its first pilot update rather than only before the full race.
3. **A4.4 and A4.2.** P1 may finish without usable legal start. T3 says every registered arm is run under matched treatment. A terminal unsuccessful P1 does not justify silently removing that arm. Record failed start as failed feasibility, run registered surviving starts, keep full-design T3 open or apply predeclared validity predicate for planned structural inapplicability. Clarify pilot 250k–1M vs 100k checkpoints as one versioned schedule or independent stages; no restart cherry-picking. T_inner for training feedback must be a separately admitted split within T, not V. A4.7 receives only result-blind completion receipt, not T4/regression verdict; new selection uses fresh V under its fixed query budget. 
4. **A4.1 and diagnostics.** Specify anchor calibration manifest by T (or dedicated calibration split when approved), effective parent and graph. A4.1Lf reveals relaxed-format repairs on D/V pilot, not R. Stated diagnostic repair ladder needs each released/strict file identity and matching control; experiments relaxing strictness never count on strict board. A4.1Lr assessed with precommitted independent controls; no packing throughput limit removes scientifically plausible methods.
5. **A1.5 and R-derived choice.** A1.5's "restatement screen runs clean" means operational pass of a calibrated detector, not absolute absence proof. Its loss/gradient verification is data-dependent and must have a frozen pilot protocol before execution, with authorization and admitted target verification set. F1p should cover that pilot or a distinct prior lock. A1.7 throughput uses synthetic non-R or explicitly admitted data, not arbitrary staged files. Teacher sample loss is unbiased conditional on fixed prefixes before drawing; repeatedly training with a fixed sampled cache no longer makes the optimization/selection unbiased. Report finite-cache versus resample/full control; on-policy requires new prefix hashes and admissions.
6. **Artifact coverage and input timing.** X2_FILE does not list A2.4 despite that job emitting the projected Boole anchor artifact; A4.1Lr can likewise produce eligible strict packed artifacts if its registered control returns to strict form. List those exact producer classes, plus all new confirmation cohorts, or a separately typed approved packing-publication node. Non-strict artifacts get labelled separate audit scope, never a strict trophy. A4.1's covariance floor need not wait on every A1.5 generated-answer and target-gradient check if its preregistered calibration split is already admitted: bind the exact calibration certificate, not an entire training-data readiness predicate. Keep the original floor generator and anchor scope frozen. A4.4 plain start preparation is described as early but the single race node waits for A4.2 and ladder; model start construction/pilot branches as independently authorized exact instances, with final T3 joining all required outcomes.
7. **T0 and T7.** D9 historical scores are descriptive, not acceptance bands. Require repeatability on all declared repeatability scopes (and report precisely if only parent double-run is intended); same item outputs must be validated not just aggregate repeat. Conversion finish says both targets reproduced but T7 only confirms T4. Preserve T7 and add a separate declared transfer replica record/trophy condition before claiming reproduced transfers. Equivalence of independent replication means and exact replay are different. D7 cross-platform tolerance is not bitwise replay.
8. **Predicates not status.** T6 actual comparable score, T5 actual floor and guarded retention, T8 direct contrast/guardrail, R/F independent evidence, MAP-GAUGE both exact released artifacts, MAP-LFM correct family. These cannot be implemented as simply `ready` plus PASS. Plan should declare required record schema, version scope and numerical predicate separately for each; unit test wrong content as well as wrong status. The evaluator can be installed without approval to run; the owner approves scoped campaign starts with both reviewers' frozen specs and may stop. Keep this rule unchanged.
9. **Markdown defect affecting authoritative trophies.** In conversion section 2A the T6 comparators paragraph interrupts the trophy table immediately before T7 and R75-R95 rows. Move that paragraph below the complete table; do not change trophy semantics. 

## 4. Trials, specifications and idea register reconciliation

The older register is not merely historical background. The active conversion plan explicitly cites its trial IDs and specifications as directions. Shared section 8 tells agents to follow research and not silently correct it. Therefore contradictory older instructions are execution defects. Preserve the original evidence and history; mark superseded instructions as such and put the effective crosswalk at the top of the document.

### 4A. Trials: every ID and order rule

Evidence: `docs/trials.md` lines 7-47, the current plan steps, shared section 3, D3/D6/D8/D15.

| Row | Verdict | Replacement operational disposition |
|---|---|---|
| S1 | Change | All-ten contamination screen, not a BFCL-only fixed 0.9 embedding threshold. Use steward's locked calibrated thresholds, source/ancestry, protected answers/tools/tests, static and separately approved semantic checks, and screen all descendants. A source is not admitted by a small overlap percentage. |
| S2 | Change | Per-package exact decode and coordinate audit, S2 descriptive fingerprints; no causal inference about method from scale ratio or sign changes. Check FP16 storage and BF16-representability as different measurements. A2.1cfg before F0rel for that release only. |
| S3 | Change | A2.2 measures weighted relative error and a finite heuristic search; cannot close I1 solely on weight error. Exact folded transforms vs idealized independent factors separate. |
| S4 | Change | A2.3 per release and matching X3a; use only admitted D diagnostic items; include explicit margin/decision and call swaps; baseline repair ranking learned from D and V, not M1 R. LFM diagnostics on a target restricted until frozen transfer under D14; no target-guided adaptation disguised as primary transfer. |
| S5 | Change | Per-pair registered decoder and coordinate adapter, tiers of inventory 3A; independent core fingerprints; projection effect separately measured/admitted. No inference of training time or method just because a fit parameter is larger. |
| M1 | Change | A1.3 independent parent and released comparator score/integrity; protected per-item failure split descriptive only. Delete "BFCL table decides" and self-generated mathematics/loop split guides training. The same kinds of diagnostics on admitted D/V can motivate repair tickets. Inference causes cannot be assigned merely by observed failures; competing hypotheses require interventions. |
| M2 | Change | A3.1 recovery, scale-only, gains-only and combined control separate, strict versus gain-float track separate. Early recovery can precede counted M1. Choices made on V, not counted M1. R75 etc use D6 absolute rung and both guardrails with fresh runs. |
| M3 | Change | A3.2/A3.3/A4.4 explicit stage and independent selection; no R-guided checkpointing or branch. Use strict codec, exact step-zero and projected rounding; separately label non-strict training or inference arms. Frozen alpha and run count, not simply three seeds as confirmation. |
| M4 | Change | Create a science-only fingerprint task for each produced floor/compensating/rounding file and any separately labelled rotation file. Inputs exact file and parent, S2-compatible domains and no R. No need to rerun S2 release if the goal is only measuring a parent-derived method. Comparison does not identify a unique training algorithm. |

Replace trials section 3 and section 4's rule "Every model run needs the ruler accepted first":

> `docs/plans/shared-rules.md`, `conversion-track.md`, `map-track.md` and the approved typed workflow govern active scheduling and pass predicates. The historical trial rows retain descriptions and evidence, not independent run permissions. Static work and admitted, authorized non-R pilots and training may start without counted ruler acceptance. All counted scoring needs the appropriate scoped valid scorer and parent integrity; the parent's own integrity test is the explicit bootstrap exception. The per-file diagnostic and fingerprint jobs use only admitted inputs and exact matching manifests. M1's protected outputs never choose text, candidates or stages. M2/M3 on recovery are separate from the parent-only race, and early on-policy or scale recovery may run under its own frozen admission/authorization. D6, not a historical five-point-gain slogan, defines the rungs. Unresolved science directions remain in the ledger and never become silently abandoned when an independent track finishes.

### 4B. S1-S4 specific executable errors

**S1.** Even after amendments, the title/running context and some subsections still refer to a tool-only screen. Shared rule 5 is now correctly broad. Replace S1 purpose and acceptance:

> This is the restricted all-ten reference and cross-split contamination protocol. The tool-specific BFCL checks are a subroutine, not the scope. Protect all task fields sufficient to recover an item (prompt, answer or options, facts, multilingual/restated variants, code tests, tool schemas and dialogue turns). Pin independent controls and hard negatives per format; calibrate retrieval thresholds and index recall on those controls, not on candidate survival. Similarity is evidence to adjudicate, not proof either way. Exclude unknown source ancestry, disputed or contaminated clusters and their generated descendants. Export only admitted candidate hashes/allowed content and safe coverage receipts, never protected matched IDs, excerpts or per-reference hits that can be joined back to the benchmark. Steward and evaluator have separate roles; the owner stages allowed public assets, agents do not fetch. Every screen subjob and descendant admission is scoped. No numerical false-positive target authorizes ignoring a real match.

**S2.** Sections 1, 3, 4B, 6-7 explicitly infer training or scale growth mechanism, and use global sign agreement as proof of no rotation. Invertible reparameterizations close to identity can preserve most signs; high sign agreement is not a coordinate proof. A group whose parent values are all zero has no scale ratio. For fixed signs b and nonnegative real scale, the weight-SSE optimum is max(0,b^T w/128), not an unconstrained negative value. For ratio D, denominator b^T w zero or negative invalidates a positive matched projection, while small denominators inflate the ratio. FP16-representable and BF16-representable are different predicates. The original external fingerprint may measure BF16-compatible values within FP16 codes, not a BF16 stored field.

Replace:
> Verify parent/child coordinate identity from architecture, vocabulary mapping, actual tensor transforms and exact packaging semantics; sign agreement is a descriptive check, not proof. Compare common vocabulary IDs with explicitly reported missing rows and parent mass on admitted inference diagnostics separately. Report each ratio only on its valid nonzero denominator domain, separating all-zero, negative signed dot, missing and overflow cases; report actual scale storage dtype, sign convention, and measured representability in FP16/BF16 independently. Decode all packages; do not force them identical or substitute them when they differ. Historical fingerprints are reference measurements with scope and uncertainty, not pass bands. Fit competing displacement, threshold and compensation hypotheses, describe residuals and nulls, and label what remains unidentified. Identical rounded rows establish byte/decoded agreement, not that no training ever touched the matrix. Causal claims about training require independent training evidence or discriminating controlled experiments.

**S3.** Section 3A states a relative error equals 128 times variance of magnitudes. That is the unnormalized squared error of a group: SSE = sum((|w|-mean|w|)^2) = 128 Var_population(|w|). Relative error divides by sum w². Section 4's whole-model error weighted by weight count is not total relative squared error: in two equal-size matrices with energies 1 and 100 and relative errors 0.9 and 0.1, the count-weighted average is 0.5, total relative error is 10.9/101 = 0.10792. Both can be reported, labelled differently. A bounded sorting and swap search is not an upper bound on achievable improvement. Free column factors change the coordinate metric and may make an error small without improving the composed function. Section 6 and trials S3 still close I1 based on proxy arithmetic, contrary to ideas section 2.

Replace:
> Report group SSE, tensor relative squared error, count-weighted mean tensor relative error and energy-weighted whole-model relative error separately, with zero-energy denominators flagged. Compare exact folded transforms in their declared canonical coordinates, including every paired transformed tensor and inverse mapping, and report native function/local activation error on the admitted follow-up. A per-matrix independent order or factor relaxation is an oracle only for its stated optimization domain; a finite heuristic result is not an optimal ceiling. Weight-space results open or prioritize a functional test and never close a functional idea by themselves. Preserve the exact legal shared order, immutable index arrays and all tried controls.

**S4.** The trials register adds a six-kind margin-survival and block swap probe; make them explicit in the executable specification rather than imply they exist. Some recall/composition subsets can be selected according to measured models' answerability, changing the evaluation population across candidates. Do not drop two-hop items because a tested model answers without a passage. Opening-line resemblance is not evidence of an external teacher or training data. S4 has both logit-only and generated-answer probes.

Replace:
> Register a single admitted D panel per diagnostic, with premeasured eligibility from independent oracle/authoring rules, never candidate outcomes. Report complete intention-to-measure panel plus separately labelled conditional strata; no outcome-dependent exclusion. For margin survival, predefine competing token or structured-answer alternatives, logit contrasts, slopes, offsets, fit/test partition and document uncertainty for each decision kind: answer, call/abstain, tool selection, argument, yes/no, digit. Register legal four-block swaps and width/cache/precision controls; direct swaps can disrupt coadapted parts, so treat them as interventions with matched controls, not definitive causal localization. Record all generated-answer terminations, parsers and style descriptively. Neither cosine similarity nor plain-rounding fingerprint establishes training history or exact functional equivalence. No R item or R-derived repair ticket enters S4 or its training choices.

### 4C. Idea register: active routing and overclaims

The following crosswalk retains the hypotheses and their adverse evidence. “Route missing” means the named idea is not fully actionable under the present graph and plan; it need not be forced into a primary race before it is justified on paper. The agent must record an explicit deferred science task, legal measurement or closure status, not silently delete it. Some idea rows contain historical wording before the rulings; preserve that as provenance and add this current disposition. This is an operational crosswalk, not a full external re-review of every citation.

| Idea | Current route / needed change |
|---|---|
| I1 | A2.2 to A4.2 exact folded alternatives. S3 cannot close on weight error. Test joint reordering, not independent channel oracle as a legal model. |
| I2 | Add explicit group-shift candidate to A4.4 signs arm: train shift only as latent, remove it from stored model, matched code/scale control. Not automatically the same as unconstrained sign training. |
| I3 | A1.5 independent tool generators and full S1 screen, not guaranteed disjoint by construction. |
| I4 | A3/A4 stage-order comparison, not proof the ternary schedule transfers. Include crossed starts and stage-order control. |
| I5 | Keep large-power mirror potential science-only until separate step-zero/gradient/export paper test. Not identical to I24 cage or I43 flat step. |
| I6 | A2.3/S4 D-only decision margins; make the four separated tool-decision loss components and matched plain-text objective an explicitly registered A4.4/A3 arm. |
| I7 | The outside two BFCL protocols do not isolate live-subset damage. M1 descriptive only; D-generated tool subset experiment can rank hypotheses, not R failure split. |
| I8 | Already challenged by fingerprint evidence. Correct even the proposed exact symmetry: residual adds and RMSNorm epsilon mean scaling one residual writer generally does not cancel. For scalar x, RMSNorm(ax) = ax/sqrt(a²x²+eps), not generally x/sqrt(x²+eps). Use exact paired transformation if one exists; keep I8 rejected as general explanation. |
| I9 | A1.5 independently verified knowledge prompts and A3/A4 matched objective. No test-derived items or unverified ancestry. |
| I10 | Inference rotation remains separate track by ruling, not awaiting a format decision. Exact offline-foldable paired symmetries may be studied on strict formula board. |
| I11 | A2.2, A4.2, A4.4 individual arms then registered factorial or cumulative combined control, student-input compensation and clean capability text. No bundled attribution. |
| I12 | A3/A4 role-separated tied gradient: one shared stored matrix, separate chain-rule contributions, train-only loss/control. Need exact tie and output/lookup branch verification. |
| I13 | A3.2/A4.4 sign-budget and scale re-fit arm. Deterministic tie cap, recomputed finite precision, local price and global accept. No claim independent flip gains compose. |
| I14 | A3.3early/late, A4.4 or next frozen recipe stage. Student-generated targets scoped and screened; use V rather than parent/R loops to choose hyperparameters; full teacher scoring on actual student prefixes. |
| I15 | S4/B4 D-only hidden alignment, native and matched-random controls in A4.4/A4.6. Don't disable sign/scale method on assumption of unaligned coordinates. |
| I16 | S4 tests rank and margins, block and head interventions. Replace "matrix never trained" with "sampled rows agree approximately with plain conversion"; causal readout failure remains hypothetical. |
| I17 | S2 all rows, S4 legal swap diagnostic and separately controlled scale-only tied arm. Identical codes cannot resolve the two proposed training histories. |
| I18 | Failure bank constructed exclusively from admitted D/V (V for selection only, never training examples). Use independent T generators for chosen quotas. M1 failure split cannot choose quotas. |
| I19 | S4 fixed fitted slope/offset and held-out prediction; local diagnostics, not proof scales can repair all kept slopes or signs required for all lost slopes. |
| I20 | S5 tiers and exact pair verification. Do not infer known budget from displacement alone, or use inaccessible ParetoQ assets. |
| I21 | S2 model comparison to other nulls; normal-displacement fit is descriptive, not identified training trajectory. Flag undefined bins and zero scale cases. |
| I22 | A3.2 recovery initialization, legitimate only on imported child lineage, not clean parent-only conversion. Check exact packed identity and tail-stable inverse-Mills calculation at zero/tiny fitted displacement. |
| I23 | S4 style diagnostic, A4.4 hard-label objective controlled on screened T. A different opening line or correct answer on teacher failure does not identify a second teacher. |
| I24 | A4.4 cage arm only after nonconvex projection steps, signed zero and representable terminal scale proof. Distinguish exact corner closure from ability. LFM3's post-norm scale invariance is approximate at finite epsilon; don't assert an arbitrary matrix radius is exactly free. |
| I25 | LFM diagnostic, exact multilinear channel relation before surrounding nonlinear operations. Fold paired factors in projections/kernel, verify finite precision. Distinguish free 16-bit kernel from strict binary tap layout. |
| I26 | LFM3 post-sublayer gains named 16-bit arm vs strict gain scale in A5 diagnostic. Replace "corrected exactly" with "in the zero-epsilon idealization, for a positive scalar; actual norm epsilon and arithmetic must be checked." |
| I27 | LFM2.5 original and FP32 QAD twin, weights-only plus 16-bit round-trip control, registry missing today. End of row states a conditional outcome ("20% down from 45%") in column that reads like a measurement. Mark hypothetical unless source records actual weights; S177's 4-bit error result is not group-binarization error. |
| I28 | Mandatory per-tap channel grouping under D3 plus optional sort arm; delete "format does not ask for this." Format specifically does. No reliance on upstream runtime exclusions to redefine target. |
| I29 | Strict every learned value is settled. Replace final "to be settled" with "strict target under D3; separate labelled 16-bit gains and kernel arms." Exact special layout is mandatory even if T1c fails. |
| I30 | A4.4 blend training arm; strict forward vs temporarily relaxed training explicit. Final exported state must be strict; step-zero equality for recovery checked. |
| I31 | A4.2/A4.4 sequential compensation. Define tied role order and final strict state. Temporary unconstrained matrices are training-only; compare matched controls. |
| I32 | A3/A4 separate-scale and latent-margin baseline; exact gradient claim applies to continuous scale before FP16 rounding, so specify surrogate or exact discrete step. |
| I33 | Preserve the combined priced-flip alternating method in A4.4/A4.7 with the same exact start and plain STE control. Distinguish science-only mirror/cage status from defined registered arms. |
| I34 | A2.2 and optional A4.2 fold; exact full-precision algebra not necessarily bit-identical BF16. Fold transfers column magnitude into matrices; anchor and lineage remain as ruled. |
| I35 | A3.1/A4.1 bottleneck and A5 gain-only controls. LFM2 pooled query/key group: equivalence between uniform positive rescalings relies on gains after normalization and preserved product; not free per-channel gain. |
| I36 | Scorer fixtures first; replay actual R answers only within evaluator, never leak outcome to training; descriptive historical protocols separate. |
| I37 | A2.2/A4.2 exact value/output basis arm, one shared KV map per grouped-query block, verify RoPE/value operations and head gates. No new runtime transform. Keep singular/ill-conditioned choices out by proof, not score. |
| I38 | A5 LFM3-only scale/gain diagnostic. Uniform magnitude absorption qualified for epsilon, dtype and positive scale. |
| I39 | Same controls as I27, include 4-bit faithful grid error and 1-bit error independently; shape equality cannot identify conversion robustness. |
| I40 | LFM3 Base as separately admitted control, no first-transfer substitution. Same graph is necessary, not proof isolating individual training stage. |
| I41 | Campaign reliability record across every attempt and failed run. Increased variance does not prove a rare lucky outcome; compare distribution, valid-rate and uncertainty. |
| I42 | Each Qwen recipe version and frozen paired targets separate, preregister profile and never use old LFM results to call a later target untouched. |
| I43 | Separate fully specified flat-step mirror toy, not the same algorithm as I5 or I24. Report off-step training values, exact final scale/format, and transition behavior. |
| I44 | B11/B12/A4.6 causal sign influence arm. A feature's dependency is not a unique input-independent set of signs in a nonlinear network. Use signed local sensitivity, finite packed flips, matched random and magnitude controls, test interactions, report uncovered edges instead of claiming exact role footprint. |
| I45 | A4.6 arms C/E. Weighted scale formula requires positive b^T H b; if zero under PSD H, b^T Hw is zero and no unique optimum, use fixed legal tie rule. FP16 chooses adjacent representable candidates within finite range, zero and overflow boundary handled. Include exact neighboring loss tests and correlated groups; local curvature optimum is not a global model optimum. |

Proposed active register rule: a hypothesis is an idea, not an automatic model job. Every open route above either has a named active step and exact evidence scope or a registered science-only paper/toy gate and later entry into the race. A legitimate falsification may close a scientific hypothesis without a retention gain; only counted conversion trophies require retention. This corrects the broad ideas section 2 sentence "An idea earns nothing until it raises retention," which incorrectly devalues byte, map and diagnostic evidence.

## 5. Plan numbers versus research records, including independent arithmetic

All checks in this section use the repository's source records (not new primary-source downloads) and the attached script. Reported observations and derived arithmetic are deliberately separated. Confidence intervals and hypothetical probabilities are not measurements. Source records may themselves be wrong; re-reading an internal comparison is not external validation.

| Claim/location | Check and source | Disposition |
|---|---|---|
| Conversion §3.1: loss 44%, MMLU 14%, five retention points 29 summed points | damage-table sections 1-3: parent sum 582.4, child 408.8, damage 173.6; 70.1923% retention, top two 44.0668%, MMLU 13.5945%; .05 × 582.4 = 29.12 | Confirm rounded arithmetic; 29.12 is specific to that historical parent, not necessarily our ruler. |
| Conversion §3.2 outside retention and BFCL gap | PLAN §2C: 44.97/58.83 = 76.4406%; published BFCL figures 67.4 and 34.9 differ by 32.5, not 32 | Change to 32.5 raw points, explicitly different protocols, not demonstrated repair. |
| Conversion §3.3 and §3.4: compensation, tied order | PLAN §§2K-2M proxy: 16.2/33.8 = 47.93% vs 3.5/33.8 = 10.36%; 16.2 − 14.4 = 1.8 using printed numbers (plan 1.9 may reflect unrounded original); 16.2−4.5 = 11.7. 11.1/33.8 = 32.84% in 76,800-token control | Label as proxy next-token accuracy on already quantized SmolLM2 Instruct teacher, with stated non-strict geometry and interface treatment, not Qwen benchmarks or a strict model. Print 1.8 from shown values unless raw figure independently reconciles 1.9. |
| Conversion §3.5 "restoring one original part ... makes it worse" | PLAN §2M U5 contains particular part restorations on coadapted proxy, not a theorem | Change to "some restorations in this measured proxy hurt; compare matched interventions; float rescue outside strict board." |
| Conversion §3.7 GSM8K 30 vs 69 | PLAN §2I describes ternary run and text change | Report as that run/setting, not proof text alone accounts for every low-bit reasoning loss. |
| Conversion §3.8 KL order 98-100% | batch-14-comparison close-pair table: **outside silent zone, gap 2 to 5 points**, 98/100%; both within 2 of best 54/58%; within named silent zone 52/54% | Change scope exactly. Do not generalize to every pair 2+ apart or project candidates. Reserve is validate-before-use, not already proven. |
| Conversion §3.9 published 89% | PLAN §2I ParetoQ recorded 89.2% at 1.5B, body only | Narrow to "surveyed result in cited source" and named quantizer, per-row vs 128-group difference; not strict tied target. No claim all literature covered. |
| Conversion §3.9 counting bound 1.22 | batch-9-comparison §4E: bound for independent equiprobable bits and Hamming distortion, not benchmark correctness. Stored group 144 bits for 128 values, effective distinct values at most 1.116829 bits/value under the finite positive-scale convention used in the script | **Change substantive overclaim**: rate-distortion argument bounds independent random information recovery under the stated distortion, not model benchmark retention. No mapping from number of bits to accuracy on this suite was proved. 99% remains empirical target, neither guaranteed nor ruled out. |
| T4 margin | 1.4/58.24 ×100 = 2.40385 retention points at historical denominator | Confirm only at stated denominator, raw margin remains 1.4. |
| T4/T8 power | 90% power, true T4 difference 0, SE <= 1.4/(1.96+1.282) = .43190; one-sided 95% gives .47840. T8 true 100% and historical macro 58.24: .5824/2.927 = .1990155 | Confirm under normal approximation and fixed alpha. Actual clustered/seeded paired estimator, alpha budget and true target contrast drive final design. |
| Transfer n | with s=4 and pilot factor 1.56, ceil(2×3.29²×(6.24)²/25)=34; not-worse ceil(2×2.927²×(6.24)²/25)=27 | Confirm for the illustrated equal independent per-family run variance. Simulate actual paired items and seed effects; 1.56 is only for its specific pilot uncertainty assumptions, not universal. |
| Reserve n | 10.5 d/δ² at 90% power two-sided 5%; d=.10 δ=.02 leads ~2627, rounded 2630. 7.85 coefficient at 80% ~1963. One-sided 90% would be 2141, not 2630 | Confirm conservative two-sided formula, explicitly name sidedness and null. It is for paired binary difference, not the final weighted multi-format selection problem. Ties and multiple close candidates/queries require simulation of regret and coverage under frozen branch/query policy. |
| B1 extents | Qwen architecture dims in S2/B1: embedding 151936×2048 = 311164928, 28 blocks total 1,409,408,000 incl per-layer query/key and before gains; overall learned gains 123904, unique 1,720,574,976, duplicated serialized 2,031,739,904 | Confirm predicted counts from shapes, not file bytes. B1 must discover actual headers and storage. Never force totals. |
| S3 matrix grouping | down 12,582,912/layer, V/Q/O geometry as recorded; residual-reader weights 1,250,689,024 incl embedding | Confirm dimension arithmetic. Per-head group unaffected by within-head channel permutation, not by every allowed head/value-basis transform. |
| Map §4.3 dictionary sizes | batch-15 comparison and b15_counts: 5,638,176,768 parameters 8x replacement for declared geometry / 1,409,408,000 = 4; FP32 22.5527 GB. 32x 90.20945 GB. Inventory's combined listings 113/227 GB are approximate listing-based footprints | Confirm geometry for stated arrays, not actual admitted files or total loaded memory. List variants separately; code, metadata, optimizer, activations not included. |
| Map §4.2 "no published route ... any model" | batch-15-comparison surveyed methods; 8–27% retained compute for 67M param decomposition, about half top-1 for cited 18-layer CLT; 30% feature sharing at 131K for cited cross-seed setup | Change universal claim to "none of surveyed methods establishes our complete six-level floor claim." Retained compute, agreement, FVU, role completeness are distinct; no cross-metric inference. |
| Map §4.4 sparse exact representation measure-zero | union of subspaces dimension ≤k<d for finite dictionary and fixed linear decoder in ambient real d-dimensional space | Confirm only under those assumptions; a model's actual activation support need not have full dimension or continuous density. This is not impossibility of exact native reconstruction or of exact roles on a discrete bounded domain. |
| Map §4.5 RMSNorm/attention math | Jacobian with r=sqrt(mean x²+eps) as written; softmax derivative a_i(δ_ij−a_j) | Confirm for differentiable unmasked logits / fixed mask. Multi-head contributions, grouped-query mapping, mask, RoPE and gate context must be logged explicitly. |
| Map §4.6 61,440 /186,368 terms | 10×2048×3, 13×2048×7 | Confirm term counts for gated tap product expansion, not full-network roles. State exact on projected branch variables with known boundary/cache; normalizations, gates and surrounding nonlinearities still need mapping. Qwen 56 sites; LFM2 32, LFM3 48 (two per block) plus other operations. |
| Map §4.7 0.74 vs 0.76 | batch-15 comparison S242 architecture comparison on named representation-alignment experiment | Replace "features largely carry" with "this experiment's alignment score was 0.74 vs 0.76 across Pythia seeds; it suggests testing correspondence, not independent universal roles or causal transfer to LFM." |
| D12 power | Single test δ/(1.645+1.282)=δ/2.927. 56-site false-fail union bound at .10 total gives z_(1-.10/56)+1.645 = 4.55858 | Confirm illustration. Does not control familywise false positive by itself; do frozen joint power and error budget across metrics and repeated looks. |
| D12 widening | ceil(log(.05/m)/log(1-pq)) with p=.001,q=.8: 3744 for m=1; 6621 for 10; 7487 for 20; 15252 for 10000. Historical p=.003 gives 998 at q=1,1996 at .5,8132 at .5 and m=10000 | Confirm under independent sampling, fixed detector and stated lower q. Must account for confidence in estimated q_L itself and multiple strata/looks; not proof no rarer/unmodelled role exists. |
| Group bits and sign pair search | 144/128=1.125; 128 choose 2=8128 pairs | Confirm storage payload, not whole container bytes. Enumerating all pairs is local; acceptance must recost correlated changes and finite scales. |
| BFCL counts and S205 | BFCL historical subset counts sum 3641. 10974/76800=14.289% truncation | Confirm derived numbers from repository reports, not actual dataset bytes. Freeze full subset universe; quarantined external rollouts remain unused. |
| Five seed successes | lower exact one-sided 95% bound for 5/5 = .05^(1/5)=.54928 | Confirm; not evidence of high reliability simply because minimum five valid runs met. Report failures and estimand. |

Further sources checked for scoped claims: batch-9 comparison on local sign cost and storage model, batch-10 comparison on fold/small tensors, rulings-2 comparison §9 on guardrails/transfer/history, batch-14 comparison on near-pair metrics and reserve, batch-15 comparison on dictionary sizes and role closure. No new external facts are claimed. I would not certify the historical entries C143 ("settle once a first pair ... scored") or C142 ("before any LFM score") as currently actionable. Replace active checklist text: "C143: per-benchmark margin and statistical form fixed by D3/D6 before any counted score. C142: D14/F2 fixed before primary LFM student score and any target quality accessible to conversion, with the sealed family-parent audit exception." C163 read-only dictionary measurement is correct for published artifacts; D10 permits a separately labelled trained stand-in, so split checklist objective vs replacement branch. C55 correlation is a variance-planning diagnostic, not confirmation sample size by itself.

I have not recomputed every number in PLAN.md's historical paper summaries from primary PDFs. That remains a real coverage gap, separate from the concrete corrections above.

## 6. Inventory entry-by-entry use and omissions

Every current entry is a candidate until offline verification and role-specific admission. I accept owner-controlled early staging; do not conflate a downloaded file with authorized use. The audit below is of the registry/plan interface at this commit. Where actual bytes or licenses are not present, that remains an explicit pre-use acceptance requirement, not a verified fact.

### 6A. Models and comparison objects (inventory §2, §3, §3A)

| Entry | Step relationship | Verdict/change |
|---|---|---|
| Qwen/Qwen3-1.7B, intended 70d244... | B1, A1.1, B3, all parent-derived tasks | Accept intended revision requirement; exact effective identity only after D8 and parity. Add candidate graph certificates as 1C. |
| LiquidAI/LFM2-1.2B | A5.lfm2/B13 | Accept target; add exact family source/loader/data and score locks, no mandatory dependence on Qwen closed map. |
| LiquidAI/LFM3-1.7B | A5.lfm3/B13 | Same; include native gate, window and tokenizer/chat template checks. |
| prism-ml/Bonsai-1.7B-gguf | A1.2import.prism, S2/S4/S5, A3, T4, B4d/B11 | Accept, canonical artifact exact filename/hash. Released format exceptions measured, not assume strict. |
| prism-ml/Bonsai-1.7B-unpacked | S2/A3 | Change explicit separate package admission and exact decoded comparison before training; no automatic substitution for GGUF hash, no blocking parent-only work. |
| prism-ml/Bonsai-1.7B-mlx-1bit | A2.1/S2 | Accept as candidate packaging; separate 2s, bias, finite-precision checks and actual stored rate; no proof same bytes/weights. Add explicit per-package artifact input for S2. |
| prism-ml/Ternary-Bonsai-1.7B-gguf | C55 variance diagnostic | Change missing A1.3 ternary scoped score job; never required for strict floor or treated as binary result. |
| precision-numerics/Boole-1.7B | A1.2import.boole, S5/S4, A3.4, B4d/B11, baseline | Accept as separate packagings; select canonical comparator before scores, track packed dual-scale and GGUF separate, strict projected child new lineage. |
| precision-numerics/Boole-1.7B-GGUF | Packaging verification | Accept dedup only after hash equality; add exact scope to Boole import and preflight. |
| LiquidAI/LFM2-350M | A5 engineering check | Accept role, add missing authorized code-check node. No quality selection. |
| HuggingFaceTB/SmolLM2-135M | A4.3 | Change as 3F: distinguish base from original Instruct Q4_1 and non-128 widths. |
| alllwang/bonsai-repro-1.7B-ternary | S5 tier 2 | Accept with basis, source revision, zero state observed; separate adapter and BF16 fold error. |
| fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline + TinyLlama/TinyLlama_v1.1 | Optional S5 pair | Accept conditional identity and geometry; no matched quality inference from child's card. |
| HF1BitLLM/Llama3-8B-1.58-100B-tokens + NousResearch/Meta-Llama-3-8B-Instruct | Optional S5 family | Accept as incomplete candidate identity, not three independent experiments or verified ungated parent. |
| HF1BitLLM/Llama3-8B-1.58-Linear-10B-tokens | Optional S5 family | Same, verify actual version and ancestry. |
| HF1BitLLM/Llama3-8B-1.58-Sigmoid-k100-10B-tokens | Optional S5 family | Same. |

Missing: exact LFM3-1.7B-Base and LFM2.5-1.2B-Instruct original and 32-bit QAD twin named by I27/I39/I40 and rulings-2 §9; a named 4-bit exported reference for the faithfully matched grid, if needed; public low-bit LFM frontier comparators for T6. These are not approved data today. Add candidate registry entries with exact identifiers and links after discovery, version and source rights; if unavailable the dependent optional diagnostic stays open. Don't guess a QAD repository suffix. Earlier batch records refer to these controls but not enough here to certify actual bytes. Also add historical SmolLM2 Instruct `llm-smollm2` package (PLAN S59) as an explicitly separate proxy, if the pilot intends to reuse that evidence. Do not make any optional control block the main strict path.

### 6B. Dictionaries (inventory §4)

| Entry | Current use | Verdict/change |
|---|---|---|
| OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B | B4p all 28 MLP/attention layers, B5 overlay | Accept candidate widths and hooks; record pre/post ebc8c39, normalized input, actual per-site recipe/weights, no double gain. |
| mwhanna/qwen3-1.7b-transcoders-lowl0 | B4p/B5 | Accept only checkpoint-compatibility test, explicitly unknown source checkpoint. |
| adamkarvonen/qwen3-1.7b-saes | B4p supplemental probes | Accept three-depth residual dictionary; not the missing attention or MLP site replacement. |
| bluelightai/clt-qwen3-1.7b-base-20k | B4p supplemental candidate | Accept Base mismatch and 20,480/2048=10x correction; separate cross-layer error injection tests. |
| Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_50 | B4p residual candidate | Accept Base/residual scope; no evidence of full 56-site native replacement. |
| Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100 | B4p residual candidate | Same, distinct asset. |

For B4p's all-site measurement, enumerate 56 actual site cells. An unsupported cell remains unsupported or uses separately labeled D10 stand-in after its own training approval. A dictionary choice cannot be made from R. Add generated dictionary versions and training data dependencies to §9.

### 6C. All ten benchmarks (inventory §5)

All ten are required; the scorer and steward use the identical pinned reference universe in scoped roles. No missing benchmark is silently omitted from the macro. The following checks are specific to each entry.

| Dataset | Steps | Required binding/constraint |
|---|---|---|
| HuggingFaceH4/MATH-500 | RULER_ITEMS/S1/A1.3/B10/H separation | Pin exact test/problem/answer formatting, parser and overlap parent MATH sources; no benchmark train derivative without provenance. |
| gorilla-llm/Berkeley-Function-Calling-Leaderboard | same + BFCL scorer | Pin full v3 multi-turn and live/non-live schema, scorer version, complete state/test fields and aggregation, not only single turn. |
| edinburgh-dawg/mmlu-redux-2.0 | same | Pin actual corrected item count, scoring/options; separate cais/mmlu dev/val diagnostic provenance, screen all restatements. |
| openai/gsm8k | same | Freeze split, few-shot policy, answer extraction; no same problem in other sources. |
| evalplus/mbppplus | same | Pin task IDs, reference tests and sandbox; protect code/test fields in screen. |
| evalplus/humanevalplus | same | Same; no use public benchmark examples as development generators. |
| Idavidrein/gpqa Diamond | same, optional disjoint S4 diagnostics | Gate/terms handled only under owner's approved access conditions; no unauthorized route. If absent, ten-task claim blocked, not a nine-task trophy. |
| google/IFEval | same | Pin strict/loose and aggregation definition, instruction parser and item family. |
| TAUR-Lab/MuSR | same | Pin task splits, scoring and shared-context clusters, normalization. |
| allenai/IFBench_test | same | Verify actual 300 count and scorer version, never use inferred count as fixed bytes. |

No external file verification was performed in this round; eligibility and data-rights evidence must be in the admission records. A1.3's synthetic build can be independent of actual R until the steward emits safe schema and lock receipts, but the project must not promise a counted ten-task result without all ten valid inputs. If a newly introduced harness is not in inventory, it needs its own source/dependency entry first.

### 6D. Training, screen and diagnostic candidates (inventory §6)

| Entry | Disposition |
|---|---|
| Salesforce/xlam-function-calling-60k | Quarantine; BFCL-related ancestry is explicit, verify allowed acquisition and full lineage. No approval from size or negative controls alone. |
| MadeAgents/xlam-irrelevance-7.5k | Same inherited ancestry, separate source but same related family for splitting. |
| Team-ACE/ToolACE | Quarantine; unknown overlap does not mean zero overlap. |
| NousResearch/hermes-function-calling-v1 | Quarantine; distinguish upstream Glaive-derived clusters and license chain. |
| nvidia/When2Call | Quarantine; any generated descendants screened. |
| nvidia/OpenMathReasoning | Accept as quarantined prompt-source candidate, not generated answers. Need pinned AoPS/MATH origin/license, source problem family exclusions and screened unique lineage. If source ancestry unresolved, use declared generators. |
| nvidia/OpenCodeReasoning | Accept quarantined, require actual TACO/APPS split/source/index and license entries before reconstructing split_1. No current exact entries for those upstream datasets; until then exclude affected split. |
| nvidia/OpenScienceReasoning-2 | Accept not admitted; goal of GPQA improvement is risk evidence not measured leakage. Only optional future provenance audit can reconsider. |
| HuggingFaceFW/fineweb-edu | Quarantined, pin chosen dump/sample/document IDs, screen before chunking; generic raw text route needs an explicit ADMIT_T producer not only A1.5desc generated records. |
| cais/mmlu | D diagnostic only dev/validation; all-ten restatement screen, not automatically independent of Redux. |
| Idavidrein/gpqa non-Diamond | Separate diagnostic only, exact item-family overlap screening and rights; if unavailable only named alternative D diagnostic branch. |
| akariasai/PopQA | D recall/copy diagnostic; 400/16 historical plan figures are sampling design, not proof actual selected records. Freeze eligible facts and held-out splits. |
| YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking | Remains quarantined. Larger teacher completions conflict with A1.5 item 9 external-solutions ban even if overlap and truncation are resolved; authorize a separately named non-primary source ablation by explicit ruling or use independently screened prompt statements only where ancestor rights known. |

I still support the quarantine design and independently authored generators. No external set is necessary to make the strict project start. The four training sources are candidates and one is specifically not admitted, not approved training. For the original question "do the S5 pairs belong?" yes as separately scoped scientific diagnostics, especially the same-parent core and known-recipe ternary; 8B and TinyLlama comparisons cannot be substitutes for Qwen data, and must never block the core.

### 6E. Code and not-yet-chosen assets (inventory §7-9)

| Entry | Audit |
|---|---|
| ggml-org/llama.cpp | Named unmodified upstream for T1c correct. Add explicit B1/B3 loader, A2 preflights and family runtime use where applicable, exact commit/build and offline dependency locks. |
| PrismML-Eng/llama.cpp | Reference only. A2.3pre specifically needs runtime parity as declared; record it rather than silently treat fork as upstream. |
| ml-explore/mlx and mlx-lm | A1.3/A2.1 as registered, also A1.7 and A4.3/A3/A4 training where chosen. Bind backend implementations and dependencies; do not substitute runtime across comparators without declared parity. |
| huggingface/transformers | A1.1/B3/B13 correct; B1 loader/tokenizer code and scorer/diagnostic use also listed explicitly. |
| decoderesearch/circuit-tracer | B4/B5/B10 candidate; pin compatibility and no auto-download/remote code. |
| OpenMOSS/Llamascopium | B4/B5 candidate; pin exact hook variant and dependency versions. |
| PrecisionNumerics/boole-demo | Accept uncertain status as recorded, not evidence absent forever or confirmed availability. If cannot acquire, independent verified decoding adapter approved; no silent change to canonical comparator. |
| goodfire-ai/param-decomp | B5 candidate; scope exact native vs overlay decomposition and tests. |
| xuyuzhuang11/OneBit | A4.4 control candidate; read source, isolate incompatible assumptions at 1.125, don't implicitly load checkpoints or data. |
| Unselected label model | B6 candidate, exact local artifact and prompt/seed, labels hypotheses; native rule-based baseline and independent verification. |
| Native label baseline | B6 generated asset; needs exact code/panel manifest, no outside judge. |
| Unselected screen embedding model | S1 calibrate on protected planted controls/hard negatives, scope distinct from candidate selection; pin model and index. |
| S1 negative control | Independent source/authoring and all-ten hard negatives, no benchmark recirculation or prompt reuse. |
| Knowledge/instruction sources | A1.5 explicit source and provenance, screen and freeze. |
| No judge model | Accept. Deterministic scorer rules plus restricted human/steward review for ambiguous contamination/labels is not a hidden LLM judge. |
| V | A1.4 role-specific pilot, select and independent audit admission split; after pilot freeze sample size. |
| H | H steward; currently graph absent, remedy 3D. |
| D | B2 strata and separate roles, family-specific as necessary. List exact sources, permitted reuse and originating doc identities before model use; no "all fineweb" blanket. |
| T | A1.5 with raw and generated routes, teacher hash and every descendant provenance, internal train/validation roles. |
| Screen outputs | Restricted evidence, safe receipts only. |

Missing explicit code assets: the QDA loop/cut-off generator check named by A1.4 (the previous brief identifies https://github.com/humanfia/qda, but exact version and required file not verified here), and any public fingerprint implementation used as a reference in S2/S5 (S19/S73 and C76; record only exact verified code path), released QAOPD/SD-SA implementations if directly used in A3/A4, additional solver/fixture backend and actual harness packages imported by the implementation. PrismML's Bonsai-demo is already linked in §5 but needs a registry role for reference-only whitepaper/scoring evidence if code is used. Add upstream datasets named in §6B as explicit dependencies or exclude their descendants. External primary research citations are not automatically software admission. No dependency introduced by a Python/Rust/MLX package manager is exempt.

Replacement inventory opening:
> An entry names every external input actually consumed by a step, including its tools, package-lock identity, transitive dependencies and allowed read roles. A historical citation is not execution admission. Crosswalk entries to typed consumers, and require manifest validation before that instance. Missing optional comparison assets leave only their branch open. No unlisted dependency, remote code or model is loaded. Owner may stage early; bytes remain quarantined until verification and role admission.

### 6F. Governing PLAN and ranked-work contradictions

Additional read passages: PLAN sections 6A and 6B, rules 1-12; ranked-work sections 1-3. These are particularly serious because A4.5 explicitly rests on PLAN section 6B and A1.5 invokes rules 11-12.

| Older operative statement | Conflict | Exact replacement |
|---|---|---|
| PLAN §6A says enlarge question pool if suite cannot resolve margin; §6B.7 repeats enlargement beginning with code | Shared section 3 rule 8 prohibits changing ruler; H is separately labelled | "The ten-task R universe is fixed. Increase independent runs where justified by the frozen design; if item-level noise prevents the required precision, R verdict is inconclusive. Fresh H may support a separately labelled independent claim, never replace or enlarge R." |
| PLAN §6B.5 makes KL the deciding number, then replaces it after reading rank outcomes | D3 and A1.4 make paired reserve correctness the decider, KL gross screen; query budget and V_audit | "Use only admitted V_select paired correctness with frozen tie policy after gross-validity/KL screen calibrated on V_pilot. V_audit estimates regret independently once. Any selector change is a new version with fresh audit panel. R chooses nothing." |
| PLAN §6B.6 "at least three seeds", add more if wide | Current minimum five and fixed valid-run target/alpha. Post-hoc expansion to get pass is invalid | "Fix confirmation target from independent pilot, at least five independent runs, all attempts recorded; no outcome-driven sample extension except registered sequential rule with allocated alpha." |
| PLAN §6B.7 SE .50, 80% power, transfer margin from script, older T8 .21 | Current D3 90% power and fixed transfer 5, T4 fixed raw 1.4, direct T8 contrast | "Historical derivations remain as provenance. Current decision rules, effect sizes and alpha allocations are those of D3/D6/D14 and conversion §2; reproduce the actual clustered paired estimator using 90% power, no margin changes after outcome. C55 alone does not determine seed count." |
| PLAN §6B.8 one test per trophy | Multiple recipe versions/rungs, repeated looks, IUT and separate H | "Each confirmation hypothesis and its repeated-attempt error allocation is preregistered and adjudicated against actual cohort evidence. No post-hoc favorable test." |
| PLAN §6B.10 says 10-30B tokens out of reach, all candidates start from compensating conversion unless forbidden | Owner's no-budget exclusion, A4.4 crossed starts | "Budgets are measured and matching exposures recorded; none is a scientific exclusion merely for cost. Cross legal RTN/covariance, P1 and registered other starts with controls. Unsuccessful feasibility is recorded." |
| PLAN §6B.11 says every optimizer crosses four text types in first stages | Current A4.4 staged/quota design may not do full factorial in first stage | "Freeze stage-specific comparison design, matched data/exposure and permitted cuts in A4.4; later text/hidden-state interactions registered explicitly. All choice and checkpoint scoring use V or admitted T_inner according to their roles." |
| PLAN §6B.12 "never as top-k probabilities" | A1.4 permits top-128+tail reading-only KL screen; training caches are different | "Sampled target representation is the default training arm with full-target verification. Truncated/top-k variants are separate declared training arms; the top-128+tail KL diagnostic is a different distribution-coarsening lower bound and may not silently replace the full KL or target cache." |

Ranked-work §1 correctly names itself historical recovery ranking rather than stop rule, but retained prose repeatedly contradicts that qualification. Rank 2 says tied matrix never trained; use "sampled rows are compatible with plain rounding; training history unidentified." Rank 3 larger teacher is not an unlabelled primary same-size teacher, and rank 5 inference rotation is separate track. Its post-table Boole paragraph proposes moving the recovery line to Boole if admitted with two scales, violating D15 never-moved lineage anchors and strict format. Replace with: "Original Boole and its admitted tied strict projection are separate lineages, with their own fixed anchors; neither moves the Prism recovery line. Multiple scale sets remain outside strict format." The next table calls baseline gate for every run and says failure types choose training; section 3 repeats ruler-first. Replace with the trials section 3 replacement in this review. The odds remain historical judgment, never an arm-removal criterion. Also reconcile I14's 50% vs ranked-work's 52% with dated separate judgment records rather than silently make one a measured fact.

The old ruler-spec §9 says a step needs movement on benchmarks that supplied no text; D3/D6 define the actual rung and guardrail predicate. Preserve generalization/no-source-family results as independent reported sensitivity and H claims, not a new undisclosed trophy gate. Ruler-spec's final paragraph explicitly calls sections 1-10 pre-ruling drafts to be rewritten before scoring; annotate the authoritative current policy immediately rather than let old numbers govern scorer design. Its statement that differences in absolute score "largely cancel" in retention is a hypothesis, not a mathematical identity across different harnesses; replace with "measure on identical settings; cancellation is not assumed." Its assumed MMLU/IFBench counts must be replaced by actual protected RULER_ITEMS counts before scoring.

## 7. Specific pre-execution questions and acceptance checks

These are gaps in the current plan, not requests for the owner to run a model or supply credentials. Several are intended to be resolved by the two reviewers in the plan.

| First work | Question still left by the plan | Required answer in the plan |
|---|---|---|
| B1 static | Are actual staged revision/file hashes identical to intended? What precisely if different head? | Verify bytes as stated; any difference quarantined pending joint disposition, not runtime tie inferred from config. Candidate graph/parity order as 1C. B1 may record an unresolved mismatch without authorizing A1.1. |
| A1.2build | Does "generic strict" include special LFM logical layout, sign zero and finite FP16 policy, malformed aliases? | Explicit common codec contract, with logical gather/scatter independent of vendor files; test actual tensor layout only after X0. T1a/b/c separately. |
| A1.3build | Can a scorer fixture inspect real test content despite R isolation? Who controls actual item manifest? | Synthetic fixtures only in development; restricted steward RULER_ITEMS and evaluator integration behind separate permissions, exact scoring-profile identity. No real scoring approval from build. |
| Any of these | What is a static build vs authorized model action? | Static file read, parsing, synthetic arithmetic and specification drafts use no model; later actual forward, embeddings/labelling or training are distinct scoped jobs. No model runs in this review. |

Before declaring a simultaneous zero-defect round, the next review must check each amended clause against the new graph and its independent counterexamples, each registry role against its consumers, all remaining historical numeric claims against their recorded evidence, and the current register against the plan. A test suite can support convergence but cannot define it merely by its own assertions. The current commit has not met that condition.

## 8. Reproduction and conclusion

From this report's directory:

```sh
python audit.py /path/to/1-bit-summit-51673e6
```

See `checks.txt` for the captured original graph match, actual missing/extra ancestry, synthetic readiness counterexamples, four mutated graph runs, and arithmetic. The script consumes the supplied plan files and standard-library arithmetic only. The mutations are made in temporary folders and do not alter the source ZIP. For any future candidate commit, update the assertions to match the jointly approved replacement texts; test both valid and invalid alternatives, not only the happy path.

**Final ruling: not converged.** The previous checker caught real errors, but its new intersection logic and task classification are not complete enough to detect the remaining prohibited routes. Both tracks still have clean independent scientific paths, and none of the above challenges is an argument against the owner's hard trophies or unlimited research mandate. No success odds were revised from these planning corrections: no new empirical model evidence was produced. The unresolved external and historical source coverage and unfinished exact idea-prose reread are disclosed at the beginning. I am not issuing a full-source audit certificate or a recommendation to begin specifications. The next candidate commit must receive the same adversarial scrutiny from both reviewers.
