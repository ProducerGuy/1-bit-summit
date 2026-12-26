# Consensus 3: ready to execute

The second reviewer's final readiness review of commit `9aabec0` (`readiness-review-second-reviewer.md`, with `readiness-review-second-reviewer-support/`) approves the merged strategy and the start of foundation work. He asks for local corrections to the execution contract before the model campaigns they affect. Every correction was checked against the plans and adopted.

## 1. How it was checked

1. His `check_workflow.py`, run against the plans at `47622c1`, reproduces his findings. Each absent prerequisite he lists was absent.
2. Each prose conflict he cites was found:
   - map section 3A's old pass rule beside section 3C;
   - map stop rule 4 against B10's early audit of the parent;
   - T6's two-sided wording;
   - the recovery phase saying "training on T, V and D";
   - shared section 3 listing two reserve parts while A1.4 uses three.
3. His arithmetic matches `../plans/shared-rules.md`: 2.926 and 4.559 for single and joint closure power; 3,744, 6,621, 7,487 and 15,252 for widening; 34 and 27 transfer runs.

## 2. Adopted

| His item | Change |
|---|---|
| P0-1, isolation covers the result ledger | Shared rules section 3, rule 9: during a sealed campaign the development repository holds only specifications, safe manifests, opaque identifiers and receipts. An owner-controlled adjudicator applies the frozen branching and trophy rules. Exposure is logged. An H steward allocates fresh panels. The boundary is tested with planted forbidden records before any real benchmark is scored. Evidence is published at the end of the development period. V_audit is used once. Every hand-off carries its data ancestry |
| P0-2, locks and authorizations match the graph | Typed SPEC_APPROVED and RUN_AUTHORIZED records per campaign (section 2C, item 9). Four run authorizations in the graph: pilots, recovery, race and map. D9 moved from F0 to T0 alone. D10 gates MAP-FIRST, D12 gates MAP-WIRING and LFM closure. Recovery gets its own pre-data lock. Reserve and selection locks precede V choices. F1's pilot part no longer waits for F0 |
| P0-3, trophies are not task statuses | `workflow.py` now has 24 trophy predicates separate from 62 tasks. QUAL (a qualifying Qwen recipe) gates F2; T7 needs T4 itself; MAP-M4, MAP-GAUGE, MAP-1BIT and each LFM map trophy stand alone; T6 needs a positive lower bound |
| P0-4, a real state machine | The graph's states now include INVALID_TECHNICAL, which never counts as done and allows a retry, and NOT_APPLICABLE for D8. A finished task is never re-run. Item 9 of section 2C sets the production order: schema, gate checks with negative tests, isolated storage, a replay with dummy artifacts and no model |
| P1-1, runnable loops | Forward-only and retraining ladders split. A4.2 reads the packed floors, not T2's score. The race design generated as an explicit table, with unrun arms listed with their revival trigger. A3 trains on T only. T1a rebuilds the container from parsed records rather than copying the file |
| P1-2, the map's final evidence | Section 3C is the only passing rule. B9 tests every metric and stratum jointly, with residuals outside the 56 sites included. B10 freezes its definitions and needs validated path-role coverage. Stop rule 4 now permits the parent's audit under its approval |
| His two open questions | Ruled as D14 (transfer on the first qualifying Qwen recipe, not waiting for T4) and D15 (each lineage's first anchor, named in F0 and never moved) |

The graph now has 106 nodes and 177 dependencies, with no cycle. Its 27 forbidden and 19 required dependencies are checked, and its 14 failure scenarios pass (`../plans/workflow_check.txt`).

## 3. First reviewer's mistakes, found by this review

1. **The graph contradicted the rulings.** F0 depended on D9, though D9's own ruling gates T0 alone. Dictionary training and recovery selection had no authorization or lock in front of them.
2. **Trophies were attached to task nodes.** One PASS of the confirmation step stood for T4, every rung and T6 at once. So F2 and T7 waited on the wrong things.
3. **A wording error in the last commit.** The recovery phase said "training on T, V and D", against the plan's own rule that V and D are never trained on.
4. **Stale rules left beside new ones.** Section 3A's old pass rule, stop rule 4, the two-part reserve and T6's two-sided wording.
5. **An overbroad claim.** The graph printed that F2 "waits for no map step". It does wait for B1 to B3, the shared byte inventory and rebuild. It waits for no map closure, which was the point.

## 4. Second reviewer

- **Credit.** He ran an independent script against the graph instead of trusting its own checks, and found real gaps. He separated execution state from scientific claims, which no earlier draft did. He kept his recommendations within the rulings already made.
- **Errors.** None found.

## 5. Where both reviewers stand

1. **The plan.** The strategy is approved by both. No further plan review; the next review is of concrete run specifications and the working gate.
2. **Ready now, with no run:** the byte inventory (B1), the codec and its fixtures (A1.2), the ruler build (A1.3build) and the pilot lock (F1p).
3. **One owner action:** installing the isolated evaluator on its own account (D13). It is needed before any counted score, not before the work above.
4. **Odds.** No measurement exists, so neither reviewer changes his odds.

**Erratum (consensus 18).** Filing: in the filed readiness review, a name was replaced by a role (line 156); the text is otherwise as delivered.
