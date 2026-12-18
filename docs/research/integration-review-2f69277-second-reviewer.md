# 2f6927709971c77e064951007d12e55138582166

# 1 Bit Summit: independent closure review, consensus 11

Reviewed 17 December 2026. Archive: `1-bit-summit-2f69277.zip`, SHA-256 `398cfcdb49dfdb168ee1eec654b3b96b6fcc3919086f84713b1a51d5d0b97508`. The archive comment identifies the full commit above. I used that archive, not the moving main branch. This identifies the supplied snapshot; it is not a separate cryptographic verification against GitHub.

## 1. Ruling and closure ledger

**Defects found. Planning stays open.** The scientific goals, trophies and rules need not be reopened. The new fixed catalogue is a considerable improvement, but six fresh broken graphs pass the entire 235-check suite without changing the independent catalogue. The repairs needed are local; the checker does not need another architectural redesign.

| Required ledger field | Result |
|---|---|
| Previous defects resolved | 12 of the 20 entries marked FIXED on this commit confirmed independently. The other 20 previously CONFIRMED entries were not reopened wholesale. |
| Previous defects remaining | 8 of the 20: P1-04, P1-06, P1-08, P2-03, INV, S-03, N10-01, N10-03. |
| Regressions introduced | 0 additional independently established against the previous commit. Several rejected repairs introduce new failure modes, but they are counted once under their original IDs; two other findings are conservatively marked newly discovered, not dated to their introduction. |
| Newly discovered defects | 2: N11-01 (route-specific independence), N11-02 (opaque manifest disclosure mismatch). |
| Total outstanding | 10 = 8 + 2. This is down from 20 awaiting confirmation at entry, not a zero-defect result. |
| Full-read compliance | **NO.** Consensus 11, the closure ledger, S4 and the four adapted scripts were read in full. Full executable catalogue and crosswalk structure was audited; substantive line-by-line review of every entry and every unchanged and changed file was not completed. Other reading coverage below. Closure is prohibited on this ground too. |

The reduction from 20 to 10 is real on this definition of counting. It is not a claim that half of all possible bugs have been eliminated. Multiple counterexamples to one obligation are not new ledger IDs. I have not silently changed the closure criterion or stopped recording small defects. These are recommended ledger decisions, not edits to the supplied repository.

### 1A. What was run

Only local Python checks, text, declared graphs, arithmetic and synthetic reachability fixtures. No language model was downloaded, loaded, trained, scored or evaluated. No credentials or network services were used.

- `python3 docs/plans/workflow.py`: 609 nodes, 1,995 dependencies, 235/235 checks pass. Exit 0. Output matches `docs/plans/workflow_check.txt` byte for byte (cmp exit 0). See `baseline.txt`, `baseline_status.txt`.
- The archived `old_audit_port_v6.py` rejects the earlier M01–M22 as submitted and with the generated snapshot regenerated. M23 is a contract-only change, rejected as submitted, erased by regeneration.
- `fsm_v6.py` ran the seven old entire-suite mutant copies, and `ffs_v6.py` the four newer copies X01, X03 (renamed ports), X05 and X14; all fail the suite. M14 reaches 82/235. Logs in `replay/`. A failure due to missing auxiliary files is not counted as detection; these replay scripts copy catalogue and crosswalk with the checker.
- `first_reviewer_fresh_attacks.py`: all 28 fresh cases supplied by the first reviewer reject. The earlier arithmetic script was rerun; `arithmetic.txt` records it. Arithmetic is not a model result.
- New local audit: `fresh_attacks.py`, `fresh_full_suite.py`, `variant_wait.py`, `variant_wait_full.py`, and `catalogue_audit.py`. All run against the supplied API, with logs beside them.

The graph simulator is reachability, not actual jobs or scientific adjudication. PASS below means a simulated reachable template unless explicitly referring to the checker. None of the attacks establishes an actual leak or false benchmark award in a production implementation that does not yet exist.

### 1B. The six whole-suite false accepts

The independent catalogue is untouched and the shipped tests are unchanged. Only the broken graph and generated snapshot are edited. Original catalogue and crosswalk copied to each isolated temporary tree.

| Mutation | Deliberate damage | Result |
|---|---|---|
| Y01 | A4.5train lineage formula becomes none | 235/235, exit 0 |
| Y02 | A5.lfm2.conv family lfm2 becomes shared | 235/235, exit 0 |
| Y06 | INIT.conf loses its direct D6 requirement | 235/235, exit 0 |
| Y08 | INIT.early loses its direct L_rec requirement | 235/235, exit 0 |
| Y16 | B1 emits UNREGISTERED_ARTIFACT | 235/235, exit 0 |
| Y19 | ONGEN.conf waits for B8.all | 235/235, exit 0 |

See the corresponding full logs. Y04 (the raw component changed from conditional to mandatory) passes the static check, then the suite crashes when a variant is no longer recognized. It is not a seventh full-suite pass, nor a satisfactory named static rejection.

## 2. Disposition of every FIXED ledger entry

Source paths below are relative to the exact archive. Short references: W = `docs/plans/workflow.py`; C = `docs/plans/catalogue.py`; XW = `docs/plans/crosswalk.md`; A = `docs/plans/conversion-track.md`; B = `docs/plans/map-track.md`; S = `docs/plans/shared-rules.md`; I = `docs/plans/inventory.md`; Dmg = `docs/specs/s4-damage-map.md`. Line numbers refer to the reviewed commit, not proposed revisions. The baseline log contains the named tests. Each rejection below has a concrete replacement in section 3, with no double counting of its constituent failures.

