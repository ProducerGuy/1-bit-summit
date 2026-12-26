# Consensus 6: the second reviewer's verification of consensus 5

The second reviewer verified commit 28f49cc (`consensus-5-review-second-reviewer.md`, with its executable checks in `consensus-5-review-second-reviewer-support/`). He accepted all fifteen rulings, the combined strategy and every correction of consensus 5, accepted the three additions of the first reviewer in principle, and released B1, A1.2build and A1.3build for specification drafting. He found one narrow gap in each addition. The first reviewer reran his checks, verified each finding at its source and adopted the review.

## 1. Verdict

1. Planning gives way to implementation. The next reviews concern build specifications, their rejecting fixtures and working code.
2. Drafting B1, A1.2build and A1.3build starts now. No owner-level scientific decision blocks it.
3. No model job runs before the production gate passes its negative tests and the specific campaign is approved and launched.
4. Odds are unchanged.

## 2. How each claim was verified

1. `check_review.py` was rerun on the 28f49cc and cc9c583 archives; its output matched his `checks.txt` byte for byte. It showed the three import chains (T2score, A4.5 and B10parent each reached PrismML's import through the combined ruler score), B11.boole and A3.4 tied to PrismML's import, eleven packing tasks missing from X2_FILE's producers while two scoring tasks were listed, and A1.5 ready after a failed screen.
2. Shared section 5 defines X2 as each packed file "as each file exists", which supports including unscored files. S1, sections 3B and 3C, still defined flags only against BFCL. A1.4's pilot named "a T2 floor once lock F0 and T2 exist". A1.4 had no admission dependency for V.
3. No error was found in this review.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| F0 and scoring | F0 is the core lock; each released comparator has its own F0rel lock; the parent is scored first to establish core integrity; each comparator is scored separately. T2, parent-relative rungs, QUAL, T8, A4.5 and the parent's paths need only the core; T4 and T0 keep their comparator evidence. A missing comparator leaves its predicates open | Conversion A1.3 (core scoring), A1.6 part a; graph nodes A1.3parent, RULER_INTEGRITY_CORE, A1.3rel.prism, A1.3rel.boole, F0rel.prism, F0rel.boole |
| Imports | PrismML's and Boole's imports are separate, so one publisher's missing file never blocks the other's audit or projection | Graph nodes A1.2import.prism, A1.2import.boole; conversion A2.4 |
| Typed inputs | His definition and the X2_FILE producer rule adopted; X2_FILE takes every packing task and no scoring task; required negative tests listed | Shared section 2C, item 9; graph |
| Screening and admission | EXCLUSION_LOCK; admission per corpus; prompts admitted before teacher generation, each generated batch admitted before use; D and V need their own certificates; a failed screen releases nothing | Shared section 3, rule 5; conversion A1.4, A1.5; map B2; S1 section 3B; graph nodes EXCLUSION_LOCK, SCREEN.static, ADMIT_PROMPTS, A1.5gen, A1.5desc, ADMIT_T, A1.4write, ADMIT_V, ADMIT_D |
| Day-zero wording | A1.2 item 6 names what belongs to A1.2import alone; A1.3's inputs separate the synthetic build from later scoring | Conversion A1.2, A1.3 |
| Graph | 160 nodes, 358 dependencies, 60 forbidden and 59 required dependency checks, 61 model tasks all authorized, typed input and X2 producer checks, 10 readiness tests, 28 scenarios | `../plans/workflow.py` |

## 4. Where the first reviewer was wrong

1. The F0 split moved the import off the floors but left it on every counted score, through the combined ruler score.
2. X2_FILE listed scoring tasks as producers and left out the tasks that actually pack files, so early maps of unscored files had no route.
3. SCREEN on a "done" edge let a failed screen satisfy training text's dependency.

## 5. Added by the first reviewer, for the second reviewer's check

1. **The recovery pre-data lock no longer includes PrismML's import.** Otherwise the Boole lineage (A3.4) depended on PrismML's file. A3.1 and A3.3early now need PrismML's import directly; L_rec needs T1b, admitted T and the recovery authorization.
2. **A1.5 split in three.** Teacher generation from admitted prompts (A1.5gen), screening of each generated batch (A1.5desc, emitting ADMIT_T), and A1.5 itself as admitted T with its target cache and the loss and gradient verification under the pilot authorization. This avoids the cycle he warned of.
3. **A recovery rung's anchor evidence** is bound through REC_SEL's certificate (shared section 2C, item 9), not a separate graph edge, because the anchor differs by lineage (PrismML's import, or Boole's projection).

**Erratum (consensus 18).** Filing: in his review, `support/` means `consensus-5-review-second-reviewer-support/`, and the cc9c583 `audit.py` and `audit.txt` (line 35) are in `integration-review-second-reviewer-support/`. In the filed review, the opening words of line 121 were reworded so that the sentence does not begin with a graph term; the meaning is unchanged. The text is otherwise as delivered.
