# 1 Bit Summit: independent execution proposal

Base commit: `1629d1a593161762ef58b2db1d8dfae08a4858fb`

Status: proposed replacement plans, 10 December 2026. No training, inference, benchmark evaluation, or repository modification has been performed to produce this package. No trophy is awarded. The current plans remain authoritative until the owner accepts replacements.

## 1. Decision for the owner

Adopt the two independent designs in this package as contenders, not as amendments that must preserve the first reviewer's sequencing. They were constructed from the desired outcomes backward: prove the artifact, find and repair its causal damage, qualify the repair, repeat. Both agents have the same non-negotiable format, ruler, evidence boundaries and six-level map finish. The engineering mechanisms are deliberately different from a fixed sequence of papers or methods.

- `01_SHARED_EXECUTION.md`: mandatory interface, data firewall, release rules, approvals, evidence and run control.
- `02_CONVERSION.md`: Track A. Parent-derived conversion is the primary engineering effort from the start. Recovery from released files is a separate parallel probe, not an entrance requirement. Use an oracle ladder to locate the real constraint, compete on initial states and optimization, and repair measured defects.
- `03_FULL_MAP.md`: Track B. Exact executable graph first, then a causal residual ledger and closure worklist. Build competing explanations only where they reduce an actual unexplained effect. Deliver useful interventions before full closure, without claiming a smaller definition of complete.
- `support/workflow.json` and `support/verify_design.py`: proposed execution graph and executable static/synthetic checks, not a model implementation. `support/verification.txt` is the recorded output. `support/source_manifest.sha256` pins the local source files consulted.

## 2. Why this is a different plan

Conversion is a constrained functional preservation problem, not chiefly a weight approximation problem. A small projection error may damage a rare capability, while a large weight change can be harmless or compensated. We search initialization, discrete optimization, training signal and coordinated compensation independently. We do not let the first viable starting method monopolize the race. The strict representable model is the object being optimized throughout, with soft or relaxed search only as explicitly labelled ways of proposing legal artifacts.

The full map is a causal reverse engineering problem, not chiefly a dictionary reconstruction problem. An exact native ledger is the foundation, not a semantic trophy. A dictionary is one competing representation of a native operator. Unexplained computation is measured by interventions at the actual nonlinear program, not just distance in activation space. We optimize the remaining causal error and the quality of role evidence, then test joint closure. We never equate a reconstruction with an explanation, or absence of a discovered error with proof of completeness.

The two tracks communicate through immutable, scope-limited artifacts. Conversion does not wait for the complete map. The map does not wait for a successful conversion. A partial map can help conversion if its particular causal claims pass validation. It cannot award a full-map trophy. Results on the protected ruler never flow back into optimization or mapping-for-training, even indirectly.

## 3. Source basis and limits

I reopened the exact uploaded commit archive and verified its ZIP comment and integrity. This is not a new exhaustive literature review. The factual basis is the owner's trophy addendum, PLAN.md sections 1A, 1B, 2A and 5 to 8 (targeted reading), docs/ruler-spec.md (read, including the superseding rulings), docs/research/rulings-1-comparison.md and rulings-2-comparison.md section 9 and the latter's section 4B, docs/research/batch-15-comparison.md, and shared-rules.md. I also consulted the trophy definitions in the existing two execution plans to preserve the targets, not to adopt their order. The package contains new proposals, not assertions that these methods have already worked on Qwen. The pinned source register is a local audit trail, not a claim of independent verification of all primary sources cited by the repository.

Both plans are intentionally executable specifications for agents who will build tools. The commands described in them are interface contracts to implement and test, not commands that are already installed. Exact model, data and dependency revisions, actual headers, empirical noise and run sizes will be generated in the named bootstrap steps. The owner must approve the remaining decisions D1 to D5 and any amended trophy interpretation before execution. We do not infer these approvals from this request. Full semantic closure is a genuinely open research objective. It cannot be guaranteed by any finite plan; the maps and trophies explicitly remain open if the tests cannot be met.


## Erratum (consensus 20): what verify_design.py checks

`support/verification.txt`, line 3, records "freeze-before-audit ... verified structurally", printed by `support/verify_design.py`, line 24. No assertion of the script tests it: lines 13 to 18 check that B-close is not an ancestor of A11-confirm, that A11-confirm is not an ancestor of B11, LFM2 before LFM3, A12-f2 before both LFM nodes and baseline and map independence; none tests that A11-freeze is an ancestor of B11. A graph in which the audit no longer waits for the freeze prints the same line.