| ID (ledger line) | Decision | Evidence and test |
|---|---|---|
| P0-05 (17) | CONFIRM | C1091 onward fixes each release port, sources and recipients; W865–876 fixes the receipt fields and field schemas; W1886 onward checks both directions plus envelope/field checks. X01, X13, G05, G05b, F19 reject. All 83 releases compare exactly in the structural catalogue audit. This confirms the prior release expansion defect, not correctness of every field's semantics (N11-02). |
| P1-04 (22) | REJECT | W294–297,389–391; C41–42,67; A360–371,448; Dmg77–82,94,114. X05, X06, F40 and the P6 split regression tests pass; the new independent catalogue itself omits intervention operations of the unchanged work. See 3A. |
| P1-05 (23) | CONFIRM | W980,1027,1689 onward and 1795 onward; B441–443: the child floor and parent comparison floor are distinct and bound to their own subjects. X07 rejects. The omitted interventions at A2.3/A4.1Lf are fixed under P1-04, not counted again here. |
| P1-06 (24) | REJECT | W1649–1652,1653–1665 and 1863–1885, C6–13,81,92,500–501. Y01–03, Y16, Y18: lineage/family/output declarations can drift without catalogue rejection; three pass the whole suite. See 3B. |
| P1-08 (26) | REJECT | W93–120,309–320,447–476,1933–1942,1987–1991; A388,426–428,536,576,626,636; S65. X03, X04, X10 and existing positive scenarios pass but Y04–08, S01–03 and S10 expose actual omissions. See 3C. |
| P2-03 (33) | REJECT | Dmg139–155 corrects the primary table well. A359,365–369 still overstate what the uncontrolled readings justify, and Dmg9,17–22,24–40,3H and 188 leave concrete inconsistencies. Compared the two instructions in context; see 3D. |
| INV (36) | REJECT | I section 1A, XW9–163 and 165 onward; W2533–2544 only compares names, producers and readers. C01–04 demonstrate that class, requiredness and section 2 may be wrong or missing. XW188,192,223,360 lack initializer/base requirements. See 3E. |
| S-03 (39) | REJECT | W1430–1475,1480–1509,1909–1926. X14–17 and F32–37 reject their named malformed records, but Y09–15 and Y17 show additional malformed or ignored schema. See 3F. |
| S-04 (40) | CONFIRM | W1828–1831,1869–1885, CAT INTERFACES. X02, F30, F31 reject aliases and reader drift, and crosswalk structural check found no extra/missing interface reader. Type/scope and requiredness beyond reader identity remain separate defects. |
| N10-01 (42) | REJECT | S132,134 now give one registry authority (correct) and distinguish H_R from H_ONLY (correct). W600–621 gives both templates the same untyped registration and lacks the named no-R evidence/dependency; S08 cannot distinguish the branches. See 3G. |
| N10-02 (43) | CONFIRM | W reason/status policy and W1945–1946; X11 rejects a narrowed valid-record policy. N10-02 scenario observes T2 from valid FAIL covariance floor, not from TECH. |
| N10-03 (44) | REJECT | W28–35,1960–2046; S68,97–98. S04/S05 close with zero attempted scores and a pending prerequisite. S07 silently accepts conflicting events. Eleven existing fixture rejections and the new terminal-first scenarios are real improvements but incomplete. See 3H. |
| N10-04 (45) | CONFIRM | S99: different low trace without an authorized release must FAIL; an exposure record does not turn it into a pass. Text check. No claim actual isolation is implemented. |
| N10-05 (46) | CONFIRM | B345–348 distinguishes B7native's symbolic graph from B7cov's empirical coverage, as do W648–650. Text and dependency review. |
| N10-06 (47) | CONFIRM | B467 and S327 explicitly separate target measurement access that could shape the map from earlier isolated scoring. Text check; does not certify real isolation. |
| N10-07 (48) | CONFIRM | B325–332, B family and child routes, I labelling-tool entries. N10-07, F38/F39: absent LABEL_TOOL still permits all native routes. No finding that the optional model has to be used. |
| N10-08 (49) | CONFIRM | A232–234 and S122: steward owns protected item manifest, evaluator and path auditor get their scoped inputs, development gets no protected rows. Original reader/access contradiction fixed. N11-02 isolates remaining field-schema mismatch. |
| S-06 (50) | CONFIRM | Relative markdown links in S1, S2, S3 and S4: `catalogue_audit.py` resolves backticked .md relative paths and found no missing targets. This is a path-resolution check, not validation of every cited source claim. |
| S-07 (51) | CONFIRM | W2041–2045 and the N10-03 LFM3-waiting scenario specifically stop an exhaustion event from closing while the prior receipt remains pending. Explicit independent terminal-first events are a different transition. Other pending prerequisites remain N10-03. |
| S-08 (52) | CONFIRM | W151–152,1722–1726, X06 and F40, exact RA direct prerequisites. D1/D2 and GATE_READY cannot be supplied merely by a different path. |

## 3. Defects and exact replacements

The replacements below specify changes, not a claim that an untested patch already works. No catalogue regeneration from a broken graph. Change the independent expected record by reviewing its source obligation first, then adjust the graph and rendered crosswalk. Every old and new negative case remains a regression. Severity P0 = can invalidate claim integrity or legal execution; P1 = wrong declared work, dependency or fail-closed behavior; P2 = text or operational clarity defect. Every severity remains blocking under the owner's rule.

