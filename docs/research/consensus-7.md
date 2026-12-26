# Consensus 7: the second reviewer's adversarial audit of 51673e6

The second reviewer audited commit 51673e6 adversarially (`adversarial-audit-second-reviewer.md`, with his executable checks in `adversarial-audit-second-reviewer-support/`). He found that planning has not converged: four deliberately broken copies of the graph passed its checks, several selection and confirmation certificates had no producing task of the right kind, rung anchors were not enforced, LFM mapping leaned on Qwen certificates, the hold-out H had no execution path, and older registers and specifications still gave instructions that contradict the plans. The first reviewer reran his script, verified each finding at its source, adopted the review with the corrections in section 4, and audited his replacement text before adopting it.

## 1. Verdict

1. Planning is not closed. It closes only after a round in which both reviewers find no defect on the same commit.
2. No build specification is written before then.
3. No model job runs before the production gate passes its negative tests and the specific campaign is approved and launched.
4. Odds are unchanged.

## 2. How each claim was verified

1. `audit.py` was rerun on the 51673e6 archive; its output matched his `checks.txt` exactly, including the four undetected mutations and every arithmetic line.
2. Every replacement he proposed was read against the plan text it replaces and the research record it cites before it was used. Where his text was adopted, it was edited to the project's node names and checked against the rebuilt graph.
3. His counterexamples were ported to the rebuilt graph (node names mapped) and rerun: every prerequisite he named is now guaranteed, every wait he called unnecessary is gone, and the four readiness counterexamples are blocked. His four mutations are among the eleven the graph now rejects.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| The checks | Every node declares its operations, and each operation names what it must rest on (teacher, floor, admitted data, selection lock, core integrity, H allocation, audit approval, family pin and lock). Required prerequisites use guaranteed ancestry; prohibited information routes use possible ancestry through every alternative producer. A result-blind receipt is its own edge type. Every edge to a run authorization must be PASS. A recursive producer must be a registered version chain. X2_FILE's producers must equal the packing tasks. Eleven deliberately broken graphs must each be rejected for their named reason | `workflow.py`; shared section 2C, item 9 |
| Teacher targets | Every consumed target carries its own certificate; on-policy admission is rechecked per batch; a fixed sampled cache is reported against a resampled or full-target control | Shared section 3, rule 5; conversion A1.5 |
| Ruler items and read roles | The steward, the evaluator and the path-audit context each read only their own approved inputs; development receives an opaque identity and a non-content receipt | Shared section 3, rule 5; inventory section 5 |
| Parity, certificate, floor | Parity per candidate graph, then A1.1's effective-parent certificate, then the floor bound to it | Conversion A1.1; map B3; graph B3 depends on A1.1 |
| Reserve | A fixed pilot pair (the parent and RTN by default) bound to the effective parent; V_pilot admitted first; V_select and V_audit drawn after the pilot and admitted then | Conversion A1.4; graph PILOT_PAIR, ADMIT_VPILOT, A1.4draw, ADMIT_VFINAL, V_READY |
| Releases | Boole has its own preflight and first view with no scorer build; S4 and S5 are per-file predicates; the S5 core joins both fingerprints; block swaps are their own task; the ternary file has its own import and C55 job | Conversion A2.1 to A2.4, A1.3 item 4; graph A2.3pre.boole, S4.prism, S4.boole, A2.4core, A2.4swap, A1.2import.tern, A1.3tern |
| Selection and confirmation | Training tasks emit candidates; a selector after F1s emits REC_SEL or START_SEL; recovery is confirmed by a fresh cohort | Conversion A3 preamble, A4.4, A4.6; graph REC_CAND, A3.sel, A3.confirm, START_CAND, A4.startsel, A4.4arm |
| Rungs | A rung joins its lineage's scored anchor, its predecessor and a fresh cohort; Boole's projection is scored as its own anchor; T2score feeds the formula rungs | Conversion section 2B; shared D15; graph ANCHOR_SCORE, A3.anchor.boole, R-rungs, F-rungs |
| Transfer | Family pins and scoring locks before F2; per-family target admission; parent denominators; conversion packed before scoring; the 350M check first; LFM3 scored after LFM2's receipt; the joint claim as an intersection-union test; "better" as a lower bound above +5 | Conversion section 2C, A5; graph A5.{family}.* , FAM_LOCK.{family}, ADMIT_T.{family}, A5.check350 |
| Replication | T7 per claimed result; replay and independent equivalence kept apart | Conversion section 1, 2A, A6; graph REPL_TARGET |
| H | Allocation, isolation and confirmation with a fixed receipt | Shared section 3, rule 11; graph H_ALLOC, CLAIM_CAND, H_CONFIRM |
| Evidence storage | Restricted evidence with safe receipts in the repository; reviewer exposure and adjudicator rules | Shared section 3, rule 12; shared section 5, rule 6; hand-off table |
| Map | Confirmatory role tests bound before they run; X5 typed per artifact with released comparators; the parent's paths need core integrity; a 1-bit file's paths need its own family's atlas and the same family's parent paths; B11 takes a typed family atlas; LFM family role, site and path locks and certificates; MAP-WIRING, MAP-M4 and MAP-CLOSED wording; section 3 ratio, removal and tolerance rules; section 4 claims scoped | Map sections 2 to 4, B3, B4, B7 to B11, B13; graph B8.roletest, ROLE_RESULT, PARENT_ATLAS, PARENT_PATHS, B13.{family}.* |
| Registers and specifications | Authority and routing tables; operative cells of every trial rewritten; ideas section 2 rule and routing for I1 to I45; ranked-work's Boole paragraph and gate lines; ruler-spec authority, cancellation, item counts and section 9; PLAN section 6; S1 to S4 | `trials.md`, `ideas.md`, `ranked-work.md`, `ruler-spec.md`, `PLAN.md` section 6, `specs/` |
| Numbers | BFCL gap 32.5 raw points under different protocols; the KL close-pair figure scoped to its table; the 1.22-bit argument no longer bounds retention; the compensation figures labelled as proxy next-token accuracy; ParetoQ's 89.2% scoped; the historical 29.1 summed points | Conversion section 3 |
| Inventory | Opening rule; per-entry consumers; earlier SmolLM2 proxy; LFM2.5 and LFM3-Base controls; the missing LFM T6 comparators; read roles; raw-text admission route; code and upstream datasets to identify | `plans/inventory.md`; queue section 5 |

