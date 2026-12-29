# Consensus 23: the first reviewer's review of Repair 27

The input is the second reviewer's Repair 27, delivered as an archive on dcdc7bf (Repair 26) and filed as commit f2be89d. On filing, one change was made: a participant codename that the Repair 27 scanner and its injection witness stored, split in two, was removed from those two files (section 5). P1 to P9 stay frozen. No model job, campaign or execution authorization is issued.

## 1. Verdict

Of the eight FIXED entries, three are confirmed (FR-330, N20-04, N20-05) and five are returned (N20-02, N21-02, N21-03, N23-01, N23-03). No confirmed entry is reopened. One new group is found (N24-01). All six are repaired in Repair 28 and await the second reviewer. Planning stays open.

## 2. The eight FIXED entries

### 2A. Confirmed

- **FR-330.** The mechanism holds: the six Repair 27 errata are bound and pinned (`fr330_repair27_pins.py`, 30 cases refused), every new or changed pair was checked against its citing line and erratum, every CORRECTED quote is on its line, and the index passes. The one error found in this area, the Repair 27 erratum's account of the ranked-work outcomes, is an error in a record the N23-03 erratum chain covers and is returned there.
- **N20-04.** PLAN C165 now gives three regressions (two within the returned entries, one outside them) and six further groups, which agrees with consensus 20 lines 10, 41 and 107 to 111, the ledger's Review of Repair 19 row (14 + 1 + 6 = 21) and the directive ledger. Ideas I26 now places LFM3's gains after each attention or convolution sublayer and each feed-forward sublayer, which agrees with `batch-10-findings.md` sections 2B and 3B: 24 blocks of two sublayers give 48 gain vectors of 2,048 (98,304 gains), each sublayer holds several matrices, and a uniform positive scaling of a sublayer's final output matrix cancels at zero epsilon. The dated 60% forecast is unchanged. `c165_witness.py`, `c165_mutation.py` and `i26_witness.py` pass.
- **N20-05.** Every mathematical statement in the two new errata was checked independently: a cap bounds flips and forces none; an update below half an FP16 spacing (0.036 plus 1e-6, spacing about 3.05e-5) leaves the stored scale unchanged; a per-step bound gives only a lower bound on crossing time; tanh(t x)/tanh(t) equals x at x = -1, 0 and 1 for every finite nonzero t; at n = 128 the closed cage is its corners, and a trial step across zero projects to the flipped corner; for fixed nonnegative group scales the squared relative change of a sign-only flip is four times the flipped weights' squared scales over all weights' squared scales, which is 4k/n for one scale. Every cited line carries the claim attributed to it, both errata are append-only, and the five live rows (PLAN P3, ideas I13, I32 and I33, ranked-work line 19) agree with their sources. No odds, trial, threshold or format rule changed.

### 2B. Returned

