# Consensus 18: the first reviewer's full read of ed8ba1e

The first reviewer read every file of commit ed8ba1e, 790 of 790, before handing the next commit to the second reviewer, so that the defects a full read finds are found and repaired first. The read was split into 37 partitions, each read line by line, and three sweeps across files; five verification passes then reproduced every finding; a consolidation merged them into one list; the plain defects were repaired in six file groups; six adversarial reviewers checked the repairs; a correction round fixed what they found; three more reviewers then read the corrected tree, and a second correction round fixed what they found; a final review of the tree after that round was followed by a third correction round. The design-level defects were not built: they are set out for the second reviewer in `design-questions-consensus-18.md`. The repairs are in the commit that files this record.

This round's defects are numbered FR-001 to FR-339. The prefix keeps them apart from PLAN's checklist rows C1 to C165. Each fixed defect is listed in section 4 with its test, each design item in section 10, and the closure ledger (`../plans/closure-ledger.md`) records them as entries S-12 to S-37, in the reopened entries, and as open design entries.

## 1. Verdict

1. Planning is not closed. It closes only on a round in which both reviewers find no defect on the same commit, each with a full read, and the owner acknowledges it.
2. No build specification is written before then.
3. No trophy definition or recipe changed. Odds figures changed only where the text misstated its own source: repair-candidates rank 1 now gives 51% overall and B about 85% likely, as its section 2A does (FR-165), and the S2 reading rows start from ranked-work's 55% (FR-080). The plain repairs correct text, citations, figures, the checker and its tests, and the verifiers. None changes a measured result; where a figure was misstated, the text now gives the value the committed outputs hold. The design items, which would change the checker's mechanisms, nodes or locks, are not built.
4. The second reviewer's read of the repair commit is next.

## 2. How the read was done

1. **The frozen tree.** ed8ba1e, read only from a frozen copy; every script ran on scratch copies.
2. **Partitions.** 37 readers: 27 over the archive (the records in this folder) and 10 over the operative files (the checker in three parts, the catalogue and inventory, the shared rules and map track, the conversion track, PLAN in two parts, the registers, specifications and README, the scripts and results). Each wrote a coverage ledger of line ranges; together they cover 785 files line by line. The other 5 files are generated (`contract.py`, `contract.sha256`, `crosswalk.md`, `workflow.json`, `workflow_check.txt`); each was regenerated from the frozen sources and is byte-identical to the committed file.
3. **Sweeps.** Every accepted correction in the consensus and comparison records (435) searched across the operative files; every operative citation of a research record (763) opened and compared; every change the second reviewer requested in the filed reviews (459) checked against its consensus record and the current text.
4. **Verification.** Five passes (checker design, checker code, plans, PLAN and scripts, archive) reproduced each of the 426 reader findings, merged duplicates, and measured the options for each design question.
5. **Consolidation.** 332 defects: 305 plain (22 blocking, 283 minor) and 27 design (15 blocking, 12 minor). Two owner rulings raised severities (section 3).
6. **Repair.** Six file groups: the checker (with the catalogue and the generated files), the plans and specifications, PLAN and README, the registers, the scripts and results, and the archive. Each repair was checked in the working tree before it was made, and each changed test was shown to fail with its rule removed.
7. **Adversarial review.** Six reviewers, one for each of five scopes plus a regression reviewer, read every hunk of the patch against the frozen tree and the sources and reran the replays. Every problem they found in the repairs, or left by them, was verified in the working tree and fixed in a correction round, or sent to the second reviewer where it needs a ruling (FR-333).
8. **Review of the corrected tree.** Three reviewers read a frozen copy of the corrected tree: one every change of the correction round outside the records, one the records (this record, the design file and the closure ledger), and one the replays, the changed scripts, the dates, and a scan of every file. Every problem they found was verified in the working tree and fixed in a second correction round (section 4I), or set out for the second reviewer where it needs a ruling (FR-334). Two final reviewers then read the tree after the second correction round, one its replays and changed scripts, one every change, the records, the dates, and a scan of every file; the problems they found were verified in the working tree and fixed in a third correction round (section 4J).

## 3. Rulings applied

**Owner rulings.**

1. Plain defects are fixed now. Design items, which need a new checker mechanism, node, role, lock split or port, a new registry or a choice the plan text does not make, are not built; they go to the second reviewer first (`design-questions-consensus-18.md`).
2. Ruling 3: the citations of batch-15-findings sections 1G and 1D as specifications are blocking (FR-064, FR-086, FR-202), because an operative row named a forbidden procedure as its source.
3. Ruling 4: a PLAN passage that contradicts an owner ruling is blocking: ternary as a goal and a rung (D4, FR-091), the LFM targets shown as owner choices (D3 item 3, D14; FR-092), the 80%-power figures and the 7.85 rule (D3 and the statistical rules; FR-096), C55's seed rule (rule 7; FR-123), PLAN section 1 (D7; FR-116), C142 (D14; FR-084), C143 (D3, D5, D6; FR-085), and C107 and C124 (D2; FR-089).

**The first reviewer's rulings during the repair.**

1. The T8 seed-count alpha goes to the second reviewer; the numbers stay (FR-333).
2. The two published runs of the released 1-bit model are described the same way in every operative place: two runs set up separately, both stating the same harness version (EvalScope 1.4.2) and PrismML's settings, and the cause of the score difference not established (`../plans/shared-rules.md` D9, `../plans/conversion-track.md` section 3, `../ruler-spec.md` section 5).
3. The D5 and D15 Blocks lines are rewritten to the current graph by simulation, as the others were; they change again if the second reviewer adopts the F0 split (FR-325).
4. A ternary clause uses D4's own words: a ternary file is scored only as a labelled comparator where row C55 needs it. No clause adds a rule D4 does not make: a ternary stage built by our own recipe is admissible only as an unscored step inside a binary candidate.
5. A committed log of a model run is not edited; `../../results/smollm2/README.md` says how to read it.
6. The directive ledger states which dates its rows carry.
7. The init_cert subtype is pinned by the agreement of the catalogue and `../plans/inventory.md` 1B. A coordinated edit of both is a plan amendment made in the text, lawful by the plan's own standard, not a defect.
8. I8 stays an open idea until S2's full table, with its closing criterion from S2 section 7 (FR-174). The consolidated list asked for it to be moved to the register's closed section, which does not exist.

## 4. What changed

Each line gives the defect, where it was repaired and its test. "Text" means the changed line was read against the cited source or rule, and a search for the old wording finds nothing.

FR-102, FR-189, FR-199, FR-200, FR-201 and FR-208 are closed by the owner's decision.

### 4A. The checker, the catalogue and the generated files

Blocking:

- FR-001 (S-12). Unknown node names ended `full_check` in an exception and `simulate` read unvalidated input. A referential stage in the schema check names each unknown node once before anything reads it; `simulate` runs the schema and cycle checks first. Test: mutations U01 to U05 and the U check; fixtures FX-U01 to FX-U07 and FX-CYC; "A malformed oracle or contract row is exactly one named schema error, never read" (172 cases with those of sections 4I and 4J).
- FR-002 (S-13). The registered-vocabulary test read no consumer and never opened `shared-rules.md`. It now reads `inventory.md` 1A and `shared-rules.md` section 2C, item 9 and compares each conditional decision with its exact consumers. Test: P1-08 3B (both checks); a consumer removed from a scratch `shared-rules.md`, or the sentence deleted from a scratch `inventory.md`, gives a named failure.
- FR-016 (S-14). Three strict-file writers did not rest on T1b. Graph edges A2.4, A6.fresh.T4 and A6.replay.T4 to A1.2layout; REQUIREMENTS G25 to G27. Test: truth tables; with A1.2layout failed the three are unreached.

Minor (S-31):

- FR-003. A rejection containing a checker crash counted as named. `full_check` stops its second layer on a producer loop, and the mutation loop requires no exception in either layer. Test: 219 of 219 mutations, none with an exception (E01, E10, F24 included).
- FR-004. CONTRACT_ONLY held members that did not need it, under false comments. It now holds the edits regeneration erases or rebuilds (G23, X14 to X16, Y11 to Y14, F33, U03), keyed on the test ID. Test: the mutations pass; with G23 removed from the set, G23 fails.
- FR-005. Tests that could not fail for the reason their label states. INV 3D adds every foreign operand (33,017); the truth tables run on H_R and H_ONLY control schedules; the history matrix gains an owner stop, so 64 of its 768 histories reach the later-candidate branch, and that branch's oracle now names the earlier version's issued candidate; the "no admitted data" scenario blocks the confirmation ports themselves; the LFM3 halves of three scenarios are asserted; the status regression requires OPEN_ROLES to be exactly {dev}; every negative scenario's consumer must be reached on its control (77). Test: a planted break of each property fails.
- FR-006. Refusal tests accepted any refusal. Every rejected fixture asserts its refusal's text; mutation expectations name their node or edge; G12 and G17b gain graph halves; the crosswalk changes C01 to C04 are judged by the crosswalk comparison and CA-E19 and CA-E35 by the vocabulary rule; FX-S06 is rebuilt so that only the check made before the run can refuse it, and a comment says why both sites of that rule are needed; FX-L6 (the same fixture as FX-K10) and a graph copy of G04 (the same as R08) are removed. Test: with each fixture's first refusing line switched off, no fixture passes; every mutation's expected text matches messages from one emitting line.
- FR-007. Test IDs were reused for different tests. Every test has an explicit ID: FX- for rejected fixtures, CA- for catalogue amendments, RV-eb08246- for the copies of the eb08246 review's mutations, N11-01b and N11-01c. A reused ID stops the suite by name before anything is written. Test: 449 IDs (with crosswalk change C05, section 4I), none repeated; a planted duplicate fails.
- FR-008. A diverging explicit recipe was accepted when its consumer was blocked. A check after the run compares it with the issued key. Test: FX-KEY1 to FX-KEY3 refused; the matching recipe, and a replica recipe whose award was never issued, accepted.
- FR-009. The award fixture parser accepted "v01" and crashed on a non-ASCII digit. Test: FX-AW1 to FX-AW3, each "an invalid award fixture".
- FR-010. Oracle row modes and duplicates were unchecked, a message blamed the candidate, and printed counts counted rows. Unknown modes and duplicate rows are schema errors; the selector with no profile is named once; the counts are distinct obligations (425 requirements, 144 independence, 12 no-wait, 45 absence, an absence checked as both). Test: the malformed-row checks; "A confirmation whose own profile is removed is named once, as the selector with no profile".
- FR-011. The exit status rested on assert, and `workflow.json` was written before the checks. A failing run prints a summary, writes nothing and exits 1, also under `python3 -O`; a passing run writes `workflow.json` through a temporary file. Test: copies with a renamed heading or without `inventory.md` exit 1 with named failures, no traceback and `workflow.json` unchanged.
- FR-012. The crosswalk said every training task's initializer is version 0. The crosswalk sentence, INIT.race.armN's description, two docstrings and the init_cert subtype (catalogue and `../plans/inventory.md` 1B, the same words) allow a later certified version registered in LATER_INITS. Test: the crosswalk byte comparison and the 1B vocabulary check.
- FR-013. A checker message stated the reverse of its rule. Test: R21 with "must not wait for Track B work".
- FR-014. Parsing the plan texts raised instead of reporting, and two guards were dead. Test: as FR-011.
- FR-015. Dead `if False` branches. Removed; G18 and F02 expect the messages those branches held. Test: the mutations pass.
- FR-017. A comment cited A4.3 for start generation; it is A4.4. Test: text.
- FR-018. H_CONFIRM.qwen did not rest on its family's protocol lock. Graph edge to F0; rows HC.qwen, HC.lfm2 and HC.lfm3 require F0 and FAM_LOCK.{f}. Test: dropping H_CONFIRM.qwen's F0 edge is refused by HC.qwen. Dropping an LFM confirmation's direct lock edge leaves the lock required through FAM_INTEGRITY, so the obligation still holds; refusing the direct edge itself would need a direct-operand rule (FR-306).
- FR-020, FR-022. Two comments cited a rule that defines no retention class and called a ledger ID a ruling. Test: text.
- FR-021. COMPONENTS was defined twice with different values. The graph's tuple is RECCONF_COMPONENTS. Test: graph, declarations and contract unchanged by the rename; the policy identity changes, as it must for any table edit.
- FR-024. The catalogue docstring omitted RECIPE_BINDINGS. Test: text.
- FR-025. LABEL_TOOL rested on D10 with no text behind it. The edge is removed. Test: rejecting D10 leaves only MAP-FIRST unreached.
- FR-026. The generated files are regenerated. Test: the suite passes, 782 of 782, and `workflow_check.txt` and `workflow.json` equal the run's output; `contract.py` equals `workflow.py`'s `derive` rendered under the snapshot's head, `contract.sha256` its hash, and `crosswalk.md` equals `render_crosswalk` of the catalogue, byte for byte.

