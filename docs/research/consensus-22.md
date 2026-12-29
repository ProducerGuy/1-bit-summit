# Consensus 22: the first reviewer's review of Repair 25, and Repair 26

The second reviewer's Repair 25 reviewed the first reviewer's Repair 24 (692a61a) and repaired what it found (`second-reviewer-repair-25.md`, `repair-25-support/`). It is filed unchanged as commit b06a30a. The closure ledger left nine entries FIXED for the first reviewer: S-33, FR-330, N20-05, N21-02, N21-03, N22-01, N22-02, N22-03 and N22-04.

## 1. Verdict

1. Planning is not closed.
2. Of the nine FIXED entries, four are confirmed (S-33, N22-01, N22-03, N22-04) and five are returned with witnesses (FR-330, N20-05, N21-02, N21-03, N22-02).
3. Two confirmed entries are reopened (N20-02, S-36), and three new groups are opened (N23-01 to N23-03). None changes a design decision, a requirement, a threshold or a forecast.
4. Every returned, reopened and new defect is repaired in Repair 26 and stands FIXED, awaiting the second reviewer.
5. The repository was read in full, every line of every file, for this review (section 7).

## 2. The nine FIXED entries

### 2A. Confirmed (4)

- **S-33.** C41 stays open; C136 now reports the batch 9 reading as reported, with the tool-account limitation; the research queue's rows agree with both.
- **N22-01.** The base reproduces the defect (18 rows, byte-identical to `repair-25-support/n22_01_proof24.log`). Across 285 stop fixtures (every reason, every request task forced blocked or technical, initial and later stops), the repaired checker adds nothing to the base and changes no issued or inherited status; it withholds exactly the request work the base issued after the disposition, and what depends on it. A technical status forced after a stop is not dispatched and its fault is refused (BAD_RETRY); a retry beside the stop gives TERMINAL_CONFLICT; work forced in a later version gives CLOSED_REQUEST; a forged history gives PRIOR_MALFORMED. Earlier evidence and unrelated work (the floor, B13, the other family's score, A4.7, A4.4) stay. Across 741 fixtures, nothing lawful at the base is refused except the stop fixtures and the same-version retries of N22-03.
- **N22-03.** The order of the issued statuses is the simulator's dispatch order, and refusing a retry of an attempt issued before its own request within one version follows shared-rules 2C items 7 and 9 and conversion-track A5. The base allowed more than the record names: VA_DESC.{f} runs before F2 and so necessarily before the request, and under a verified_ce or kl_verified recipe its same-version retry was accepted, as was RAW_ASM.{f}'s under kl_raw; ten such retries in all, not six (`second-reviewer-repair-25.md` line 32). The repair refuses all ten. Retries across versions, and same-version conversion and score retries after the request, behave exactly as at the base, and the FR-332 exhaustion rule is untouched (432 retry and exhaustion fixtures give the base's result). The changed expectation of the Repair 22 adversarial witness is right: its fixture issues the generation stage at position 491, before the request at 505.
- **N22-04.** `batch-2-findings.md` lines 111 and 121 report 4-bit embedding and output and limit the unknown to a 1-bit embedding or output matrix; the comparison erratum states that, and I14 already does.

### 2B. Returned (5)

- **FR-330.** The mechanism holds: 34 independent attacks (changed headings, neighbouring lines, erratum contexts with only their digest refreshed, routing changes, dropped or added cross-record targets with everything regenerated, narrowed or diverted pins, removed bindings, schema mutations) give their named refusals, the migration carried no changed pair (2,558 carried rows identical in outcome, note, quote and scope; 492 new or changed pairs reviewed fresh), and every one of the 492 pairs agrees on independent reading but one disputed at low confidence (section 6). A literal reading of the whole citation register (57,647 lines) against its errata found dispositions that misstate their pair, older than this round: the note at conversion-track line 425 against `batch-4-findings.md` line 476 names A4.7 where the line sits under A3.3 (also in `repair-21-support/science/review_followup.py` line 78); ideas I29 against `batch-10-second-reviewer.md` line 631 and ideas I13 against `batch-2-findings.md` line 262 are CORRECTED with quotes that state no correction, while their notes argue the lines are not affected; the two quotes on ranked-work line 19 against `batch-9-findings.md` line 387 and `batch-4-findings.md` line 453 are crossed (the first states the premise, the next clause the correction); eleven notes written by the first reviewer in Repair 24, on directive-ledger lines 55 to 59 and 105, list other errata's claims as their own erratum's; and the reviewed summary of erratum E141 (`plan-review-comparison.md` lines 182 to 186) says the MAP-LFM figures are conditional estimates, where the erratum says only that section 6 does not hold them.
- **N20-05.** Two statements of the corrected first-update claim remain outside every erratum's places. `batch-9-findings.md` line 12 ("nothing but scales moves for hundreds to thousands of steps, then signs cross in a wave") summarises lines 77 and 149, which the Repair 25 erratum corrects. `batch-9-comparison.md` line 9 credits "the two papers that start exactly at the parent and move from the first step", the claim corrected at `batch-9-findings.md` lines 11, 86 and 150 and contradicted by the same comparison's line 7. This is the omission for which N20-05 was returned on Repair 23.
- **N21-02.** Two defects. The first reviewer's filed witness `consensus-21-replay/privacy_scan.py` was replaced in place: its bytes (SHA-256 0437c133…) are no longer in the tree, while its log, its README entry, `consensus-21.md` line 116 and the ledger's N21-02 test cell still describe it. The same round kept originals beside successors for its other replaced witnesses (`adversarial_current_witness.py`, `closed_primary_current_witness.py`, `archive_proof_repair25.py`). And the repaired scanner does not look for participants' names, the convention of shared-rules 2A item 1 and the owner's first privacy concern: a planted assistant name, vendor name, connector name and codename, and the owner's and the second reviewer's names used for persons, all pass with no finding. The delivered tree holds no such name; a scan of every file found none.
- **N21-03.** The rows of the two Repair 25 rounds lack values for the six fields that closure-ledger.md line 3 requires: "See final replay results and limitations", "None counted twice with the preceding review" and "See exact reading and replay records" are not counts or compliance statements. FR-332's test cell still names `repair-22-support/checker/adversarial.py` as current, which now exits 1 by design after N22-03, with no mark that it is historical or pointer to its successor; S-21's cell likewise names `repair-19-support/archive_proof.py` unmarked, which has exited 1 (S21_ARCHIVE_LAYOUT) since Repair 25 appended an erratum to the archive, beside its current successor `repair-25-support/archive_proof_repair25.py`, which passes. And `consensus-21.md` line 95 still states the 1,399-file attribution that the ledger corrects.
- **N22-02.** The science of the corrections holds: S35's squashing function, adaptive optimizer, clipped start and the two figures 9.56 and 9.62 (`batch-10-comparison.md` lines 119 and 122); rule 11's feature-statistics contrast (`batch-6-findings.md` lines 181 to 184); the linear theorem, the stationary-teacher statement and the local factor, with the finite q=4 counterexample recomputed (at w=1 and eta=0.2 the finite factors are 0.3584, 0.3914 and 0.3133 against the local 1/3); and the DiscQuant distinction, with the rank-one counterexample verified and a second one built with an interior teacher. Two defects in ideas I5. The new evidence cell writes `1/[(q-1)|w|^(q-2)]` with unescaped table pipes, so the row has ten cells against an eight-column header and its odds and status do not show. And its "What it claims" cell was rewritten from the idea itself into a hedged hypothesis with "a separate shell-promoting force", which the cited sources say they do not supply (`batch-6-findings.md` lines 12 and 146), moving the kept 8% and 5% judgments onto a different idea against "odds unchanged".

## 3. Reopened entries and new groups

- **N20-02 (reopened).** Four members of each primary request's work have no regression case: ONGEN, ONDESC, RAW_ASM and VA_DESC. Removing ONGEN and ONDESC, or RAW_ASM and VA_DESC, from `request_work` lets a disposed request launch them in the next version, and the full suite still passes 1,030 of 1,030. The requirement is conversion-track A5 and shared-rules 2C item 9; the gap is older than Repair 25.
- **S-36 (reopened).** `batch-9-findings.md` line 199 still gives SDQ-LLM's stored rate as 3.16 bits; consensus 18 corrected the same figure to 3.17 in `batch-6-comparison.md` and PLAN S136 but missed this row.
- **N23-01 (operative plan text).** Four PLAN table rows are split by pipes inside code spans, so each loses its last cell: line 119 (S37, `max(|w|^(1+e), b*|w|^q)`), line 289 (`min ||W X - W_q X_q||`), line 1021 (C28, its status) and line 1126 (C140, its status). C80 and the docstring of `scripts/real/real_whole.py` say "three ways" where the script runs four conversions, as PLAN section 2J reports (the "scales" arm was never described). Shared-rules section 8 lists the consensus rounds as `consensus-1.md` to `consensus-20.md`, while later rounds exist.
- **N23-02 (record facts).** `plan-sections-1a-1b-2026-12-26.md` line 24 still gives "T1a and T1b alone 90%" as a conversion-track figure, withdrawn in consensus 20 (line 87) and absent from conversion-track. `consensus-10.md` item 4 counts 144 mutations "beside the earlier rounds' R, E and N series", which total 83 with 25 + 83 + 37 = 145: N13 was not carried, and the record does not say so. `consensus-15-replay/README.md` line 8 names cases J01 to J27 where the script holds J01 to J10 and J21 to J27. `batch-10-followup-comparison.md` line 85 counts 16 drawing sheets where there are 15. The consensus 20 erratum in `batch-13-second-reviewer.md` names JSONDecodeError for invalid UTF-8, where the archived reader raises UnicodeDecodeError.
- **N23-03 (support-record pointers).** Filed support records name files that were never filed or were filed elsewhere: `repair-21-support/wiring_rulings.md` lines 16 and 100 (and its identical copy under `grounding/`); `repair-22-support/reading/grounding-findings.txt` lines 26, 78, 109, 161, 173, 183 and 192; `repair-22-support/reading/mapping-review.txt` lines 28, 49, 51, 52, 58 and 62. `repair-23-support/README.txt` line 5 says ten assignment manifests where the folder holds twelve besides `all-files.json` (ten with acknowledgement records). `repair-25-support/n22-02-targeted.log` comes from an intermediate tree (159 errata, 2,969 pairs, 37 bindings, against the delivered 163, 3,050 and 41) without a label. `second-reviewer-repair-25.md` line 26 cites shared-rules section 2C for the re-review and routing requirements, which are in section 8 item 1, and line 32 says six where ten retries were affected. `consensus-21-replay/fr332_exhaustion.py` line 4 says three retry policies where it records four.

## 4. Repair 26

### 4A. Checker

- **N20-02.** A suite case withholds each of ONGEN, ONDESC, RAW_ASM and VA_DESC for each family and checks that it stays closed in later versions after a scientific disposition and after a stop. Each of the four code mutants in `consensus-22-replay/p10_make_mutant5.py`, which remove one of those jobs from `request_work`, must fail it; the suite gives 1,031 checks.

### 4B. Citation index (FR-330, N20-05, S-36, N23-02, N23-03)

- Each new erratum is indexed with its exact places, bound to its ledger entry and pinned like the earlier errata (`research_citations.py`, REQUIRED_CONSENSUS22); dropping a binding, binding to another entry, moving a place, adding a corrected record or removing the corrections is refused by name (`consensus-22-replay/fr330_consensus22_pins.py`).
- The misstated dispositions are corrected: the conversion-track line 425 note names A3.3; I29 and I13 against those two errata are NOT_AFFECTED, with their reasons; the ranked-work line 19 quotes are each the clause that states its own correction; the eleven directive-ledger notes name their own erratum's claims; E141's reviewed summary states what the erratum says.
- Every new or changed pair was read and given an outcome.

### 4C. Records and plan text

- **N20-05.** Dated consensus 22 errata in `batch-9-findings.md` (line 12) and `batch-9-comparison.md` (line 9).
- **S-36.** A dated consensus 22 erratum in `batch-9-findings.md` (line 199: 2 log2 3 = 3.17 bits).
- **N21-02.** The Repair 24 scanner is restored, byte for byte, as `consensus-21-replay/privacy_scan_repair24.py`; the second reviewer's Repair 25 scanner stays at its path; the successor `consensus-22-replay/privacy_scan.py` adds the refusal of participants' names (roles only; "Producer Guy" and model or dataset names such as GPT-2 and GPT-style are allowed), with `consensus-22-replay/privacy_archive_witness.py` showing every planted class refused, including six name injections. Errata in `consensus-21.md` and `consensus-21-replay/README.md` describe the files as they now stand. The ledger's N21-02 test cell names the successor.
- **N21-03.** The six fields of the two Repair 25 round rows are filled from the second reviewer's own `repair-25-support/verification/status.txt`; FR-332's test cell marks the Repair 22 adversarial script historical and names its successor, and S-21's cell marks `repair-19-support/archive_proof.py` historical; PLAN's odds paragraph points to the T1a and T1b erratum in section 10 of this record, which stands here because `archive_proof_repair25.py` pins the archive's exact suffix; the `consensus-21.md` erratum corrects line 95; the directive ledger's Repair 25 row gives that round's outcome instead of a pointer, and a row records this round.
- **N22-02.** I5's claim cell is restored word for word; its evidence cell keeps the Repair 25 correction, written `1/[(q-1) abs(w)^(q-2)]`, so the row has its eight cells.
- **N23-01.** The four PLAN rows escape their pipes and have their cells; C80 and the script's docstring say four ways and describe the scales arm; shared-rules section 8 keeps its range `consensus-1.md` to `consensus-20.md`, which the citation census routes and `consensus-20-replay/fr330_witness.py` checks, and adds consensus 21 and 22 and the second reviewer's five repair records by name.
- **N23-02 and N23-03.** Dated consensus 22 errata in `consensus-10.md`, `consensus-15-replay/README.md`, `batch-10-followup-comparison.md`, `batch-13-second-reviewer.md`, both copies of `repair-21-support/wiring_rulings.md`, `consensus-21.md` and `consensus-21-replay/README.md`; cross-record errata at the end of this record for `plan-sections-1a-1b-2026-12-26.md` line 24 (its moved-block pin is left as it is) and `second-reviewer-repair-25.md` lines 26 and 32; the text-file pointers are listed in section 5. No historical file was edited.

## 5. Support files corrected by this record

These files are text, not research records, so their corrections are listed here rather than as indexed errata.

- `repair-22-support/reading/grounding-findings.txt`: line 26's `*.recheck.log`, line 78's `P8_P9_role_and_coverage_draft.md`, line 173's `frozen_archive_followup_witness.log` and line 183's `supporting_reviewer_full_read.tsv` were not filed; line 109's `citation_review_method.md` is filed as `reading/citation-review-method.txt`; line 161's `frozen_recompute_figures.log` is byte for byte `grounding/final_scope_recompute_figures.log`; line 192's `frozen_fr330_full_historical_replay.log` is byte for byte `grounding/final_scope_fr330_full_historical_replay.log`. The figures quoted match the filed logs.
- `repair-22-support/reading/mapping-review.txt`: `integrated_mapping_witness.log` (lines 28 and 51), `mapping_source.patch` (49), `repaired_mapping_witness.log` (51), `mapping_workflow_check.log` (52), `frozen_integrated_mapping_witness.log` and `mapping_read_manifest.tsv` (58) and `historical_replay/` (62) were not filed. Only `baseline_mapping_witness.log` and `post_kl_scope_mapping_witness.log` are; the 54 of 54 mapping result is evidenced by the latter.
- `repair-23-support/README.txt` line 5: twelve assignment manifests besides `all-files.json`, of which the ten named have acknowledgement records; `root-original.json` and `root-before-tail.json` have none. Coverage is computed from `all-files.json` and the records, and is unaffected.
- `repair-25-support/n22-02-targeted.log` is from an intermediate tree; the delivered tree's figures are in `repair-25-support/verification/final-replays/noda.log`.

## 6. Not blocking

Recorded for the second reviewer; none breaks a rule or a ruling.

- `trials.md` line 36 (M2) against the PRISM Repair 25 erratum is CORRECTED; the line's "matching case for an already trained model" reads as the published analogue rather than PrismML's model, which consensus 20 corrected, so the outcome stands.
- The A2.3pre.tern scope is grounded on the A2.3 heading, while the node is introduced in A1.3 (conversion-track line 231); the heading-prefix rule allows it, and A2.3 describes the ternary reproduction. A4.4armRaw's edge to START_CAND is graded as clause evidence on conversion-track line 566, whose first sentence sets the raw arm apart; the same line's parenthesis supports the edge. P8 asks for neither to change.
- The new scanner refuses anonymous temporary folders and UTC offsets, which led to the edits of 43 historical logs; the edits are verified to change only those prefixes, and the owner has said these are not privacy concerns.
- Several records refer to the reviewers or the owner as he or his; these are roles, not names.
- The history check of N22-01 is not tested with work placed immediately after the disposition; it stands behind the identity check. The confirmation request's on-policy jobs showed no reachable difference when withheld.
- `repair-25-support/checker24_adversarial.py` prints without asserting, and the decision JSON files and `intermediate-suite-1028.log` are not described in the folder's README.

## 7. Method and reading

Eighteen supporting reviewers read the repository in full, every line of every one of its 2,029 files, in partitions of consecutive paths, each keeping a log of the files read with their line counts and hashes; searches, parsing and hash comparisons were used only beside the reading. Four lines too long for the reading tool (single lines of 91,590 and 133,933 characters among them) were read in chunks rejoined byte for byte. Four further reviewers attacked the repairs: the checker (N22-01, N22-03, FR-332), the citation index (FR-330, N20-05, N22-04), the science and plan text (N22-02, S-33, N20-05), and preservation, privacy and evidence (N21-02, N21-03). The lead reviewer ran the checker, reviewed the findings against the files and wrote the repairs.

## 8. Closure ledger, six fields

| Field | Count |
|---|---|
| Previous defects resolved | 4 of 9 |
| Previous defects remaining | 5 returned (FR-330, N20-05, N21-02, N21-03, N22-02) |
| Regressions | 2 confirmed entries reopened (N20-02, S-36) |
| New groups | 3 (N23-01 to N23-03) |
| Outstanding | 0 known after Repair 26; 10 FIXED await the second reviewer; 128 CONFIRMED |
| Full-read compliance | Complete: 2,029 of 2,029 files read line by line |

## 9. Replays

The suite, the witnesses and every heavy replay were run once on the final frozen tree of Repair 26, with no operative file changed after they began; the commands, counts and logs are in `consensus-22-replay/README.md`.

## 10. Cross-record errata

## Erratum (consensus 22): plan-sections-1a-1b-2026-12-26.md line 24, the T1a and T1b odds

`plan-sections-1a-1b-2026-12-26.md` line 24 gives conversion-track's odds including "T1a and T1b alone 90%". That figure is withdrawn: no earlier record holds it (`consensus-20.md` line 87, and the consensus 18 erratum in `consensus-2.md`), and conversion-track's T1 row gives no recorded odds for T1a and T1b alone. The other odds on that line match conversion-track section 2A.

## Erratum (consensus 22): second-reviewer-repair-25.md lines 26 and 32

Line 26 cites shared-rules section 2C for re-reviewing changed pairs and routing every reuse to every erratum that corrects its record; those requirements are in section 8 item 1. Line 32 counts six preparation outcomes that could be retried under a later-issued policy; ten could, including VA_DESC under the verified_ce and kl_verified recipes and RAW_ASM under kl_raw. The repair refuses all ten.

## Erratum (Repair 27): exact ranked-work disposition outcomes

Line 47 (read with line 24): of the two ranked-work line 19 pairs, the batch-9-findings.md line 387 erratum is marked CORRECTED with the quote "which motivates, but does not establish, the many-layer hypothesis". The batch-4-findings.md line 453 erratum is instead marked NOT_AFFECTED with an empty quote and the note that the paragraph asserts no fold or symmetry as bit-identical and draws no training history from the affected section. Thus the second quote was removed, not replaced by a matching correction clause. The filed outcomes are not changed by this correction to their description.

## Erratum (consensus 23): section 5, records filed under other names

Lines 64 and 65 call four records "not filed" that are filed under other names, and claim a byte identity that could not be checked.
- `repair-22-support/reading/grounding-findings.txt` line 78's `P8_P9_role_and_coverage_draft.md` is filed as `repair-22-support/reading/grounding-policy-review.txt` (its title is the P8, P9 and roles implementation notes, and its scope line calls it the draft for the integrating second reviewer).
- Line 183's `supporting_reviewer_full_read.tsv` is filed as `repair-22-support/reading/grounding-read-record.tsv`, an extended successor: rows 56 to 65 record the supporting reviewer's full reads of the five historical scripts, `research_citations.py` (Repair 22, lines 1 to 761) and the four header helpers.
- `repair-22-support/reading/mapping-review.txt` lines 58 and 62's `mapping_read_manifest.tsv` is filed as `repair-22-support/reading/mapping-read-record.tsv` (rows 19 to 27 are the nine historical scripts line 62 names).
- Line 62's `historical_replay/` is filed as `repair-22-support/replays/mapping-historical/`: its eight logs and `exit_status.tsv`, every exit 0, reproduce the figures in the table at lines 64 to 72.
- Lines 161 and 192 of `grounding-findings.txt` name `frozen_recompute_figures.log` and `frozen_fr330_full_historical_replay.log`, which are not filed, so "byte for byte" is not established. The figures they quote (34 of 34; 103 PASS, failures none) match `grounding/final_scope_recompute_figures.log` and `grounding/final_scope_fr330_full_historical_replay.log`.
The names are matched by content, since the originally named files are absent; no file is changed.

## Erratum (consensus 23): the Repair 27 erratum on the ranked-work outcomes

The Repair 27 erratum at lines 109 to 111 describes the outcomes as Repair 26 filed them, in the present tense, and says the filed outcomes are not changed. Repair 27 itself changed one of them: the citation register now records the ranked-work line 19 pair against `batch-4-findings.md` line 453 as CORRECTED, with the quote "whether the released file arose from such training is not identified by its weights" (`second-reviewer-repair-27.md` line 11). Both ranked-work line 19 pairs are therefore CORRECTED, each with its own clause, which is what line 47 states. The Repair 27 erratum stands as an account of the Repair 26 filing only.