### 3A. P1-04, missing operation in the independent catalogue (P1)

A2.3's work incorporates every S4 arm. Exchanges of states, tied matrices, attention/MLP swaps and block substitutions are interventions, not plain fwd/KL (Dmg77–82,94,114). A4.1Lf's instant swaps explicitly include restoring layer groups and replacing teacher/student states (A448). Yet W294–297 and W389–391 omit interv, and C41–42,67 pin that same omission. The catalogue can faithfully preserve it forever. The oracle itself correctly says interv requires the actual floor (W980). The already-present B3 dependency of A2.3 is not a floor declaration (C rows say None). In A4.1Lf B3 is otherwise reached via the registered floor or pilot. The shared rule to refuse actual operations outside the signature (S98) would abort the prescribed experiment if obeyed.

**Replace their signature requirements:** 
- A2.3 and A2.3.boole: add `interv` to `ops` and pin `floor="B3"`.
- A4.1Lf: add `interv` and pin `floor="B3"`, with its required ancestor explicit. These are forward-only interventions, not training; the full-precision restorations are diagnostics only.
- If the verified comparator does not support an exchange, retain a signed skipped-stratum diagnostic record. Do not delete the operation from the possible signature or call the refused arm a valid execution.
- Correct C and XW corresponding rows after reviewing these obligations. If decomposed into separate subjobs, each intervention subjob inherits exact artifact, matched controls and floor before execution.

Acceptance: for each of the three tasks, remove interv or replace its floor with None in an isolated graph and regenerated snapshot. The unchanged independent catalogue must reject each. A synthetic positive registered swap under the correct authorization passes the production gate; wrong-model floor and oracle artifact offered as strict fail. Review actual operation inventory for the other prescribed interventions before closing P1-04.

### 3B. P1-06, family, lineage and output scope missing from independent signatures (P0)

W1863–1865 compares kind, role, operations, campaigns and floor only. Family, lineage and output kind list are absent. W1651 and 1664 deliberately allow neutral scope. Therefore a mandatory scoped operation can be made neutral instead of illegally crossing scope. Y01 converts formula lineage into none, Y02 converts LFM2 into shared; both pass 235/235. Y03 neutralizes a recovery selection input and Y18 neutralizes a released Boole input; static acceptance. Y16 adds an output not declared by any typed port, also 235/235. W1653 only iterates known input kinds, so unknown output kinds escape. This is not an actual proof a production file crosses a boundary, but the independent declaration intended to stop that error does not.

**Replace catalogue signature definition in C6–13 and S item 9:**

> Each node's approved signature fixes its kind, role, family, lineage, complete possible-operation set (with variant restrictions where applicable), direct authorization templates, required floor, and exact output artifact classes. Neutral family and lineage values are legal only where the independently reviewed signature explicitly declares common scope; neutral is never an escape from an identity check. The catalogue also fixes required versus objective-conditional dependency kinds at typed ports. Every declared output kind has an approved producer and an independently registered artifact class and scope, whether or not it has a consumer yet. The artifact join in the production gate binds the exact instance identities; a neutral declaration cannot widen a restricted artifact.

Implement tuple comparison with fam, lin, and sorted out appended symmetrically. All emitted output kinds belong to a closed approved producer/class mapping (including terminal artifact outputs not consumed by graph inputs). Do not require every archival output to have a graph reader. XW reader lists remain exact. The graph still generates its snapshot; expected signatures do not follow it.

Acceptance: Y01/02/03/16/18 reject with distinct catalogue/schema messages after snapshot regeneration; approved shared instances still pass. Production gate uses same-family wrong artifact and same lineage/wrong version negative cases already required, plus neutralized transfer and recovery identity.

### 3C. P1-08, initializer and objective variants (P0)

This repair got important things right: separate raw and teacher ports; separate transfer and replication contexts; explicit on-policy generation path. Five independent counterexamples remain:

1. **Every training update needs version zero, not only on-policy.** S65 requires it. In W110–119 train_port returns before declaring any initializer for static contexts; for mixed contexts its certificate is reached only through the on-policy component. S01 forces INIT.conf to FAIL; raw or teacher-only A4.5train still PASS. The same occurs for recovery confirmation, LFM transfer, fresh replication. Y06 and Y08 remove key initializer dependencies and pass all 235. Y07 removes the race design from INIT.race and passes static checks. The common race version zero (W461–462) names START_CAND and RACE_DESIGN but not the exact selected start stage for A4.6, E_init's treatment-specific start or the later recipe lineage. The relevant training consumer already has some prerequisites, but the certificate producer itself must prove which start it certifies.
2. **Pure early on-policy is still tied to static targets.** W309–318 puts A1.5 (static verification, S126) into L_rec. S02 forces A1.5desc FAIL; L_rec, INIT.early, ONGEN.early and A3.3early all absent. That prevents exactly the pure on-policy objective S65 permits without static warm-up. A388 and A428 need consistent wording. The effective teacher is still essential for the on-policy teacher-evaluated objective; static target cache is not.
3. **Variants are free subsets instead of registered recipe classes.** W1987–1991 accepts any nonempty subset of cond component names, including repeated raw entries (S10). W1939–1942 bypasses the unselected components. Changing the selected criterion across A4.5train, LFM2, LFM3 and T4 fresh replication produces PASS for every template and F2/T5a/T5b in S03. This is not actual scoring or proof a real recipe would transfer; it establishes that the abstract scenario does not check the central sameness rule it claims to exercise. Y04 and Y05 demonstrate edge-kind drift as well: static checks accept turning a conditional input mandatory, and vice versa.
4. **Teacher operations are not variant-restricted.** S65 expressly says a teacher query is allowed only where the frozen objective requires it. W473–474 includes teacherQ for a raw-only eligible A4.5train, and W training signatures do likewise in transfer and the general race. Declaring a template union is fine as a union, but the approved *instance* must not inherit the entire union. Conversely, the selector's teacher comparisons are legitimate distinct operations on V; do not remove them.
5. **Consensus-11 line 42 is wrong on its own condition.** It says verified answers need a fourth component if a registered objective needs them without teacher targets. A536 already registers verified cross-entropy alone, from independent exact mathematics, executable tests and schema checks, separately from KL or the teacher's own answers. A287 specifies own generators; I35 separately names independent verified answer targets. The shared teacher cache admission cannot be made a necessary prerequisite for this objective. It is not enough to call a gold answer a teacher target when doing so retains a teacher-dependent producer and cache prerequisite.

