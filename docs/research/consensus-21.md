# Consensus 21: the first reviewer's review of Repairs 21 to 23, and Repair 24

The second reviewer delivered one snapshot carrying three rounds on top of 4b5c211 (Repair 20): Repair 21, his review of Repair 20 with repairs (`second-reviewer-repair-21.md`, `repair-21-support/`); Repair 22, the implementation of the joint rulings P1 to P9 (`second-reviewer-repair-22.md`, `repair-22-support/`); and Repair 23, its completion (`second-reviewer-completion-23.md`, `repair-23-support/`). The closure ledger left 14 entries FIXED for the first reviewer: P1-08, N16-02, S-12, S-31, S-33, FR-019, FR-317, FR-319, FR-330, FR-332, N18-02, N20-03, N20-04 and N20-05.

The snapshot is filed as commit b118aa0 with privacy edits only: em dashes in seven support files (`repair-22-support/reading/conversion-final-core-read.txt` and `grounding-v5-source-check.txt`; `repair-23-support/reading/findings/citation.txt`, `delta-review.txt`, `fresh-prior-1.txt` and `science.txt`; `repair-23-support/reading/literal_read.py`), the timestamps with a UTC offset in the two header lines of `repair-21-support/checker/workflow_independent.patch` and `workflow_independent_labelcorrected.patch`, and an absolute run path replaced by `<run>/` in `repair-23-support/probes/science-final/science-regressions.err` and, older and missed by both reviewers until now, `consensus-19-replay/science_regressions.log`. These eleven files therefore no longer match the hashes that the second reviewer's manifests and reading records give for them (`repair-23-support/replays/freeze-before.sha256`, `delivery-added-files.sha256`, `repair-22-support/file-manifest.sha256` and the reading records); every other file matches. The old and new hashes are listed in `consensus-21-replay/privacy-edits.tsv`.

## 1. Verdict

1. Planning is not closed.
2. Of the 14 FIXED entries, 10 are confirmed (section 2A) and 4 are returned with witnesses (section 2B): P1-08, N20-03, FR-332 and N20-05.
3. One regression (N21-01) and three new groups (N21-02 to N21-04) were found (section 3).
4. Every returned entry and every new defect is repaired in Repair 24 and stands FIXED, awaiting the second reviewer (section 4).
5. The P1 to P9 implementation matches the adopted rulings, except for the retry-exhaustion gap returned under FR-332 (section 5).
6. No trophy definition, recipe, odds figure or measured result changed.

## 2. The 14 FIXED entries

### 2A. Confirmed (10)