- **N23-03, the ranked-work outcomes.** The Repair 27 erratum appended to `consensus-22.md` (lines 109 to 111) says, in the present tense, that the ranked-work line 19 pair against `batch-4-findings.md` line 453 "is instead marked NOT_AFFECTED with an empty quote" and that "the filed outcomes are not changed", while Repair 27 itself changed that pair to CORRECTED (register; `second-reviewer-repair-27.md` line 11). Its indexed corrected statement repeats NOT_AFFECTED. The CORRECTED outcome is right: the line's clause "whether the released file arose from such training is not identified by its weights" states the erratum's correction of identified training histories.
- **N20-02.** The checker extension holds: removing any of the fourteen members of either family's request is refused (thirteen by the behaviour rows, the A5 score by the exact-membership row, since a score never reruns after its own disposition), and adding a member is refused by the exact-membership row. The ledger's defect cell, however, says that only the A5 descriptor removal passed the Repair 26 suite and that "other member removals fail the independent matrix". The second reviewer's own logs show three removals passing 1,031 of 1,031 (`repair-27-support/checker/untested-1.log`, `untested-3.log`, `untested-5.log`: descriptor, verified data and on-policy data), three failing only through N22-01, and all six failing the matrix (`checker/README.md`).
- **N21-02.** The Repair 27 scanner adds a participant codename to its name list as two string fragments, and its injection witness plants it twice, once joined to "Producer Guy". The repository allows no participant name but "Producer Guy" (`../plans/shared-rules.md` line 28 and the owner's ruling); a scanner that refuses a name must not carry it. The first reviewer made the same mistake first: his Repair 26 scanner (`consensus-22-replay/privacy_scan.py`) and its witness stored every participant name it refuses, the owner's codename among them, as split strings, and the Repair 27 files copied that list. The scanner's other repairs stand: the Repair 26 scanner did miss a lower-case model abbreviation used for a person, names delimited by underscores, names in file names and co-author signatures. The record's phrase "genuine role-naming violations undetected" overstates it: run on the Repair 26 tree, the Repair 27 scanner itself finds 0, so these were gaps in the scanner, not names in the repository.
- **N21-03.** Seven confirmed entries' test cells still named scripts that exit 1 on the current tree, with no mark that they are historical: S-36 (`repair-19-support/citation_attacks.py`, refused with FR330_CITATION_SCHEMA since the register schema moved past 1), N11-01 (`consensus-15-replay/first_reviewer_fresh_attacks_v10.py`, KeyError on the current recipe table), N15-01 (`integration-review-8ba2b07-second-reviewer-support/coverage/ordering_witness.py`, which runs only against the 8ba2b07 extract), FR-316 and FR-322 (`repair-19-support/integration_attacks.py`, which exits 1 on its technical-retry case), FR-332 (that case and `repair-19-support/primary_history_cases.py`, both refused with BAD_RETRY under the P6 retry ruling) and INV (`repair-19-support/operand_scope_semantic_review.py`, TypeError on current register rows). This is the pattern returned under N21-03 for FR-332 and S-21 in consensus 22; neither repair swept the class. The Review of Repair 26 and Repair 27 round rows also still said full reading and replay were pending after both had completed (`repair-27-support/final-verification/status.json`).
- **N23-01.** The research-queue repair stands. `../ranked-work.md` line 23 says "Two runs earn no step" over a table of three runs (ruler acceptance, the fingerprint script and the paired damage map).
- **N23-03, section 5.** The second reviewer's support corrections stand, and he found real defects in the first reviewer's Repair 26 records: the comparative witnesses were given the Repair 20 commit 4b5c211 labelled as Repair 21, and the `p10_make_mutant5.py` docstring gave a direct invocation that cannot apply overlapping edits. But the first reviewer's own section 5 of `consensus-22.md` is wrong in a way his review did not catch: it calls four Repair 22 records "not filed" that are filed under other names, and it claims "byte for byte" identity for two logs that are not in the repository (dated erratum in `consensus-22.md`).

## 3. New group

- **N24-01, record facts.** `consensus-14.md` line 74 says "five new ones" and names six (H19, H20 and H26 to H29; `consensus-14-replay/whole_suite_mutants_v9.py` lines 26 to 31). The docstring of `consensus-18-replay/whole_suite_mutants_v13.py`, lines 13 and 14, repeats the X03 description the consensus 20 erratum corrects in that folder's README line 9 and in `consensus-18.md` line 433. Both predate Repair 27.

## 4. Repair 28

- N23-03 (ranked-work outcomes): a dated consensus 23 erratum in `consensus-22.md` states the current outcomes; bound to N23-03, as the second reviewer bound the erratum it corrects, and pinned.
- N20-02: the ledger's defect cell states the three survivors, the three N22-01 failures and the matrix result.
- N21-02: the codename is removed from both Repair 27 files on filing (section 5), and no participant name is now stored anywhere in the repository: both scanners match names by the SHA-256 of each lower-cased token (letters and digits; an underscore or any other character separates tokens), and both witnesses plant a synthetic token whose digest they add for the test. The Repair 26 scanner passes with 15 of 15 injected cases refused and the Repair 27 scanner with 22 of 22; both still refuse each real name, checked outside the repository.
- N21-03: the seven cells mark each historical script with its cause and name the current test; the two round rows give the completed counts. So that the class cannot recur, every script a ledger test cell names is now either run by the Repair 28 driver or marked historical: the driver adds the 19 such scripts no earlier driver ran, runs `integration_attacks.py` and `plan_text_attacks.py` through `consensus-23-replay/expected_cases.py`, which requires exactly their one known historical case each to fail, and `consensus-23-replay/ledger_tests_witness.py` refuses any named script that is neither run nor marked (150 references, 0 problems; two planted faults refused).
- N23-01: three runs.
- N23-03 and N24-01: dated consensus 23 errata in `consensus-22.md`, `consensus-14.md` and `consensus-18-replay/README.md`, bound and pinned (REQUIRED_CONSENSUS23; `consensus-23-replay/fr330_consensus23_pins.py`).
- Shared-rules section 8 names this record; the directive ledger's Repair 27 row gives its outcome and a row records this round.
- The FR-330 index was regenerated and every new or changed pair reviewed: 12 new pairs against the four new errata, and 45 pairs of changed lines carried only where the line's change does not touch the erratum's claim. The index passes: 466 citation lines, 186 errata, 3,356 pairs, 64 bindings.


- Sources needing no account, at the owner's direction: GPQA (Diamond and the other items) is taken from the authors' own `dataset.zip` on GitHub, and xLAM-60k from an ungated Hugging Face copy whose file is identical to Salesforce's (same size, and its SHA-256 `4ef5c6f0…` gives the Git LFS pointer object `e3a0920…` that Salesforce's public listing shows). Changed: the two GPQA rows and the two xLAM rows of `../plans/inventory.md`, and the owner decisions on access agreements in `../specs/s1-tool-data-screen.md` and `../specs/s4-damage-map.md`, which no longer need one. The suite (1,031 of 1,031, byte-identical) and the FR-330 validator pass on the changed files.

