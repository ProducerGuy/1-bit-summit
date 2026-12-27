# Independent review of 5a4a999

Commit: `5a4a9992295a632036e5a6c033ba8a6650dee3fe`

Archive: `1BitSummit_5a4a999.zip`, SHA-256 `25acc71462f3a63eb40c60617c8efb700c2752638b656415167467aa62af81c9`. ZIP comment matches the full commit and its CRC check passes. The moving branch was not used. No model was trained, loaded or evaluated.

## 1. Verdict and convergence

**Defects found. Planning remains open.** The 782-check baseline reproduces byte for byte, including the regenerated workflow JSON. The large corrective round is materially useful, but its test count is not a closure certificate. Of the 39 FIXED entries, I confirm 28 narrowly, return 11 (one for an outstanding reproduction requirement), retain all 31 design entries already OPEN, and add three defect groups. The denominator is ledger entries, not individual findings within an entry.

| Closure ledger | Result |
|---|---:|
| Previous defects resolved | 28 |
| Previous defects remaining | 42 (11 returned or unverified + 31 OPEN design) |
| Additional independent regressions | 0 |
| Newly discovered defects | 3 |
| **Total outstanding** | **45** |
| Full-commit reading compliance | 819/819 content coverage; fresh reread incomplete |

The starting count was 70 (39 FIXED awaiting confirmation plus 31 OPEN); this review reduces it to 45, a net reduction of 25. A failed attempt at fixing an existing entry stays under that entry; I do not count it again as a regression. This is **real convergence in the ledger**, although it is not yet convergence of every scientific and software claim. Thirty-one entries were explicitly left for decision before this audit, and the next revision must implement the grouped decisions below, not invent another independent design. The three new groups do not justify reopening the agreed research goals.

**Reading qualification, not a waiver:** I divided the entire archive among four reviewers. 819 files, 13,949,801 bytes and 138,179 lines reconcile exactly, including every new or changed file. Of those, 459 files are freshly covered in full, 358 are carried forward by exact SHA-256, byte and line count from the earlier signed-off reading, and two use mixed fresh and identical-content ranges. In total 100,781 lines freshly inspected, 37,398 lines previously read with verified exact content/range continuity. No path is missing from the coverage ledger. This is a complete content-coverage reconciliation, **not** 819 fresh rereads in this turn. Under the owner's stricter fresh-read standard it is incomplete and cannot support closure. The archived prior manifest is evidence of previous reading, not a claim I have opened a fresh historical ZIP. The supplied `full_coverage.tsv` distinguishes every path and basis. Reversible grouped views of generated tables preserve field values; I do not claim fresh independent retrieval of every external paper. Historical errata supersede the original assertion only where explicit.

## 2. Test evidence

- `code_baseline.log`: exact 782/782; standard output and regenerated JSON both equal archived files byte for byte. All work isolated from the moving branch.
- `code_guard_attack.py/.log`: passed new nested alias, shared container, cycle, replacement and injected-exception restoration cases. The original identities and contents were restored. This is a genuine improvement.
- `code_schema_attack.py/.log`: ten new malformed declaration cases, including both the graph and direct fixture layer. Several are refused only by conformance, some escape simulation, and one throws a generic TypeError. The named-schema promise is not satisfied.
- `code_recursive_cli.py/.log`: changed only the copied RECURSIVE row to a malformed value. The command line continues to run the suite, prints 592/782, exits 1 and emits no new JSON. It should have stopped before any scenario with a named schema error. A failed overall suite is not a successful schema refusal.
- `code_obligations.py/.log`: unmodified graph passes with three Qwen child-audit operand omissions; inspect actual subject contracts, not only pass edges. Also probes obligation rows.
- Original `whole_suite_mutants_v13.py`: mandatory unmutated baseline passed, and the first two completed mutants (Y19 and Y01) were correctly caught. The complete mutant replay did not finish in this session; `code_v13.log` preserves the observed prefix, not a 0-bad claim. This is a test-completion gap independent of the discovered defects. Rerun the original replay in a clean copy before claiming it complete.
- Replay arithmetic, text, register paths, queue, planted verifier and Blocks-line checks are filed under `replay/`. The successful direct executions supersede early invocations with incorrect working-directory arguments, which are retained in the logs. The complete old-history moved-block verification cannot run from the supplied ZIP: it invokes git history, which is absent. The drop sweep did not return a final count. Reading a script is distinct from executing it.
- `numeric_attacks.py`, `additional_plain.py`, `history_a_math.py`, `history_a_s191.py`, `history_a_header.py`, `history_b_cage.py`, `history_b_flip.py`, `history_b_science.py`, `history_b_schedule.py` and corresponding logs contain independent numeric and static witnesses. They do not invoke model runners.
- All references below are to this exact archive, using line numbers in that archive. The previous hash ed8ba1e in the filed research is resolved through `docs/research/history-map.md`; the history rewrite itself is not a reason to reject the scientific claims. The old raw Git commit is not bundled with the ZIP.

## 3. Returned entries and specific remedies

### 3A. INV: the parent's numerical floor is an unbound operand (design-level consequence, plain declaration fix)

