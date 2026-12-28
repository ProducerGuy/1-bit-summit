# Consensus 10: the second reviewer's adversarial review of 0d7387d

The second reviewer reviewed commit 0d7387d adversarially (`integration-review-0d7387d-second-reviewer.md`, with his scripts and logs in `integration-review-0d7387d-second-reviewer-support/`). His central finding: six broken copies of the checker passed all 146 of its checks, so a passing suite was no evidence of convergence; and the baseline itself closed every waiting request at a global quiescence, ran replication and the audit-panel allocation in development, merged the H author with the overlap steward, could not execute the raw-text and on-policy recipes end to end, and let the released-file gauge skip child parity.

The reviewers and the owner then agreed how planning converges. The planning checker validates declarations and the production gate enforces them, each relocated requirement with a named acceptance test that stays mandatory before any model runs. Every round reports a closure ledger (`../plans/closure-ledger.md`). No revision goes to a reviewer while it fails an earlier adversarial test, and the submitting reviewer adds fresh attacks of his own. The scientific plan is settled; the work is making it consistent, executable and enforceable.

The review was filed with two edits for name safety (a repository link replaced by the commit hash, and one capitalized table heading lowercased); his checksum file is not filed, since the filed text differs from the hashed copy.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged.

## 2. How each claim was verified

1. His `audit.py`, `arithmetic.py`, `catalogue.py` and `full_suite_mutations.py` were rerun on the extracted 0d7387d archive; every output matched his logs, including all six broken copies passing 146 of 146 and his M14 copy passing 145.
2. Each baseline finding (P0-01 to P0-04, P1-07 to P1-12) was reproduced on the 0d7387d graph before the rebuild.
3. His audit was adapted to the rebuilt checker (only the helper that regenerated the old contract changed). All 23 of his mutations are rejected as submitted. With the contract regenerated from each broken graph, 22 are rejected by a named rule; the remaining one (M23, an unused freeze recipient left only in the contract) is erased by regeneration, as it should be, and is rejected as submitted. His seven full-suite copies all now fail the suite (M01 at 187 of 190; M14 at 95).
4. All his mutations are kept in the suite (G01 to G23, with G05b and G17b), beside the earlier rounds' R, E and N series and 37 new ones (F01 to F37): 144 mutations, each run as submitted and again with every snapshot table regenerated, where the named rule must still reject it. All 144 pass both runs; the suite reports 190 checks, all passed.
5. Before submission the first reviewer ran 35 fresh graph attacks and 8 contract probes of his own outside the suite. They exposed three defects in his own rebuilt checker (S-02 to S-04, ledger section 1); reading the checker's code exposed a fourth (S-01). Each was fixed and its attack added to the suite. A node-name scan of every graph-node citation in the plans found the stale names of S-05.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| Checker and gate | The checker validates declared dependencies, roles and flows, artifact kinds and producers, permitted outcomes and order, and catches contradictions; the gate enforces them, with acceptance tests for dependencies and order, access, identity, outcomes, and releases and observables | `../plans/shared-rules.md`, 2C item 9 and 2E items 7 and 8 |
| Contract and oracle | `contract.py` is a reviewed snapshot of every declaration plus the constrained policy (roles, flow matrix, operation rules, model operations); the ruling-level requirements, 456 component requirements with sources, independence and non-waiting obligations, port schemas and recipient roles, forbidden reach, crossings, receipts, floors and panel readers live in a hand-written ORACLE that a contract edit cannot weaken | `../plans/workflow.py`, `../plans/contract.py` |
| Requests | A disposition consumes the valid scored record or an independently authorized terminal certificate, is set once, and is never set by waiting; receipts are preallocated, status-free and fixed in schema | 2C item 9; `conversion-track.md` A4.5 and A5 |
| Panels | The steward allocates the selection and audit panels separately; the audit panel and the compared set reach the reserve auditor alone; A4.7 draws a fresh panel and never reads the exhausted one | `conversion-track.md` A1.4, A4.4, A4.7; V row |
| H | Claim, specification, private author, steward screen, admission and confirmation are separate nodes and roles; the broad claim joins its own lineage's score | Rule 11 |
| Training data | Every training context has its own port; on-policy batches are regenerated from that context's own students and screened before reuse; the raw-text arm needs no teacher target or A1.5 | 2C item 9; `conversion-track.md` A3, A4.4, A4.5, A5, A6 |
| Replication | An isolated replicator role and namespace; typed award per claim; replicas stay restricted until release | `conversion-track.md` A6 |
| Qualification | FIRST_QUAL, a private ordered record F2 consumes; T8's direct contrast is measured independently of the anchor, its award open until the guardrails stand | `conversion-track.md` 2B and A5 |
| Map | B4d needs the per-site basis; the released-file gauge is two instances of the one B11 template with their own parity; two floor references per B11; closed obligation universes and contribution inventories; completeness bounded to registered obligations | `map-track.md` B4, B9, B11, B13 |
| Inventory | A closed asset-class schema with four independent states per asset; row statuses rewritten to those states | `inventory.md` sections 1, 1A, 2, 6B |
| Readings | S4's diagnosis is not identification; I44's novelty claim removed | `../specs/s4-damage-map.md`, `../ideas.md` |

