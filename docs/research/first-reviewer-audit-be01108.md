# Audit of commit be01108 by the first reviewer

After consensus 6, the second reviewer recommended moving from planning to build specifications. The first reviewer did not agree that the plan was finished: each of the last three review rounds had found real defects, and two of the three findings of the latest round were defects introduced by the round before it. A plan whose repairs keep creating defects has not converged. This audit checked commit be01108 against the plan's own research, fixed what it found, and added graph checks that would have caught most of it. Every fix below cites the plan text it rests on. Nothing here has been reviewed by the second reviewer yet.

## 1. Defects found

| # | Defect | Introduced | The plan text it breaks | Fix |
|---|---|---|---|---|
| 1 | Recovery training (A3.1, A3.3early) and A1.5's own verification no longer rested on the frozen effective teacher. The ADMIT_T input cut the chain A1.5 → A1.5gen → A1.1 | be01108 | Decision D8: the effective teacher is frozen before any score; conversion A1.5, item 3: the parent writes every target | A1.5 depends on A1.1 directly; a property check now requires it of every teacher-using task |
| 2 | The exclusion lock depended on the finished scorer build, so through D's admission the exact rebuild, A1.1, F0 and all of Track A waited on A1.3build | cc9c583 (SCREEN), carried into be01108 | Shared section 3, rule 5: the lock binds to the ruler's item universe; conversion A1.3, item 5: that universe is the pinned splits, item IDs and counts | New static node RULER_ITEMS (the steward's ruler item manifest); the exclusion lock, F0 and each LFM audit lock rest on it; the synthetic scorer build does not |
| 3 | A1.1 depended on all of X1, the floor included, so receiving the parent waited on the admitted D corpus | 1fdc23f; missed in four rounds | Shared section 5, X1: parity before forward comparison, the floor before any KL screen; conversion A1.1: "X1 ... before any forward comparison"; map B3, item 4: the floor is measured after parity, on D | B3 split into B3.parity and B3 (the floor); A1.1 needs only the parity part |
| 4 | A1.4 builds the KL screen but reached the floor only through A1.1; fix 3 exposed it | 1fdc23f | Shared section 5, X1; conversion A1.4, item 3 | A1.4 depends on B3 directly; a property check requires the floor of every KL-screen user |
| 5 | X5 rested on no file: B10model could run with only the evaluator installed | 1fdc23f | Map B10: "X5: archived generations and audit permission for that exact file" | X5 is a typed input produced by the scoring tasks |
| 6 | Boole's first damage view had no graph node | be01108 | Inventory, section 3: Boole is used by B4d; map B4 | B4d.boole on Boole's own import |
| 7 | The LFM audit lock freezes item IDs but did not rest on the item manifest | cc9c583 | Map B13, item 7 | B13.{family}.lock rests on RULER_ITEMS |
| 8 | A4.6's start certificate existed in the text but not the graph; D12's role lock did not rest on the B3 pilot it is derived from | cc9c583 | Shared section 2C, item 9; decision D12 | START_SEL input; D12_ROLE rests on B3 |
| 9 | Text left behind by the last rounds: A4.5 and the phase A3 preamble still required the full RULER_INTEGRITY; A1.3's and A1.2's pass tests still described one combined result; D14's ruling and A1.6, item 9 still said LFM freezes come "before either is scored"; S1's title, purpose and output still described a BFCL-only pool and its running constraint omitted the steward's context; A2.1, A2.2, A3.3, B2 and B4's dependency lines named superseded nodes | cc9c583 and be01108 | The adopted texts of consensus 5 and 6 | Each line rewritten to the adopted rule |

## 2. Why the graph's checks missed them

The static checks followed dependency chains. A typed input deliberately depends on none of its producers, so every chain through an input stopped there, and a "must depend on" check could pass when it should fail. Defect 1 is exactly that.

`workflow.py` now computes what each node is guaranteed to rest on: its dependencies and, through a typed input, what every one of its alternative producers rests on. Every forbidden and required check uses this. A producer that is a later instance of the same template (A4.7's candidate, confirmed by a new A4.5 instance) is treated as a version chain whose first link is a producer that is not recursive.

Eight properties are now checked across every task, each tied to its source: the frozen teacher (D8), the core ruler integrity (A1.3), admitted T, D and V (shared section 3, rule 5), X1's floor for every KL-screen user (shared section 5), no development task resting on a counted score (shared section 3, rule 9), and D1 and D2 for every model task. The graph is 164 nodes and 373 dependencies, with 67 forbidden and 72 required dependency checks and 45 passing tests.

## 3. Open, for both reviewers

1. **Auditing LFM 1-bit files.** B11 rests on B8.role, a Qwen role certificate. Shared section 2C, item 9 says a Qwen role certificate cannot validate an LFM inventory, and B13 has no role-level certificate. As written, an LFM transfer file cannot be audited against a validated LFM inventory before that family's full closure. The plan needs a family role certificate in B13, or a stated rule that LFM files are audited only after closure.
2. **Not yet audited.** The plan's numbers against every historical research batch (only spot-checked), `trials.md` and `ideas.md` against the current steps, and every inventory entry against the steps that use it.

**Erratum (consensus 18).** Rows 2, 7 and 8, and the cc9c583 half of row 9, were introduced at 28f49cc, not cc9c583: cc9c583's audit (`integration-review-second-reviewer-support/audit.txt`) has no SCREEN and tests only D12, and those changes are listed in `consensus-5.md` (lines 22 to 34) and checked at 28f49cc in `consensus-5-review-second-reviewer-support/checks.txt` (lines 40 to 48).