## 5. Filing edit

The delivered Repair 27 (bd46115 as first filed) carried a participant codename in `repair-27-support/privacy_scan_repair27.py` (its name list) and `repair-27-support/privacy_archive_witness_repair27.py` (two injection cases). With the project owner's approval, main's history was rewritten so that the filed Repair 27 commit f2be89d carries the two files without it; no other file or line differs from the delivery. The delivered and filed hashes are in `consensus-23-replay/privacy-edits-on-filing.tsv`. The second reviewer's frozen manifest, reading receipts and filed logs for these two files therefore describe the delivered bytes; the Repair 28 replay runs the filed ones.


At the owner's direction the codename was then removed from the repository history as well: the five commits from Repair 26 to Repair 28 were rebuilt with the codename lines taken out of the Repair 26 and Repair 27 scanners and witnesses, and nothing else changed; every commit before Repair 26 is untouched. Commit identifiers in these records are the original ones; `consensus-23-replay/history-rewrite.tsv` maps each to its rebuilt commit, and gives the original and rebuilt SHA-256 of each changed file, which the run manifests record under the original value.
## 6. Not blocking

- PLAN H20 says that with the fixed-norm closing the cage "ends exactly in the format"; the same bullet later requires "the legal FP16 cap and its radius chosen before strict closure is declared", as idea I24 does in its own row, so both rows carry the Repair 27 qualification.
- Ideas I26 changed "should train" to "can train" within the named 16-bit track; the title still says the gains belong to the scale-only stage. A wording choice, not a changed result.
- The second reviewer files I26 under N20-04 rather than as a new group. N20-04's scope, extended in Repair 23 to statements that exceed their cited evidence, covers it; I26 mis-copied `batch-7-findings.md` line 296 ("output matrix").
- `n20_05_witness.py` checks synthetic values and never reads repository text, and `i26_witness.py` admits a mutant that adds the old phrase beside the corrected sentence; the stale-phrase pins and the pair review carry the text protection.
- The N20-02 case label still names only the on-policy, raw-assembly and verified-answer jobs; the case now binds all fourteen members.
- Removing a member of the confirmation request REQ.a45 passes the named rows, but over 358 fixtures with a terminal stop no simulated schedule changes for eight of its members; it is outside N20-02, which concerns primary requests, and no failure is shown.
- Twenty-six citing lines carry one note for both new batch-9 errata; each note is specific to its line and true.
- Records refer to roles with gendered pronouns in places; these are not names.
- `repair-23-support/README.txt` tells readers to verify `freeze-before.sha256` with `sha256sum -c`, which holds only on the Repair 23 tree; the Repair 27 delta receipts cite lane-local names (`science-lane/...`) for files filed under `final-source-reads/`.

## 7. Method and reading

Eighteen supporting readers read every unique content of bd46115 line by line: 1,732 of 1,732, covering all 2,826 paths through byte-identical aliases, none partial (`readNN/readlog.tsv` in the first reviewer's working folder; each line gives path, lines, SHA-256 and status). Four review lanes attacked the eight entries; the project owner's stop of the session ended three of them (checker, citation index, privacy and preservation) before they reported, and the first reviewer completed their scope himself from their partial records and the readers' reports: the member-removal attacks on the checker, the full register read and every new or changed pair, the scanner, the preservation inventory (18 modified, 42 added, 0 deleted against dcdc7bf; the 2,393-file frozen manifest equal to the tree) and the replay records. Every finding above was verified against the files by the first reviewer before it was counted. Changed and new files of Repair 28 were reread in full after repair.

## 8. Six fields

| Field | Count |
|---|---|
| Resolved | 3 of 8 (FR-330, N20-04, N20-05) |
| Remaining | 5 returned (N20-02, N21-02, N21-03, N23-01, N23-03) |
| Regressions | 0 confirmed entries reopened |
| New | 1 (N24-01) |
| Outstanding | 0 known after Repair 28; 6 FIXED await the second reviewer; 133 CONFIRMED |
| Full read | 1,732 of 1,732 unique contents, 2,826 of 2,826 paths |

## 9. Replays

The suite, the witnesses and every replay were run on the Repair 28 tree with `consensus-23-replay/replay_frozen_c28.py` and the exact Repair 19, 21, 22 and 23 archives; the commands, counts and logs are in `consensus-23-replay/README.md`. After that run the four privacy files and three text files were changed, as section 4 describes; every invocation that reads any of them, and every other witness, was then run again on the final tree, while the whole-suite packs and the code mutants were not: of the changed files they read only the ledger, and only its entry identifiers, which did not change (the README lists both runs and the exact changed files).
