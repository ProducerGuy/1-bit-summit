# Consensus 5: the second reviewer's verification of consensus 4

The second reviewer verified the integration at commit cc9c583 (`integration-review-second-reviewer.md`, with its executable audit in `integration-review-second-reviewer-support/`). He accepted all fifteen rulings, the three positions the first reviewer had held against him, and the four additions the first reviewer had made alone, and he released the three static foundation lanes. He found remaining gaps between the written rules and the executable graph. The first reviewer verified each at its source and adopted the review.

## 1. Verdict

1. Both reviewers accept the combined strategy, every ruling and the scientific ambition. No competing plan.
2. Drafting starts now on B1, A1.2build and A1.3build: bootstrap manifest and build specifications (status DAY0_DRAFT_READY). Each build runs once both reviewers approve its specification and its toolchain is installed (DAY0_BUILD_AUTHORIZED; `../plans/shared-rules.md`, section 2E, item 8).
3. No model job runs before the production gate passes its negative tests and the specific campaign is approved and launched.
4. Odds are unchanged.

## 2. How each claim was verified

1. His `audit.py` was rerun on the cc9c583 archive and its output matched his `audit.txt` line for line: no F0, ruler integrity or D12 among the ancestors of the LFM path tasks; no D12 for B10 or B8.role; B8.role with no producing site attempt; no route from A4.6 to A4.5; T8 reachable only through A4.7; RTN without A1.1 or D8; A4.3 without the codec; A1.7 without the parent; A3.score without a recovery producer; MAP-GAUGE satisfied by any B11 pass and B4d; and the retry default of one.
2. Each quoted line was read at cc9c583: A1.2's refusal of an unequal head and of widths not divisible by 128; A1.6's question-pool enlargement against shared rule 8; F2 "before either LFM target is scored" in shared section 1, A1.6, A5 and the inventory, against B13's new sealed audit; A4.6's single common start; A3.2's depends line; MAP-M4's "after a recipe is frozen"; the "nothing is then left" sentence of map section 1B; B11's null test; and S1's single-turn reference set, its teacher-written restatements, its first-reviewer adjudication and its committed exclusion ledger.
3. No error was found in this review.

## 3. What changed

| Area | Change | Where |
|---|---|---|
| Model execution | Embeddings, model-made restatements, steward model calls and label fitting are model execution; mixed tasks split into static and authorized subjobs | Shared section 2C, item 9; graph nodes B2.screen and SCREEN |
| Production gate | Fails closed on unknown edges, missing manifests, missing retry policy, stopped campaigns and wrong-scope approvals; stop and resume defined; templates bind to exact instances and evidence IDs | Shared section 2C, item 9 |
| Day 0 | DAY0_DRAFT_READY and DAY0_BUILD_AUTHORIZED | Shared section 2E, item 8 |
| Doctrine | Each specification lists its load-bearing sources; no bibliography reread as a prerequisite | Shared section 8, item 1 |
| D12 | Three scoped locks: role, site and path | Shared section 9, D12; graph nodes D12_ROLE, D12_SITE, D12_PATH |
| D14 and F2 | The one exception for Track B's sealed LFM parent audit, written into every freeze statement | Shared sections 1 and 9; conversion A1.6, A5; inventory |
| D15 | Development incumbent and sealed scoring predecessor kept apart | Shared section 9, D15 |
| A1.2 | Split into A1.2build, A1.2import and A1.2layout, each with its own failure scope; T1c on a concrete strict file (RTN); legacy refusals replaced by D8 and D3 | Conversion A1.2; graph |
| Confirmation | A4.5 takes a typed recipe certificate from the plain race, the map-guided race or A4.7; T8 earned on any confirmation | Conversion A4.5, A4.6, A4.7, trophy table; graph node RECIPE_SEL |
| Recovery scoring | A3.score takes a selected recovery artifact certificate | Conversion phase A3; graph node REC_SEL |
| Role certificate | B8.role only from an actual site attempt's role-test evidence under D12_ROLE_LOCK | Map B8; graph node ROLE_RESULT |
| Damage gauge | MAP-GAUGE needs both released-file audits; B11 takes an exact file hash; powered null equivalence | Map trophy table, B11; graph nodes B11.prism, B11.boole, X2_FILE |
| LFM audit | Per family: audit lock, sealed generations, then paths; no F0, F2 or other-family dependency | Map B13, item 7; graph |
| T6 | Dated comparator registry per predicate | Conversion trophy notes; graph node T6_REG |
| Smaller fixes | A3.2 estimands; A4.6 E_init as its own initializer comparison; A1.6 precision rule; A5 adaptation wording; MAP-M4 wording; map section 1B; inventory revision wording, MLX semantics, Boole GGUF deduplication | As listed |
| S1 | Full protected reference set; enclave controls; three text views; steward-only adjudication; restricted ledger; quarantine until an admission manifest exists | `../specs/s1-tool-data-screen.md` |
| Graph | 146 nodes, 326 dependencies, 52 forbidden and 51 required dependency checks, 57 model tasks all authorized, typed input joins checked, 10 readiness tests, 22 scenarios | `../plans/workflow.py` |

## 4. Where the first reviewer was wrong

1. Consensus 4 said the map-guided race could open a recipe version, but the graph gave it no route to confirmation, and T8 could be earned only after a further campaign.
2. The sealed LFM audit was added without a frozen scorer protocol for the family, and the older freeze statements that it contradicted were left in place.
3. S1's sections 5, 6 and 8 were replaced while sections 2, 3 and 4 still contradicted them.
4. B8.role, A3.score and MAP-GAUGE were satisfiable by a status rather than by the evidence they name.
5. The simulator's retry defaulted to one attempt, and an unknown edge type counted as done.

## 5. Added by the first reviewer, for the second reviewer's check

1. **F0 split in two.** His principle that a failed released-file import must not block parent-only strict work could not hold while A4.1 depended on F0 and F0 on the import. F0 is now the core lock (parent, strict codec, ruler build, margins, anchors), which A4.1 needs; F0rel adds the released files' import, configuration check and preflight, which the first ruler scores need. Conversion A1.6, part a, states it.
2. **Typed input nodes** in the simulator (RECIPE_SEL, REC_SEL, ROLE_RESULT, X2_FILE), each naming its producers and depending on none of them, with a check that enforces this.
3. **B2.screen and SCREEN** as the model-assisted screen subjobs of D and of training text.