**Replacement for S65, component and initializer part, and linked A3–A6 dependencies:**

> The registered objective specification declares an exact component set from admitted raw text, admitted independent verified answers, admitted teacher targets/caches and admitted current-student on-policy batches, and an exact permitted operation subset. A plain raw arm and verified-answer-only arm need no teacher target cache or teacher query; a teacher-dependent arm requires the applicable target or current-prefix scoring. Independently verified answers have an independent checked producer, including oracle proof, screened prompts and descendants, and their own admission or a separately typed subtype that does not require teacher generation. A frozen verified-only objective may run while teacher target generation is unavailable. The teacher identity remains pinned wherever the conversion and comparison contract requires it.
>
> Every training instance, static and on-policy alike, requires a verified version-zero initializer certificate directly, binding the registered context, artifact hash, parent, lineage, arm, seed, start procedure and relevant stage/recipe lock. Static updates need no rollout. For the race, the certificate comes from the exact registered start for the arm: legal start, V-selected start, or registered E_init treatment and matched control; a later stage starts from its exact named prior checkpoint rather than silently reusing an earlier start. Confirmation and replicas start under their respective frozen recipe or replay contract. Transfer starts under the family adapter and F2-frozen recipe, with only permitted shape-dependent computations. Version n of an on-policy stream binds the exact context's current student hash and admitted prompt; its scored and screened batch is consumed only by that context's next update producing version n+1. A static initializer has no required on-policy dependency. No variant may omit a mandatory component, change a frozen objective, introduce duplicate components, or invoke an unregistered operation.
>
> L_rec is a pre-data recovery lock on the admitted start, effective parent/teacher as applicable, codec, campaign and frozen data contract. It does not require a static-target generation/verification job to finish merely to launch the pure on-policy branch. Every actual data batch, including the first rollout's prompts and scoring on the current student prefix, has its own admission and identity gate. Static-data branches still require exactly their own admitted components and verification.

Represent the initializer as a mandatory typed input for all training updates. Pin the expected certificate prerequisites and the component edge kinds in the independent catalogue, not merely the input's name and reader set. The initializer need not be a fresh service or 15 unrelated mechanisms: a common schema, context-specific instances and independently reviewed start source/requirements suffice. Preserve P6's separate training template. Maintain a finite objective-variant registry (stage and context restrictions, exact component set and operation subset, version and lineage) and freeze these at recipe registration; use actual stage source/certificates in the gate. In simulation exercise lawful combinations, rather than free unrelated overrides. No expansion into a real training engine is requested.

Acceptance: 
- S01 all five static/mixed examples blocked with INIT failed; on-policy still blocked at version zero. Y06–08 must reject. Add wrong START_CAND vs START_SEL vs E_init and later-stage certificate cases. 
- S02 can reach pure early on-policy when static target generation is absent, with the teacher identity and current-prefix scoring authorized. Verified-only case when teacher cache generation fails. Raw case when all teacher targets absent; teacher-dependent case when only raw present refuses (S12 already partly exercises this).
- S03 cannot change a selected/frozen objective in confirmation, either transfer, or replay. A fresh confirmation of a new objective is a new recipe and claim, not a substitute. S10 invalid duplicate/unsupported objective rejected; Y04/Y05 edge-kind changes rejected by name.
- Production gate negative fixtures: initializer missing for non-on-policy too; version zero from wrong start, later version from wrong checkpoint; raw-only attempted teacher query; independently verified-only admitted with no teacher cache; teacher and verified oracle provenance distinct; mismatched confirmation/transfer/replay objective. Distinguish abstract fixture statuses from actual evidence.

### 3D. P2-03, S4 not wholly aligned (P2)

Dmg139–155 is a good correction: measured differences prioritize controlled scale/sign trials and do not identify lost knowledge. But A359 says where the release loses what the parent knows; A365 and A366 imply respectively scale restores knowledge and knowledge waits for sign training, and A369 says damage is placed. Those are stronger than Dmg9 and table 6. Dmg188 says nothing is known at one bit; the cited 4-bit sources do not establish such a universal absence. 
There are execution ambiguities too: Dmg9 requires an RTN control but 2A's model list omits it and 3's measurements do not consistently say where it is run. A370 already names it on B4d/B4d.boole, while A2.3 does not directly consume it. Dmg19 assigns Boole only sections 3F/G while A361/A370 prescribe per-release paired S4 work, W294–297 gives the same full task template to both. Dmg40 says no text is generated, yet 3F/G explicitly perform generation. 3H uses tool-name/argument/call contrasts without enumerating a specific admitted tool prompt source and scope in 2B.

