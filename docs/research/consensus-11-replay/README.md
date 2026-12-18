# Replay scripts for consensus 11

Static and synthetic only; no model is loaded. Run each from any directory with the repository path as its argument.

- `old_audit_port_v6.py REPO`: the second reviewer's ported earlier audit; an attack on a policy table the contract no longer holds is replayed as an attempt to carry that table in the contract.
- `fsm_v6.py REPO OUTDIR` and `ffs_v6.py REPO OUTDIR`: his earlier and new whole-suite mutants, copying `catalogue.py` and `crosswalk.md` beside the checker; X03 uses the new port names.
- `first_reviewer_fresh_attacks.py REPO/docs/plans/workflow.py`: the first reviewer's 28 fresh attacks outside the suite.