**Sources:** map-track.md:443 (B11 needs both floors); catalogue.py:1857–1859; workflow.py:1014–1016, 1049–1050, 1156–1160; inventory.md:51. Compare B11.lfm2 and B11.lfm3.
**Witness:** `code_obligations.py` prints full_check=[] and the three audit rows. B11.qwen, B11.relprism and B11.relboole each depend on B3, but their exact subject contract omits B3's certificate. The child floor is named; the parent floor is not. An ordinary successful edge is not the actual bytes/evidence against which the null is calculated. A task can make the wrong equivalence conclusion while satisfying the declaration checker.

**Replacement:** For each of those three rows, retain all existing subjects and add B3 as an explicit model-family numerical-floor artifact in TASK_ASSETS and COMPARISON_SUBJECTS. Register the role as atlas or floor, include the corresponding exact artifact identity in the direct reader contract and scope the numerical certificate to the actual parent, operator, site, precision and corpus. The production gate rejects the missing floor, a different parent or precision, and two references to the same child floor. Test removal even when the dependency B3 remains PASS. This is not a request to conflate ordinary dependencies with data operands. The two LFM rows' existing correct treatment is the positive control. FR-317 remains a separate already-open general declaration problem.

### 3B. S-12 and S-31: incomplete schema and direct scheduling validation (plain)

**Locations:** workflow.py:2051–2105 (policy tables and shapes), 2108 onward (schema), 2768 (cat_schema), 3184 (full_check), 3374 onward (simulate).
**Witness:** code_schema_attack.py S18A–J; code_recursive_cli.py. Unknown snapshot DEPS, INPUTS, KIND_OWNER, floor and EDGE_POLICY names are reported by full_check only through later conformance checks; simulate accepts them with F2 PASS. Unknown EXCLUSIVE or RECURSIVE producers also pass direct simulation. Adding a producer loop SCREEN -> ADMIT_D -> SCREEN is caught by full_check yet produces a valid-looking direct schedule. RECURSIVE with a None row causes a generic TypeError in full_check and 592/782 in the copied CLI. An unregistered SELECTORS candidate with its profile gives KeyError in simulation.

**Replacement:** One preflight validates shapes of every table that the subsequent rule bodies read, including RECURSIVE, then every row key and referenced value against closed node, kind, role, family and other vocabularies, then required rows and actual producer/edge cycles. A recursive producer must explicitly bind to a strictly earlier issued version; current-version graph cycles are forbidden. Both full_check and simulate consume the same successful preflight result. If direct simulation is intentionally a private unchecked implementation, expose only a validated entry point and label the internal call private; do not pass unvalidated graph parameters into ordinary fixture tests. For each supplied malformed row, require one named refusal identifying the table and row before any scenario, no traceback, no new workflow.json; include positive controls. The CLI test should not accept 592/782 as proof of a schema-stage refusal. Do not change the restoration guard: the independent identity and exception tests passed.

### 3C. N16-R01: wrong-sign subnormal passes the projection certificate (plain)

**Location:** scripts/cage_projection_check.py:63–109, especially :84. The product-based sign check underflows.
**Witness:** numeric_attacks.py and history_b_cage.py. For y=-5e-324, cap=1 and requested squared radius .0625, a returned +.25 is certified, since the nonzero opposite-sign product rounds to -0. The nearest permitted point is -.25. Another witness uses a positive subnormal and a negative 1e-10 candidate. The normalized-water-level solver's correctness on ordinary numbers does not repair this certificate.

**Replacement:** Compare signs directly for nonzero input coordinates and nonzero output coordinates using signbit or ordered signs, never their product or a normalized ratio that may underflow; preserve exact zero policy for zeros. Add both subnormal witnesses to the planted incorrect-point tests and a correct point control. Keep the independent residual/radius/nearest-point checks.

### 3D. N15-07 and S-35: the bounded flip price can choose a strictly worse legal scale (plain)

**Location:** scripts/flip_price_check.py:10,17–26,42–57; docs/ideas.md I13.
**Witness:** history_b_flip.py and numeric_attacks.py. Let H have diagonal 1e12+ulp(1e12), off-diagonal -1e12, signs=(1,1), w=32768 signs. This PSD H has d=.000244140625>0, r=8. The approximate-null rule picks scale zero, giving error 131072, while scale 32768 is legal FP16 and gives exactly zero. A smaller example with d=4.44e-16 also disproves the exact-null claim. A numerical near-null tolerance does not justify exact equality of losses.

**Replacement:** Declare zero-curvature only with a justified exact null proof; otherwise use a stable factorized/high-precision calculation of the candidate losses, or return an inconclusive numerical certificate, never an exact minimum claim. Search the legal nonnegative finite FP16 grid including its endpoints and use a declared tie rule only for equal losses. Add both witnesses. This keeps the legal-bound repair but closes the new failure domain of its certificate.

Two additional S-35 script defects:

