# FR-319 and FR-331: source grounding and independent document checks

Static review only. This note supersedes the initial 2,655-row snapshot and its partial semantic pass. The final dependency register has 2,653 rows (the two erroneous B4p waits were removed). The source-register TSV artifacts are independent *review annotations*, not replacement declarations, and are not loaded by the production planning checker.

## 1. Actual reviewed source clauses, not a heading-existence test

After the first classification, I read every remaining dependency group (the 832-line grouped print of actual node/prerequisite/edge identities, not just counts) against the actual Work, Passes when, Depends on, shared rules, and decision Blocks clauses. I then read every group of operand rows (310 lines) and every group of scope rows (337 lines). Final generated annotations retain each exact register row and add the reviewed clause and substantive rule. Read them alongside the operative plan, not as an automatic proof that a source keyword entails a dependency.

- `source_register_semantic_review.py` writes `source-register-semantic-review.tsv`, all 2,653 exact dependency rows and their specific clause/class anchors. The classes are disjoint: 1,029 exact repeated class rules; 218 deliberate redundant scheduling edges (safe removal not assumed; each has an independently traversed alternative **PASS-only** path, and is neither an operand nor an input); 20 explicit source claim assertions; 898 actual step-clause rows; 488 actual shared pipeline/decision clause rows. No residual dependency row is unassigned. The additional 37 explicit reviewed-source-claims are all independently replayed; they overlap the row classes and are not new edges.
- Deliberate redundant scheduling ties rely on the **normative register** law in shared-rules.md line 60 (the exact separately reviewed dependency register is a plan obligation, never re-generated from a mutant) together with section 7 item 1 (line 173). The proof of redundancy uses actual other pass chains as recorded per row. It never treats a typed input's optional producer, a `done` record, a conditional, a receipt, or merely ancestral model identity as an equivalent direct requirement. A nonredundant edge needs the exact class or actual Work/Passes/Depends clause.
- `operand_scope_semantic_review.py` writes `source-register-operands-reviewed.tsv` and `source-register-scopes-reviewed.tsv`, exact identity and source context of all 677 final operand rows and all 693 scope rows. The scope check derives roles from the plan's real access classes, separately from the catalogue row: owner and operational-control roles, independent author/steward/H roles, evaluator and adjudicator, private archive/path auditor, isolated replicator, reserve auditor, private per-family map, each declassifier, and ordinary development. All source scope groups were read, including neutral shared selectors/claims/composites. The independent role, family and lineage expectations pass for all 693.
- Existing operand identities were reviewed by actual usage: exact own initializer; effective teacher including target family and separate proxy/engineering identities; own-family calibrated manifest and stage data component; fixed paired comparison; exact structural subject and separate reference; native role hypothesis/role set and scoped floor; archive/path role and actual child identity; screened source/embedding/label tool. The test additionally checks all model-graph operand identities carry their actual scope, all 68 named reference teachers against that family's exact parent, and all nine named comparison files against the specific plan pair (not just any in-family model).
- The protected H_ADMIT and ruler-item panels are separately bound by the exact typed-port contract as now stated in inventory.md 1A (line 51). Their real bytes, revision, content and scope identity are mandatory production-gate checks, never inferred from a model-subject record or released to development. The graph probe checks every H confirmation's own H_ADMIT direct PASS edge. A static result is not proof that real protected content is isolated.

## 2. Findings that this semantic review actually identified

