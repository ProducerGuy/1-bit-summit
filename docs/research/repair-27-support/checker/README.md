# N20-02 primary request membership witness

The Repair 26 named N20-02 case directly covered four primary job templates. The existing request-work boundary includes fourteen templates per family. Six more independent omissions (CKPT, A5.desc and TDATA.raw, verified, teacher, onpol) allow real post-disposition work: the independent baseline matrix passed 176 of 176 and each individual omission failed it. The counts of failures in edit-number order are 14, 6, 14, 14, 6, 14. These errors are not equivalent mutants. The prior named N20-02 case alone passed all six because it omitted their independent withholding controls. Its 8 rows are retained and the extension independently names all 14 members, checks exact membership, and demonstrates permitted work while live and forbidden work after closure. The extended case passes all 38 rows unmutated and refuses all six removals by name. There are no changes to graph or simulator policy.

Rooting: conversion-track A5 requires the exact still-live request under remaining retry authorization; shared-rules section 2C item 9 requires an irreversible operational closure and no subsequent work of the exact request (except independent campaigns). The extension checks the already implemented boundary rather than adding a requirement.

Run from the repository root:

```
python3 -I -B docs/research/repair-27-support/checker/primary_member_witness.py .
python3 -I -B docs/research/repair-27-support/checker/target_member_case.py docs/plans/workflow.py
python3 -I -B docs/research/repair-27-support/checker/targeted_mutants.py . 1
```

The targeted runner executes only the actual named check extracted from workflow.py, not the full workflow suite; `1` denotes expected case refusal for each mutant. `target-r26.log` is the same targeted runner on the unmodified Repair 26 source, with `0` denoting expected survival; `target-r27.log` is the extended case run on the disposable repair candidate with the same checker patch. The six `matrix-mutant-*.log` files record the independent matrix on each mutated Repair 26 source. `primary_member_witness.log` records the matrix on unmodified Repair 26. The literal edit table can also be copied alongside the full p10 runner and run one edit at a time; full-suite results are separate from targeted results.

Full suite on the exact Repair 26 input: `untested-0.log` (CKPT), `untested-2.log` (raw) and `untested-4.log` (teacher) show N22-01 failing although the N20-02 case passed, with 1,030 of 1,031 checks. The runner labels these ENDS OTHERWISE because its required named N20-02 case did not fail. `untested-1.log` (descriptor), `untested-3.log` (verified) and `untested-5.log` (onpol) show true survivors with 1,031 of 1,031. The full Repair 27 replay must refuse all six via the actual N20-02 case; the focused run is not a substitute for that replay.