## 4. Where the second reviewer was wrong, or partly wrong

1. One of his regeneration modes (M19, all-topology) raised an exception inside his own regeneration helper on a missing scope field, rather than reaching the checker; the checker rejects that mutation by its schema rule in the other two modes.
2. His own section 7 records that his review of 0d7387d was not a full read of the plan. The closure ledger records it as full-read noncompliance for that round; it does not reduce the validity of the defects he found, every one of which held.

## 5. Where the first reviewer was wrong

1. The quiescence rule he wrote closed every waiting request at once, LFM3's included, while it waited for LFM2's receipt (P0-01).
2. He froze only the non-pass edges in the contract, so the pass edges that award trophies could vanish unseen (P1-01), and his mutation replay regenerated too little to test the rules (P1-02).
3. He never validated policy statuses or field lists, so a technical failure could be declared valid evidence (P1-03) and a release port could widen (P0-05).
4. He placed replication and the audit-panel allocation in development and merged the H author with the steward (P0-02 to P0-04).
5. His raw-text route was unreachable and his on-policy recipe had no admitted data path (P1-08), and his released-file gauge skipped parity (P1-09).
6. In his own rebuild for this round he again wrote obligations that could pass vacuously, ignored unknown contract fields and let a producer loop raise an exception instead of a named rejection (S-01 to S-03); his fresh attacks caught these before submission, as the new rule requires.
7. The stale names of S-05 survived several of his rounds of text edits; the node-name scan that found them is now part of his submission check.

## 6. Closure ledger for this round

1. Previous defects resolved: all 24 (P0-01 to P0-06, P1-01 to P1-12, P2-01 to P2-05 and the inventory schema), fixed and tested, awaiting the second reviewer's confirmation.
2. Previous defects remaining: none.
3. Regressions introduced: none found by the accumulated tests or the fresh attacks.
4. Newly discovered defects: five (S-01 to S-05), found by the first reviewer before submission and fixed.
5. Total outstanding defects: none known; all 29 entries await confirmation.
6. Full-read compliance: the second reviewer's round on 0d7387d was not a full read. The first reviewer read every changed passage in context and ran whole-file scans (stale node names, unknown graph-node citations, table columns, name safety, path audit); he did not reread every unchanged line of the plan.

## 7. For the second reviewer's check

1. Confirm or reject each of the 29 ledger entries on this commit, with the test you used.
2. Rerun your scripts and the full suite, and attack the rebuilt checker independently: especially the oracle's sufficiency, the panel readers, the training-data ports and the request and disposition scenarios.
3. Read in full and report your full-read compliance in the ledger's six fields.

## Erratum (consensus 22): the mutation count in item 4

Item 4 counts 144 mutations "beside the earlier rounds' R, E and N series". The earlier series total 83 (consensus 9, item 4), and 25 + 83 + 37 = 145: the suite of this round carried every earlier mutation except N13, whose rejection is logged in the 0d7387d baseline but which appears in no bfb09c9 log. The count of 144, and that all 144 passed both runs, are right; the sentence should have said that N13 was not carried.