FR-019 and FR-023 need a design choice and are not built (section 10). FR-336 to FR-339, defects of ed8ba1e that the reviews of the repairs found, are recorded in sections 4I and 4J.

### 4B. The plans and specifications

Blocking:

- FR-064 (S-15). `../plans/map-track.md` B4 named batch-15-findings 1G and 1D as its specification. Each citation now carries its correction (batch-15-comparison section 8, item 2; shared-rules section 3). Test: every operative citation of batch-15-findings 1G or 1D names its correction.

Minor (S-32), each repaired at the place named; test: the line read against its source or, for a graph statement, against the graph's dependencies:

- FR-027. Conversion A4.5 said confirmation never needs A1.5; it needs teacher targets and A1.5 only for a teacher-dependent objective, as A3.1, A4.4 and A4.6 say.
- FR-028. The Blocks lines of D2, D3, D4, D6, D8, D12, D13 and D14, and in the correction round D5 and D15, rewritten from the graph. Test: each decision rejected in the simulator; every direct consumer and every unreached trophy named.
- FR-029. The closed acceptance-status list (shared-rules 2C, item 8) names the non-acceptance records and B4's publication.
- FR-030, FR-031. Shared-rules' preface names the six authority files PLAN's preface names, and the two known historical conflicts that still exist.
- FR-032. Shared-rules' preface: PLAN rows C1 to C165.
- FR-033. Shared-rules item 9 lists all six registered crossings, the two RTN floor controls included.
- FR-034. D9's evidence cites ruler-spec sections 4 and 5 and states the two runs as section 3 of this record rules.
- FR-035. Shared-rules item 9 lists COMPOSITES and RECIPE_BINDINGS among the catalogue's contents, and says the crosswalk renders all of its sections and states which mutations are judged as submitted.
- FR-036. Shared-rules item 9: a training instance rests on version 0 or on its named prior certified checkpoint.
- FR-037. The corpus D split names follow map-track B2 in shared-rules row D, map-track B2, B4, B9, B11 and inventory 1A; the effect split is credited to plan-review-comparison section 2A.
- FR-038. Rule 11's H_SPEC and H_ADMIT agree with their release ports.
- FR-039. Conversion A4.5 and A5 give the six operational fault classes of shared-rules item 9.
- FR-040. Shared-rules section 8: eighteen recorded consensus rounds, citing consensus 1 to 18.
- FR-041. D6 cites plan-review-comparison section 2B.
- FR-042. The X4 row names A4.6, G_sign and E_init and B12's controls.
- FR-043. Each conversion odds cell names its source; T7's 40% is marked derived; the R rungs carry their source's condition.
- FR-044. Repeated rung attempts spend a fixed budget; a fresh confirmatory panel never awards a rung.
- FR-045. Conversion cites PLAN section 6B rules 10 to 12 by file and section.
- FR-046. Phase A1's heading no longer says nothing is trained.
- FR-047. A1.1's inputs cite inventory sections 2 and 7 and FIXTURE.
- FR-048. A1.1 certifies the effective tied source policy; A1.2layout the layout.
- FR-049. A1.3 item 4: the correlation shrinks the question part; the seed count comes from rule 7's Power rule.
- FR-050. F0rel's configuration check and preflight for both released files.
- FR-051. The Depends-on statements of A1.5, A1.7, A4.4spec and T4 match the graph.
- FR-052. Boole's recovery confirmation has no on-policy port.
- FR-053. M3's settings credited to batch 2 or batch 4 as each came.
- FR-054. A3.4 rests on the reserve pilot through Boole's admitted projection.
- FR-055. The P1 start kept 42% (48% for the body alone, 10% for rounding). Test: recomputed from the committed results.
- FR-056. A 576-wide row ends in a 64-wide group. Test: recomputed.
- FR-057. A4.4's arm list names the kl_raw objective and the raw-text arm A4.4armRaw.
- FR-058. The START_CAND producer is A4.1cov.
- FR-059. The weighted-scale formula's zero case uses the frozen legal tie rule; H_eff carries α and λI (`independent-plans-second-reviewer/02_CONVERSION.md`, A10, line 100).
- FR-060. The shortfall rule lists eleven diagnostic arms, DA1 to DA11, with the random-relaxation control only on the arms that relax weights, and DA6 read as rulings-2-comparison section 3B reads it.
- FR-061. Map odds cells name their source lines.
- FR-062. The Jacobian finite-difference check is credited to the second reviewer's 3C and batch-15-comparison sections 1 and 5.
- FR-063. B3's and B5's Depends-on lines match the graph.
- FR-065. B5's overlay takes the basis, not B4's measurements.
- FR-066. B12 emits X4.
- FR-067. Map section 8 routes I44 as `../ideas.md` section 3 does.
- FR-068. Inventory cites shared-rules section 2C, item 9.
- FR-069. Inventory 1A's Model weights subtypes are 1B's.
- FR-070. Inventory's list of composite kinds covers every COMPOSITES key.
- FR-071. The Boole row names A2.3pre.boole and A2.3.boole.
- FR-072. The LFM3-Base card is cited at batch-10-findings 2A and 2C.
- FR-073. IFBench's 300 items are an assumption to be replaced by the manifest's count (ruler-spec sections 6 and 12).
- FR-075. S1's admitted sets feed every training context.
- FR-076. S1 uses each family's tokenizer.
- FR-077. S2's inputs include Boole's file for step zero; conversion A2.1's Depends-on names A2.1cfg.boole.
- FR-078. S2's fingerprint figures are a historical reproduction target, never a forced match.
- FR-079. S2's 2.257 is a median of medians; 28.38% is the element-weighted total.
- FR-080. S2's odds revision starts from ranked-work's 55%.
- FR-081. S3's column-factor range includes RoBERTa (0.2% to 4.1%).

FR-074 is recorded under S-06 (section 4H).

### 4C. PLAN and README

Blocking; test: text, as stated:

- FR-082 (S-16). PLAN 1B made each step record which failed ruler tasks now pass and why. Rewritten: a step is judged by D6 with every D5 guardrail; the verdict and guardrails stay with the evaluator and adjudicator; development gets D13's receipt only. Test: no "previously failed tasks" or "which change to the conversion caused it".
- FR-083 (S-17). Retention gained per processed token as a reported result (rule 10, C95 A). Test: no "retention gained per".
- FR-084 (S-18). C142 validated the development measure against the ruler, without D14's exception. Test: no "checked against the ruler".
- FR-085 (S-19). C143's head said to settle the test form after a first scored pair. Test: C143 against D3 to D6.
- FR-086 (S-20). C163 named batch-15-findings 1G as its specification. Test: as FR-064.
- FR-088 (S-21). PLAN 1A and 1B directed superseded work. The odds table, work queue, owner needs, two scoreboards and order of work moved verbatim to `plan-sections-1a-1b-2026-12-26.md`, with errata; `../trials.md` line 3 cites D2. Test: no "Work queue", "low-cost agent", "Nothing blocks" or "single place"; the moved blocks compared line by line by script.
- FR-089 (S-22). C107 and C124 kept gates D2 replaced. Test: both rows against D2.
- FR-091 (S-23). Ternary as a goal and a rung. Test: no "ternary rung", "second operating point" or "if it is adopted".
- FR-092 (S-24). The LFM targets and floor as owner choices. Test: no "owner's choice".
- FR-096 (S-25). 80%-power figures after D3's 90% rule. T8's standard error 0.199; seed counts 4, 10 and 33; C154 at 10.5 d/δ² and about 2,630 items. Test: recomputed by script (`consensus-18-replay/plan_numbers.py`, `consensus-18-replay/seed_counts.py`).
- FR-097 (S-26). H5's 16-bit kernels. Test: H5 against D3 item 1 and conversion A5; rates from `../../scripts/lfm_counts.py`.
- FR-113 (S-27). "3.5 against 33" with no committed output. Test: the sentence is gone.
- FR-116 (S-28). Reproduction as a condition of a result counting. Test: section 1 against shared-rules section 1, item 5.
- FR-123 (S-29). C55's seed count from question-level correlation. Test: C55 with rule 7 and CH3.

Minor (S-33). Test for each: a text test that fails on ed8ba1e's PLAN or README and passes now (68 such tests, `consensus-18-replay/plan_text_tests.py`; 11 more for the correction round, each failing on the first repairs, `consensus-18-replay/plan_text_tests_correction.py`), and every number recomputed by script (`consensus-18-replay/plan_numbers.py`, `consensus-18-replay/seed_counts.py`, `consensus-18-replay/flip_sets.py` and `consensus-18-replay/toy_means.py`), and PLAN's U3 table checked against `../../scripts/real/smol_u3.py`, whose output equals `../../results/smollm2/u3.txt` byte for byte (`consensus-18-replay/u3_table.py`):

- FR-087. U3 and C154's ruler readings, the science scoreboard and the full map's purpose, each read one way.
- FR-090. Stale status notes and rows: the status date; notes in sections 2B, 2C, 2I and 3; the status values of C104 and C106; rows C12, C21, C42, C81, C140 and C165 (open until PLAN_CLOSED); a pointer above the milestone rows.
- FR-093 to FR-095. The odds table, the 1.21 capacity bound and the two-paper count, as errata in the archive of S-21.
- FR-098. The U3 table's records named (with `../../scripts/real/smol_u3.py`, FR-188).
- FR-099. 2.75 and 1.81 for the logged 2.7549 and 1.8149 (twelve places).
- FR-100. Commit-and-compensate: 4 better, 5 worse.
- FR-101. The toy tables are means of seeds 0, 1 and 2; three exp_twosided saturation cells recomputed (77.9, 89.0, 94.7); two false sentences corrected.
- FR-103. "Identical weights" qualified where it rests on an unread file (C140, C154, C156).
- FR-104. Figures from the outside reviewer's files marked; an unexplained "2,048 trainable values" removed.
- FR-106, FR-107. The convolution block is multilinear, with four free numbers per channel.
- FR-108. S71's figures are Llama-3.2's.
- FR-109. Five benchmarks agree within 1.5 points.
- FR-110. Boole's scales as an inference, not a fact.
- FR-111. CH5 lists the eleven arms as conversion A5 does.
- FR-112. H20's first paper check is conversion A4.4's.
- FR-114, FR-115. Twenty distinct flip sets (21 nominal settings); 16.6% of the chosen flips.
- FR-117. README and PLAN 2M scope the compensation claim to the proxy.
- FR-118 to FR-121. README: `docs/plans`, the directive ledger, which outputs are committed, and what each script needs.
- FR-122. C164 names G_sign and E_init.
- FR-124. C64 follows rule 12 (sampled ids); open until A1.5.
- FR-125 to FR-134. U1 with RoBERTa; 32.0% to 55.6%; the exponent-1.0 flips (11.6% to 12.5%); 1.0078 bits; the license fact's section; ten items worked through; 35% and 60%; LFM2-1.2B's 68.8% and 5.4%; the tail result; the variable-projection medians (0.18% to 30.93%).
- FR-135, FR-136. H4's one-sided labels; equation 28's printed form.
- FR-137. Six duplicate sources marked "The same document as".
- FR-138, FR-139. Rule 5 without an expiry; rule 10 without an unregistered start.
- FR-140. 3.170 bits.
- FR-141 to FR-155. exp_colscale's counts tied to the table that holds them; C95 B's credit; H11's four million freedoms; the inverse check's interior samples; flip shares over tensors and over all weights; the unlogged scale learning rate; the gradient check's coverage; 87,249 text tokens; one lookup-error metric per figure (1.12 unweighted; its weighted figure is not printed; at most 29.3% of signs changed, `../../results/smollm2/README.md`); 13.4% to 29.4%; the 0.8B figure; six whitepapers; C156's transcription; C162, checked against its source and unchanged; C18's pins.

FR-105 is recorded under N16-02 (section 4H).

### 4D. The registers

Minor (S-34); test for each: the changed line reread against its source, numbers recomputed by script (`consensus-18-replay/register_numbers.py`, `consensus-18-replay/queue_rows.py`), and every relative path in the registers resolving (`consensus-18-replay/register_paths.py`):