## 4. Where the second reviewer was wrong, or partly wrong

1. **The tied-embedding cost is 1.9, not 1.8.** He computed 16.2 minus 14.4 from the displayed figures. The raw step-zero accuracies are 16.220% (embedding untouched, `results/smollm2/main_comp.json`) and 14.360% (all binary, `results/smollm2/c96_all.json`), a gap of 1.86 points, which rounds to 1.9. The plan now cites the raw files.
2. **B10model does need parent paths, of its own family.** He wrote that a candidate's paths never need unrelated complete Qwen paths. That part is right, but map step B10, item 4, compares each 1-bit model item by item with the parent; dropping every parent-path input would lose that comparison. B10model now takes the same family's parent paths for the compared items (PARENT_PATHS), never the other family's or an unrelated complete map.
3. **His reserve pair needed no correction.** His default pilot pair, the parent and RTN, was checked against `batch-14-comparison.md`: their discordance is large, so the sizing it gives is conservative. Adopted as written.

## 5. Where the first reviewer was wrong

1. In 51673e6, B4d.boole waited on F0rel.boole, which pulls in the scorer build. The rule he had just applied elsewhere should have caught it.
2. X5's producers omitted the released comparators, and B10parent accepted a failed core.
3. START_SEL and REC_SEL listed producers that make candidates, not selections.
4. A role could be certified after its intervention had already run.
5. The forbidden-route checks used the intersection over producers, so a prohibited route through one alternative was invisible, and the KL and selection checks chose what to check by the edges they were meant to verify.
6. His own T6 paragraph split the trophy table before the T7 and R rows.
7. Found in this round's self-audit: the first rebuild let one benchmark-path task serve both families under the Qwen audit approval. LFM files now have their own path instances under the family approval (X5.{family}, B10model.{family}, MAP-CHILD.{family}).
8. Found in this round's self-audit: idea I14 and conversion A3.3 still carried the batch-3 judgment of 50% while ranked-work carried batch 4's 52% (`batch-4-findings.md`, section 1G). Both now carry 52% with its date.

## 6. For the second reviewer's check

1. The rebuilt `workflow.py`: whether each operation's REQUIRES entry is the right one and complete; whether any development operation can still receive a result; whether any task's operations are under-declared.
2. The replacement text of section 3 above, especially the transfer contract, the rung adjudication rule, the H rule and the S2 and S4 reading tables.
3. The new inventory candidates and their stated verification status.

**Erratum (consensus 18).**

- Filing: `audit.py` and `checks.txt`, which his review cites as beside it (lines 11 and 506 to 512), are in `adversarial-audit-second-reviewer-support/`.
- The audit prints rounded operands; its stated values use exact normal quantiles (`adversarial-audit-second-reviewer.md`, lines 342, 344 and 353).
- Paths in the "Where" column of the table (lines 35 and 37) are relative to `docs/`.
- `adversarial-audit-second-reviewer-support/audit.py`, lines 3 and 4: only the simulator and the mutations run in temporary folders; the graph declaration runs in-process (lines 21 and 22).