**Replace A359,365,366,369:**
> Goal: measure paired output, activation and controlled-restoration differences between each released artifact and its effective parent, without assigning a unique origin of damage.
>
> Mostly narrow misses: prioritize a controlled scale-repair experiment; the observed ranking does not identify the necessary repair.
>
> Early persistent activation or decision disagreement: prioritize matched early-state and sign/scale restoration controls; neither necessity of sign training nor localization is inferred.
>
> Controlled block substitutions that change call decisions: among other legal controls, register a scale-repair arm on those blocks; the result measures the intervention on its co-adapted context.

**Replace Dmg2A/2B/2C and gaps:** 
> For each admitted released comparator register the exact parent and common strict RTN control. The shared paired diagnostic panel and RTN forward comparison cover all supported common observational probes, and the first map view uses that identical fixed control. Record exactly which interventions that comparator's coordinate, runtime and tokenizer contract permits; unsupported strata get explicit skipped records, not substituted observations. Boole receives the same registered common panel and its own 3F/G descriptive comparisons; where an intervention is only defined for PrismML, state that scope and report the gap. A comparator's missing data or control never masquerades as its completed S4. Bind the exact RTN input to the subjob(s) that compare it, without requiring the covariance floor score or any ruler read.
>
> Section 2C forced-letter scoring, including the four cyclic presentations, generates no text. The response/format/recall/tool probes separately declare their generation, termination and parser rules.
>
> Add a registered independently generated non-R tool/schema and argument panel for 3H, with exact source/generator, seeds and coverage fixed before reading outputs, admitted as D with the same ancestry and exclusion rules. No BFCL test prompt or descendant may be used. Define eligible canonical call/abstain and argument alternatives before score.
>
> No additivity of these substitution effects is established for these particular one-bit files on this panel. Do not sum the layer curve or matrix-class recoveries.

Acceptance: matched per-release and RTN manifest fixtures; unsupported comparator/stratum report; generated vs forced-letter parser fixture; all 3H sets present and admitted. No new source claim. Source check was text in the repository, not an independent reread of the two outside 4-bit papers.

### 3E. INV, crosswalk declaration checks are not both-way for the claimed schema (P1)

Consensus-11 line 34 says the crosswalk checks class, subtype, producers, readers, ops, roles, scope and requiredness plus per-task assets. W2533–2544 compares only the producer and reader names in section 1; it drops the parenthesized operations, discards four significant columns, silently overwrites duplicate rows and never reads section 2. The independent catalogue tuples likewise do not record independent asset class and requirement semantics.

My structural audit enumerated 609 signatures, 153 interfaces, 83 releases, 153 crosswalk port rows and 211 model-task rows. No duplicate Python dictionary literal keys. On the unmodified commit these counts and shared fields agree. This is genuine improvement. C01 changes TDATA.conf.raw to the wrong asset class, role and scope; C02 changes requiredness and operation text; C03 deletes section 2 in an in-memory copy; C04 inserts a duplicate conflicting row. The exact parsing/comparison predicate from W2533–2544 still finds equality in all four. These are parser-level tests, not additional whole-suite mutant runs.

There are real document holes, not just hypothetical changes: XW188,192,223 give no initializer/base for A3.1, A3.4 and A4.startP6, and XW360 gives none for ONGEN.conf despite its current-checkpoint requirement. I28–40 already names model, configuration, runtime, protected corpus, generator/oracle, verified answers, data roles, etc. The asset-class schema should extend those obligations rather than replace them by a second prose list.

**Replace the crosswalk acceptance text in S and inventory 1A:**

> The catalogue is an independent approved requirements record, not only a record of the current interface's endpoints. Each typed interface fixes a closed class/subtype, scope, producer set, direct reader set and their operation/role and requiredness contract. Each model-executing task has a reviewed outside-port asset requirement record with its exact input artifact type (if it has one), initialization/start or current-checkpoint type, runtime/configuration/tokenizer and device class, role and campaign, floor, training state where applicable, reference data purpose and evidence retention class. “None” is allowed only when independently justified for that field. Unacquired concrete assets are unpinned/pending, not invented; task use requires the verified instance before execution. Generated Markdown is a full projection of these requirements, not the authority for them. Validate every row and column against the approved record, both ways, including duplicate keys, missing and extra rows, closed class/subtype and requiredness enum, and both tables. Inspect every new class amendment against the plan.

Use structured records for the projection; compare canonical rendered rows or parse a strictly defined table format. Do not compare Markdown prose by fuzzy matching. Unknown columns/duplicate rows are named errors. C01–04 must reject individually. Scope and output registry from 3B are the shared repair; do not fork a second competing scope registry. Fix the four listed initializer/base rows and review the other tasks against actual work, especially scorer artifact type and training context. The gate checks actual asset identity, not the checker. No need to list every script's temporary filename before implementation.

### 3F. S-03, schema not closed (P1)

