# Consensus 21 replays

The first reviewer's witnesses for the review of Repairs 21 to 23 and for Repair 24 (`../consensus-21.md`). Static and synthetic only; no model is loaded. Each script takes the repository checkout as its argument and runs from any directory; the commands below are given from the repository root. No script writes into the repository; temporary copies are made under the system temporary folder and their paths are not printed. Each log beside a script is that script's output on the Repair 24 tree unless its name says otherwise.

## Witnesses

- `fr332_exhaustion.py` (FR-332, P6): for four retry policies of LFM2's request after its primary score fails with the verified fault `crash`, what the simulator issues in the same version and in a later one. `python3 -I -B docs/research/consensus-21-replay/fr332_exhaustion.py .`; expected `CASES BAD: 0`. `fr332_exhaustion_on_b118aa0.log` is the same script on the snapshot as filed (b118aa0): the two policies whose permits cannot serve the fault issue neither a retry nor an exhaustion (`CASES BAD: 2`, exit 1).
- `fr330_consensus21_pins.py` (N20-05): the two consensus 21 errata are bound and pinned by place; dropping a binding or moving a place is refused by name. Expected `CASES BAD: 0`.
- `privacy_scan.py` (N21-02): every tracked text file scanned for em dashes, a time of day with a UTC offset and absolute machine paths; prints relative paths only. Expected `findings: 0`.
- `check_generated_current.py` (N21-01): a fresh run of the checker on a temporary copy compared byte for byte with `docs/plans/workflow_check.txt` and `workflow.json`. Takes one full suite run. Expected both `True`, exit 0.
- `privacy-edits.tsv`: the eleven files edited for privacy on filing b118aa0, with their hashes as delivered and as filed.

## Code mutants of Repair 24

- `p10_make_mutant4.py`: eleven edits, each removing or weakening one refusal branch of the FR-332, P1-08 and N20-03 repairs, or restoring the snapshot's count-only exhaustion rule in the simulator or in the issued-history check; its `refuses` table names the suite case each edit alone must fail. Edits 6 and 10 touch the same lines, so the script is run one edit at a time, never `:all`.
- `p10_mutant_runner.py`: this folder's copy, byte for byte, of `../consensus-20-replay/p10_mutant_runner.py`, so that it finds `p10_make_mutant4.py` beside it. `python3 -I -B docs/research/consensus-21-replay/p10_mutant_runner.py . p10_make_mutant4.py:0 ... p10_make_mutant4.py:10`; expected every edit `MUTANT REFUSED`.

## Logs of the heavy replays on the Repair 24 tree

- `whole_suite_mutants_v13_on_repair24.log` and `whole_suite_mutants_repair19_on_repair24.log`: the two earlier whole-suite replays, run through `../consensus-20-replay/run_earlier_replay.py`.
- `p10_mutant_runner_on_repair24.log`: the p10 runner on the three earlier mutant scripts (whole and per edit), on the Repair 22 port `../repair-22-support/checker/p10_retry_port.py` (which stands in for p10_make_mutant.py edit 0, whose code was replaced under P6) and on `p10_make_mutant4.py` (per edit).
- `check_generated_current.log`, `fr332_exhaustion.log`, `fr330_consensus21_pins.log` and `privacy_scan.log`: the witnesses above on the Repair 24 tree; `check_generated_current_on_b118aa0.log` and `fr332_exhaustion_on_b118aa0.log` on the snapshot as filed.

## Erratum (consensus 22): the privacy scanner and one docstring

- Line 9: `privacy_scan.py` in this folder is the second reviewer's Repair 25 scanner; the scanner described here, whose output `privacy_scan.log` is, is restored as `privacy_scan_repair24.py`. The successor that also refuses participants' names is `../consensus-22-replay/privacy_scan.py`.
- `fr332_exhaustion.py`, line 4 of its docstring, says "three retry policies"; it records four, as lines 6 to 9 of the docstring and line 7 above say.
