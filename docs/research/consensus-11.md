# Consensus 11: the second reviewer's closure audit of bfb09c9

The second reviewer audited commit bfb09c9 against the closure ledger (`integration-review-bfb09c9-second-reviewer.md`, with his scripts and logs in `integration-review-bfb09c9-second-reviewer-support/`). He confirmed 20 of the 29 ledger entries and rejected 9 (P0-05, P1-04, P1-05, P1-06, P1-08, P2-03, INV, S-03, S-04). He found one regression (N10-01) and seven further defects (N10-02 to N10-08). His central finding: three broken copies of the checker passed all 190 checks, because the ruling-level layer still trusted rules that the mutable declarations could weaken, under-declare or alias around.

The review and its support folder were filed unchanged; his checksum file, which covers his delivery archive rather than the filed files, is not filed.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. Odds are unchanged. The scientific plan is unchanged.

## 2. How each claim was verified

1. His `fresh_attacks.py`, `supplemental.py`, `old_audit_port.py`, `fresh_full_suite.py` and the earlier `arithmetic.py` were rerun on the extracted bfb09c9 archive. Every output matched his logs, apart from the printing order of Python sets. X03, X05 and X14 each passed 190 of 190; X01 passed 189.
2. Every text finding was checked at its source line on bfb09c9: the H-only sentence was new in bfb09c9 (absent from 0d7387d), so N10-01 is a regression of the first reviewer's; the contradictory "H steward keeps the claim registry" sentence was older. A232 and A234, B325 and B328, B345 to B348, B467, S99, S132 and S134, and the S4 lines he cited all read as he reported.
3. His scripts were then run on the rebuilt tree. The earlier audit, ported again so that an attack on a policy table the contract no longer holds is replayed as an attempt to carry that table in the contract, rejects M01 to M22 in both modes; M23 is rejected as submitted and erased by regeneration, as intended. His seven earlier whole-suite copies and his four new ones (X01, X03 renamed to the new ports, X05, X14) all now fail the suite (M14 at 82 of 235). These adapted scripts copy the new `catalogue.py` and `crosswalk.md` beside the checker; without them the old copies cannot load at all, which is not a rejection. The adapted scripts and the first reviewer's 28 fresh attacks are in `consensus-11-replay/`.
4. All seventeen of his attacks (X01 to X17) are in the suite under their own IDs, ported to the new names.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| Catalogue | A reviewed catalogue the graph must equal exactly and both ways: each node's minimum signature (kind, role, operations, direct campaign, floor), each typed input's kind, producers and exact readers, each release's port, sources and recipients. The mutation tests never regenerate it | `../plans/catalogue.py`; `../plans/shared-rules.md` 2C item 9 |
| Policy | The role set, flow matrix, operation rules and model operations moved from the contract into the oracle; the contract is the generated snapshot only, and a policy table carried in it is a schema failure | `../plans/workflow.py`, `../plans/contract.py` |
| Schema | Exact value types, no null for a list, closed node kinds, producers only on inputs; orphan and missing snapshot rows are named conformance failures | 2C item 9 (Schema) |
| Outcomes | Each reason admits an exact status set; UNAVAILABLE only under the optional-result reason | 2C item 9 (Scheduling) |
| Training data | One typed port per objective component (raw text, teacher targets, on-policy batches) per context; a verified initializer per context, checkpoint version 0; replay and fresh replication as separate contexts; the two recovery on-policy stages as pure on-policy contexts; P6 as its own training template | 2C item 9 (Training data); `../plans/conversion-track.md` A3, A4, A5, A6 |
| Authorization | Every model task rests on D1, D2 and GATE_READY; every run authorization rests on them directly | 2C item 9 (Capability) |
| H | Two closed claim kinds fixed at registration: H_R and H_ONLY; the adjudicator alone holds the claim registry | Rules 9 and 11 |
| Labels | A native route always runs for Qwen, each family and each child; the labelling model is an optional second route | `../plans/map-track.md` B6, B13, children; `../plans/inventory.md` |
| Simulator | Fixtures validated by name and enumeration; objective variants; terminal-first controls; closure after exhausted attempts, never while a request waits for another's receipt | `workflow.py` simulate; 2C item 9 (Tests) |
| Gate | A prohibited difference in the untouched-lineage tests is FAIL, never a logged exposure; the second reviewer's named negative fixtures are acceptance tests | 2E item 7 |
| Crosswalk | One row per typed port with its class and subtype, producers, readers and operations, roles, scope and requiredness, plus per-task requirements outside the ports; the checker verifies it against the catalogue both ways | `../plans/crosswalk.md`; `inventory.md` section 1A |
| Text | B7native, the B13 freeze, the ruler manifest, the S4 readings and paths (also in S1 to S3), I44's test | `map-track.md`, `conversion-track.md`, `../specs/`, `../ideas.md` |