W1437–1449 never types graph what (Y09 None and Y17 number accepted); unhashable kind or need triggers TypeError (Y10,11). W1459 calls .items() on None (Y12); W1469 converts items to tuples before validating (Y13 scalar row). W1912 and 1480 use ct or CT, so explicit empty contract is silently replaced by default (Y14). W1485 skips all __-prefixed keys (Y15). W1493–1505 also accesses declaration fields before all row types are validated. The wrapper catches exceptions, but its own stated standard is a named schema rejection, not an EXCEPTION string (W1909–1926). These cases violate the purported closed schema. No claim that the TypeErrors authorize a job.

**Replace validation sequence:**
> Only absence (None) of the optional API argument selects the loaded default. An explicitly supplied empty or malformed mapping is validated and refused. Load only the seven explicitly named snapshot tables from the Python module, separating exact interpreter metadata at load time; do not silently ignore arbitrary underscore-prefixed caller keys. First validate the top-level mapping type, exact keys and key types. Then each table's value type, row key shapes, record mapping type and exact field domain. Then field scalar and sequence element types (including graph description, kind, edge enum, output classes, all declaration fields), before set construction, hashing, sorting, membership, tuple conversion, field access, walks or conformance. Then check duplicates, enums, domains and exact row sets. On an error return a named schema failure with table, row and field; do not enter the graph walker. Treat a malformed fixture similarly. An exception is still a checker failure, not passed as a successful negative test.

Implementation: `if ct is None: ct = CT` at each API taking optional contract. Separate known loader metadata from user-supplied mapping at the loader, only explicitly recognized metadata on the internal path. Validate `isinstance(d["need"], str)` before membership, `isinstance(row, list)` and each two-string pair before converting or set building. Require `what` string for graph records. Use string-key validation before sorting malformed keys. Do not call conformance on any schema failure. Add tests Y09–15, Y17 and nested malformed dict keys/items in both modes, exact named reason. Keep valid historical tests.

### 3G. N10-01, registered H branch has no enforced branch identity in declaration (P0)

I accept the explicit H_R/H_ONLY rule and sole adjudicator claim registry in S132,134. The remaining issue is W600–621: both restricted claims consume the same untyped H_CLAIM template, no explicit no-R evidence is a prerequisite for HONLY_CLAIM, and the helper at W76–77 declares it a trophy despite the text “no trophy”. In S08 the default fixture reaches both claims. Multiple independently registered H claims would be legal; their *templates* being reachable is not a false award. The failing case is that the fixture for **one claim registration** cannot encode which kind it is, and the catalogue cannot distinguish a legally preregistered H-only endpoint from reusing a failed R-required claim. The text already prohibits the latter, so fix the declaration and the production contract, not the science.

**Replacement:**
> A claim registration has one immutable kind and ID. H_R requires a registration of kind H_R and its exact nonempty registered R evidence. H_ONLY requires a registration of kind H_ONLY and its explicit pre-data no-R certificate; its output is an endpoint evidence predicate, not a trophy. H_R cannot fall back to H_ONLY on missing, failed or technically invalid R. Different H-only and H_R registrations may independently exist for one family; the simulator must test the two cases per registration, not infer their mutual exclusion across all claims.

Use registered branch types or typed registration ports; no requirement to create a model for every individual H claim in the graph. If branch identity is enforced at the instance gate, explicitly mark both graph endpoints as possible templates, require the specific branch in the independent catalogue and named tests before GATE_READY, and stop describing default template reachability as lawful claim adjudication. H-only branch remains legal with no R evidence; it cannot satisfy T8, formula rungs or transfer. Change W620 from claim/trophy to a scoped endpoint predicate.

Acceptance: synthetic registration H_R with no/invalid R cannot emit either claim; correct H_R emits its own; preregistered H_ONLY with explicit no-R emits only endpoint evidence; correct second independent claim may pass independently; altered kind, no-R retroactively issued, wrong cohort/R joins and attempts to claim retention on H alone rejected.

### 3H. N10-03, exhausted attempts are not established by quiescence (P0)

W docstring 28–35 is right. W2035–2045 checks only request registered, no VALID score and no direct pending receipt. It does not check an actual attempted score, retry/exhaustion or a pending approval/training prerequisite. S04 (RA_eval blocked), S05 (A4.5train blocked) both produce OPERATIONAL and a receipt even though no scorer attempt happened. A4.7 then becomes reachable in S04. This is not merely the earlier LFM3 receipt defect; S-07 fixes that one prerequisite. A fixture forcing an operational outcome cannot by itself establish exhaustion. 
W1976–1999 doesn't detect incompatible terminal events (S07 forces DISP.a45 BLOCKED and terminal_first, both accepted: result is absent). S09 accepts NOT_APPLICABLE for D1, outside its lawful conditional meaning, though it blocks rather than bypasses. S06 independently terminal-first stops an LFM3 request waiting for LFM2. That may be legal if an independently authorized owner stop actually occurred. I do not classify this as an erroneous early exhaustion. It needs an event reason distinct from waiting.
S97 also says a “terminal control that arrives first” is itself a refused negative fixture. This contradicts the legal event in S68 and W1971–1972. I contributed to that ambiguous shorthand in an earlier review; correct it rather than treating it as solely the first reviewer's mistake.

