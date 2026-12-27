# Checker peer audit, consensus 19

Independent checker peer (the author of the science corrections, not the checker patches). Static source and synthetic schedules only, no model execution.

## Attacks witnessed before repair

`peer_cases_prefix_v19.py` and its log target the in-progress pre-fix checker SHA-256 `07547376216ffc9890e4fabdcb9f5743547558ae4cea647f1e3cddb1a311a294`. This is not the owner's 5a4a999 archive and not the final repaired checker. The script takes the plans-directory path. It records incorrect accommodation of the common map start P6, incorrect replica binding to a failed earlier family attempt, and seven invalid/surplus policy rows with no static error. A further direct case established a later family run after an earlier owner stop with an unstarted primary; the post-fix script now asserts both families' negative cases. The positive examples (common P1, uncalibrated RTN, covariance calibration blocked) protect the legal alternatives.

Relevant sources are conversion A4.6, A4.7 and A5 and shared 2C item 9 / 2E item 7: a common start must be one of the single selected canonical floor or P1 routes; a replica binds a successful exact primary record, not a technical attempt; later versions cannot revive a disposed primary. Missing or altered reviewed policy rows cannot silently change these obligations.

## Independent after-fix tests

Run from the repository root:

```sh
python3 -I -B docs/research/consensus-19-replay/peer_regressions_v19.py
```

The saved log gives the actual tested workflow and catalogue hashes. 27 checks passed in the final run, including successful prior primary records supporting the isolated fresh and replay replicas without restarting the primary or reissuing already admitted shared static data. This is an independent targeted replay using the public checker API, not a full CLI mutation suite. The latter is separately run by the checker author and root. A pre-fix whole-suite attempt on a scratch snapshot was not complete when the targeted results were recorded; no result is claimed for it.

## Read coverage of this peer audit

The catalogue at SHA-256 `de3e80cbcedcd7c627b02d2b8bfc9177a2580ac0def8a73bc4edb7322b2eaf4e` was reviewed in full by semantic row render, preserving the complete value of every row and reading the source header. The table line ranges and counts are:

| Table | Source lines | Rows |
|---|---:|---:|
| Header/docstring | 1–3 | none |
| SIGNATURES | 4–2064 | 693 |
| INTERFACES | 2065–2549 | 174 |
| RELEASES | 2550–2912 | 98 |
| STARTS | 2913–2949 | 36 |
| OUTPUT_CLASSES | 2950–3215 | 234 |
| TASK_ASSETS | 3216–3594 | 238 |
| COMPOSITES | 3595–3628 | 33 |
| RECIPE_BINDINGS | 3629–3638 | 10 |

No additional concrete defect was identified in these rows against the interpreted plan during this pass. This is a semantic row-by-row reading, not an assertion that every line of the entire archive or all code has been reread. The peer checker reading included the prior snapshot's schema lines 2301–2880 and graph identity/history/simulation lines 3688–4363, plus selected declaration and checker ranges (100–151, 1540–1710, 2020–2170, 2257–2301, 2880–2955, 3592–3690). The peer reread the current changed methods at lines 2545–2615, 3933–3964, 4035–4076, 4121–4157, 4211–4250, 4352–4405 and 4420–4440 on the tested after-fix workflow. Full reading of the rest of the archive is not claimed by this peer; see the integrated reading record and the separate science reading manifest.

## Warm-cache mutation and final sequential checker pass

A separate peer mutation found that the schema rejected `frozenset` replacing `START_KINDS` and `MappingProxyType` replacing `START_PRODUCERS`, but the cached simulator accepted them: the identity encoder conflated both type pairs. `peer_identity_before.log` demonstrates that discrepancy on workflow SHA `bd261cc52f383717492063104f920feb60aff08892068d070de4441c91ae582b`. Its fix in `_typed` uses distinct concrete type tags, and `peer_identity_after.log` proves both mutations refused and the restored legal baseline accepted on workflow SHA `5e153f97b9a38cb821bd3df4102819f1a1c4ae7630156ab33599a27c5df8654a`.

The later checker peer pass read workflow source sequentially in complete chunks of 1–2300, 2881–3687, and 4364–7147, then reviewed 2301–2880, 3688–4505 and 7148–7196 explicitly on SHA `bd261cc52f383717492063104f920feb60aff08892068d070de4441c91ae582b`; the file evolved during earlier source chunks. The subsequent changes for concrete type tagging, `PRIMARY_SHARED_STATIC` declarations, inheritance, schema and C3 checks were reviewed on SHA `5e153f97b9a38cb821bd3df4102819f1a1c4ae7630156ab33599a27c5df8654a`, including lines 2565–2614, 3724–3754, 3774–3790, 4100–4148, 6975–7005 and 7180–7210. The final targeted replay and cache attacks above support the changes. This is full sequential *source coverage across the development revisions and a final delta/targeted review*, not a claim to have independently reread every line of one frozen final snapshot or every historical repository file.

## Subsequent final peer replay and a newly caught refusal regression

