# Full-read package reproduction

The attached archive 1-bit-summit-8ba2b07.zip is the only source snapshot. Its SHA-256 is e60c22d8491ef705b8ca40ebf0828efb14410525ddf6a893e3d4d7f180bfb458. Use a scratch directory; these are Python static/synthetic planning checks, not model jobs.

The support root retains the original review's scripts and README; pass the path of the exact extraction as REPO. Old README and logs describe that earlier stage. The current report is authoritative for cumulative results and reading compliance.

For the new checks with fixed relative paths, reproduce the original layout. In a scratch directory, extract the exact input ZIP to its normal root 1-bit-summit-8ba2b07, copy this ZIP's support/coverage directory there under the name exhaustive_8ba2b07, and support/full_read_checks under the name fullread_8ba2b07. Then, from the scratch directory:

    python3 exhaustive_8ba2b07/verify_coverage.py 1-bit-summit-8ba2b07
    python3 exhaustive_8ba2b07/ordering_witness.py
    python3 exhaustive_8ba2b07/grouping_counterexample.py
    python3 exhaustive_8ba2b07/cage_zero_witness.py
    python3 exhaustive_8ba2b07/math_edge_cases.py
    python3 exhaustive_8ba2b07/code_support/direct_subject_scope.py
    python3 exhaustive_8ba2b07/code_support/selector_subjects.py

The last two scripts use the current planning checker API; use a clean extraction. The math scripts use numpy for synthetic arrays or historical function definitions only; they use no models. verify_coverage.py validates complete disjoint byte/range manifests and progress ledgers, not comprehension. Semantic reading notes are the evidence of the reading itself. Reversible representations are in the coverage folder and its code_support subdirectory. The source files and reviewer notes distinguish historical research findings from currently governing plans.

Run the original review's direct and whole-suite mutations as described in support/README.md. The extra legacy whole-suite rerun prefix under full_read_checks is actual output, not a complete replay or an expectation file. The archive audit script can additionally verify the prior 2b435e9 comparison when both archives are supplied. For the additional_subjects.py reproduction, use the actual command signature in its source. The snapshot is immutable; use disposable extraction for scripts that emit workflow.json.

No model training, inference, model scoring, credential use or external retrieval occurred during this audit.


## Erratum (consensus 20): two toy-script paths renamed after this package was filed

This package was filed with the delivered paths. In the consensus 18 commit (now 6340180) two scripts of the repository were renamed to remove a name from their file names, and their paths were rewritten in place, with their hashes kept, in this folder's records. The history rewrite then carried the new names into every earlier commit. The map, with the SHA-256 the records give:

| Path in these records | Path in `1-bit-summit-8ba2b07.zip` (SHA-256 e60c22d8...) | SHA-256 of the file |
|---|---|---|
| `scripts/toy/check_radix_package.py` | the one file matching `scripts/toy/check_g*_zip.py` | bbae7dd45fed9e5ed238fe30250859014faa24a901b22b26ffbd20eb3d306c40 |
| `scripts/toy/exp_equivalence_note.py` | the one file matching `scripts/toy/exp_g*3.py` | 512a4cfca07dd6f7203623c83060aa085bf016fb0bdc62c528ba46fd6c35f957 |

Rewritten rows: `coverage/research_a_assignment.json` lines 765 and 795, `coverage/research_a_progress.tsv` lines 179 and 184, `coverage/full_read_manifest.tsv` lines 549 and 554 (the second is now out of sorted order), `coverage/research_a_notes.md` line 103 and `full_read_checks/file_integrity.tsv` lines 549 and 554. Against the archive, step 1 above stops with FileNotFoundError for `scripts/toy/check_radix_package.py`, and `read_chunks.py research_a` fails the same way.

Use the original archive named above. Commit 19a8e87 of the rewritten history is not a substitute: 24 of its files differ in content from the archive, the two scripts carry the new names, and its `check_radix_package.py` has a different hash. After extracting the archive and before step 1, rename the two files in the extract:

    cd 1-bit-summit-8ba2b07/scripts/toy
    mv check_g*_zip.py check_radix_package.py
    mv exp_g*3.py exp_equivalence_note.py
    sha256sum check_radix_package.py exp_equivalence_note.py
    cd ../../..

The hashes printed must be the two above. `python3 exhaustive_8ba2b07/verify_coverage.py 1-bit-summit-8ba2b07` then exits 0 with output byte-identical to `coverage/verify_coverage.log`, and `python3 exhaustive_8ba2b07/read_chunks.py research_a` lists its 65 chunks. The manifest that `verify_coverage.py` rewrites in its own folder differs from the filed one only in the position of the `exp_equivalence_note.py` row, which it sorts. `full_read_checks/archive_audit.py` reads the zip itself, so its regenerated `file_integrity.tsv` carries the archive's names and differs from the filed file only at lines 549 and 554, by this map; its log, `relative_refs.tsv` and `structural_issues.tsv` regenerate byte for byte. It compares every archive member with the extract under the member's own name, so on the renamed extract it stops with FileNotFoundError: run it on a separate extract that is not renamed, with an extract of the 2b435e9 archive as its previous tree, as `python3 fullread_8ba2b07/archive_audit.py 1-bit-summit-8ba2b07.zip CLEAN/1-bit-summit-8ba2b07 PREV/1-bit-summit-2b435e9 OUT`, where CLEAN, PREV and OUT are scratch folders.