**Replace S68 request fixture rule and S97 final phrase:**
> A terminal-first authorized stop, cancellation or registered operational disposition before any score is a distinct event with an approved reason and authority. It closes that exact live request, makes later score or retry attempts invalid, and does not constitute a scientific result. A terminal-after-attempts event is legal only with a synthetic certificate recording attempted statuses, spent/remaining registered retry permits, and the verified exhaustion decision. Pending prerequisites, pending approval, a score not yet scheduled, temporarily blocked training, and temporary quiescence do not count as exhausted attempts. A pending preceding receipt is never a reason for exhaustion. A separately authorized stop may terminate independently of waiting, with explicit reason and evidence. Fixture events may not conflict with one another or set NOT_APPLICABLE on an unconditional decision.
>
> Negative test: after a valid terminal-first control, any attempted score/retry or scientific record for that same disposed request is refused. Positive test: valid terminal-first itself produces its one operational receipt, and no scorer runs.

Static planning simulator need only accept explicit synthetic event/certificate and verify its declared consistency with abstract attempts and pending prerequisites. It must not implement full runtime retries, resource locking, or cryptographic validation. Production gate verifies actual signed ID, authority, attempt schedule, faults, remaining permits, timing and idempotence; that is already the intent of S98.

Acceptance: S04/S05 pending prerequisites leave DISP/RECEIPT/A4.7 unreached under an exhaustion event; S07 conflict rejected by name; S09 nonconditional NA rejected; genuine technical exhaustion with all scheduled attempts disposed and correct authority may close; positive terminal-first independent event still works; no late scoring or re-opening; retain S-07 waiting-for-receipt case.

## 4. Additional findings

### 4A. N11-01, independence computed over the wrong quantifier (P1)

W1376–1402 takes intersections across conditional component paths and alternative typed producers, which is correct for common *mandatory* capabilities under alternatives. It is not generally a proof that any one permitted route never waits on a forbidden dependency. W1840–1847 uses that same intersection for NO_WAIT, ABSENCE and SCHED_FREE. This conflates “B8.all is not mandatory on all routes” with “B8.all cannot prevent the plain chosen route from working”. Existing rules rightly permit map-guided recipes to require their local map evidence; the formula path is not required to finish the map.

Y19 adds a PASS edge from ONGEN.conf to B8.all, leaving catalogue and snapshot shape otherwise unchanged. Static check returns []; the entire suite is 235/235. With B8.all forced FAIL and plain A4.4 selected, baseline A4.5score reaches PASS under on-policy confirmation. Mutated graph: A4.4, RECIPE_SEL and INIT.conf still PASS, but ONGEN.conf, A4.5train and A4.5score become absent. See `variant_wait*.py/txt`. This is an avoidable map-completion blockade of a valid plain objective, not a claim that the real map closes or actual score passes.

**Replacement for independence checker doctrine:**
> Guaranteed ancestry is for obligations shared by every eligible producer and objective variant. A scheduling independence promise is checked on each declared route to which that promise applies, conditioning on the selected producer, required objective components and registered optional dispositions. The promise that a plain formula branch never waits for a map conclusion applies to every legal plain objective (raw, verified-only, teacher, on-policy and registered combinations), including its initializer and batch-generation subjobs. A genuinely selected map-guided branch may use its certified map prerequisite; an unrelated map result never blocks the plain branch. Do not prove a route-independent prohibition from an intersection over unlike legal routes.

Keep the existing cheap static intersection for shared capabilities. Add a finite scenario per registered plain variant and selected plain producer with every relevant unrelated map completion failed/absent, plus an explicit prohibited ancestor check on its required ports/subjobs. No universal prohibition on possible map ancestry, as that would incorrectly eliminate the map-guided race. Y19 must fail by name after regeneration; its reachability counterexample becomes a regression fixture. This closes a separate scheduling gap rather than changing how model results are validated.

### 4B. N11-02, manifest receipt's field contract contradicts its prose (P2)

A232 and A234 promise an opaque manifest handle **and** approved aggregate coverage/count receipt; S122 contains the corresponding disclosure description. W159–160 releases RULER_ITEMS.pub. C1197–1199 selects opaque_lock; W873 permits only opaque_id. No approved coverage/count fields in that port. Thus an implementer obeying prose can violate the exact release schema, while one obeying the schema cannot emit the named receipt. This does not establish a leak and does not undo N10-08's corrected readership. Small but genuine mismatch. The minimal repair is the safer default, not to add protected information gratuitously.

**Replace A232/A234 and corresponding S122 clause:**
> Development receives only the opaque, random manifest identity on its registered opaque_lock port. Public expected counts that are fixed from the benchmark specification may be recorded in the public protocol, without consulting protected membership. No protected coverage or count aggregate is released unless a separate, approved, typed release specifies its exact field, recipient, aggregation, and permitted use before exposure. Such an optional aggregate is never needed for development readiness. No rows, per-item IDs, hashes of protected membership, or reversible ordering are released.

Alternatively, if a coverage receipt is actually necessary, authorize and pin a separate narrow release with the exact allowed public information and schedule, not an informal widening of opaque_lock. Negative fixture: add count or coverage fields to the opaque_lock message; reject unless using the separately approved port. No new declassifier is needed by my recommended default.

## 5. Catalogue verdict and disagreement with consensus 11

