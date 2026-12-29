# Consensus 22 replays

The first reviewer's witnesses and replay record for the review of Repair 25 and for Repair 26 (`../consensus-22.md`). Static and synthetic only; no model is loaded. Each script takes the repository checkout as its argument and runs from any directory; the commands below are given from the repository root. No script writes into the repository.

## Witnesses

- `privacy_scan.py` (N21-02): the successor of `../consensus-21-replay/privacy_scan.py` (the second reviewer's Repair 25 scanner), with the same checks (em dashes, a time of day with a UTC offset, absolute machine paths, symlinks, unreadable files) plus participants' names: roles only, with "Producer Guy" and model or dataset names such as GPT-2, GPT-style and openai/gsm8k allowed. Prints relative paths and line numbers only. `python3 -I -B docs/research/consensus-22-replay/privacy_scan.py .`; expected `findings: 0`.
- `privacy_archive_witness.py` (N21-02): the scanner on the whole tree as a control, then on a scratch tree with every class planted, names included; expected every planted case refused.
- `fr330_consensus22_pins.py` (FR-330, N20-05, S-36, N21-02, N21-03, N23-02, N23-03): the thirteen consensus 22 errata are bound to their ledger entries and pinned to their exact corrected records and places (`research_citations.py`, REQUIRED_CONSENSUS22); for each, dropping its binding, binding it to another entry, moving a place, adding a corrected record or removing its corrections is refused by name. Expected `CASES BAD: 0`.
- `p10_make_mutant5.py` (N20-02): four code mutants, each removing one of RAW_ASM, VA_DESC, ONGEN and ONDESC from a primary request's `request_work`; its `refuses` table names the suite case each must fail. The edits touch the same line, so it is run one edit at a time, never `:all`.
- `p10_mutant_runner.py`: this folder's copy, byte for byte, of `../consensus-20-replay/p10_mutant_runner.py`, so that it finds `p10_make_mutant5.py` beside it.
- `replay_frozen_c22.py`: the second reviewer's Repair 25 driver (`../repair-25-support/replay_frozen.py`) with this round's additions marked "Repair 26": the four mutants above and four witnesses (the consensus 22 pins, the name-aware scan and its injections, and the restored Repair 24 scan `../consensus-21-replay/privacy_scan_repair24.py`). It runs the fresh exact-output check first, then both whole-suite packs, every current witness and every code mutant one edit at a time, and compares a byte manifest of the tree before and after.

## The run on the frozen tree

The driver ran once on commit ab2e2d8, the pushed Repair 26 tree; its byte manifest (`frozen-run/frozen-before.json`, 2,038 files) equals that commit exactly and was unchanged at the end (`frozen-after.json`). Command, from the repository root, with the two historical baselines extracted outside the checkout (`git archive 02d1fb8 docs/plans` and `git archive 4b5c211`):

`python3 -I -B docs/research/consensus-22-replay/replay_frozen_c22.py . OUT --repair19 DIR19 --repair21 DIR21 --workers 1`

Results (`frozen-run/results.tsv`): 99 invocations, 95 exit 0.
- The fresh exact-output check: the suite gives 1,031 checks, 1,031 passed, byte for byte as filed in `docs/plans/workflow_check.txt` and `workflow.json`.
- Both whole-suite packs: 85 of 85 and 106 of 106 mutants refused, 0 bad.
- Every current witness exits 0, the second reviewer's and this round's: the consensus 22 pins (`CASES BAD: 0`), the name-aware scan (0 findings on 2,038 files), its injections (15 of 15 refused), the restored Repair 24 scan (0 findings), the Repair 21 comparative race and retry witnesses and the Repair 19 annotation attack.
- Every historical code mutant one edit at a time: refused, except edits 2 and 6 of `p10_make_mutant2.py`, which survive alone as recorded (equivalent).
- The four exits of 1 are the four `p10_make_mutant5.py` runs: the runner reads a mutant script's tables as literals, and the script as run named its search text through a variable, so the runner stopped before applying any edit. This was the first reviewer's error in the witness, not a checker result. The script was rewritten with literal edits in commit ec5b883, which changes no other file, and the four edits were run on that commit with the same runner one at a time (`frozen-run/n20-02-mutants-rerun/`): each makes the suite fail its own N20-02 case (`own cases failed: 1 of 1`, `MUTANT REFUSED`).

## Logs

- `frozen-run/`: every invocation's `.log`, `.err` and `.exit`, `results.tsv` and the two manifests, filed after the run. The scratch copy written by the historical FR-330 witness and the grounding report folder are not filed.
- `frozen-run/n20-02-mutants-rerun/`: the four N20-02 mutants on ec5b883.
- `frozen-run/evidence-redactions.tsv`: five stderr files had the checkout's absolute path and temporary paths replaced by `<repo>` and `<tmp>` on filing; each is listed with its original and filed SHA-256.

## Erratum (Repair 27): comparative baseline and extracted-archive replay

Lines 3, 12, 16 and 23: the recorded command to supply the Repair 21 baseline actually extracts the earlier Repair 20 commit 4b5c211. The Repair 21 delivered archive has workflow.py SHA-256 59976009a636706904f9080bc8c8dbc62f37f89b47708be2a5fd63c3e44531e6; the Repair 20 commit has 83d0354b6cc856c060cba7aa60106e87c4247016b90804165b1ab414889bc3c0. Use the exact delivered Repair 21 archive for the comparative witnesses (the Repair 22 support README specifies its recovered extract). Independent replays of both comparative witnesses on Repair 26 gave byte-identical passing results using either earlier baseline, so this is an attribution and reproduction correction, not a changed scientific outcome.

The restored, byte-preserved Repair 24 scanner expects a Git checkout and fails when directly invoked against a plain archive extract. The recorded historical run in a checkout is not invalidated; an extracted archive must use the successor adapter `../repair-27-support/replay_privacy_repair24.py` to run it on a disposable local checkout-shaped copy of the exact source, without modifying the archive or requiring a remote. For the complete current verification use the Repair 27 driver and the authenticated Repair 19 and Repair 21 extracts. The historical driver and its filed logs remain unchanged.

Line 10 and the docstring of `p10_make_mutant5.py`: the direct invocation shown by the docstring is not executable as a successful combined mutation. The four edits each search for the same original text; after the first edit the second assertion fails before the scratch file is written. Execute only the individual indexed edits using `p10_mutant_runner.py REPO p10_make_mutant5.py:0` through `:3` (on the exact applicable checker), never invoke the mutation-table script directly or use `:all`. The filed individual replays used the proper runner; no successful combined replay is claimed.