1. Two released views' `done:B4p` edges contradicted map B4 (lines 283, 290–291), where matching parent basis is required but the parent's separately measured result is read *when it ran*. Removal tested: with B4p deliberately pending, BASIS, B4d and B4d.boole each pass independently. This does **not** waive the appropriate per-site compatible basis, parent floor or null comparator.
2. A1.7's actual synthetic fixture input was absent from the exact operand contract, although its graph dependency existed (conversion:328). The gate must bind SYNTH_FIX explicitly as admitted data. The omission test removes that operand from the actual catalogue row and requires a named rejection, not simply graph ancestry.
3. Both map-guided training variants A4.6 and A4.6einit consume X4_READY as the parent-role/effect certificate (conversion:602, inventory 1A:51). Adding that exact atlas/floor operand is necessary; a generic INIT or graph ancestry is not a role identity. Each omission test removes the operand while retaining graph prerequisites and requires named rejection. X4_READY now consumes the actual typed B12 export (artifact kind x4_role_weights_qwen, inventory 1B:97) rather than a Boolean status. Two mutated full checks with regenerated snapshots refuse a status-only producer B8.role and a B12 that emits no actual artifact.
4. INIT.early.fixed and INIT.late.fixed needed the actual matched-control source A3.3:426 rather than a generic A3.1 reference. C55's joined archives are specifically A1.3:230. P2's source description means no *gradient update*, not no changed scale/sign. These citation and wording corrections were integrated.
5. R/H data are not just another admitted development fixture. The original literal "each operand" clause was ambiguous about protected panels bound through separate scorer ports. Inventory 1A:51 now explicitly names that separation and the required production-gate checks. This is a clarified representation, not permission to omit the actual protected panel.

## 3. FR-331 actual independent checks of written dependency claims

Run `python docs/research/repair-19-support/plan_blocks_depends.py`. The script transcribes the named relationships from all A1.1–A6 and B1–B13 Depends on paragraphs and every D1–D15 Blocks paragraph. It computes required ancestry using an independent least-fixed-point intersection across alternatives; possible ancestry separately; and exact typed edges when the source states an exact edge. It does not use the production ancestry function as its oracle. Broad decision clauses are then tested by withholding the ruling against a maximal positive control schedule.

- 531/531 explicitly named prerequisite/independence assertions passed.
- 883/883 broad decision checks passed (default maximal schedule, all baseline-positive targets). 
- Four additional blocked-alternative witnesses pass: no Prism import does not hold Boole admission; first confirmation does not require parent score integrity; reduced raw route without teacher targets; reduced raw route without fixed KL pilot.
- B4p pending no longer blocks released views.
- `wiring_source_claims.py` independently verifies exact traceability and declared graph relation of all 37 named source claims. A surviving-row check cannot by itself verify that the claim table was never silently shortened; the persisted source-claim register must stay under reviewed identity.

These checks cover named and machine-readable dependency claims in the operative text, not every possible runtime scenario. Conditional objectives, exact family calibrated starts, scientific record versus missing/technical record, and optional terminal evidence separately use the independent wiring and selected-start tests. Clauses such as "same cohort", "same panel", "complete trace", "matching geometry", "no leaked timing", and "every required comparison" are explicit **instance and production evidence** obligations; no static ancestry test can validate those facts. The plan text controls.

## 4. Scope and limitations of semantic coverage

All exact rows are preserved in the new TSV annotations and every group has been read against its step or source rule. This is stronger than checking that a heading exists, and it discovered real discrepancies. It is not a mathematical proof of exhaustive absence of undeclared dependencies/operands, nor proof that a real executable has only its declared operations. A source rule for a repeated class is conditional on the actual reviewed task signature and exact invocation identity; template groups cannot substitute for real production evidence. The checker verifies declarations, and the real gate must refuse false artifacts, reader scope mismatches, workflow and evidence timing violations. No model, data panel or production gate was run here.

Final SHA-256 and counts are recorded in the adjacent logs after the final integration.

Final reviewed register SHA-256 (frozen integration):

```
241d63ac5f9dc0fcd92452bacd643434314c49b7d2047ffbdc6a801527667285  reviewed-dependencies.tsv
6793de007919762a22a07146cf3a341e674b90297b313c9d3e94c7469e0dd7ee  reviewed-operands.tsv
0c5dbfad32265f6916f6968aac6feced47054397b8c9cfb89e802b8564e9930c  reviewed-scopes.tsv
87cb729711563a5384baca237ebc7c681f1938662ca33dd95107cca7f913ff09  reviewed-source-claims.tsv
```