1. `scripts/tools/paired_evidence.py:37–61` accepts a single training seed and exits 0 even under python -O; output contains null seed uncertainty and a null confidence interval. That is not an acceptance-quality paired-evidence record (consensus-18:232). `numeric_attacks.py` reproduces it. For inference require at least two independent seeds and the trophy's actual preregistered minimum (at least five for applicable trophies). A labelled descriptive-only one-seed output may exist separately and must never be interpreted as an inferential certificate. Parameterize the allocated alpha as in decision D.
2. `scripts/real/smol_freesigns.py:57` Bernoulli-samples a count rather than matching it; its docstring promises the same number. Extracting only the arithmetic via AST, `additional_plain.py` selects two signs under seed 1 when the target count is three. Use sampling without replacement from a defined eligible-index set, with the target count being the **actual** intervention count in the first arm, and assert equality before evaluation. Log both counts. Existing uncommitted/nonmatched results must not be restored by this repair. S-27 itself is narrowly confirmed because the false comparison was removed from PLAN.

### 3E. N16-02: snapshot observations still identify an unobserved training mechanism (plain scientific overclaim)

**Locations:** PLAN.md:38 U4 (the last 8% of codes are trained; “a level, not a mechanism”; Boole's scales supposedly known trained parameters), :552, :891 H22, :1085 C95; ranked-work.md:19,28; ideas.md I17/I19; repair-candidates.md:33,37. See history_a_notes.md.

A released file's sign changes and scale distribution, even if measured exactly, do not identify its training trajectory or whether a free choice was exercised during training. The same end weights can be produced by different procedures. Near-chance sign agreement does not prove safe free choices, and a scale-only update can change an answer with fixed signs (witness: two positive grouped weights with input (1,-1), scales (2,1) versus (1,2), margin +1 versus -1). One measured ablation on a particular layer cannot identify all mechanisms of damage.

**Replacement:** “The measured fingerprint constrains the space of candidate mechanisms, but does not identify the procedure that produced a released checkpoint. Test predeclared rounding, weighted/rank assignment and trained alternatives against identical manifests and output evidence. A matching training-free candidate is a demonstrated route for our model, not proof that the published model used it. Occupancy, covariance, and scale statistics motivate interventions; they are not intervention results.” Replace the categorical clauses throughout the operative documents; add explicit dated errata to historical claims rather than erasing history.

### 3F. S-21: the moved block proof cannot be reproduced on this archive (plain; verification pending)

**Locations:** consensus-18 replay archive_moved_blocks.py:17–38; closure-ledger.md:82. Current PLAN 1A/1B no longer carry the superseded instructions, but the test promised line-for-line movement from the earlier commit. The script stops on git log because there is no object database in this archive; the membership test uses a set, which also does not prove ordered multiplicity preservation. I do not infer that content was lost, or that the original historical run failed.

**Replacement:** Bundle immutable ordered source blocks from the earlier mapped commit, their source path and SHA-256, start/end offsets and ordered occurrence counts. Compare preserved blocks in order, including duplicate occurrences, with the exact new archive; separately verify that removed operational instructions no longer direct action. A hash of the source version and an actual byte extract are required, not just a citation. Then rerun offline. S-21 is awaiting that part of verification, not confirmed falsely.

### 3G. S-33: bibliography and research-state repair remains incomplete (plain)

**Locations:** PLAN.md:1012 C6 labels the MLX/1-bit path Done, but expressly says the PrismML llama.cpp fork kernels were not opened. C41 and the S179/C156 partial-results wording require equivalent scope precision. The shipped plan text assertions, corrected U3 reconstruction and numeric tests passed; they do not establish the read status.
**Replacement:** Split each artifact/implementation scope, record “read in full” only for the explicit files read, and “read in part, kernels not opened” for the fork. Preserve the separate statement that the current first-run stock runtime requirements are satisfied where actually demonstrated. For C156/S179 distinguish numbers read from a published results table from the underlying results not opened, with no implication of full file access. Do not convert a readiness decision into a full research-read certificate.

### 3H. S-34: remaining register arithmetic, scope and authority discrepancies (plain)

**Locations:** docs/damage-table.md:56,70,90,95,97; docs/ruler-spec.md:75 versus :164 and D9. `history_a_math.py` gives 39.6/2+36.9/4=29.025 point-sum gain against the required .05×582.4=29.12; that hypothetical repair is 4.9837 retention points, not a whole step. MATH's recorded 4B to 8B retention decreases from 79 to 78, contradicting “every one recovers.” Separate released checkpoints do not demonstrate causal repair of a given task. A historical reference-retention sanity check must not supersede D9's final descriptive-only treatment.

**Replacement:** “Hypothetical nearly-five-point gain, 4.984 points if other task scores and the reference stay fixed; not a measured step.” Say the size pattern generally improves with the stated MATH exception. Label proposed locations of damage as hypotheses. Replace older ruler reference-score acceptance wording with a descriptive comparison only; any independently preregistered parser or determinism test still applies. Register path and count scripts passed; these content disagreements survive them.

### 3I. S-36: verification provenance and unresolved historical claims (plain)

**Locations:** consensus-18.md:245; replay/archive_numbers.py:76–77. It claims every number recomputed, yet the FR-256 calculation prints supplied percentages. I independently recomputed the pairwise agreement from the archived per-candidate records in history_a_s191.py. Score ties excluded, proxy ties half credit: Qwen <2 points 175.5/256=68.554688%; <=2 points 185.5/266=69.736842%; Devstral <2 217.5/327=66.513761%; <=2 224.5/334=67.215569%. The corrected numerical result is right. Its advertised verification method was wrong. Replace the print with the independent calculation and denominator definitions.

Further historical errata are still needed: batch-2-findings.md:40 (below-chance accuracy need not imply invalid outputs; 41 valid correct of 198 gives 20.707%), :67 (the fixed-sign counterexample in 3E); batch-4-findings.md:341 (an algebraically exact permutation or power-of-two operation does not guarantee bit-identical finite-precision execution; FP32 addition [2^24,1,-2^24] yields 0 versus reorder [2^24,-2^24,1] yielding 1); batch-11-second-reviewer.md:361 and :406 (variance-bound inconsistency: the stated conservative Var<=d uses 841 and 2479, not 831 and 2468; the latter use the alternative-specific d-delta² correction). Witness history_a_math.py. Add explicit errata. Preserve original measured results.

## 4. New groups, not duplicates of open design questions

### N18-01. Binary-existence claims exceed their mathematical hypotheses (plain)

PLAN.md:582 counts at least d-k+G saturated entries. For d=4,k=1,G=2, this would require five entries in four coordinates. Zero-cap groups break that count. The static LP witness in additional_plain.py finds feasible [1,-1,0,0] with two group caps 1,0. At an extreme point with k independent equality constraints, p positive caps, and G-p zero caps, count the independent active constraints: a positive group contributes at most one active sign bound per saturated coordinate and a zero group with g coordinates at most g+1 independent constraints. The dimension is d+G; at least d+G-k independent active inequalities are needed. Counting zero-group coordinates as saturated gives a lower bound d-k+p, not d-k+G. Clarify if no finite vertex exists without extra assumptions and distinguish equality rank from estimated input rank.

PLAN.md:653 also says with exact null space a perfect binary row exists. A rank-two input subspace selecting the first two coordinates in one group, with target row (1,2) in those coordinates, gives an exact null space outside the first two. No common-scale signed pair equals (1,2), and on isotropic Gaussian samples the best binary classifier agrees in population only 1-arccos(3/sqrt(10))/pi = .8975836. A finite sampled classifier score near 100% is evidence about the sample, not a theorem of representability.

**Replacement:** “Vertex counting guarantees the stated lower bound only for the actual equality rank and positive group caps, with the stated convention for zero caps. Exact input nullspaces can permit redistribution but do not in general guarantee a binary equivalent row or perfect classification. The reported experiment shows a case, not universal existence.” Add the LP and two-coordinate impossibility tests. No changes to the measured experimental claims.

### N18-02. Archived header-reference fixtures understate malformed-header cases (plain)

B1 map-track.md:213,218 requires exact header validation. batch-13's read_header.py:13–19 accepts bool or integral-valued float offsets and ignores malformed metadata. batch-14 model_bytes_audit.py:31,36–37 accepts duplicate keys through ordinary json parsing, bool dimensions, non-integer offsets and unknown dtypes. `history_a_header.py/.log` exercises both implementations on synthetic data without loading any model. The current plan does require auditing these before adoption; this finding concerns the archival reader and missing concrete fixture, not a claim that production code exists and is compromised.

**Replacement:** B1's header fixture must reject duplicate tensor names and duplicate tensor fields (including metadata), unknown/unsupported dtype, nonnegative-integer-type failures including bool and float, inconsistent byte size and offset range, and non-string-to-string metadata. Refuse before hashing payloads. Mark both historical helpers as unsafe for unmodified reuse with dated errata. Preserve the independently specified byte inventory trophy.

### N18-03. Unqualified reserve-derived training instruction survives the corrected citation (plain, blocking protected-data boundary)

map-track.md:419 cites batch-15-findings section 2D without qualification. The historical section at :211–220 puts reserve benchmark graph evidence into importance/training/selection. The S-30 erratum at :316 explicitly covers 1D and 1G, not 2D. B11's corrected instruction at :434 does not supersede an unqualified earlier operative citation of the unsafe procedure. S-30 is nevertheless confirmed for its exact 1D/1G defect; this is a distinct surviving place and is counted once here.

**Replacement:** “Section 2D is historical exploratory evidence only. The reserve-derived importance weighting, tuning and selection instructions are superseded. Train and select on admitted D and V partitions only, under the frozen task-specific rule, with no R/H audit traces or derivative feature labels, rankings, teacher outputs or per-item decisions. Only the approved release ports described in shared-rules can leave an audit. The reserve H is opened only under its confirmation contract.” Add a matching dated 2D erratum and qualify B11's actual citation. Test failure if any protected graph/prompt/derivative reaches the development objective. This does not ban map-guided training on independently admitted data.

## 5. All FIXED entries adjudicated

Ledger line numbers identify the exact entry and source/test enumeration, not an assertion that the entire research corpus of the entry is proved. A confirmation is for that entry's narrow repair; OPEN design work may still prevent that mechanism from being runnable.

| ID (closure-ledger line) | Verdict | Test / checked evidence |
|---|---|---|
| P1-08 (26) | Confirm scoped repairs | 782 baseline, vocabulary tests, actual FIRST_QUAL/F2 history matrix 768 and cut 450/template 608; later branch 64. Route-specific independence remains FR-322 and primary transfer history FR-332; neither is silently counted resolved. |
| INV (36) | Return | code_obligations, section 3A; exact per-row 33,017 foreign additions do not guarantee the reviewed minimum itself is correct. |
| S-06 (50) | Confirm | register_paths and relative paths in S1/S2/S3 reread. |
| N15-02 (61) | Confirm | shared rule 9, conversion A1.3 and ruler section 8; protected evidence remains restricted. Separate 2D citation raised as N18-03. |
| N15-05 (64) | Confirm | directive-ledger batch 14 row and C154, between-packing spread not noise floor; source errata. |
| N15-06 (65) | Confirm | H20, ideas I24, archived 4C erratum, solver support-exhausted branch; certificate defects returned in N16-R01. |
| N15-07 (66) | Return | history_b_flip and numeric_attacks, 3D. |
| N15-08 (67) | Confirm | corrected gradient erratum and kurtosis_replicate_check, planted exit-status test. |
| N16-R01 (68) | Return | numeric_attacks, history_b_cage, 3C. |
| N16-01 (69) | Confirm narrow | corrected active gates/order in PLAN 1A/1B/5/10, queue, C107/C113/C124; plan_text tests. |
| N16-02 (70) | Return | 3E source contradiction, fixed-sign counterexample. |
| N16-03 (71) | Confirm narrow | pressure, epsilon, C161 tail, FP16 bound corrected; numeric scripts and prior range check; not a blanket binary-existence theorem. |
| S-11 (72) | Confirm | scripts/se.py and radix path/read/output. |
| S-12 (73) | Return | 3B, CLI and direct schema attacks. |
| S-13 (74) | Confirm | baseline registered vocabulary tests read both texts, include exact decision consumers and later history branch. |
| S-14 (75) | Confirm | G25–G27 baseline truth tables; three named strict writers need T1b; generalized packing remains FR-314. |
| S-15 (76) | Confirm | map B4 citation corrected with batch15 1D/1G erratum. |
| S-16 (77) | Confirm | PLAN 1B and sealed scoreboard rule; plan_text_tests. |
| S-17 (78) | Confirm | PLAN 6B/C95 intermediate retention reporting withdrawn; plan_text_tests. |
| S-18 (79) | Confirm | C142 and D14 audit exception read together. |
| S-19 (80) | Confirm | C143 test fixed prior to scores; D3–D6. |
| S-20 (81) | Confirm | C163 qualified citation; batch15 erratum. |
| S-21 (82) | Return, verification pending | current instructions fixed; archive_moved_blocks fails without Git history, 3F. |
| S-22 (83) | Confirm | C107/C124 and D2. |
| S-23 (84) | Confirm | D4; no ternary rung or strict trophy claim; H13 remains FR-334. |
| S-24 (85) | Confirm | D3 target/floor, D14; dated account distinguished. |
| S-25 (86) | Confirm narrow | plan_numbers and seed_counts rerun, 90% target; FR-333 still needs actual allocated alpha. |
| S-26 (87) | Confirm | H5 versus D3 strict/FP16 arm, lfm_counts arithmetic. |
| S-27 (88) | Confirm removal | 3.5-vs-33 claim removed; additional actual-count script defect remains under S-35. |
| S-28 (89) | Confirm | PLAN 1, shared 1 item 5, D7 separate replication. |
| S-29 (90) | Confirm | C55, A1.3 item 4, 6B rule 7; actual seed variance needed. |
| S-30 (91) | Confirm narrow | batch15 1D/1G erratum present; different 2D route in N18-03. |
| S-31 (92) | Return | 3B. Shape and reference stages do not cover every table they consume; guard itself passed. |
| S-32 (93) | Confirm scoped listed repairs | plan text, plans_numbers, Blocks lines, dependency reachability and corrected spec passages; not an assertion the unimplemented design nodes are fixed. |
| S-33 (94) | Return | 3G; plan_text_tests/corrections/number tests passed but status contradictions remain. |
| S-34 (95) | Return | 3H, actual arithmetic and ruler authority. |
| S-35 (96) | Return | 3D, one-seed output/refusal and matched-count witness. |
| S-36 (97) | Return | 3I, independent FR256 computation and remaining historical errata. |
| S-37 (98) | Confirm | ledger 39 FIXED /31 OPEN count and current cited output/check paths; scoped to listed record repairs. |

All 31 FR OPEN entries remain open until rebuilt and reviewed. The following decisions settle their intended behavior, not their implementation.

## 6. Decisions A through E

Each is a single grouped ruling. These are acceptance contracts for the replacement design, not findings of implementation closure.

### A. Adopt the dependency register and class rules, with independent authority and explicit scope

**Decision: adopt the design in Part 1 in amended form.** A complete independent register is necessary. The most important lesson is that a graph-derived contract plus a regenerated catalogue can agree about a broken graph. I support exact expanded ordinary dependencies as well as typed ports, and an independently reviewed normative register with explicit source and semantic meaning. In particular:

- The register is a reviewed source of obligation, never regenerated from the graph being judged. Templates can expand families/lineages/sites, but give the exact normalized dependency set in both directions, with explicit, documented derived edges. Pin the input/output kind, subtype, evidence condition and direction; an added edge can wrongly block independence just as a removed one can wrongly grant authority. Every row names the precise operative heading/ruling that justifies it, its scope and regression test. FR-306/319 are related: automatic source-line existence is not proof of semantic agreement. Do not mechanically impose a new obligation because a prose line changed.
- A done edge means a typed, valid terminal evidence record. It cannot stand in for a passed lock, freeze, decision, authorization, admission or numerical certificate. “Done” is not “passed.” Declare the allowed terminal evidence set once and test each value, including TECH and UNAVAILABLE where they do not qualify.
- Exact family and lineage control applies to every initializer, selector, replica, comparator and child graph, including nested operands. Use actual artifact identities and types, not a suggestive node name. Neutral/common scope is only an enumerated purpose-specific exception; it never automatically erases lineage. A twin assertion may check a specifically registered same-signature twin; it must not classify arbitrary shared operations by spelling.
- Register the exact artifact-kind to subtype/class mapping, not merely whether the set of possible pairs is known. Closed operation, asset, reference and operand semantics need equality in both directions, plus the actual intended minimum. INV's present B11 issue is a concrete example.
- Declare one canonical map-work classification, and explicit map-guided exceptions; test each plain route, not the intersection of alternate routes.
- The H author and protected screen remain separate from development, and public information may flow only through frozen, reviewed purpose-specific released fields. A decision/service role is separate from a development data reader. Simulated status separation alone is not actual noninterference.
- Every strict Qwen writer requires tested format parity and relevant strict codec acceptance (T1b/A1.2layout, not merely codec build); LFM requires its own applicable family layout and format evidence. For new targets the shape adaptation is frozen; do not transfer a Qwen layout certificate as if it validated LFM.
- Every data/dictionary operation binds an admitted immutable manifest/dictionary/atlas handle for its actual purpose and family, not an unnamed ambient dataset. Keep training state retention and output artifacts separate. An input-conditioned derivation or a learned role decomposition also needs its exact data provenance.
- Recursive continuations are explicit earlier-version reads, never a same-version dependency cycle. The declared finite stage profile must match the actual ordered recipe and immutable predecessor checkpoint.

Implementation should be smaller than the accumulated special cases: canonical dependency expansion, independent reviewed signature/port contract, typed finite state-machine simulation, and a closed conformance check. All above *runtime* guarantees still belong to the production gate with negative tests. Do not recreate the failed idea that a planning script authorizes runs. The register is not a second independently mutable workflow engine.

**Evidence:** design Part 1:71–149, shared 2C item 9, inventory 1A/1B, code_obligations and code_schema_attack. The failing malformed fixtures and correct-but-incomplete B11 contract demonstrate why snapshot agreement and tests over assumed minima are insufficient.

### B. Adopt the plan-wiring changes, but preserve independent routes rather than forcing unrelated work

**Decision: adopt Part 2 with these exact semantics.** The goal remains the agreed trophy plan, not more prerequisites.

- Separate the parent/scorer freeze from conversion-format readiness. Parent-only score/audit needs the effective parent, frozen scorer build and item manifest, approved fixed model-family protocol and scoped audit authorization; no dependence on strict codec success, D3/D5/D15 or conversion qualification. Keep scores/paths sealed. Parent/map work cannot leak scores or prompt evidence into development. RTN file generation may proceed under a frozen format/manifest contract as soon as its true prerequisites are satisfied; it cannot become a scored or counted floor before its own relevant locks. No model runs before the real gate.
- Split semantic wiring generation and validation from purely structural records. MAP-WIRING and MAP-CLOSED consume actual semantic validation and full required site coverage, not a “done” site or structural map. Apply the same rule to child and family wiring; provide their evidence producers. MAP-CLOSED keeps the owner's all-sites and whole-model finish, exactly as previously agreed.
- Each registry comparator has a separate import/configuration/preflight/lock chain before it may be scored; a comparator's exact file must match the frozen registry. C55's ternary comparison is a labelled permitted pair, not a binary rung; do not silently mix families or widths.
- The A3.3 matched fixed-corpus control deserves its own explicit template and selection lane. Freeze identical teacher logits and prefixes, start checkpoint, corpus and optimizer/seed handling; use the specified teacher-distribution loss, not teacher-answer CE as a substitute for KL. If the target mechanism is the prefix distribution in an on-policy arm, use independently pinned rollout generation and matched target queries, then explicitly compare static versus policy-generated prefixes. No mismatched objective or cherry-picked corpus. Admit the static targets under their A1.5 purpose and do not wait for on-policy generation when the frozen fixed-corpus design does not require it.
- P2 is cyclic repair of the exact P1 artifact, not a generic start from a related floor. Separate the initializer generators and bind P1 -> P2 directly. P4/P5 and each additional registered race start get their own completed or genuinely terminal records. No RACE_COMPLETE when any required start or cut is unresolved.
- A calibration-based family start needs a per-family calibration manifest and exact frozen estimator, sampling and construction rule. Freeze the rule on Qwen, never tune on LFM scores. Require that family manifest conditionally for a start actually using it; other legal initializers must not depend on an unused calibration file.
- Keep the full race trophy full. A reduced raw-only lane has its own frozen eligibility, selection, confirmation and statistical error allocation. It can run independently but cannot be passed off as T3's complete race. Unavailable means terminally evidenced infeasibility, not a pending authorization, a missing file that can be produced or merely slow scheduling.
- Permit A4.2's prespecified fixed-checkpoint diagnosis on a purpose-scoped D partition under RA_diag. It must not train on D, promote D's outcomes into the ruler, or consume the separate reserved/audit record. Admit its exact D manifest and exact parent/RTN/covariance inputs. A race-wide access grant is unnecessary.

**Evidence:** Part 2:153–219; map-track B10/B11 and D14; conversion A3/A4.2/A4.4/A5; replay exclusion_lock_reach and history_b_schedule. These changes remove both false waits and false evidence grants without deleting any criterion for existing trophies.

### C. Adopt route-specific scheduling, immutable primary requests and valid terminal evidence

**Decision: use route-specific readiness; preserve primary transfer records across versions.** FR-322 and FR-332 are not resolved by choosing an existential union/intersection over different possible recipes. If A4.5's selected route is legal and has all of that route's inputs and selector, it may confirm even when another entirely separate objective is waiting, unless it is claiming the full race. All required evidence on the actual route is conjunctive. For a full T3 protocol, every registered arm needs a valid record; a choice to run a reduced protocol beforehand cannot award it. Same distinction for the native role-label route and optional model-assisted labelling.

LFM3's first scorer waits for LFM2's first receipt, not for an actual improvement or scientific success. A valid technical disposition produces its authorized receipt only after its own genuine terminal condition; no global quiescence. An owner stop must be scoped and not coexist with an actual score outcome. Fix the first F2 key and primary transfer request ID at issue. Later schedule versions inherit requests, dispositions, receipts and first claims as immutable records and may resume the exact still-live request with remaining retry authority. They must not reissue a new primary request because the Qwen frontier improved. A separately approved replication or exploratory retransfer has a new versioned, named request tied to the specified F2/recipe and exact parent; preserve the initial result, artifact and lineage. A target-informed revision is labelled exploratory, not a clean first transfer.

**Evidence:** history_b_schedule.py/log: raw is PASS while A1.5 waits, but A4.4/A4.5train wait; optional LABEL_TOOL waiting blocks B6 and B8; LFM3 waits lawfully on LFM2 receipt; new Qwen version repeats both family primary nodes while only FIRST_QUAL/F2 is inherited. Parts 3 and shared section 2C. Resolve these via explicit actual-route contracts and version-bound events, not another inferred intersection rule.

### D. Adopt the scientific rulings, with fixed estimands and actual alpha

**Decision: adopt Part 4 with the following integrated interpretation.**

1. FR-323: all three named screen safety cases become required production gate tests with positive controls, including the exact exclusion-manifest binding and named refusal on wrong/invalid/stale/sensitivity-failed evidence. No screen match record leaks to developers. A valid engineering positive case must exist so that blanket refusal cannot pass.
2. FR-326: classify B4p's matched-rank PCA fit as a dictionary fit. Use only admitted D, match rank and the fitting/evaluation partition, record the very same numerical floor and loss conventions. PCA's linear reconstruction is a control, not proof of semantic completeness.
3. FR-327: register AUDIT_ONLY_AUTH as a scoped owner run approval under D2/D13/D14 and the real gate. Freeze family scorer protocol and item manifest first. Audit only authorizes the named operation, family, inputs and context. No clean-transfer exception through protected pre-scores.
4. FR-328: where A4.3 can lawfully close UNAVAILABLE, use only separately reviewed and pre-frozen P1 propagation/search defaults and grid before that campaign. If no defensible independent defaults exist, P1 remains unavailable; do not use post-score guesses. A genuine negative result is not a pending input. Preserve P1's exact data and floor binding.
5. FR-329: T5's award is “not worse” with the specified absolute Qwen/target floors, and the existing lower one-sided confidence-bound transfer margin (> -5). Equivalence and better are additional labels with separate tests. A superior target is not penalized by an equivalence band. Preserve the existing requirement that the formula and target meet the strict lineage and format. Use the conjunction of guards and the allocated testing policy, not just a best aggregate statistic.

**FR-333 T8 alpha and power.** Adopt the actually allocated one-sided alpha, not an undocumented 0.025 convention. For a standalone one-sided 95% test alpha is .05; if the frozen repeated-looks or multiplicity procedure allocates .025, compute at .025. D3's 90% power applies at an alternative above 99%, not exactly on its null boundary. For historical parent macro 58.24 points, an actual 100% alternative gives delta=.5824 points. For seed SD s and n independent runs the noncentral t has df=n-1, noncentrality sqrt(n)*delta/s, critical quantile t_(1-alpha,n-1). Choose the smallest n at least five with Pr(T>critical)>=.9 using independently justified upper planning SD and the prescribed cluster/seed evaluation procedure. Recompute from the pinned parent, not from historical published numbers if they differ.

| SD in macro points | alpha=.05 | alpha=.025 | alpha=.0125 |
|---:|---:|---:|---:|
| .2 | 5 | 5 | 5 |
| .5 | 8 | 10 | 12 |
| 1.0 | 27 | 33 | 40 |

History_b_science.py computes exact noncentral t; numeric_attacks.py independently replicates .05 and .025. At 99.5%, delta=.2912, alpha=.05, n=6,27,103 for the same SDs. At exactly 99% the boundary rejection rate is alpha, so no finite n attains 90% power. This is a planning illustration for the seed-level contrast, not a solution of all item-cluster or multiplicity uncertainty. A priori use the actual statistical claim's estimand and uncertainty, not just seed means with hidden model selection. In paired_evidence.py parameterize one-sided bound and alpha explicitly; do not confuse its historical two-sided 95% interval with the trophy's one-sided bound. Validate at least the allocated alpha and use the predeclared look/seed rules. The normal approximation and 0.58 rounding are not exact count authorities.

**FR-334 H13:** retain the mixed-width proposal as unregistered hypothesis, not an executable strict arm under D4. A ternary layer is not one sign per weight. Averaging to the bit budget does not change that constraint. Unscored intermediate optimization representations may exist under an approved recipe, but the evaluated strict file must meet the exact format. A new mixed-width scored comparison needs the owner's separate named exception/arm, cannot claim a strict rung, and is not automatically authorized by C55's labelled ternary comparator.

### E. Owner process decisions

No ruling on Part 5. I recommend an explicit research-citation/erratum index and structured failure reason codes because 3E and N18-03 are evidence that corrections do not reach every dependent use. Keep historical versions and exact source hashes; do not silently rewrite past findings. A test that only matches a substring in an exception does not establish correct refusal. A genuine negative should fail at the intended stage, with named reason, the expected state mutation or absence, and a passing positive control.

## 7. Independence and blind spots

I disagree with the first reviewer's implication that the schema is exhaustive, that every printed number was recomputed, and that a source's originally corrected clause certifies every reuse of it. The independently produced examples establish these disagreements. I agree that the restore guard and the prior first-qualification cases are substantially stronger than before. I do not infer motives, optimizer identity, or released-file training history from incomplete evidence.

The prompt's scope contains two different notions of validation. First, the plan's declarations can be checked statically and by synthetic schedules. Second, authorization, exact file/data contents, protected information flow and measurement must be checked by the actual production implementation before any model runs. Neither the current checker nor an independently reviewed register proves arbitrary runtime safety. We should not grow a second production gate inside this checker. We should also not delete the actual test requirement as “too much effort.” Maintain named tests and immutable inputs linked to each ruling, and keep one independent declaration authority. Fix individual symptoms and their shared class without promoting a local successful example into general proof.

One archive replay depends on Git history which this archive lacks; give the next reviewer self-contained fixtures rather than requiring repository access after a history rewrite. The full v13 replay has not completed here; its prefix cannot establish that all renewed mutants fail. I have not independently retrieved all external primary sources or rerun any experiment requiring a model. Those limits are explicit, not assumed results. I cannot certify literal fresh all-file compliance despite complete path content coverage. No probability update follows from this plan audit.

Hypotheses to test once authorized, not defects: calibrated coverage and sign/covariance geometry may make useful repairs on certain layers but do not guarantee a low-bit equivalent row; exact null-space structure may be less useful than the effective spectrum and input-dependent quantization error, test that separately. A map-guided candidate may outperform output-only training, but protected-data boundaries and a matched plain route must remain even if it does. A type-first dependency register and immutable actual-route binding should reduce the number of new software defect classes per revision. Test this prediction on the next ledger rather than promising convergence.

## 8. Final ruling

**Defects found on 5a4a999.** Confirm 28 of 39 submitted entries; return 11 including the reproducibility-pending S-21; retain 31 open design entries; add three new defect groups. Outstanding 45. No independent additional regression group counted twice. The planning baseline and guard passed; malformed cases, actual operand and numeric witnesses remain. All these fixes remain blocking, regardless of size. Resolve the grouped design decisions and specific defects, replay the old and fresh attacks including the entire original v13 replay, and review a single pinned commit with the owner's complete-read and acknowledgement conditions. This is not a recommendation to begin specifications or any model run.



## Erratum (consensus 20): cited logs and the replay folder

Section 2 (lines 26 to 33) and the findings at lines 41, 48, 55, 62, 114 and 215 cite logs that are not in the repository: `code_baseline.log`, `code_guard_attack.log`, `code_schema_attack.log`, `code_recursive_cli.log`, `code_obligations.log`, `code_v13.log`, `history_a_header.log`, `history_b_schedule.log` and the "corresponding logs" of the numeric and static witnesses. Their scripts are filed in `repair-19-support/prior-review/`; the logs are not, so the 782/782 byte-identical baseline and the v13 prefix (Y19 and Y01 caught) cannot be checked from the repository without rerunning. The `replay/` folder of line 32 is not filed under that name. `repair-19-support/replays/` holds later runs made during the repair, at least two of them on an intermediate tree (`second-reviewer-repair-19.md`, consensus 20 erratum on that folder), not this review's replay output.