Consensus-11 4 item 1: **agree with the drafting method, conditionally.** Generating a first draft from the graph once is legitimate. Independence here means independent review against requirements and independence from later mutations, not hand-typing. The fixed catalogue must not be regenerated along with routine broken-graph snapshots. The existing implementation meets the mechanical half of that condition; the reported omissions mean the substantive half is not yet established. Specifically:
- all 609 graph nodes correspond to the expected signature IDs, all 153 typed interfaces have matching kinds/producers/readers, and all 83 release declarations have matching port/sources/recipients (machine comparison). No missing/duplicate rows in the unmodified tested structural subset.
- Source-required operations wrong: A2.3, A2.3.boole, A4.1Lf (3A).
- Scope/output classes omitted from the independently fixed record: A4.5train, A5.lfm2.conv, REC_SEL.prism, RELEASED_FILE.boole and unregistered B1 output (3B).
- Source-required initializer and objective-specific producer/reader requirements missing; common race start is underspecified; independent gold producer needed; component edge modes aren't pinned (3C).
- H_R/H_ONLY branch and endpoint evidence class need explicit identity (3G).
- Opaque manifest release fields do not agree with prose (4B).
- Outside-port requirements incomplete in four named XW rows and the validator disregards most crosswalk fields and all per-task assets (3E). No claim other substantive rows have all been verified.

Consensus-11 4 item 2: **disagree** that no verified-only objective has been specified. A536 already has precisely that objective. A plan can share the steward screening machinery without requiring the teacher cache generation as an input. A separate class or a rigorously distinct subtype is sufficient. Do not require a new language model or external verifier to implement the exact-answer oracle.

Consensus-11 5: the earlier defects and the first reviewer's self-corrections reproduced. He did not claim every item is already proven independently; the ledger correctly marks them awaiting confirmation. Add the actual remaining errors above to the next consensus rather than describing the catalogue as fully independently verified.

## 6. Convergence and next patch discipline

I do not propose another wholesale checker rebuild. This time the independent record, direct authorizations, exact reader checks and status policy held against many previous attacks. Retain them. The missing fields and wrong obligations are now localized.

1. Fix the semantic source contradictions first: objective and initializer contract, request exhaustion and H branch, intervention signatures, S4 and manifest text. Write the exact independent expected records from those source rules.
2. Fix the local checker gaps (scope/out, edge requiredness, crosswalk projection, validation order, route-specific scenarios). A single requirement may affect multiple generated interfaces; no unreviewed mass regeneration is allowed.
3. Run every prior attack, every new attack, then the original suite. Report named rejections and genuine positive paths, not crashes. Each of Y01/02/06/08/16/19 must stop passing. The simulator remains an abstract declaration and reachability check; actual identity, signed controls, side channels and scientific result validity remain production-gate acceptance obligations.
4. Keep the 10 ledger IDs until the other reviewer independently checks these actual fixes. Count subcases as subcases; retain their individual tests. If a smaller new defect is found, fix it, but do not increase scope merely to prove hypothetical implementation properties in the planning checker.
5. Complete the required full-read review on the *same* final commit. The owner's no-defect and full-read closure rule stands; this review does not authorize drafting specifications or starting foundation work.

## 7. Reading, limits, and prompt accountability

The prompt is correctly aimed at a fixed revision and reproducible adversarial cases. Its danger is treating “catalogue equals graph” as evidence that the graph equals the scientific obligations, and treating a template reachability fixture as a proof of complete instance execution. The two distinctions above are essential. A single exact suite result cannot certify correctness of source text, requiredness, task identity or isolation.

Reading record:
- Read in full: `docs/research/consensus-11.md` (67 lines); `docs/plans/closure-ledger.md` (59 lines), these first; `docs/specs/s4-damage-map.md` (192 lines); the four `consensus-11-replay` Python scripts. Source of all is supplied archive.
- Read in part: `workflow.py` (node/port declarations, schema, policy and ancestry logic, catalogue comparator, simulation, crosswalk validation, selected mutation/scenario sections; all of it executed but not every line independently reread); shared-rules, conversion-track, map-track, inventory (the referenced sections and decisions in context; not full rereads of their hundreds of lines).
- The entire executable `catalogue.py` was loaded with runpy and AST, and all 609 signatures, 153 interface records and 83 release records machine-compared. All 153 crosswalk interface and 211 outside-port model-task rows were machine-compared on the shared fields, with selected rows inspected against their source. This is a complete structural enumeration, not an entry-by-entry independent semantic review of every row. Read in part under the owner's reading standard.
- S1–S3: path scan only, not substantive full source reread. Earlier arithmetic source executed; earlier research documents and PLAN.md not read whole in this round. My findings rest on the local plan/graph/ledger text and executed checks, not independent new literature claims. Do not cite them as a fresh primary-source audit of the scientific literature.
- No source access blocker for the local archive. Full coverage is an unfinished obligation, not a failed URL, and I have not asked the owner to fetch anything.
- No real production gate exists in this review, so none of its planned acceptance fixtures were run against production code. No claim about actual file bytes, model scores, role-map closure, model behavior, future probability or exact runtime reproducibility is made. The four conversion and map odds do not update on declaration repairs alone.
- Some fresh malformed fixture attacks demonstrate poor or incomplete fixture diagnostics without implying a real authority bypass; the report distinguishes these. Crosswalk C01–04 test the precise shipped predicate rather than rerunning all 235 checks for each document change. The six full-suite passes, Y04 exception and all other static/synthetic cases are distinguished in the logs. Remaining blind spot: other graph routes, catalogue entries, and interactions of objective/optional-start variants may still contain errors. No negative claim of exhaustiveness.

**Final ruling: defects found on 2f69277. Ten ledger IDs outstanding on this review, including eight repairs not confirmed and two newly discovered defects. Full-read requirement not met. Planning remains open.**