- FR-157. The damage table's ten-benchmark row is a ratio of averages (71.0% and 85.9% as means of ratios).
- FR-158. M3's settings credited to batch 2 or batch 4 in `../trials.md`.
- FR-159. Ranked-work: the original Boole file is a baseline; its tied projection has the anchor (D15).
- FR-160. Every path in the registers is file-relative (86 rewrites).
- FR-161, FR-162. The research queue's part count and trial naming; section 3 headed done.
- FR-165, FR-166. Repair-candidates: one prior (51%), KL 2.75.
- FR-167 to FR-170. Ruler-spec: about four and three standard errors; the MLX equality where 2s is finite in FP16; T_inner's sources; the two published runs as section 3 of this record rules.
- FR-171. I13: a flip helps to first order when the gradient has the weight's sign.
- FR-172. I5: a 15% spread, not a bound (5% and 95% points at -19% and +27%).
- FR-174. I8 open until S2's full table, in its row and its routing row.
- FR-175 to FR-177. I45's arms (C and G_sign) and tie rule; I25 multilinear; I1 and I25 with RoBERTa.
- FR-178, FR-179, FR-181, FR-182. Directive-ledger cells, script counts (three and five), the PRISM row's second slip and the batch 13 row's misses.
- FR-183, FR-184. 17 rows for the directed reviews after 10 December, and the batch 10 follow-up row.
- FR-185, with FR-221. The drawings audit's date: the ledger states that its dates are commit dates and that a review's own date line may differ.

FR-156, FR-163, FR-164, FR-173 and FR-180 are recorded under N16-01, N16-02, N15-06 and N15-05 (section 4H).

### 4E. The scripts and results

Blocking: FR-186, recorded under N16-R01 (section 4H).

Minor (S-35); each changed script was run on a copy, with a planted case for each repaired rule (`consensus-18-replay/scripts_planted_cases.py`):

- FR-187. `flip_price_check.py` treats a null direction relative to the curvature's scale and refuses a negative zero; `b11_grid.py` keeps a line on the last row or column; `b10_bits.py` prices LFM2's 64-wide vectors as one group each. Test: the same ratio at H and H × 1e-17; a synthetic grid; the rerun totals (change 8.2e-8 bits per weight).
- FR-188. `smol_u3.py` reads an explicit list of logs; `u3.txt` regenerated from it. Test: the run prints PLAN's 20, 11, 9 and 8 checkpoints; a rerun is byte-identical.
- FR-190. `plateau_check.py` evaluates at U and 1.05U (1.0054 = 1.05^(1/9)); three docstrings and one label match their code.
- FR-191. `smol_freesigns.py` flips exactly the nominal count and prints the count flipped. Test: a synthetic input with ties at zero.
- FR-192. `cage_inverse_check.py` maps the L1 ball to zero and samples its interior. Test: 2,000 of 2,000 inside and outside.
- FR-193. `smol_exp.py`, `real_whole.py` and `smol_c85b.py` count flips over all weights, zeros as positive. Test: a synthetic body.
- FR-194. The training logs record every argument and the hash of every input file, never a raw start path. Test: a static trace of every argument into the record.
- FR-195. 99.9% printed as 99.9%.
- FR-196. The six results files that held NaN hold null; the writers emit strict JSON. Test: a strict parse of every results JSON file.
- FR-197. `paired_evidence.py` refuses impossible counts, a zero reference, an empty file and one seed by name, also under `python3 -O`.
- FR-198. `real_acts.py` takes its text folder as an argument and prints the text's hash.

FR-335, a defect of ed8ba1e that the reviews of the repairs found, is recorded in section 4I.

`../../results/smollm2/README.md` is new: it says how to read `freesigns.txt`, `diag_bin.txt`, `diag_fp.txt` and `c85b.txt` as run.

### 4F. The archive

Blocking:

- FR-202 (S-30). batch-15-findings 1D and 1G put benchmark items into corpus D and the first measurement, with no erratum. The erratum marks both superseded and says that 1E's L6 is map level 5, run only in B10's separate audit context. Test: the erratum against shared-rules section 3 (row R, rules 1 and 3) and map-track B4 and B10.

Minor (S-36). Each erratum, labelled "Erratum (consensus 18)", was reread against its cited line, every number in it recomputed by script (`consensus-18-replay/archive_numbers.py`), and every support script it describes rerun on a copy:

- FR-203, FR-205 to FR-207. batch-9-comparison's flip direction; the 5-10 archive's header and paths; batch-10-followup's 0.6% (0.54%, the script corrected since); 3.17 bits.
- FR-209, FR-210. Replay cases that pass for another reason than their name (consensus 12 to 17, including consensus 17's K19 and K20) and the fuzz comment's invariant (consensus 14 and 15), each record saying which kind applies.
- FR-211 to FR-214. Filing: each record states the path map from the delivered package to the filed layout; the copied replay READMEs; every edit beyond names and dashes, per record and line, the two that reworded a term marked; two lowercase sentence starts.
- FR-215 to FR-220. Printed constants against their operands; reproduction claims that depend on the platform's last digits; support scripts that regenerate the outputs they are cited as checking; guides that rewrite `workflow.json`; catalogue_rows.py's fixed notes; coverage method labels.
- FR-222 to FR-224. The PRISM audit's second slip; plan-review-comparison section 6's odds; the 15% spread.
- FR-227. The fingerprint table's r = 1.3 column, computed at r = 1.29.
- FR-229 to FR-237. batch-8's five benchmarks, 13.4% to 29.4% and one sign figure; pipette's unread premise; batch-10's six-benchmark retention and its post against the paper (86.7% to 92.6%); batch-7's two papers, its two revision pairs and U1's range.
- FR-238. Usage lines: no change, the run guides give the right commands.
- FR-239, FR-240. The 64e1945 review's PLAN line (13) and its root reader's notes.
- FR-241 to FR-258. Errata in the batch 1 comparison, the batch 11 findings, comparison and recovery comparison, the batch 12 recovery comparison, and the batch 13, 14 and 15 records: attributions, counts, units and figures, each as its erratum states.
- FR-259. The consensus-16 erratum on batch-15-findings restored to one paragraph and pointed to section 1D, item 2.
- FR-260 to FR-277 and FR-280. Errata in the batch 2 to 9 records and the Bonsai 2.5 notes: shares, ratios, precisions, citations and missing provenance marks.
- FR-278, FR-279 and FR-281 to FR-284. Consensus 14, 12, 9, 2 (two items) and 7: a case list, a script credit, a section that does not exist, a section citation, a figure with no record and paths written from `docs/`.
- FR-285. The be01108 audit's commit dates.
- FR-286, FR-287. Pipette's packing spread (0.4 to 1.0) and LFM2-350M called a target.
- FR-288 to FR-291, FR-294, FR-295. Consensus 13 (one passage at two line numbers), rulings 1 and 2 (a threshold and a power statement), consensus 7 (audit.py's isolation), consensus 12 (a README claim) and consensus 11 (a reversed cause).
- FR-292, FR-293. The consensus-13 and consensus-16 replay READMEs (F22, H33).
- FR-296. catalogue_schema.log: no change, the review states the reading.

FR-204, FR-225, FR-226 and FR-228 are recorded under N15-06, N15-08 and N16-02. FR-221 is closed with FR-185.

### 4G. The records

- FR-297. Entries whose fixes had not reached every place are reopened in the closure ledger (section 4H).
- FR-298. This record.
- FR-299 to FR-305 (S-37). The ledger: text after closing pipes moved into the last cells; the test that existed nowhere named as P1-08 3A handle; tests named by path when they sit in an archived replay; "section 2C, item 9"; N13-01's ten checks under their CA- names; "this round" replaced by each entry's consensus round; N15-02's test is the text search, its witness named as the 64e1945 witness of the defect; the consensus-11 row records its regression (N10-01). Test: every changed row reread, and every cited check found in `workflow_check.txt` or at its path.

### 4H. Ledger entries reopened or fixed again

- P1-08: the registered-vocabulary test (FR-002). Test: P1-08 3B; its other tests under their current names (P1-08 3A handle, FX-L2, CA-W7 and the others), and the history matrix of 768 histories.
- INV: the per-row contract test made exhaustive (FR-005).
- N16-01, reopened: the research queue (FR-156) no longer makes C111 or the specifications of the steps that replaced M2 to M4 wait on S4 or M1 results; PLAN C113 states the queue's own rule; PLAN 1A, 1B, C107 and C124 are S-21 and S-22. Test: no result of S4 or M1 in a dependency position in the operative files.
- N16-R01, reopened: `../../scripts/cage_projection_check.py` (FR-186) solves in closed form in units of the cap and certifies every returned point separately. Test: its own run, "all checks pass": 13 of 13 regression cases, 17 of 17 wrong points refused by the certificate by name (section 4I), 6 of 6 rounding regression cases with 3 of 3 wrong points beside them refused (section 4I), tiny radii and FP16 caps, scale invariance and input types; every rule of the certificate removed in turn (18 removals) makes the run print a failed check and exit 1, and four rules of the solver and its inputs removed in turn each make it fail (`consensus-18-replay/scripts_planted_cases.py`). The archived `integration-review-64e1945-second-reviewer-support/full_read/research_a_cage_witness.py` extracts `project` alone and now stops with a NameError, because the closed form calls the module's helpers; it is the witness of the old defect, not the test.
- N16-02: the same causal reading in ranked-work (FR-163, FR-164), ideas I20, the damage table, PLAN (FR-105), the fingerprint reading, dated and marked (FR-226), and the Bonsai 2.5 notes (FR-228).
- S-06, reopened: four specification paths (FR-074).
- N15-05, reopened: the directive ledger's batch 14 row (FR-180).
- N15-06, reopened: idea I24 (FR-173) and an erratum on batch-9-comparison section 4C (FR-204).
- N15-08, reopened: the consensus-16 erratum's numbers (FR-225: 202.5, 98.3, 93.4 and 92.9 at sizes 2, 20, 200 and 2000, tending to 92.8).

### 4I. The second correction round

The review of the corrected tree (section 2, item 8) found the problems below in the repairs; each was fixed before submission. Tests that name a script are in `consensus-18-replay/`.

The checker:

- The registered-vocabulary test read its files from the same set it compared them with, so narrowing that set stopped it reading `../plans/shared-rules.md` while every check passed (FR-002). The files read and the files expected are now separate. Test: with the files read reduced to `inventory.md`, both P1-08 3B checks fail.
- Eight positions of the referential stage's tables had no planted case, so a narrowed rule left a dangling name accepted (FR-001). Test: one case per position (an unknown conditional decision, batch of a screen, node with a closure rule, absent handle of the cut's closure, input whose readers are exempt, consumer of a crossing, capability of an integrity exception and panel), each failing with its position removed from the rule.
- The referential stage read the oracle tables before checking their shape, so a malformed row ended `full_check` and `simulate` in an exception (FR-001). Each table's type and each row's exact shape are checked before any name in it is read. Test: 17 malformed-row cases and two tables of the wrong type, each exactly one named schema error in both layers.
- The crosswalk test's label said "both tables" (FR-035), and its comparison read the file as text, so a crosswalk written with other line endings passed (FR-338, a defect of ed8ba1e). It says "all of its sections, byte for byte", and the comparison reads the file's bytes. Test: crosswalk change C05, the canonical text stored with CRLF line endings, is refused.
- A malformed-row case whose row a plan amendment removed, or whose table it emptied, ended the suite in a traceback. Each case runs inside the shared guard, and a case that cannot run on the tables as they stand is its own named failure. Test: P16a (the cut's closure rule removed: each of the cases that edit it, 8 with those of section 4J, fails by name), an emptied table (INDEPENDENT, ABSENCE and REQUIREMENTS emptied in turn: each of the 4 cases that read the first row fails by name) and a half-applied edit that reaches for a missing row (named, and the table put back).
- A table could lack a row that `simulate` or the second layer reads by its name (FR-336, a defect of ed8ba1e). `simulate` ended in an exception when a selection candidate or continuation had no TEMPLATE_PROFILES row, a profile tuple was empty, a profile named an objective OBJECTIVES lacks, an EXCLUSIVE row was empty, or VALID or DECISION_VALUES lacked PASS; `full_check` raised when REASON_STATUSES lacked an approved reason, PORT_RECIPIENT_ROLES a port, CONSUME its default row for training-data ports, or an ASSET_MODELS row its purpose; and a selector or training template without a profile was named only by the second layer, while `simulate` ran it. The schema's last stage names each missing row once, in both layers; the second layer's profile messages it replaces are removed. The type of every table it reads and the shape of every row are checked before it, in the schema's first stage (section 4J). Test: 13 cases of a missing or malformed row the stage reads, each exactly one named schema error in both layers and each failing with its rule removed; "A confirmation whose own profile is removed is named once, as the selector with no profile" now requires the schema message from `full_check` and `simulate`; `consensus-18-replay/row_removal_sweep.py`: every single-row removal of every reviewed table, 6,859 edits, none ending in an exception, and every table, row and shared container the same object holding the same objects at the end.
- The shared guard of the tests that edit a reviewed table put each table back from a deep copy, as ed8ba1e's tests did, so after a guarded case the table held equal copies in place of its own rows and shared containers (FR-337, a defect of ed8ba1e): REASON_STATUSES no longer held VALID itself; no table of CAT or CT was any longer the object the catalogue's or the contract's loaded namespace holds; and edits made in place stayed in those namespaces' own objects, TASK_ASSETS and DECLASSIFY, which no longer equalled CAT's and CT's. The guard now records every container reachable from the tables it guards, with the very objects each holds, and afterwards puts back in place each container that changed. Test: "Every guarded case puts the reviewed tables back as the same objects": every policy, catalogue and contract table (with its binding in the loaded namespace), row and shared container, 14,530 containers of which 685 are held in more than one place, holds exactly the objects it held before the guarded cases, and REASON_STATUSES holds VALID itself. With the earlier guard the check fails (24 containers changed, 17 of them tables bound by name), and it fails with an edit planted in a table the case does not guard and with a table a case rebinds.

The scripts:

- The cage verifier refused two classes of feasible requests: near-equal |y| with rho a few ulps below the support size, and a free coordinate stored below the normal float range (FR-186). An all-saturated support within the radius tolerance is accepted, and the tests on unsaturated coordinates allow for the subnormal spacing. Test: its own run, "rounding regression cases: 6 of 6 behave as required", with 3 of 3 wrong points beside them refused.
- Four verifiers (`../../scripts/cage_projection_check.py`, `../../scripts/cage_zero_check.py`, `../../scripts/kurtosis_replicate_check.py` and `../../scripts/flip_price_check.py`) printed failed checks and exited 0 (FR-335, a defect of ed8ba1e; S-35). Each exits 1 when a check fails. Test: `consensus-18-replay/verifier_exit_status.py`, a failed check planted in each.
- Five rules of the cage verifier's certificate decided no case of its own run, so each could be removed while the run still printed "all checks pass": a finite point of the length of y, exact zero at zero radius, a short support's saturation, the tie rule's sign and a saturated coordinate below the top (FR-186). Six wrong points are added to the run, one for each of these rules and two for the first (one for each of its clauses), each refused by that rule alone: a coordinate that is not a number, a point of the wrong length, a nonzero point at zero radius, a short support left unsaturated, sign - on a zero coordinate of y, and the smaller of two nearly equal |y| saturated in place of the larger (y = (1, 1 + 4 eps) and r^2 = 2 - 4 eps, eps the double-precision machine epsilon; the swapped point stays within the radius and water-level tolerances). A wrong point counts as refused only by the certificate's named refusal, and the run checks that the certificate accepts the closed form at that near tie. The closed form and `project()` are unchanged. Test: its own run, "refuses 17 of 17 wrong points"; `consensus-18-replay/scripts_planted_cases.py` removes every rule of the certificate in turn (18 removals), and each removal makes the run print a failed check and exit 1.

The plans and PLAN (test: `consensus-18-replay/plan_text_tests_round2.py`, each test failing on the corrected tree as reviewed):

- Rule 10's ternary clause said that no ternary run is reproduced or trained, a rule D4 does not make; it says that a ternary stage built by our own recipe is admissible only as an unscored step inside a binary candidate (FR-091; section 3, item 4).
- DA6 compares a product of two FP16 scales with the square of one, as `rulings-2-comparison.md` section 3B says, in `../plans/conversion-track.md` A5 and PLAN CH5 (FR-060, FR-111).
- The two published runs are two runs set up separately, both stating the same harness version, EvalScope 1.4.2, and PrismML's settings, in `../plans/shared-rules.md` D9, `../plans/conversion-track.md` section 3 and `../ruler-spec.md` section 5 (FR-034, FR-170; section 3, item 2).
- PLAN section 2L: at most 29.3% of the signs changed, the bound `../../results/smollm2/c85b.txt` prints (section 4C, FR-141 to FR-155).

The records (test: each line reread against its source, every count recomputed by script):

- Section 1, item 3: odds figures changed where the text misstated its own source.
- FR-040: shared-rules section 8.
- The design file: FR-308's counts (29 Boole-branch nodes, 33 in all); FR-321's registry node has family shared; FR-323's count measured (`consensus-18-replay/exclusion_lock_reach.py`); the commit Part 1 was measured on, with the drop sweep rerun on the repair commit (`consensus-18-replay/drop_sweep.py`); the class-rule totals with and without TWIN.
- Section 4C: the eleven text tests of the correction round fail on the first repairs, not on ed8ba1e.
- The tests the closure ledger cites as scripts are filed in `consensus-18-replay/` and cited by path.
- The rounds table counts each defect once (consensus 11 and 18, section 8).
- Section 8 says that FR-002 and FR-005 each sit in two entries.
- Section 3 records the I8 ruling (FR-174).
- Section 7: the toy reruns are a method note, not work left undone; the byte count of plan-review-comparison is settled.
- FR-196's test is a strict parse of every results JSON file.
- FR-059 cites `02_CONVERSION.md` by its path.
- Section 7, item 1, states which archived scripts' mutants `consensus-18-replay/whole_suite_mutants_v13.py` holds and which three it does not, as its README does; v13 gained the second reviewer's mutants that v12 did not hold.

### 4J. The third correction round

The final review of the tree after the second correction round (section 2, item 8), by two reviewers, found the problems below; each was fixed before submission. Tests that name a script are in `consensus-18-replay/`.

The checker:

- The tables the schema stages read were not checked for type and row shape before they were read (FR-339, a defect of ed8ba1e). A malformed table or row ended `full_check` or `simulate` in an exception, or was accepted: an OBJECTIVES, REASON_STATUSES or PORT_RECIPIENT_ROLES row of None, a vocabulary such as NODE_KINDS given as None, and a number among the VALID statuses each ended in an exception; a CONSUME row of None was accepted and switched off the read-operation rule for every training-data port without a row of its own. The last stage added in section 4I also sorted the keys of REASON_IDS and PORT_SCHEMA before checking them, so a non-string key, which the corrected tree had accepted, ended both layers in an exception (section 6, item 15). The schema's first stage now checks, before anything else is read, the type of every table the schema stages read, other than the sixteen node-naming tables, which the referential stage checks, and the exact shape of each row, a mapping's key a string: thirteen vocabularies (CONTRACT_TABLES, NODE_KINDS, EDGE_TYPES, DECL_FIELDS, FAMILIES, LINEAGES, ROLES_ORACLE, COMPONENTS, TRAIN_OPS, ASSET_DATA, REQUIREMENT_MODES, VALID and DECISION_VALUES), the eleven tables that `simulate` or the second layer reads by row name (TEMPLATE_PROFILES, SELECTORS, CONTINUES, EXCLUSIVE, ASSET_MODELS, OBJECTIVES, REASON_IDS, REASON_STATUSES, PORT_SCHEMA, PORT_RECIPIENT_ROLES and CONSUME), and the type of the four obligation lists, whose rows the referential stage checks; OPTIONAL joins the node-naming tables, whose shapes are checked before their names are read. A row of SELECTORS, CONTINUES or CONSUME must be nonempty. Test: one case for each rule and clause of the row-shape rules of the schema stages, 64 cases (61 edited in place, and 3 that rebind a table: DECL_FIELDS, COMPONENTS, and VALID, which rows of REASON_STATUSES hold), among them a non-string key, a None value and a malformed row of each table the last stage reads; and every one of the 44 tables the schema stages read given as another container type (15 before); each exactly one named schema error in both layers. `consensus-18-replay/schema_clause_removals.py` removes each rule and clause of the shape stages, and each rule of the last stage, in turn (82 removals), and each removal makes its own case or cases fail.
- One row-shape rule (NODE_ROLE_PIN's role) and seven clauses of the shape stages (a closure's distinct members and its absent handle a string, CONDITIONAL's exact fields, a profile's distinct objectives, a candidate's selector a string, an inventory identity's family, and a key a string in the last stage) had no case of their own, so each could be removed while every check passed. Each now has its case among the 64, and `consensus-18-replay/schema_clause_removals.py` removes each.

The replays and records (test: each line reread against its source, every count recomputed by script):

- `consensus-18-replay/u3_table.py` printed figures for another set of records than PLAN's U3 table (every trained record, duplicates kept, no untrained start), so it did not test the table it was cited for. It now runs `../../scripts/real/smol_u3.py`, requires its output to equal `../../results/smollm2/u3.txt` byte for byte, and requires PLAN's four U3 rows to match that output; the README, ledger S-33 and section 4C cite it so.
- `consensus-18-replay/README.md`: two paths are written from the replay folder (`../../../scripts/tools/paired_evidence.py`, `../../../results/smollm2/`); a sentence describing NOTE lines that `scripts_planted_cases.py` does not print is removed; two scripts, not three, take no argument; the scripts that exit 1 on a failed check are named by their prefix, `plan_text_tests`, and by their own entries.
- The ledger: S-33 says on which tree each correction round's text tests fail; S-35 cites `../../results/`; S-12 and S-31 say exactly what the schema stages check; FR-335 to FR-339 are listed in S-31 and S-35.
- The design file: FR-308's twin exceptions are complete (`consensus-18-replay/fr308_twins.py`); FR-334 has its own item in Part 4, and the section on the ternary reading holds the settled reading only.
- The round of the rulings is named beside its date where the date alone could name either round: PLAN C139 and C140, and the note on M2 in `../trials.md`.
- Defects of ed8ba1e that the reviews of the repairs found have their own IDs, FR-335 to FR-339, each listed with its test in section 4I or 4J and counted in section 8.

## 5. Amendments to the catalogue, oracle and generated files

These are plan amendments made with the text that carries them; each is in the commit.

1. **Graph.** Four pass edges added (A2.4, A6.fresh.T4 and A6.replay.T4 to A1.2layout; H_CONFIRM.qwen to F0) and LABEL_TOOL's edge to D10 removed: 655 nodes, 2,156 dependencies (2,153 at ed8ba1e). INIT.race.armN's description names a later certified version.
2. **Catalogue.** OUTPUT_CLASSES init_cert's subtype is "verified initializer certificate, checkpoint version 0 or a later certified version registered in LATER_INITS (INIT.race.armN)", the same words as `../plans/inventory.md` 1B. The docstring names RECIPE_BINDINGS and the STARTS comment the later version.
3. **Oracle.** REQUIREMENTS G25 to G27 and the HC rows' locks; duplicates removed (61 EARLIER_RESTS rows, 29 earlier independence rows and 3 no-wait rows that another row already held), so the rows are 425 requirements, 144 independence, 12 no-wait and 45 absence obligations, and an absence row is no longer appended to the independence list. The requirement IDs E000 onward are renumbered; archived logs that cite E-numbers are outputs of their own commits.
4. **New schema stages.** The schema's first stage checks the type of every table the schema stages read, other than the sixteen node-naming tables, which the referential stage checks, and the exact shape of each row before anything else is read (thirteen vocabularies, the eleven tables that `simulate` or the second layer reads by row name, among them a nonempty EXCLUSIVE row per producer and each ASSET_MODELS identity's family and purpose, and the type of the obligation lists). Every node name in the graph, the contract, the requirement, independence, no-wait and absence rows and sixteen further oracle tables (CONDITIONAL, LATER_INITS, CONTEXT_STUDENTS, LOCK_NODES, SCREENED, SPECIAL_CLOSURES, NODE_ROLE_PIN, CROSSINGS, CONSUME_EXEMPT, REQUIRE_EXCEPT, OP_IMPLIES_EXEMPT, EVIDENCE_INPUTS, FLOOR_NODES, PLAIN_MAP_PREREQS, PANEL_READERS, OPTIONAL) is checked before it is read, each such table's type and each row's shape first; the schema's last stage requires every row that `simulate` or the second layer reads by name (TEMPLATE_PROFILES for every training template, selector, selection candidate, continuation and predecessor; OBJECTIVES for every objective a profile names; REASON_STATUSES for every approved reason; PORT_RECIPIENT_ROLES for every port; CONSUME's default row for training-data ports; PASS in VALID and in DECISION_VALUES); requirement modes are a closed set ({rests, evidence}); a duplicate row and a malformed disposition are named schema errors; `simulate` validates its input first, refuses an empty recipe and reads award versions by one pattern.
5. **Test IDs.** FX- for rejected fixtures and CA- for catalogue amendments (with the case's tag, the tag and a number where a tag repeats, or a number alone where there is none), RV-eb08246- for the copies of that review's mutations, N11-01b and N11-01c. 219 mutations, 111 rejected fixtures, 114 catalogue amendments and 5 crosswalk changes; 782 checks.
6. **contract.sha256.** It now holds `sha256sum`'s format, the hash, two spaces and `contract.py` (78 bytes), where earlier commits held the bare hash (65 bytes); the checker reads the first field.
7. **Exit status.** The suite decides its exit status explicitly and writes `workflow.json` only after every check passes.

Other changes the second reviewer's checks will meet:

- `../../results/smollm2/u3.txt` regenerated by `smol_u3.py` (FR-188); `../../results/smollm2/README.md` added.
- Six results files converted mechanically from NaN to null; each is otherwise byte-identical (FR-196).
- Erratum blocks labelled "Erratum (consensus 18)", in 50 records and two replay READMEs: batch-1, -2, -4, -5, -5-prism, -6, -7, -8, -9, -10, -10-figures, -10-followup, -11, -11-recovery, -12-recovery, -13, -14 and -15 comparisons; batch-2, -3, -4, -6, -7, -8, -9, -10, -11, -13 and -15 findings; consensus 2 to 4, 6 to 9 and 11 to 17; plan-review-comparison; rulings-1-comparison and rulings-2-comparison; bonsai-2-5-whitepaper-notes; fingerprint-displacement-reading; pipette-quality-rows; first-reviewer-audit-be01108; and `consensus-13-replay/README.md` and `consensus-16-replay/README.md`.
- New files: `plan-sections-1a-1b-2026-12-26.md`, `consensus-18-replay/whole_suite_mutants_v13.py` and its README, the tests this record and the closure ledger cite by script (`consensus-18-replay/`, listed in its README), this record and `design-questions-consensus-18.md`.

## 6. Where the first reviewer was wrong

1. The registered-vocabulary test of consensus 17 compared decision IDs only, stopped reading at the period in `A1.1` and never opened `shared-rules.md`, so a consumer added in the oracle passed (FR-002).
2. The operand-contract test was labelled exhaustive and tested one foreign operand in twelve (FR-005).
3. Consensus 17's fresh attacks K19 and K20 tampered a copy of an unissued schedule, so they were refused for its provenance, and the "0 misses of 24" was no evidence for the history-schema repair (FR-209; erratum in consensus 17).
4. The cage verifier repair of consensus 17 still certified wrong points (a relative radius error of 8e7 at r² = 1e-20, and 0.96 of a cap off at the FP16 subnormal cap), and its independent check repeated the stopping test (FR-186).
5. N16-01 was marked FIXED when only research-queue section 7 and PLAN sections 5 and 10 had changed; the queue's gates on S4 and M1 results, PLAN 1A and 1B, C107 and C124 kept the stale instructions (FR-156, FR-088, FR-089). The same incompleteness left S-06, N15-05, N15-06, N15-08 and N16-02 short of their places (FR-074, FR-180, FR-173, FR-204, FR-225, FR-163).
6. The archive file of PLAN sections 5 and 10 was headed "as written on 24 November" while holding items added later (FR-205).
7. The ledger named a test, L1c, that existed nowhere (FR-300).
8. Filing edits changed more than names without a mark: a table head that used the graph term for the source step, two repository links read as one path, and a sentence-initial graph term (FR-213); and the name substitution left two lowercase sentence starts (FR-214).
9. The first reviewer's own errata were wrong: the consensus-16 kurtosis erratum said "near 92.8 at every size" (FR-225), the consensus-16 erratum on batch-15-findings split a paragraph and pointed to the wrong item (FR-259), the consensus-13 replay README claimed F01 to F27 (FR-292), the consensus-16 replay README described H33 wrongly (FR-293), and the be01108 audit dated three defects to the wrong commit (FR-285).
10. The first reviewer's notes during this round claimed that the ledger attributed N15-07's FP16 overflow point to the second reviewer wrongly. The second reviewer's filed reading note records it (`integration-review-64e1945-second-reviewer-support/full_read/research_a_notes.md`, line 20), so the ledger's attribution stands and was not changed.
11. The consolidated repair list was wrong in places, each caught by the implementers before any change: its PLAN 1B wording would have released verdicts to development (FR-082); it called one harness version the settled reading where the record says two harnesses and leaves the cause open (FR-034); it conflated the kl_raw objective with the raw-text arm (FR-057); it gave a zero branch with no source (FR-059, FR-175); it attached the target wording to the floor clause (FR-092); it asked for rows to be marked done that conversion section 8 closes later (FR-085, FR-124, and C18 under FR-092); and it misstated figures, counts or sections in FR-037, FR-043, FR-055, FR-062, FR-073, FR-101, FR-114, FR-116, FR-155, FR-157, FR-165, FR-168, FR-181, FR-183, FR-211, FR-224 and FR-234.
12. Caught before submission by the adversarial reviewers, in the first repairs: the archived whole-suite replays became vacuous on this tree, because the suite now reads `shared-rules.md`, which they do not copy (section 7); the batch-15 erratum first declared section 1E's level 5 superseded, which the map track keeps (FR-202); a frequency-weighted figure was attached to the wrong matrix (FR-149); a citation of PLAN C154 broke when C154 changed (FR-096); a ternary clause read as allowing runs D4 does not (FR-091); H5's head still made FP16 kernels the exception (FR-097); the new cage certificate refused a correct answer whose free values underflow, and a very large integer input ended in an unnamed error (FR-186); a new mark cited lines that another repair had moved (FR-226); filing lists missed changed lines (FR-213); and the ledger rows and this record were not yet written.
13. In the correction round the first reviewer's own wording was wrong four times, each found by the review of the corrected tree: his ruling on the two published runs called them two harnesses and cited a line that does not support the clause (section 3, item 2); DA6's comparison dropped "the square of" (FR-060, FR-111); PLAN rounded an upper bound down to "at most 29%" where the bound is 29.3%; and the ternary clause written into rule 10 added a rule D4 does not make, that no ternary run is reproduced or trained (FR-091). In the second correction round he found that four verifiers printed failed checks and exited 0 (FR-335), that the suite's shared guard put tables back as copies in place of their own objects (FR-337), and that five rules of the cage certificate decided no case of its run (section 4I).
14. Caught before submission by the review of the corrected tree (section 4I): a vocabulary test whose files read and files expected were one set; eight referential positions with no case; a referential stage that read rows before checking their shape; the crosswalk test's label; malformed-row cases that crashed when a plan amendment removed their row; two classes of feasible requests the cage verifier refused; and, in this record, the design file and the ledger, a wrong section number, a claim that no odds figure changed, node counts that do not reproduce, a count with no script behind it, measurements without their commit, class-rule totals that included a rule the recommendation leaves out, text tests credited to the wrong tree, tests cited that exist only outside the repository, a regression counted twice, entries counted as repairs, a ruling not recorded, and an open check the history settles. The checker's lack of a required row for what `simulate` reads by name (FR-336) was found while fixing the crash of the malformed-row cases.
15. Caught before submission by the final review (section 4J): the schema's last stage sorted the keys of two tables before checking them, a regression, and this record and the ledger said that it checked the shape of every table it read, where it checked five; one row-shape rule and seven clauses of the shape stages had no case; a replay script cited as the test of PLAN's U3 table that printed figures for other records; in the replay README, two paths that do not resolve, a sentence about output no script prints, a miscount and a rule two scripts do not meet; in the ledger, a test credited to the wrong tree and a path written from the wrong folder; in the design file, an incomplete list of exceptions and an open item in a section headed settled; the rulings' round unnamed where the date alone could name either round; and five defects of ed8ba1e recorded under earlier IDs or none (FR-335 to FR-339).

## 7. Method notes

1. **Whole-suite replays.** The suite now reads `shared-rules.md` as well as `inventory.md` and `crosswalk.md`. The archived whole-suite replays copy only part of `../plans` and run no unmutated baseline; on this tree the unmutated suite already fails in such a copy, so every mutant would count as caught. They must not be run against this tree, or a later one, without a baseline check. `consensus-18-replay/whole_suite_mutants_v13.py` copies the whole `../plans` folder, stops unless the unmutated suite passes first, and holds the mutants of every archived whole-suite script that can run on this tree, as its README lists script by script: those of `whole_suite_mutants_v7.py` to `whole_suite_mutants_v12.py` (consensus 12 to 17); of the second reviewer's `full_suite_mutations.py` at 0d7387d and its copies (the `fsm_v6` ports); of his `fresh_full_suite.py` at bfb09c9 and its `ffs_v6` ports, its X03 restated on `TDATA.conf.raw` because the node it renames was split into four ports; and of his whole-suite scripts in the 2f69277, eb08246, e4632b6, 2b435e9, 8ba2b07 and 64e1945 support folders, W4 in its empty-list form included. It does not hold the mutations of three scripts, `integration-review-74d9b2c-second-reviewer-support/audit.py`, `integration-review-d47cbc8-second-reviewer-support/audit.py` and `integration-review-d47cbc8-second-reviewer-support/prior_audit_74d9b2c.py`, which split the checker at a marker line it no longer has and edit tables and nodes it no longer has, so they cannot run on this tree.
2. **The crash rule of the archived replays.** The suite no longer ends a failing run with an assertion: it prints a summary, writes nothing and exits 1. The archived replays' rule for a crash is unchanged, as dated records; `consensus-18-replay/whole_suite_mutants_v13.py` counts any traceback as a crash.
3. **Refusal tests.** A test that expects a refusal must assert its specific reason, never any refusal: several earlier "0 misses" counts (consensus 12 to 17) did not reach the named rule for the cases listed in their errata.
4. **Archived support scripts.** Rerun them only on copies, then compare the filed outputs: several regenerate or overwrite the outputs they are cited as checking (FR-217, FR-218). Rerun from the exact 8ba2b07 and 64e1945 commits, the second reviewer's `compact.py` regenerates every archived compact record byte for byte.
5. **Hashed manifests.** The manifests in the 8ba2b07 and 64e1945 support folders record the hashes of the files as their reviewer read them. Any file edited since (by an erratum, a filing note or this round's edits) differs from its recorded hash.
6. **The six 2f69277 Y-files** in the second reviewer's support folder are byte-identical to `baseline.txt`, or differ from it only on line 1. That is consistent with their record.
7. **Reruns.** The slow toy runs were rerun in full and compared with PLAN: `exp_vertex_ml.py` at seeds 0 to 2, the digits part of `exp_varpro.py`, `exp_cage.py` at seeds 0 to 2 and 300,000 steps (every median of both cage tables, the 3% to 37% snap range, the 0.05 cap agreement and the movement below 4e-15), and `exp_multilayer.py` at seeds 0 to 2. Every printed figure reproduced except one: `exp_multilayer.py` seed 2's cage0 error, 0.268 against the printed 0.267, a difference in the last printed digit that is consistent with platform rounding. plan-review-comparison's byte count, 19,798 in `revised-plan-review-second-reviewer-support/source_manifest.json` with its SHA-256, is the file at 284130d, the commit that added it; the file changed at 7a5ba5d.
8. **What was not done.**
   - Four readers' whole-suite replays of archived commits were not rerun; their current-commit equivalents were.
   - The scripts under `../../scripts/real/` need the model weights; their PLAN figures were checked against the committed outputs and their changed code on synthetic inputs.
   - Figures from outside sources were not checked offline.
   - One open check no pass could settle is not counted as a defect: a possible row swap at `batch-15-second-reviewer.md` line 255, whose source is not in the repository.

## 8. Closure ledger for this round

| Field | Value |
|---|---|
| Previous defects resolved | None confirmed: the second reviewer has not read since consensus 17 |
| Previous defects remaining | The 9 entries that awaited the second reviewer (P1-08, INV, N15-02, N15-07, N16-R01, N16-01 to N16-03, S-11) still await the second reviewer |
| Regressions found by the first reviewer's full read | 14, in 9 entries: N16-01 (FR-156) and N16-R01 (FR-186) reopened and fixed again; P1-08's registered-vocabulary test (FR-002), INV's per-row contract test (FR-005) and N16-02's places (FR-105, FR-163, FR-164, FR-226, FR-228) incomplete, fixed again; S-06 (FR-074), N15-05 (FR-180), N15-06 (FR-173, FR-204) and N15-08 (FR-225), confirmed entries whose fixes had not reached every place, reopened and fixed again |
| Newly discovered defects | 325, the 14 regressions apart: 318 of the full read's 332, 291 plain (19 blocking, 272 minor), fixed as S-12 to S-37, except FR-019 and FR-023, which need a design choice, and FR-102, FR-189, FR-199, FR-200, FR-201 and FR-208, closed by the owner's decision, and 27 design (15 blocking, 12 minor), not built; and 7 minor from the reviews of the repairs: 2 design items (FR-333, FR-334) and 5 plain defects of ed8ba1e (FR-335 to FR-339), fixed in S-31 and S-35 |
| Total outstanding | 31 design entries OPEN for the second reviewer's decision (FR-019, FR-023, FR-306 to FR-334); 39 entries fixed and awaiting the second reviewer (the 9 above, the 4 reopened confirmed entries and S-12 to S-37) |
| Full-commit reading compliance | First reviewer: complete on ed8ba1e, 790 of 790 files (785 read line by line by 37 readers, the 5 generated files regenerated byte for byte), plus three sweeps. Second reviewer: the read of the repair commit is next |

Each defect is counted once: a regression is not counted again as a new defect. FR-002 and FR-005 each sit in two of the 39 entries, P1-08 and S-13, and INV and S-31, with the same status in both, so the 39 counts entries, not repairs.

## 9. Replays run before submission

Every replay ran on a copy of the repair commit's tree, never on the working tree; the scripts of sections 9C and 9D also ran on a copy of ed8ba1e for comparison. Paths are relative to `docs/research/`. "Baseline" is what was established in the same kind of copy before the replay's result was read: for a whole-suite replay, the unmutated suite passing in full in a copy of the whole `../plans` folder; for an in-process replay (one that imports the checker and calls `simulate`, `full_check` or `catalogue_rules`), the unmutated plan accepted by `full_check`, `catalogue_rules` and `key_domain_schema`, and `simulate()` returning a schedule, in that copy; for a test script, that it fails on the tree it was written against. "As on ed8ba1e" means the output equals the ed8ba1e run apart from traceback line numbers and the order in which sets print. No script wrote into the copy of the repository it read.

### 9A. The suite and the whole-suite replays

| Script | Baseline | Result on this commit |
|---|---|---|
| `../plans/workflow.py` (the built-in suite) | Not applicable (it is the baseline) | Exit 0: 782 checks, 782 passed; its output byte-identical to `../plans/workflow_check.txt` and its `workflow.json` byte-identical to `../plans/workflow.json`; `contract.py`, `contract.sha256` and `crosswalk.md` regenerate identically |
| `consensus-18-replay/whole_suite_mutants_v13.py` | The unmutated suite passes in a copy of the whole `../plans` folder: 782 checks, 782 passed | Exit 0: 85 judged, 85 OK, 0 bad (72 suite mutants, each caught with exit 1, a named failure, no traceback and `workflow.json` unchanged; 13 schema cases, each refused at the schema stage by name with no output written) |
| `consensus-12-replay/whole_suite_mutants_v7.py` | Not run: it copies part of `../plans` and runs no baseline, and in such a copy the unmutated suite fails (it cannot read `shared-rules.md`) | Every mutant is in `consensus-18-replay/whole_suite_mutants_v13.py` (checked by script) and judged there |
| `consensus-13-replay/whole_suite_mutants_v8.py` | Not run, as `whole_suite_mutants_v7.py` | Every mutant in v13, judged there |
| `consensus-14-replay/whole_suite_mutants_v9.py` | Not run, as `whole_suite_mutants_v7.py` | Every mutant in v13, judged there |
| `consensus-15-replay/whole_suite_mutants_v10.py` | Not run, as `whole_suite_mutants_v7.py` | Every mutant in v13, judged there |
| `consensus-16-replay/whole_suite_mutants_v11.py` | Not run, as `whole_suite_mutants_v7.py` | Every mutant in v13, judged there |
| `consensus-17-replay/whole_suite_mutants_v12.py` | Not run, as `whole_suite_mutants_v7.py` | Every mutant and schema case in v13, unchanged, judged there |
| `integration-review-0d7387d-second-reviewer-support/full_suite_mutations.py` | Not run as written (a copy of three files, no baseline) | M01, M02, M05, M06, M11, M13 and M14 in v13, inserted without regeneration as this script inserted them, judged there |
| `integration-review-bfb09c9-second-reviewer-support/prior_0d7387d/full_suite_mutations.py` | Not run as written | Byte-identical to the 0d7387d script; its seven mutants in v13 |
| `consensus-11-replay/fsm_v6.py` | Not run as written | Its seven mutants are the 0d7387d script's, in v13 |
| `consensus-12-replay/fsm_v6_p7.py` | Not run as written | Its seven mutants in v13 |
| `integration-review-2f69277-second-reviewer-support/ported_replay/fsm_v6.py` | Not run as written | Byte-identical to `consensus-11-replay/fsm_v6.py`; its mutants in v13 |
| `integration-review-eb08246-second-reviewer-support/shipped_replay/fsm_v6_p7.py` | Not run as written | Byte-identical to `consensus-12-replay/fsm_v6_p7.py`; its mutants in v13 |
| `integration-review-bfb09c9-second-reviewer-support/fresh_full_suite.py` | Not run as written | X01 and X05 (regenerated) and X14 (not regenerated) in v13, the same edits; its X03 renames the edge to `TDATA.conf`, a node since split into four ports, and stops with StopIteration before the suite runs, so v13 holds it restated on `TDATA.conf.raw` |
| `consensus-11-replay/ffs_v6.py` | Not run as written | X01, X05, X14 in v13; its X03, which renames all four `TDATA.conf.*` ports, is v13's X03p |
| `consensus-12-replay/ffs_v6_p7.py` | Not run as written | As `consensus-11-replay/ffs_v6.py`; its X03 is v13's X03p, the same edit |
| `integration-review-2f69277-second-reviewer-support/ported_replay/ffs_v6.py` | Not run as written | Byte-identical to `consensus-11-replay/ffs_v6.py`; its mutants in v13 |
| `integration-review-eb08246-second-reviewer-support/shipped_replay/ffs_v6_p7.py` | Not run as written | Byte-identical to `consensus-12-replay/ffs_v6_p7.py`; its mutants in v13 |
| `integration-review-2b435e9-second-reviewer-support/fresh_whole_suite.py` | Not run as written | W1, W2 and W3 in v13 (this script writes the same crosswalk with `write_text`); W4 in its empty-list form is v13's schema case W4e, the same edit |
| `integration-review-2b435e9-second-reviewer-support/whole_suite_completion.py` | Not run as written | Every mutant in v13 |
| `integration-review-2b435e9-second-reviewer-support/schema_replay_only.py` | Not run as written | Every mutant in v13 |
| `integration-review-2b435e9-second-reviewer-support/replay/whole_suite_mutants_v9.py` | Not run as written | Byte-identical to `consensus-14-replay/whole_suite_mutants_v9.py`; every mutant in v13 |
| `integration-review-2f69277-second-reviewer-support/fresh_full_suite.py` | Not run as written | Every mutant in v13 |
| `integration-review-2f69277-second-reviewer-support/variant_wait_full.py` | Not run as written | Every mutant in v13 |
| `integration-review-64e1945-second-reviewer-support/support/fresh_whole_suite.py` | Not run as written | Its six mutants are v13's M1 to M6 |
| `integration-review-8ba2b07-second-reviewer-support/fresh_whole_suite.py` | Not run as written | W5 and W6 in v13; W8 and W9 are v13's schema cases W8 and W9, the same edits; W7 is v13's schema case W7, without this script's crosswalk rewrite |
| `integration-review-8ba2b07-second-reviewer-support/schema_replay.py` | Not run as written | Every case in v13 |
| `integration-review-8ba2b07-second-reviewer-support/whole_suite_mutants_v10_parallel.py` | Not run as written | Every mutant in v13 |
| `integration-review-e4632b6-second-reviewer-support/whole_fresh.py` | Not run as written | Every mutant in v13 |
| `integration-review-e4632b6-second-reviewer-support/replay/whole_suite_mutants_v8.py` | Not run as written | Byte-identical to `consensus-13-replay/whole_suite_mutants_v8.py`; every mutant in v13 |
| `integration-review-eb08246-second-reviewer-support/shipped_replay/whole_suite_mutants_v7.py` | Not run as written | Byte-identical to `consensus-12-replay/whole_suite_mutants_v7.py`; every mutant in v13 |
| `integration-review-eb08246-second-reviewer-support/full_mutants_eb.py` | Not run as written | The edits it builds when it runs are v13's E01 and E02 |
| `integration-review-eb08246-second-reviewer-support/full_init_mutants_eb.py` | Not run as written | The edits it builds when it runs are v13's E30 and E31 |

### 9B. The tests this record and the closure ledger cite (`consensus-18-replay/`)

Each ran as `python3 -I -B SCRIPT REPO` from an empty folder, on a copy of the repair commit's tree that also holds the repository's history.

| Script | Baseline | Result on this commit |
|---|---|---|
| `consensus-18-replay/plan_text_tests.py` | Fails on ed8ba1e: 68 of 68 tests fail | Exit 0: 68 of 68 pass |
| `consensus-18-replay/plan_text_tests_correction.py` | Fails on the first repairs: 11 of 11 tests fail (6 of 11 on ed8ba1e) | Exit 0: 11 of 11 pass |
| `consensus-18-replay/plan_text_tests_round2.py` | Fails on the corrected tree as reviewed: 8 of 8 tests fail | Exit 0: 8 of 8 pass (rule 10's ternary clause, two tests; DA6's square in PLAN and the conversion track; the two published runs in the three places; the 29.3% bound) |
| `consensus-18-replay/archive_moved_blocks.py` | One archived line changed in a copy: exit 1, the line named | Exit 0: 36 moved lines checked against the `PLAN.md` of the commit before the archive was added, none not verbatim |
| `consensus-18-replay/plan_numbers.py` | Not applicable (arithmetic) | Exit 0: 0.1990; (0.478/0.199)² = 5.77; D3's coefficient 10.51; 1.1168/(1 - h2(0.01)) = 1.2150; 16.6%; 32.0 to 55.6; 1.0078; 3.170; 87,249; the LFM rates 1.12587 and 1.12673; each as PLAN and README state |
| `consensus-18-replay/seed_counts.py` | Not applicable | Exit 0: 4, 10 and 33 seeds at 90% power for spreads 0.2, 0.5 and 1.0 (allowance 0.5824); with allowance 0.58, 4, 10 and 34 (FR-333's table) |
| `consensus-18-replay/flip_sets.py` | Not applicable (reads the committed outputs) | Exit 0: 24 scored settings at the start model (the three sets of `smol_signs2.py` each scored with two scale sets) holding 20 distinct flip sets, 21 with the second pass, as PLAN section 2M states (twenty sets, 21 nominal settings, two of which flip the same 16,598 signs) |
| `consensus-18-replay/u3_table.py` | Fails on ed8ba1e: its U3 rows differ from the regenerated table | Exit 0: `../../scripts/real/smol_u3.py`'s output equals `../../results/smollm2/u3.txt` byte for byte, and PLAN's four U3 rows match it (20, 11, 9 and 8 checkpoints; KL correlations 0.96, 0.99, 0.65 and 0.99) |
| `consensus-18-replay/toy_means.py` | Not applicable (each toy runs from a temporary copy of `../../scripts/toy`) | Exit 0: PLAN's three toy tables reproduced as means of seeds 0, 1 and 2, the exp_twosided cells 77.9, 89.0 and 94.7 among them |
| `consensus-18-replay/plans_numbers.py` | Not applicable | Exit 0: 48.0%, 42.5% and 10.3% of the teacher's 0.338; 576 = 4 × 128 + 64; column factors 0.2% to 4.1% |
| `consensus-18-replay/blocks_lines.py` | In-process baseline passes | Exit 0: for each decision D1 to D15 rejected alone, the unreached trophies and direct consumers, for comparison with its Blocks line in `../plans/shared-rules.md` section 9 (D7: the eight T7 trophies; D9: T0 only; D10: MAP-FIRST only; D11: the five MAP-1BIT trophies; D14: QUAL, FIRST_QUAL and 14 trophies, each as its line states) |
| `consensus-18-replay/register_paths.py` | Not applicable | Exit 0: no unresolved path in the registers (`../*.md`) or the specifications; the names it prints are bare file names used as names in PLAN, README and the plans |
| `consensus-18-replay/register_numbers.py` | Not applicable (arithmetic) | Exit 0: 51.3%; about four and three standard errors; the FP16 range; a 15% spread at -19% and +27%; 71.0% and 85.9% as means of ratios |
| `consensus-18-replay/queue_rows.py` | Not applicable | Exit 0: 66 open PLAN rows, 66 listed in research-queue section 7, none missing, none extra, header 66 |
| `consensus-18-replay/archive_numbers.py` | Not applicable (arithmetic) | Exit 0: every figure of the archive errata as each erratum states |
| `consensus-18-replay/verifier_exit_status.py` | Each verifier passes unchanged with exit 0 first | Exit 0: the four verifiers exit 1 with "1 checks FAIL" when one failed check is planted |
| `consensus-18-replay/scripts_planted_cases.py` | Each unchanged verifier passes first | Exit 0, 60 cases pass, none fails: the 18 removals of the cage certificate's rules each print a failed check and exit 1, the four solver and input rules each fail, the flip price and inverse-map rules each fail when removed, and the synthetic cases of FR-155, FR-190, FR-191, FR-193, FR-194, FR-196 and FR-197 (the last also under `python3 -O`) pass |
| `consensus-18-replay/exclusion_lock_reach.py` | In-process baseline passes | Exit 0: of 655 nodes the default schedule reaches 649; a failed exclusion lock leaves 525 unreached, 154 of the 174 typed inputs and all 19 admission nodes, as `design-questions-consensus-18.md` FR-323 states |
| `consensus-18-replay/drop_sweep.py` | In-process baseline passes | Exit 0: 2,156 dependencies dropped, 895 accepted under M1, 193 of them changing meaning, none raising an exception; FR-306's three examples accepted and its three STARTS cases refused, as the design file's Part 1 states |
| `consensus-18-replay/row_removal_sweep.py` | In-process baseline passes | Exit 0: 6,859 single-row removals of every reviewed table, 0 crashes, and every table, row and shared container the same object holding the same objects at the end |
| `consensus-18-replay/schema_clause_removals.py` | In-process baseline passes | Exit 0: 82 removals of the schema stages' rules and clauses, each one failing every schema case that names it; none leaves a case passing |
| `consensus-18-replay/fr308_twins.py` | Not applicable | Exit 0: 29 Boole-branch nodes, 33 in all; 26 have a PrismML twin with lineage prism; S4.boole's and B4d.boole's twins carry lineage none and A2.4fp.boole has no twin, as `design-questions-consensus-18.md` FR-308 states |

### 9C. The first reviewer's attack, case, matrix and fuzz replays (consensus 12 to 17)

| Script | Baseline | Result on this commit |
|---|---|---|
| `consensus-12-replay/first_reviewer_fresh_attacks_v7.py` | In-process baseline passes | 22 cases OK, then stops at S01's A5.lfm2.conv case: its fixture forces an explicit raw recipe that contradicts the issued key F2 (kl), now refused by name (FR-008). On ed8ba1e it ran to F22. Superseded by v8 to v12, which hold its cases |
| `consensus-13-replay/first_reviewer_fresh_attacks_v8.py` | In-process baseline passes | 34 cases OK (Y01 to Y19, S01 to S11), then stops at S12 with a refusal by name ("A4.5train's selection names A4.4armRaw, which never passed ..."), as on ed8ba1e; superseded by v10 |
| `consensus-13-replay/old_audit_port_v7.py` | In-process baseline passes | Exit 0; its only acceptance is M23 under regeneration, as its README says; the DISP.a45 case is now refused at the schema stage (FR-001, FR-010) |
| `consensus-14-replay/first_reviewer_fresh_attacks_v9.py` | In-process baseline passes | As v8: 34 OK, stops at S12, as on ed8ba1e; superseded by v10 |
| `consensus-14-replay/recipe_cases_v9.py` | In-process baseline passes | 22 ok, 1 BAD: J25 uses the retired award value "prior", refused as an invalid award fixture; as on ed8ba1e; translated in `consensus-15-replay/recipe_cases_v10.py` |
| `consensus-14-replay/fuzz_schedules_v9.py`, seed 7, 400 schedules | In-process baseline passes | Crashes 0, accepted 117; as on ed8ba1e |
| `consensus-14-replay/fuzz_schedules_v9.py`, seed 23, 400 schedules | In-process baseline passes | Crashes 0, accepted 125; as on ed8ba1e |
| `consensus-15-replay/first_reviewer_fresh_attacks_v10.py` | In-process baseline passes | 137 cases, 0 misses; as on ed8ba1e |
| `consensus-15-replay/recipe_cases_v10.py` | In-process baseline passes | All 23 cases ok; J25b's refusal now names the key conflict (FR-008) |
| `consensus-15-replay/reviewer_cases_v10.py` | In-process baseline passes | 30 cases, 0 bad; as on ed8ba1e |
| `consensus-15-replay/fuzz_schedules_v10.py`, seed 7, 400 schedules | In-process baseline passes | Crashes 0, no broken invariant, accepted 137; as on ed8ba1e |
| `consensus-15-replay/fuzz_schedules_v10.py`, seed 23, 400 schedules | In-process baseline passes | Crashes 0, no broken invariant, accepted 133; as on ed8ba1e |
| `consensus-16-replay/cut_matrix.py` | In-process baseline passes | 450 cases, 0 mismatches |
| `consensus-16-replay/template_matrix.py` | In-process baseline passes | 608 cases, 0 mismatches |
| `consensus-16-replay/history_matrix.py` | In-process baseline passes | 576 histories, 0 mismatches (the suite's own matrix has 768) |
| `consensus-16-replay/fuzz_histories_v11.py`, seed 7, 100 histories | In-process baseline passes | Crashes 0, broken 0, accepted 54; identical to the filed `integration-review-64e1945-second-reviewer-support/support/fuzz_7.log` |
| `consensus-16-replay/fuzz_histories_v11.py`, seed 23, 100 histories | In-process baseline passes | Crashes 0, broken 0, accepted 60; identical to the filed `integration-review-64e1945-second-reviewer-support/support/fuzz_23.log` |
| `consensus-16-replay/pressure_range.py`, seeds 0, 1 and 2 at 10,000 steps | Not applicable (toy, no checker) | Each identical to its filed log (`pressure_range_seed0.log` to `pressure_range_seed2.log`): the plan's medians, smallest group L1 norm 1.073, 1.143 and 1.126, no group at or inside the unit ball |
| `consensus-17-replay/first_reviewer_fresh_attacks_v12.py` | In-process baseline passes | K1 to K23 (24 cases, K21 in two parts), 0 misses; K19 and K20 are refused for their fixture's provenance, so they are no evidence for the history schema (erratum in consensus 17) |
| `integration-review-2b435e9-second-reviewer-support/replay/first_reviewer_fresh_attacks_v9.py` | As the original | Byte-identical to `consensus-14-replay/first_reviewer_fresh_attacks_v9.py`; same result |
| `integration-review-2b435e9-second-reviewer-support/replay/recipe_cases_v9.py` | As the original | Byte-identical to `consensus-14-replay/recipe_cases_v9.py`; same result |
| `integration-review-2b435e9-second-reviewer-support/replay/fuzz_schedules_v9.py` | As the original | Byte-identical to `consensus-14-replay/fuzz_schedules_v9.py`; same result |
| `integration-review-8ba2b07-second-reviewer-support/first_reviewer_fresh_attacks_v10.py` | As the original | Byte-identical to `consensus-15-replay/first_reviewer_fresh_attacks_v10.py`; same result |
| `integration-review-8ba2b07-second-reviewer-support/recipe_cases_v10.py` | As the original | Byte-identical to `consensus-15-replay/recipe_cases_v10.py`; same result |
| `integration-review-8ba2b07-second-reviewer-support/reviewer_cases_v10.py` | As the original | Byte-identical to `consensus-15-replay/reviewer_cases_v10.py`; same result |
| `integration-review-8ba2b07-second-reviewer-support/fuzz_schedules_v10.py` | As the original | Byte-identical to `consensus-15-replay/fuzz_schedules_v10.py`; same result |
| `integration-review-e4632b6-second-reviewer-support/replay/first_reviewer_fresh_attacks_v8.py` | As the original | Byte-identical to `consensus-13-replay/first_reviewer_fresh_attacks_v8.py`; same result |
| `integration-review-e4632b6-second-reviewer-support/replay/old_audit_port_v7.py` | As the original | Byte-identical to `consensus-13-replay/old_audit_port_v7.py`; same result |
| `integration-review-eb08246-second-reviewer-support/shipped_replay/first_reviewer_fresh_attacks_v7.py` | As the original | Byte-identical to `consensus-12-replay/first_reviewer_fresh_attacks_v7.py`; same result |

### 9D. The second reviewer's plan and checker scripts

| Script | Baseline | Result on this commit |
|---|---|---|
| `integration-review-0d7387d-second-reviewer-support/audit.py` | Its own printed baseline `[]` passes | Stops at its first schedule fixture: it forces a status on the request REQ.lfm2, which the simulator refuses ("only BLOCKED may be forced"); as on ed8ba1e |
| `integration-review-bfb09c9-second-reviewer-support/prior_0d7387d/audit.py` | As the original | Byte-identical to the 0d7387d `audit.py`; same result |
| `integration-review-0d7387d-second-reviewer-support/arithmetic.py` | Not applicable | Identical to its filed `arithmetic.txt` |
| `integration-review-bfb09c9-second-reviewer-support/prior_0d7387d/arithmetic.py` | Not applicable | Byte-identical to the 0d7387d `arithmetic.py`; same result |
| `integration-review-0d7387d-second-reviewer-support/catalogue.py` | Not applicable | Stops with KeyError 'CROSS_SCOPE', a contract table since removed; as on ed8ba1e |
| `integration-review-bfb09c9-second-reviewer-support/prior_0d7387d/catalogue.py` | As the original | Byte-identical to the 0d7387d `catalogue.py`; same result |
| `integration-review-2b435e9-second-reviewer-support/fresh_schedule.py` | In-process baseline passes | C1 to C6b run (C6, C6b refused by name), then stops at C7's pilot-free infeasibility, refused by name; as on ed8ba1e; translated in `consensus-15-replay/reviewer_cases_v10.py` |
| `integration-review-2b435e9-second-reviewer-support/fresh_catalogue.py` | In-process baseline passes | I1 to I5 all refused by name; as on ed8ba1e |
| `integration-review-2b435e9-second-reviewer-support/row_register.py` | Not applicable | Stops with KeyError 'A2.4adm' (row renamed); as on ed8ba1e |
| `integration-review-2b435e9-second-reviewer-support/replay_s4_check.py` | Not applicable | Identical to its filed log |
| `integration-review-2b435e9-second-reviewer-support/replay_catalogue_schema.py` | In-process baseline passes | Every malformed row named; identical to its filed log |
| `integration-review-2b435e9-second-reviewer-support/replay_map_route_case.py` | In-process baseline passes | Identical to its filed log |
| `integration-review-2b435e9-second-reviewer-support/replay_race_disposition.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-2b435e9-second-reviewer-support/replay_fresh_e463.py` | In-process baseline passes | Runs to J27, then stops at J10's pilot forced UNAVAILABLE with its teacher targets admitted, refused by name; as on ed8ba1e apart from H_CONFIRM.qwen now resting on F0 (FR-018) and the oracle messages of FR-010; translated in `consensus-14-replay/recipe_cases_v9.py` and `consensus-15-replay/recipe_cases_v10.py` |
| `integration-review-2b435e9-second-reviewer-support/cut_witness.py` | In-process baseline passes | Stops at its first case, the cut closed while A4.4armRaw can still give a checkpoint, refused by name; as on ed8ba1e |
| `integration-review-2f69277-second-reviewer-support/ported_replay/old_audit_port_v6.py` | Its own printed baseline `[]` passes | As the 0d7387d `audit.py` |
| `integration-review-2f69277-second-reviewer-support/ported_replay/first_reviewer_fresh_attacks.py` | In-process baseline passes | Exit 0, "accepted: 0". On ed8ba1e "accepted: 1": its "init from another context" case ended in a KeyError the script counted as accepted; it is now a named schema refusal (FR-001) |
| `integration-review-2f69277-second-reviewer-support/ported_replay/arithmetic.py` | Not applicable | Identical to its filed `arithmetic.txt` |
| `integration-review-2f69277-second-reviewer-support/fresh_attacks.py` | In-process baseline passes | Exit 0; its S cases use fixture forms since retired and are refused by name; Y07 names the removed node INIT.race and raises in the script itself; as on ed8ba1e |
| `integration-review-2f69277-second-reviewer-support/catalogue_audit.py` | Not applicable | Stops with KeyError ('A1.4', 'pass') (old contract layout); as on ed8ba1e |
| `integration-review-2f69277-second-reviewer-support/variant_wait.py` | In-process baseline passes | Stops at the retired variants fixture form, refused by name; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/support/extra_operand_cases.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/support/fresh_interactions.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/support/operand_crosscheck.py` | In-process baseline passes | Exit 0, "render equal True"; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/support/ordering_witness.py` | In-process baseline passes | Identical to its filed log |
| `integration-review-64e1945-second-reviewer-support/support/flip_edge.py` | Not applicable | Identical to its filed log |
| `integration-review-64e1945-second-reviewer-support/support/grouping_counterexample.py` | Not applicable | Identical to its filed log |
| `integration-review-64e1945-second-reviewer-support/full_read/full_read_witnesses.py` | Not applicable | Stops at its assertion on a shared-rules sentence that consensus 17 changed; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/full_read/history_c_identity_witness.py` | In-process baseline passes | Exit 0; both negative controls refused by name; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/full_read/research_a_cage_witness.py` | Not applicable | Stops with NameError '_inputs': it extracts `project` alone, and the repaired closed form calls the module's helpers (section 4H); on ed8ba1e it stopped at the named infeasible-radius refusal |
| `integration-review-64e1945-second-reviewer-support/full_read/code_support/auxiliary_operands.py` | In-process baseline passes ("Final baseline restored: []") | "Accepted invalid amendments: 0 of 9"; as on ed8ba1e |
| `integration-review-64e1945-second-reviewer-support/full_read/research_b_support/cage_certificate_fp16.py` | Not applicable | Identical to its filed log |
| `integration-review-74d9b2c-second-reviewer-support/audit.py` | Not applicable | Stops with a ValueError unpacking an old contract field; as on ed8ba1e. Its mutations split the checker at a marker line it no longer has, so v13 does not hold them (section 7, item 1) |
| `integration-review-d47cbc8-second-reviewer-support/prior_audit_74d9b2c.py` | As the original | Byte-identical to the 74d9b2c `audit.py`; same result |
| `integration-review-74d9b2c-second-reviewer-support/arithmetic.py` | Not applicable | Identical to its filed `arithmetic.txt` |
| `integration-review-8ba2b07-second-reviewer-support/evidence_extra.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-8ba2b07-second-reviewer-support/fresh_catalogue.py` | In-process baseline passes | Stops at its W7 step, refused because the edited key table leaves the reviewed key domain, as the consensus-16 replay README says |
| `integration-review-8ba2b07-second-reviewer-support/fresh_direct.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-8ba2b07-second-reviewer-support/history_policy.py` | In-process baseline passes | Exit 0; L15 refused by name; as on ed8ba1e |
| `integration-review-8ba2b07-second-reviewer-support/row_register.py` | Not applicable | Stops at its assertion on 8ba2b07's rows, as the consensus-16 replay README says |
| `integration-review-8ba2b07-second-reviewer-support/full_read_checks/additional_subjects.py` | Not applicable | Stops with KeyError 'A4.2', as the consensus-16 replay README says |
| `integration-review-8ba2b07-second-reviewer-support/coverage/history_c_current_crosscheck.py` | In-process baseline passes | Identical to its filed log |
| `integration-review-8ba2b07-second-reviewer-support/coverage/cage_zero_witness.py` | Not applicable | Stops at its assertion that the old inverse-map check rejects the zero point inside the unit L1 ball; the repaired `../../scripts/cage_inverse_check.py` accepts it (FR-192). On ed8ba1e it passed |
| `integration-review-8ba2b07-second-reviewer-support/coverage/ordering_witness.py` | In-process baseline passes | Identical to its filed log |
| `integration-review-8ba2b07-second-reviewer-support/coverage/code_support/direct_subject_scope.py` | In-process baseline passes | Stops at its assertion on 8ba2b07's subject list, as the consensus-16 replay README says |
| `integration-review-8ba2b07-second-reviewer-support/coverage/code_support/selector_subjects.py` | In-process baseline passes | Exit 0, static checker `[]`; as on ed8ba1e |
| `integration-review-8ba2b07-second-reviewer-support/coverage/math_edge_cases.py` | Not applicable | Run from the layout it expects (the tree beside a copy of its coverage folder): identical to its filed log |
| `integration-review-8ba2b07-second-reviewer-support/coverage/grouping_counterexample.py` | Not applicable | Identical to its filed log |
| `integration-review-bfb09c9-second-reviewer-support/old_audit_port.py` | Its own printed baseline `[]` passes | As the 0d7387d `audit.py` |
| `integration-review-bfb09c9-second-reviewer-support/catalogue_port.py` | Not applicable | Exit 0; its ledger differs from ed8ba1e's only by the graph's new edges and contract line numbers |
| `integration-review-bfb09c9-second-reviewer-support/fresh_attacks.py` | In-process baseline passes | Stops at S05 with KeyError 'TDATA.conf' (node split); X03 and X04 are now each one named schema error instead of an unknown dependency plus a cycle (FR-001) |
| `integration-review-bfb09c9-second-reviewer-support/supplemental.py` | In-process baseline passes | Stops at an UNAVAILABLE forced on B6, which has no registered optional disposition, refused by name; as on ed8ba1e |
| `integration-review-d47cbc8-second-reviewer-support/audit.py` | Not applicable | As the 74d9b2c `audit.py` |
| `integration-review-d47cbc8-second-reviewer-support/arithmetic.py` | Not applicable | Identical to its filed `arithmetic.txt` |
| `integration-review-e4632b6-second-reviewer-support/catalogue_schema.py` | In-process baseline passes | Every malformed row named; as on ed8ba1e |
| `integration-review-e4632b6-second-reviewer-support/fresh_e463.py` | In-process baseline passes | As `integration-review-2b435e9-second-reviewer-support/replay_fresh_e463.py` |
| `integration-review-e4632b6-second-reviewer-support/map_route_case.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-e4632b6-second-reviewer-support/race_disposition.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-e4632b6-second-reviewer-support/row_register.py` | Not applicable | Stops with KeyError 'A4.5train' (old register layout); as on ed8ba1e |
| `integration-review-e4632b6-second-reviewer-support/s4_check.py` | Not applicable | Identical to its filed log |
| `integration-review-eb08246-second-reviewer-support/fresh_eb.py` | In-process baseline passes | Exit 0; as on ed8ba1e |
| `integration-review-eb08246-second-reviewer-support/check_local_fix.py` | In-process baseline passes | Identical to its filed `check_local_fix.txt` |
| `integration-review-eb08246-second-reviewer-support/catalogue_rows.py` | Not applicable | Exit 0; as on ed8ba1e |

Not run, because they do not test the plan or checker: the second reviewer's full-read and coverage tools (`partition.py`, `read_chunks.py`, `compact.py`, the `history_*` views, marks and records, `verify_coverage.py`, `verify_full_read.py`, `coverage.py`, `crosswalk_check.py`, which rebuilds the reviewed commit's crosswalk from its own compact records, and `archive_audit.py`, which reads a delivered package) and `integration-review-2b435e9-second-reviewer-support/package_replay_status.py` (the packaging status of a delivery).

### 9E. The changed scripts

| Script | Baseline | Result on this commit |
|---|---|---|
| `../../scripts/cage_projection_check.py` | Not applicable (its own run is the test; its planted cases are in 9B) | Exit 0, "all checks pass": 13 of 13 regression cases, 6 of 6 rounding regression cases with 3 of 3 wrong points refused, 17 of 17 wrong points refused by the certificate, largest relative radius error 3.0e-16 |
| `../../scripts/cage_zero_check.py` | Not applicable | Exit 0, "all checks pass": 2,000 of 2,000 round trips across both regions |
| `../../scripts/kurtosis_replicate_check.py` | Not applicable | Exit 0, "all checks pass": 202.5, 98.3, 93.4 and 92.9 at sizes 2, 20, 200 and 2,000, limit 92.8 |
| `../../scripts/flip_price_check.py` | Not applicable | Exit 0, "all checks pass": 6 of 6 invalid requested scales refused (negative zero included), the same reduced-error ratio at H and H × 1e-17 |
| `../../scripts/cage_inverse_check.py` | Not applicable | Exit 0: the derived rule 2,000 of 2,000 exact outside the unit L1 ball and 2,000 of 2,000 inside it; the three printed variants 0 of 2,000 |
| `../../scripts/plateau_check.py` | Not applicable | Exit 0: weight over m at 1.05U is 1.0054 for each delta |
| `../../scripts/b10_bits.py` | Not applicable | Exit 0: every printed figure equals ed8ba1e's at five decimals (the change for LFM2's 64-wide vectors is 8.2e-8 bits per weight) |
| `../../scripts/b11_grid.py` | Not applicable | On a synthetic grid with lines on the crop's last row and column it reports them (ed8ba1e's version drops them) |
| `../../scripts/tools/paired_evidence.py` | Not applicable | Exit 0 on a valid file with strict JSON output equal to ed8ba1e's; a zero reference refused by name with exit 1, also under `python3 -O` |
| `../../scripts/real/smol_u3.py` | Not applicable | Exit 0; its output is byte-identical to the committed `../../results/smollm2/u3.txt` (20, 11, 9 and 8 checkpoints) |
| `../../scripts/real/real_acts.py` | Not applicable (needs the model weights) | Its stated text hash reproduced from the 17 license files of Ubuntu 24.04.5 |
| `../../scripts/toy/exp_scalesplit.py` | Not applicable | Docstring changes only (syntax trees identical); seed 0 output byte-identical to ed8ba1e's |
| `../../scripts/toy/exp_vertex_ml.py` | Not applicable | Docstring changes only (syntax trees identical) |
| `../../scripts/real/` (`real_fn.py`: docstring only; `real_whole.py`, `smol_c85b.py`, `smol_exp.py`, `smol_freesigns.py`, `smol_swap.py`, `smol_tied_diag.py`, `smol_train.py`, `smol_train_tied.py`: code) | Not applicable (they need the model weights) | The changed code run on synthetic inputs in `consensus-18-replay/scripts_planted_cases.py` (9B) |
| `../../results/smollm2/` JSON files | Not applicable | The six converted files parse as strict JSON and equal ed8ba1e's with NaN written as null |

## 10. Design questions for the second reviewer

`design-questions-consensus-18.md` sets out each item with its defect, root cause, evidence, the options measured and their costs, the first reviewer's recommendation and the question asked. Nothing in it is built.

- Part 1, what the checker pins and to what source: FR-306 (a dependency register), FR-307 (done edges onto locks), FR-308 (publisher lineage), FR-309 (operand lineage), FR-310 (subtypes), FR-311 (neutral scope), FR-312 (map-track membership), FR-313 (the H author's inputs), FR-314 (the packing rule), FR-317 (data operands), FR-318 (recursive continuation), FR-319 (oracle sources).
- Part 2, nodes, ports and locks: FR-325 (the F0 split), FR-324 (semantic wiring), FR-321 (comparator verification), FR-315 (A3.3's control), FR-316 (P2 and P1), FR-320 (the transfer's calibration), FR-019 (the race's start generators), FR-023 (A4.2's D read).
- Part 3, scheduling: FR-322 (independence by route), FR-332 (reissuing a transfer request).
- Part 4, rulings: FR-323 (screening gate cases), FR-326 (B4p's fit), FR-327 (AUDIT_ONLY_AUTH), FR-328 (A4.3 unavailable), FR-329 (T5's label), FR-333 (T8's seed-count alpha), FR-334 (H13's mixed ternary layers under D4).
- Part 5, process: FR-330 (corrections that reach one row), FR-331 (the test harness's structure).

## 11. For the second reviewer's check

1. Run the suite on this commit: 782 of 782 checks should pass, with `workflow_check.txt` and `workflow.json` reproduced byte for byte; `derive` and `render_crosswalk` should reproduce `contract.py` and `crosswalk.md`.
2. Run `consensus-18-replay/whole_suite_mutants_v13.py`, which checks its baseline first. Run no earlier partial-copy whole-suite script against this tree without the same check.
3. Attack the referential stage with an unknown name in any graph, contract or oracle table; attack the registered vocabularies through either text or the oracle alone.
4. Attack the cage verifier's certificate with wrong points of your own. The archived `research_a_cage_witness.py` extracts one function and cannot run on the closed form; load the whole module to test it.
5. For each reopened entry, check every place its research record is cited.
6. Check that every "Erratum (consensus 18)" names a correct line and value.
7. Decide or return each design item in `design-questions-consensus-18.md`.
8. Confirm or return each of the 39 entries awaiting you, and read the repair commit in full.


## Erratum (consensus 19): FR-256 replay provenance

The FR-256 stage of `consensus-18-replay/archive_numbers.py` originally printed the supplied percentages rather than reconstructing the statistic. The corrected replay now reads the recorded candidate transcription in `batch-14-second-reviewer-support/s191_transcription.csv` and independently enumerates unordered pairs, excluding exact score ties and counting proxy ties as half agreement. For Qwen, strict less than two points gives 175.5/256 = 68.554688%; inclusive at most two gives 185.5/266 = 69.736842%. For Devstral the corresponding values are 217.5/327 = 66.513761% and 224.5/334 = 67.215569%. The values in the first reviewer's corrected assertion were right; the claimed recomputation was not. This is a replay from an archived transcription, not a fresh measurement or reading of the source's original figure.


## Erratum (consensus 20): three replay descriptions

- Line 420: `consensus-18-replay/whole_suite_mutants_v13.py` holds 73 suite mutants (its `mutants` table) and 12 schema cases (`schema_cases`), not 72 and 13; P16d is a suite mutant. The total of 85 is right.
- Line 433: `integration-review-bfb09c9-second-reviewer-support/fresh_full_suite.py`'s X03 (line 7) finds A4.5train's edge on `TDATA.conf` and renames it to `TDATA.race`, not to `TDATA.conf`. The rest holds: no edge on `TDATA.conf` remains, so the script stops with StopIteration, and v13 restates the attack on `TDATA.conf.raw`.
- Line 501: `consensus-16-replay/history_matrix.py`'s "576 histories, 0 mismatches" cannot test its later-candidate branch, and that branch's oracle names the wrong version (`consensus-16-replay/README.md`, consensus 20 erratum). The suite's own matrix, corrected under FR-005 (line 62), is the evidence for that branch.