- **N16-02.** The batch 1, 2, 3, 4, 5, 8, 10 and 15 errata, the Bonsai 2.5 notes, ideas and ranked work were each read against their cited lines. Rank 1 stays at 72% (67% to 71% on Permea's slice, `batch-5-findings.md` line 136, then 72%, `batch-5-comparison.md` line 111); rank 2 returns to 53% (`batch-5-findings.md` line 137; the raise to 55% at `batch-5-comparison.md` line 110 rested on the withdrawn premise); the kernel forecast's fall from 40% to 30% (Bonsai notes lines 105 and 114) rested only on the unsupported history and is withdrawn.
- **S-12.** The warm static preflight cache keys on every file `full_check` reads: an audit hook shows the 13 files read are exactly the 13 hashed into the identity. Editing or deleting any recorded register, `contract.sha256`, `contract.py` or `catalogue.py` after the cache is warm is refused, and restoring the bytes is accepted again, on real files in a copy.
- **S-31.** The shape rows and exact domains of TERMINAL_REASONS, FORCED_VALUES and RECEIPT_FIELDS refuse every malformed variant tried (None, an extra or missing member, a tuple, a frozenset, a reordering, a duplicate), each with one named error in both `full_check` and `simulate`.
- **S-33.** Rank 10 of ranked work states C18 open; PLAN 5, C6 and C41 and the research queue's parts I and K agree.
- **FR-019.** RACE_COMPLETE has a done edge on A4.1cov (a design member, no UNAVAILABLE), T3 needs an actual P0cov PASS, and the reduced raw-only route stays independent.
- **FR-317.** No graph node trains family or child dictionaries, the native routes declare no dictionary or labelling operation, and map-track B13 item 4 makes the overlay optional (P3).
- **FR-319.** A fresh run of the grounding core grounds all 4,036 rows: 3,018 by a directed clause or rule, 325 by co-mention only and 693 by scope only, and the second reviewer's export matches row for row. The 4b5c211 core run on the same text grounds the same rows in the same modes, so the tightening removed no real row. Of 38 fabricated rows (another family, a self relation, a wrong initializer, a component port, a swapped direction), the tightened core grounds none by a directed clause or rule (34 refused, 4 by co-mention only); the untightened core grounds 22 of them. The A1.2layout to A1.2build anchor is the only mode change since Repair 22.
- **FR-330.** 115 attacks on the validator gave their expected refusals: changed adjacent prose, table header, heading or bibliography route (FR330_CITATION_DRIFT, then PENDING pairs and FR330_UNREVIEWED), a changed context around a reviewed erratum (FR330_ERRATUM_CONTEXT_CHANGED), a copied erratum (FR330_DUPLICATE_AMENDMENT), each of the 32 bindings removed (FR330_LEDGER_CORRECTION_MISSING) and each of 31 reuses removed (FR330_LEDGER_REUSE_MISSING), and 21 diversions of the seven pinned cross-record errata (FR330_LEDGER_CORRECTION_SCOPE). Every one of the 120 pairs of the Repair 23 errata was read against its erratum, and every outcome is agreed (112 NOT_AFFECTED, 8 CORRECTED). Deleting only the two scope guards (`research_citations.py`, lines 678 and 692 of the snapshot) lets all 14 diversion attacks through, so the result rests on them.
- **N18-02.** PLAN C9 names the strict B1 parser; the batch 11 range reader carries its counterexamples.
- **N20-04.** PLAN C144 now gives the scoped observations (the seven-benchmark mean and parent divergence improve; GPQA Diamond falls 1.25 points at 230M and 1.12 at 1.2B; the 350M supervised arm's weight error changes by -0.01%, `batch-10-findings.md` lines 135 to 139), and the other text corrections hold against their sources.

### 2B. Returned (4)

- **P1-08.** The continuation of an exact issued earlier checkpoint is admitted only when the later stage names itself as its continuation (`workflow.py` of the snapshot, lines 4884 to 4887), but no case tests an unnamed continuation: with the "named" condition removed, an unnamed later stage with both fresh arms blocked issues the cut and STAGE_CERT on the old checkpoint, and the whole suite still passes.
- **N20-03.** The opportunistic discovery ports (P1) are checked by kind, but no case removes a kind from both the producer's declaration and the catalogue: with the evidence-kind check removed, the whole suite still passes.
- **FR-332.** A request whose actual fault has no matching permit could neither retry nor close. The exhaustion capacity in `simulate` (snapshot lines 4903 to 4905) and in the issued-history validator (line 4369) counted the family's whole permit count and ignored whether any permit applies to the failed job and its fault. With the policy `(2, (("A5.lfm2.score", "oom"),))` and an actual fault `crash`, the retry is rightly refused, but the exhaustion disposition never issues: DISP.lfm2 and RECEIPT.lfm2 stay unset and A5.lfm3.score, which waits on RECEIPT.lfm2, is held too. The only exit is an owner terminal-first stop, which records the wrong reason. This contradicts shared-rules 2C item 9 (exhaustion once the request's permitted attempts are exhausted; a retry needs an eligible technical failure with positive remaining preapproved capacity) and conversion-track A5. Four further branches had no case: a retry beside an owner stop in the same version, a fault declared on a job that never ran, an LFM2 policy naming LFM3's job, and a positive count with no permitted pairs; with each removed, the whole suite still passed. A fault from before the request's issue was refused only by an unnamed self-check error.
- **N20-05.** Two Repair 23 errata leave out lines that state the claim they correct. The fingerprint erratum lists lines 14 to 55 and 69 to 75, but its first sentence corrects line 13 ("the plain conversion's cosine of 0.79 against the theoretical 0.798 shows it"). The batch 9 erratum lists lines 131 to 132 and 147, but not line 130, the table cell "From the parent, always" in the same column, which states the claim corrected at line 147; nor lines 143 and 153, where the blend "keeps every step moving the model". Ideas I30 was qualified for the same claim while its source lines stood uncorrected.

## 3. Regression and new groups

- **N21-01 (regression).** `docs/plans/workflow_check.txt` was not the current checker's output: it shows 1,008 checks, Repair 22's output kept on purpose, while the checker gives 1,010. README.md line 10 lists it among the checker's generated files that govern, and the closure ledger's tests name checks in it (closure-ledger.md, line 9); the N20-03 Repair 23 check existed only in `repair-23-support/replays/final_suite.log`. At 4b5c211 it was byte-identical to the checker's output.
- **N21-02 (privacy).** A UTC offset with times of day in two patch headers, two absolute run paths in stored stderr logs (one from an earlier round, missed by both reviewers), and ten em dashes in seven support files. Repaired on filing (see above).
- **N21-03 (records).** The Repair 22 and 23 additions to the ledger's test cells gave descriptions with no path or exact check name, or paths without `../research/`, against the ledger's rule that tests are named by path (S-12, FR-019, FR-317, FR-319, FR-330, FR-332, N20-03, N20-04, N20-05, and the Repair 21 witness references in twelve rows); the S-12 suite check was labelled FR-319; the directive ledger's latest row followed a blank line and so stood outside its table, and the directives of Repairs 21 and 23 had no rows.
- **N21-04 (plan text).** Correction history in operative text: conversion-track A3.1's Rests on line ("the later 55% judgment was withdrawn"), ideas I30 ("Qualification (Repair 23): ..."), and two rows of the S2 specification ("historical after withdrawal ...", "that base was withdrawn"). Deliverable plan text states the current claim; the history belongs in the records.

## 4. Repair 24

### 4A. Checker (`docs/plans/workflow.py`)

- **FR-332, root cause and repair.** The retry path already required the exact (job, fault) pair and an attempt after the request's issue; the exhaustion step counted only the remaining permits. A new rule, `retry_permit_applies`, says whether any permit of the request's frozen policy can serve one actual failed attempt: none for an attempt before the request's issue; for a verified fault, only its exact (job, fault) pair; for a fault not yet verified, any permit that names its job. The simulator's exhaustion counts the remaining permits only when that rule holds for the source's own last attempt (its fault verified in this version, or the one issued with an inherited attempt); otherwise the request's permitted attempts have ended, and the exhaustion disposition and its receipt issue, as with zero permits. The issued-history check applies the same rule, so it still refuses an exhaustion while a permit serves the attempt, and now also checks exhaustions after a first attempt. A failed score with no verified fault yet, on a job that no permit names, is exhausted: no fault could make a permit apply to it.
- **FR-332, cases.** Eight suite cases: an ineligible verified fault exhausts and releases LFM3's score, in the same version and in a later one; a job no permit names exhausts, its fault verified or not; an eligible or not yet verified fault with a remaining permit stays live; the issued-history check refuses an exhaustion while a permit applies and accepts the ineligible one; a fault from before the request's issue is refused a retry by a named BAD_RETRY (the pre-request score itself cannot run, since it waits on the request); a retry beside an owner stop is refused (TERMINAL_CONFLICT); a fault declared on a score that never ran is refused by name; an LFM2 policy naming LFM3's job and a positive count with no pair are refused, with the own-family and zero-permit controls accepted.
- **P1-08.** A case with an unnamed later stage and both fresh first arms blocked: it never reaches the earlier checkpoint, its cut or its stage certificate; the named self-continuation, the control, does.
- **N20-03.** A case removing B4p's map evidence kind from both its declaration and the catalogue: the B8.first and B8.site ports are each refused by name.
- **S-12.** The warm-cache case is labelled S-12, its entry.
- **Mutants.** Each of eleven code edits, removing or weakening one of these refusal branches or restoring the snapshot's count-only exhaustion rule, fails its own case (`consensus-21-replay/p10_make_mutant4.py`). Six of them (the unnamed continuation, the evidence-kind check, the retry beside an owner stop, the fault without an attempt, the cross-family policy row and the count without pairs) passed the whole suite on the snapshot, together with a seventh edit, the direct-edge clause of the P1 oracle, which is redundant with the reachability walk beside it and is left as it is.
- The suite gives 1,020 checks, all passed: the snapshot's 1,010 with one label changed (S-12) and ten added, none removed or weakened.

### 4B. Records and plan text

- **N20-05.** Dated consensus 21 errata in the corrected records: `batch-9-findings.md` (lines 130, 143 and 153: neither the smooth map nor the blend moves the model at every step; the blend makes movement possible without a sign flip) and `fingerprint-displacement-reading.md` (line 13: a sign cosine near 0.798 is compatible with bell-shaped groups, but 0.707 is a Laplace group and 0.866 a uniform one, so it does not establish them). Both are indexed, bound to N20-05 and pinned by place like the Repair 23 errata (`research_citations.py`, REQUIRED_CONSENSUS21); 54 new or changed (citation, erratum) pairs were each read and given an outcome. Ideas I30 states the corrected claim in its own words.
- **N21-01.** `workflow_check.txt` is regenerated from the final checker; `consensus-21-replay/check_generated_current.py` compares a fresh run with it and with `workflow.json` byte for byte.
- **N21-03.** Every ledger test cell named in section 3 now gives a path or an exact check name; the S-12 check is labelled S-12; the directive ledger's table is whole, with rows for Repairs 21, 23 and this round.
- **N21-04.** The four passages state the current claims only.
- **Observed and kept.** The Repair 22 change to shared-rules section 3 rule 2 (conversion and recovery KL against the family's pinned parent; per-subject map controls against the subject's own reference outputs, the parent comparison kept) repairs a contradiction with map-track line 34 and the per-child floors, which P9 permits; it was recorded only in `repair-22-support/reading/mapping-review.txt`, line 76, and is recorded here.

## 5. The rulings P1 to P9 as implemented

- **P1.** OPPORTUNISTIC_MAP_READS (snapshot lines 2036 to 2043) is shape-checked and pinned to an exact domain; the oracle refuses any pass or done dependency from a reader onto its optional producers; B13freeze reads only B4p's status receipt; discovery and the freeze proceed with all optional evidence pending.
- **P2.** A full graph diff shows B3 removed from exactly A4.startgen.weight, A4.startgen, A4.startP6 and INIT.A4.startP6, and nothing else lost: calibration (CALIB_T for P0cov, P1, P2 and P5), parity, the teacher targets and every D screen's floor stay.
- **P3.** As FR-317 above.
- **P4.** AUDITSCORE.qwen rests on F0parent with RULER_INTEGRITY_CORE, X2_FILE, AUDIT_ONLY_AUTH, EVALUATOR and RA_eval; its direct ancestry no longer contains F0, D3, D5 or D15, and no-wait rows forbid waiting on them or on F2.
- **P5.** The per-operation campaign rule and the catalogue pin refuse each campaign or operation change tried.
- **P6.** Completed stages never rerun, unfinished ones resume under the same request, a disposed request never resumes, a retry needs a finite issued policy, an eligible fault and remaining capacity, and rewriting an issued policy is refused (21 scenarios); the exhaustion gap is FR-332 above.
- **P7.** B10model.{child} binds the child's floor and its family's parent floor directly, and substituting another family's or child's floor is refused by name; RACE_COMPLETE accounts for P0cov; the production gate is the declared reader of the Q and G_sign tickets in shared-rules 2E item 7. The gate is not a graph node, and an edge would make the tickets a scheduling prerequisite, which that item forbids, so the declaration in prose meets the ruling.
- **P8.** As FR-319 above: the evidence mode of each row comes from the tool's own output.
- **P9.** The heavy replays ran once, on the final tree (section 7).

## 6. Not blocking

Recorded for the second reviewer; none breaks a rule or a ruling.

- Several stored red logs come from intermediate trees and cannot be reproduced from the shipped tree (`repair-23-support/probes/routing-red.log`, `routing-green.log`, `cache-red.log`; `repair-21-support/science/fr330_context_old.log`); the scope-guard deletion in section 2A is a reproducible substitute.
- `repair-23-support/replays/run_p10.py`, run where it is shipped, overwrites the shipped `p10-individual/*.log` and `p10-results.tsv`; `repair-22-support/checker/p10_parallel_replay.py` would wait forever there.
- Some probes print without asserting (Repair 21's `fresh_policy.py`, `fresh_schedule.py`, `fresh_status.py`, `interaction_prior.py`, `full_policy_mutants.py`; Repair 23's `cache_probe.py`, `contract_probe.py`, `stop_probe.py`); their printed results do show the claimed refusals.
- Files named in the Repair 21 and 22 records are not shipped (for example `patch_checker.py`, the V2 to V5 roots of the delta proofs, and the citation-review candidates).
- The validator does not tie a disposition to its context, so copying new census rows into the register with old dispositions passes; the candidate writer is correct and `contract.sha256` forces a deliberate re-record. The same held at 4b5c211.
- Only the pinned cross-record errata are protected against diversion; the 45 older unbound ones are not, as at 4b5c211.
- 38 of the 325 co-mention rows also have a directed clause in another section; P8 does not ask for them to change.
- The crosswalk's literal "P0cov/P1/P2/P5" could be derived from START_CALIB_KINDS, and T3's need of an actual P0cov PASS could be oracle data rather than a node name in the simulator.
- The Repair 23 round row counts one regression; five FIXED entries also record further Repair 23 defects in their own cells, which the Repair 22 row counted as a regression in the same situation.

## 7. Method and reading

The lead reviewer and four supporting reviewers worked in parallel, each on one lane with the shared rules and the adopted rulings in its brief: the checker code (every diff of `workflow.py`, `catalogue.py`, `contract.py`, `crosswalk.md` and `workflow.json`, 25 code mutants and attacks), the citation index and grounding (the validators, registers and every Repair 23 pair), the plan text and science (every narrative diff, each correction against its cited lines and recomputed where numeric), and the evidence folders and privacy (every record, README and script of the three support folders read, every non-heavy witness rerun). A fifth lane wrote the checker repairs, and the lead reviewed its diff.

Reading compliance: every changed or new file was read in full (40 changed files, the three records and the support folders' records, READMEs and scripts; large generated logs and tables were checked mechanically against the scripts that produced them). The 1,399 unchanged files are byte-identical to 4b5c211, which the first reviewer read in full for Repair 20; they were not reread line by line this round.

## 8. Closure ledger, six fields

| Field | Count |
|---|---|
| Previous defects resolved | 10 of 14 |
| Previous defects remaining | 4 returned (P1-08, N20-03, FR-332, N20-05) |
| Regressions | 1 (N21-01) |
| New groups | 3 (N21-02 to N21-04) |
| Outstanding | 0 known after Repair 24; 8 FIXED await the second reviewer |
| Full-read compliance | Every changed and new file read in full; unchanged files byte-identical to the fully read 4b5c211 |

## 9. Replays

All on the final Repair 24 tree, once, after the last change to the checker, registers and plan text (P9). Logs are in `consensus-21-replay/`.

- **The suite.** `python3 -I -B workflow.py` in `docs/plans`: 1,020 checks, 1,020 passed, exit 0, no standard error; `workflow_check.txt` and `workflow.json` are that run's output byte for byte (`check_generated_current.log`). On the snapshot as filed the same script finds `workflow_check.txt` stale. On b118aa0 the checker gave 1,010 of 1,010, byte-identical to `repair-23-support/replays/final_suite.log`.
- **The first reviewer's whole-suite replay** (`consensus-18-replay/whole_suite_mutants_v13.py`, 85 cases): 85 OK, 0 bad (`whole_suite_mutants_v13_on_repair24.log`).
- **The second reviewer's whole-suite replay** (`repair-19-support/whole_suite_mutants_repair19.py`, 106 cases): 106 OK, 0 bad (`whole_suite_mutants_repair19_on_repair24.log`). Both run through `consensus-20-replay/run_earlier_replay.py`.
- **The code mutants** (`p10_mutant_runner_on_repair24.log`): the baseline passes in full; p10_make_mutant2.py and p10_make_mutant3.py are each refused as a whole; edits 1 to 8 of p10_make_mutant.py, edits 0, 1 and 3 to 5 of p10_make_mutant2.py, both edits of p10_make_mutant3.py and the Repair 22 port of p10_make_mutant.py edit 0 (`repair-22-support/checker/p10_retry_port.py`) are each refused by their own cases; edits 2 and 6 of p10_make_mutant2.py are the two recorded equivalent mutants; and every one of the eleven edits of `consensus-21-replay/p10_make_mutant4.py` is refused by its own case. p10_make_mutant.py edit 0, and so its whole-script run, no longer finds its text: the code it edited was replaced under P6, and the port stands in for it, as the Repair 22 support README records.
- **Witnesses.** `fr332_exhaustion.py` gives `CASES BAD: 0` (on b118aa0, `CASES BAD: 2`); `fr330_consensus21_pins.py` gives `CASES BAD: 0`; `privacy_scan.py` finds nothing in any tracked text file; the citation index passes with 461 citation lines, 156 erratum blocks, 2,829 reviewed pairs (170 CORRECTED, 2,659 NOT_AFFECTED, none open) and 34 ledger bindings; the seven contract hashes verify; the three generated files match their generators (`repair-21-support/checker/verify_generated.py`).
- **The second reviewer's non-heavy witnesses** were rerun by a supporting reviewer on the snapshot and reproduced their stored logs byte for byte (section 2A and section 6).

## Erratum (consensus 22): the reading count and the privacy scanner

- Line 95: the 1,399 unchanged files are the count of the second reviewer's Repair 22 reading records, not of 4b5c211. Of 4b5c211's 1,077 files, 1,034 are byte-identical in 692a61a (the Repair 25 correction in the closure ledger is right). Those 1,034 were read in full for Repair 20 and not reread line by line in this round.
- Line 116 and `consensus-21-replay/README.md` line 9: the privacy scanner described there, and whose output `consensus-21-replay/privacy_scan.log` is, was replaced in place in Repair 25. Its original bytes are restored as `consensus-21-replay/privacy_scan_repair24.py`; the successor that also refuses participants' names is `consensus-22-replay/privacy_scan.py`.

## Erratum (Repair 27): provenance of the 1,399 unchanged files

Lines 95 and 121: the 1,399 figure is the number of common byte-identical paths between the exact delivered Repair 22 and Repair 23 archives. Repair 22 contains 1,414 files; Repair 23 contains 1,614, retains all 1,414 earlier paths, changes 15 and adds 200. The Repair 23 incoming assignment register itself contains 1,414 entries, and Repair 22's inherited-file coverage register contains 1,228 data rows. Neither count is 1,399. This overlap does not certify a fresh read or establish how many files the first reviewer read. The earlier correction's separately stated 1,034 unchanged paths out of 1,077 in 4b5c211 is not altered here. See the exact-archive comparison and reading-register count in `repair-27-support/archive_record_witness.py`.