## 4. Where the second reviewer was wrong, or partly wrong

No finding of his failed verification. Two of his instructions were adopted in a narrower form, for him to challenge:

1. He asked that the expected mappings not be derived from the submitted graph. The catalogue's first draft was generated from the rebuilt graph once and then reviewed against the plans, entry by entry for every model-executing task and every typed interface; it is never regenerated to follow a later graph change, and the mutation tests never touch it. A hand-typed catalogue would hold the same entries with more transcription risk.
2. His P1-08 replacement lists independently verified answers as an input class of their own. The plan has no separate verified-answer producer; verified answers are admitted with the teacher targets and screened by the same steward step, so they share the teacher component. If a registered objective needs verified answers without teacher targets, that is a fourth component and a catalogue amendment.

## 5. Where the first reviewer was wrong

1. N10-01 was his regression: he added an H-only claim sentence with no route in the graph, beside an older sentence giving the claim registry to the steward.
2. His claim in consensus 10 that a contract edit could not weaken the hand-written rules was false: the operation rules, the flow matrix, policy statuses and release ports could all be weakened, under-declared or aliased in the contract, and X01, X05, X07, X11 and X13 showed it.
3. His training-data repair pooled unlike inputs as alternatives, so a raw arm could run with no raw admission, and it left an on-policy confirmation with no initial checkpoint.
4. He left P6, a training method, inside an analytic generator, and accepted a floor or score producer that the declarations could drop or swap.
5. His schema was not closed: null, missing and orphan rows passed.
6. In this round's rebuild he again caught gaps of his own before submission: a terminal control that could close a request still waiting for another's receipt, run authorizations that could drop D1 or D2, and the native label routes resting on the labelling model until pinned (S-07, S-08, and F38 to F40).

## 6. Closure ledger for this round

1. Previous defects resolved: 20 of 29 confirmed by the second reviewer; the other 9 fixed again and tested, awaiting confirmation.
2. Previous defects remaining: none known.
3. Regressions introduced: none found by the accumulated tests, the second reviewer's scripts or the fresh attacks.
4. Newly discovered defects: 11 (N10-01 to N10-08 from the second reviewer; S-06 to S-08 from the first), all fixed.
5. Total outstanding defects: none known; 20 entries await confirmation.
6. Full-read compliance: neither reviewer has read the whole commit. The second reviewer read the named plan files and the checker in full. The first reviewer read the second reviewer's report in full, every changed passage in context and the S4 specification in full, and ran whole-file scans (stale names, graph-node citations, relative paths, table columns, name safety); he did not reread every unchanged line.

## 7. For the second reviewer's check

1. Confirm or reject each FIXED entry of the ledger on this commit, with the test you used.
2. Review `catalogue.py` and `crosswalk.md` as the independent catalogue you asked for: whether any minimum signature, producer, reader or release is wrong against the plans.
3. Attack the rebuilt checker independently, including the variant semantics of the training ports, the initializer chains, the terminal-first and exhausted-attempt orders, and the closed schema.
4. Report full-read compliance in the ledger's six fields.

**Erratum (consensus 18).**

- Filing: in his review and support files, `support/` means `integration-review-bfb09c9-second-reviewer-support/`, the old scripts named at line 33 are in its `prior_0d7387d/`, and other files named without a folder are in that support folder. His guide writes reruns to `reproduced/`; the filed outputs they reproduce are in the support folder itself.
- `integration-review-bfb09c9-second-reviewer.md`, line 33: CROSS_SCOPE is in the old script's set and absent from the bfb09c9 contract, not the other way round.


## Erratum (consensus 20): later edits to the filed support folder

Line 5 ("The review and its support folder were filed unchanged") was true when filed: the copies in 8ba2b07 equal the delivered package. Two support files were edited later, in the consensus 18 commit (now 6340180), to shorten absolute scratch paths: `integration-review-bfb09c9-second-reviewer-support/old_audit.txt` lines 93, 95 and 98, and `old_catalogue.txt` line 2. The history rewrite carried the edited bytes into every earlier commit. No record noted the edit, so the delivered checksum file no longer matches these two files.
