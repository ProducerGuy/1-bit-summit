Repair 27 verification support
Input: delivered Repair 26 archive dcdc7bf. Historical inputs are exact archived snapshots, not moving branches.
Corrective review: ../second-reviewer-repair-27.md. The closure ledger records the outstanding groups. No design change, owner closure or model execution.
Run replay_frozen_c27.py on the final source with external output directory and the exact Repair 19 and Repair 21 archive directories. Every mutation is run individually; generated text and JSON must match the delivered source before other replays proceed. The source manifest before and after the replay is checked for equality. New replay evidence is filed after freeze without changing the tested source; reading compliance is reported independently. Do not confuse a targeted witness or historical result with a final whole-suite replay.
Run archive_record_witness.py with the exact Repair 22 and Repair 23 ZIPs to reproduce the historical path-count correction; this does not certify reading.
