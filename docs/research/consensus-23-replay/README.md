# Consensus 23 replays

The first reviewer's witnesses and replay record for the review of Repair 27 and for Repair 28 (`../consensus-23.md`). Static and synthetic only; no model is loaded. Each script takes the repository checkout as its argument and runs from any directory; the commands below are given from the repository root. No script writes into the repository.

## Witnesses

- `fr330_consensus23_pins.py` (N23-03, N24-01): the four consensus 23 errata are bound to their ledger entries and pinned to their exact corrected records and places (`research_citations.py`, REQUIRED_CONSENSUS23); for each, dropping its binding, binding it to another entry, moving a place, adding a corrected record or removing its corrections is refused by name. Expected `CASES BAD: 0`.
- `ledger_tests_witness.py` (N21-03): every script a closure-ledger test cell names is either run by `replay_frozen_c28.py` or marked historical in that cell (a parenthesis or clause saying "historical", "exits 1 on the current tree" or "witness of the defect"); two planted faults, a historical mark removed and an unmarked script added, must be refused. Expected `problems: 0` and both plants refused.
- `expected_cases.py` (N21-03): runs `../repair-19-support/integration_attacks.py` or `plan_text_attacks.py` and requires exactly their one known historical case to fail (integration: "technical retry and receipt order", refused with BAD_RETRY under the P6 retry ruling; plan text: "FR-330 citations and errata before build", whose anchor sentence moved into the suite rule) and every other case to pass. `python3 -I -B docs/research/consensus-23-replay/expected_cases.py . integration_attacks`.
- `replay_frozen_c28.py`: the second reviewer's Repair 27 driver (`../repair-27-support/replay_frozen_c27.py`) with this round's additions marked "Repair 28": the two witnesses above, the two expected-case runs, and the 19 scripts that ledger test cells name as current and no earlier driver ran. Usage as in its docstring; the Repair 19 folder is `git archive 02d1fb8 docs/plans` extracted, the Repair 21 folder the delivered Repair 21 archive extracted (workflow.py SHA-256 59976009...), and the Repair 22 and Repair 23 arguments the delivered archives themselves.
- `privacy-edits-on-filing.tsv`: the delivered and filed SHA-256 of the two Repair 27 files from which a participant codename was removed on filing (`../consensus-23.md`, section 5).

## The run on the frozen tree

The driver ran on the Repair 28 tree: its byte manifest (`frozen-run/frozen-before.json`, 2,833 files) was unchanged at the end (`frozen-after.json`). After that run the codename was removed from the two Repair 26 privacy files and the scanners and witnesses were changed to store no name (see section 4 of `../consensus-23.md`), and the ledger, `../consensus-23.md` and this README were edited. Every invocation except the two whole-suite packs and the code mutants was then run again on the final tree with `replay_after_freeze_c28.py` (the same driver without those three; the packs and mutants read only the ledger's entry identifiers among the changed files, and those did not change). Its manifest (`after-freeze-run/frozen-before.json`) was unchanged at the end and equals this commit's files apart from this README, filled afterwards, and the two run folders, filed afterwards. Command, from the repository root:

`python3 -I -B docs/research/consensus-23-replay/replay_frozen_c28.py . OUT --repair19 DIR19 --repair21 DIR21 --repair22-zip ZIP22 --repair23-zip ZIP23 --workers 1`

Results (`frozen-run/results.tsv`): 141 invocations, 141 exit 0, none failed.
- The fresh exact-output check: the suite gives 1,031 checks, 1,031 passed, byte for byte as filed in `docs/plans/workflow_check.txt` and `workflow.json`.
- Both whole-suite packs: 85 of 85 and 106 of 106 mutants refused, 0 bad.
- All 44 individual code-removal tests, one edit at a time: refused, except edits 2 and 6 of `p10_make_mutant2.py`, which survive alone as recorded (equivalent).
- Every current witness exits 0, the second reviewer's and this round's: the consensus 23 pins (`CASES BAD: 0`), the ledger-test witness (150 references, 0 problems, both plants refused), the two expected-case runs (13 cases with 1 known historical failure; 18 with 1), the Repair 27 scanner without the codename (0 findings) and its injections (22 of 22 refused), the archive record counts on the delivered Repair 22 and 23 archives, the Repair 21 race and retry witnesses on the delivered Repair 21 archive, and the Repair 19 annotation attack.
- The 19 scripts newly run for ledger test cells all exit 0.

Results of the rerun on the final tree (`after-freeze-run/results.tsv`): 95 invocations, 95 exit 0, none failed, including the suite (1,031 of 1,031, byte for byte), both privacy scanners (0 findings), their injection witnesses (15 of 15 and 22 of 22 refused), the ledger-test witness (151 references, 0 problems) and the FR-330 pins and witnesses.

## Logs

- `frozen-run/`: every invocation's `.log`, `.err` and `.exit`, `results.tsv`, the two manifests and the driver's own output (`driver-progress.log`), filed after the run. The scratch copy written by the historical FR-330 witness and the grounding report folder are not filed.
- `after-freeze-run/`: the same for the rerun, filed the same way, with its own `evidence-redactions.tsv`.
- `frozen-run/evidence-redactions.tsv`: files whose machine paths were replaced by `<repo>`, `<out>` or `<tmp>` on filing, each with its original and filed SHA-256.
- `history-rewrite.tsv`: the original and rebuilt commit of each of the five commits rewritten to remove the codename from history, and the original and rebuilt SHA-256 of each changed scanner and witness; the run manifests record the original values.
- After the rerun, `../../plans/inventory.md`, `../../specs/s1-tool-data-screen.md`, `../../specs/s4-damage-map.md` and `../consensus-23.md` changed to name the no-account sources (section 4 of `../consensus-23.md`); the suite (1,031 of 1,031, byte-identical to the filed output) and the FR-330 validator were run again on the final tree and pass.