The final 516-line delta from workflow SHA `5e153f97b9a38cb821bd3df4102819f1a1c4ae7630156ab33599a27c5df8654a` to `8a631e02b30d847bb9e970fa0e3ad85a20a017c9ae9b8c8a213905ed0970583f` was read completely. Its catalogue delta (new B12 exact output, X4_READY typed port, X4's three readers, class `Native rebuild`, A1.7 exact `SYNTH_FIX`, and A4.6/A4.6einit X4 operands) was also reviewed in full on catalogue SHA `070d398b33db82fd44ebe51e266349e1082cb9026bfac1e670be1c17f4f9dd44`. `final-peer/` holds the frozen graph snapshot hashes and independent outputs on that workflow: 27 targeted checks, two cache-type checks, 6 CLI exact refusal tests and two controls, successful/closed family history checks, and all 11 schema negatives. The original consensus-18 lineage test found zero Boole-branch `none` lineages; the exclusion test found all 19 admissions unreachable on a failed exclusion lock. Seed/flip-set/U3/exit-status replays completed separately with their archived original scripts (no model calls).

A further peer attack used a syntactically valid award version with 5,000 decimal digits. On `8a631e0`, both T4 and T8 got through the regex to Python's integer conversion and raised a bare `ValueError`, rather than the stable `AWARD_NOT_ISSUED` refusal. `peer_refusal_codes_v19.py` gives both manifestations and 17 other positive/negative controls. A single bounded version-tag check was added before conversion; the only other changes are the two corresponding named suite fixtures and assigned stable codes. The exact final workflow SHA is `8d3b6d600991596fe405f20c23f36232f4986fb88281f4a2d8a752a7754a3139`, final delta read completely, and the independent stable-code suite now passes all 19 cases (`final-peer/peer_refusal_before.log` and `peer_refusal_after.log`). This change does not affect declaration or row/edge sweeps, which supply no award fixture; their exact snapshot hash, not the later hash, is recorded with those logs.

`docs/research/repair-19-support/historical/PLAN-911ad9d.md` also received a full sequential read of lines 1–1466 (SHA `e7e90a05c6da5e406fddb33f005902dfcb0a18d98534b3add8735ea8160679bc`), beyond the four exact moved-block comparisons. It is kept as immutable historical evidence, including old claims already superseded by dated errata. `source-register-coverage.md`, `wiring_notes.md`, `prior-review/README.md`, and the separate `independent_science_attacks.py` and `.log` were read fully; their explicit limitations remain in force. The complete unchanged source archive was not independently reread by this peer during this pass.

## Completed exhaustive sweeps and resulting narrow repair

The sweep was not stopped after the first passing subset. On the exact frozen `8a631e0` graph, all 2,362 single-edge deletions with regenerated contract were refused without exceptions (eight shards, each with clean static baseline and verified disjoint ordinal count). All 7,364 original row/element removal jobs were executed, all original objects restored, and three crashes were found: dropping any of the three required `REGISTER_HEADERS` filenames. These were three manifestations of one schema gap. The exact final checker after its repair is `5eb665ddcb24c22c58bc75e03c2bc9fcb20d032f5e7fc4bab1558e183701bcd2`. The source delta from the frozen sweep is 128 lines including the already-checked award tag refusal; I read every line of that delta. Mandatory reviewed filenames and ordered column tuples are now validated in the shape stage and before direct register reading; file identities use the fixed filename set. All 7,364 mutation job identities were independently enumerated from the original runner before and after, exactly equal. All 23 jobs affected by this repair were then rerun with the original judge and original restoration loop: no crashes, exact object restoration. The other 7,341 earlier passing jobs cannot exercise the added required-header error paths because they preserve that map, and the fixed file-identity list is exactly the original list. They were not physically rerun on the final source. A separate 60-case direct/warm-cache and 34-case whole-process attack on the new header validation refused every malformed table, every affected header row/column removal, every column replacement, duplicate, reorder, wrong type, extra key/name; every correct restored table passed. All CLI attacks exited 1 with named SCHEMA, unchanged graph JSON, and no traceback. `final-peer/sweep/row_status.log` is the exact before/after scope and includes the rest of the raw shard logs. `row_header_replay_v19.py` accepts the final repository alone for portable verification; the two-path diagnostic also ran while the exact earlier and later snapshots were both available.

The post-fix targeted suite, previous independent refusal/identity/history checks, and complete edge and row sweeps did not uncover another unresolved defect in this lane. This is not proof of absence of all theoretical defects or of the real production gate, and the required independent reviewer approval and owner acknowledgement remain.


## Erratum (consensus 20): final hashes, the snapshot file and the header replay logs

- Line 49 calls `8d3b6d60...` "the exact final workflow SHA", and line 55 calls `5eb665dd...` "the exact final checker after its repair". The delivered `docs/plans/workflow.py` is `5eb665dd...`; `8d3b6d60...` is the intermediate checker after the award-tag fix and before the REGISTER_HEADERS fix. Line 49's "now passes all 19 cases" was logged on `8d3b6d60...` (`final-peer/peer_refusal_after.log`, line 1). Rerun on the delivered checker (`peer_refusal_codes_v19.py docs/plans`), it gives the same 19 cases and 0 failures; only the hash line differs.
- Line 47 calls `final-peer/snapshot.sha256` "the frozen graph snapshot hashes". Its lines 17 and 19 hash `workflow.json` (`33f26e26...`) and `workflow_check.txt` (`0a0f5e8f...`) of the 5a4a999 base, a 655-node graph and a 782-check run, not of the tested `8a631e02...` checker; the snapshot's generated files were not regenerated. The tested graph is identified by that file's `workflow.py` (line 18, `8a631e02...`) and `contract.py` (line 3, `8cd983e0...`), not by its `workflow.json`.
- `row_header_replay_v19.py`, line 21, prints "same-process order checked with two paths" whatever it is given. With one path, the documented portable mode, no order comparison runs (line 20 runs only with two), yet `final-peer/sweep/row_header_replay_portable.log`, line 2, prints it. `final-peer/sweep/row_header_replay_after.log`, line 3 ("PASS all 7364 original ordered job identities identical; affected header jobs 23"), is a line the filed script cannot print, so that log came from an earlier, unfiled version. Both logs agree with the filed script on the 23 affected header jobs and 0 crashes.
