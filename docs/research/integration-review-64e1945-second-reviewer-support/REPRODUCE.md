# Reproduce the independent review

These files are evidence for commit 64e1945, and not code to install in the project. Use a clean extract of the provided archive at SHA-256 a6fcd7eec53da59cb52e6e908b98a54853b2db875f6f67094bab4ee4829ed2e3. Static and synthetic only; no model jobs. Python already exists in the review environment. NumPy is needed only for the small numeric verifiers.

Run the following commands from the unpacked review package, with a clean source extract named 1-bit-summit-64e1945 beside support/ (or replace its path with your actual extracted source path).

    python3 support/fresh_interactions.py 1-bit-summit-64e1945
    python3 support/extra_operand_cases.py 1-bit-summit-64e1945
    python3 support/operand_crosscheck.py 1-bit-summit-64e1945
    python3 support/ordering_witness.py 1-bit-summit-64e1945
    python3 support/flip_edge.py
    python3 support/grouping_counterexample.py
    python3 support/fresh_whole_suite.py 1-bit-summit-64e1945

The last script runs six complete command-line checker mutants in isolated copies and saves their logs alongside itself. It does not modify the source archive. It deliberately allows a broken graph to return success to document why that acceptance is a defect. Review its literal output, not just the script process's exit code.

Run the original checker in the extracted repo and compare stdout with its workflow_check.txt.

The three consensus-16 replay scripts and math verifiers are included in the original archive; see its replay README for exact invocation. Their logs here are independently reproduced. The old replays v10 are also in the original archive. The coverage utility takes the current archive, the preceding full-read TSV, the previous review package directory (not the ZIP itself), and a destination TSV. It reports exact identities, not a proof of reading. The previous full-read manifest is included here; the generated coverage TSV has every current entry.

The proposed replacements in the report were not applied to the project or tested as a finished implementation.


## Fresh whole-archive read and additional witnesses

The coverage declarations and reading notes are in full_read/. The original input archive is not duplicated in this review package. In the commands below, supply the paths to that exact ZIP and its clean extracted repository.

    python3 full_read/verify_full_read.py /path/to/1-bit-summit-64e1945.zip /path/to/1-bit-summit-64e1945 full_read
    python3 full_read/full_read_witnesses.py /path/to/1-bit-summit-64e1945
    python3 full_read/history_c_identity_witness.py /path/to/1-bit-summit-64e1945
    python3 full_read/code_support/auxiliary_operands.py /path/to/1-bit-summit-64e1945
    python3 full_read/research_a_cage_witness.py /path/to/1-bit-summit-64e1945
    python3 full_read/research_b_support/cage_certificate_fp16.py

The historical reading helpers record how the team viewed complete source data and are not required to rerun the defect witnesses. Their original layout uses full_64e1945/ next to the exact extracted repository. The previous incremental coverage TSV is retained in support/ as historical evidence only; current full-read compliance is in full_read/coverage_verification.log and the per-reader ledgers.

The main review supersedes the earlier incremental owner summary and all counts in intermediate reader notes. All findings remain documented. No production model or runtime was executed.


## Erratum (consensus 20): two toy-script paths renamed after this package was filed

The rename described in `../integration-review-8ba2b07-second-reviewer-support/FULL_READ_REPRODUCTION.md` (consensus 20 erratum) also rewrote this package's records in place, with the hashes kept: `scripts/toy/check_radix_package.py` stands for the archive's one file matching `scripts/toy/check_g*_zip.py` (SHA-256 bbae7dd45fed9e5ed238fe30250859014faa24a901b22b26ffbd20eb3d306c40), and `scripts/toy/exp_equivalence_note.py` for its one file matching `scripts/toy/exp_g*3.py` (SHA-256 512a4cfca07dd6f7203623c83060aa085bf016fb0bdc62c528ba46fd6c35f957). Rewritten rows: `full_read/research_a_assignment.json` lines 789 and 819 (the second is now out of sorted order), `full_read/research_a_ranges.tsv` lines 186 and 191, `full_read/research_a_notes.md` line 21, `support/prior_full_read_manifest.tsv` lines 549 and 554 and `support/coverage.tsv` lines 665 and 670.

`full_read/verify_full_read.py` checks the archive's SHA-256 and reads its members by name, so with the filed declarations it stops with KeyError: 'scripts/toy/check_radix_package.py'. Use the original archive (SHA-256 a6fcd7ee...); commit 1954bf9 of the rewritten history differs from it in 29 files and in the two scripts' names. Map the two paths back in a scratch copy of `full_read/`, taking the names from the clean extract:

    old1=$(cd /path/to/1-bit-summit-64e1945/scripts/toy && ls check_g*_zip.py)
    old2=$(cd /path/to/1-bit-summit-64e1945/scripts/toy && ls exp_g*3.py)
    cp -r full_read full_read_mapped
    sed -i "s#scripts/toy/check_radix_package.py#scripts/toy/$old1#; s#scripts/toy/exp_equivalence_note.py#scripts/toy/$old2#" full_read_mapped/research_a_assignment.json full_read_mapped/research_a_ranges.tsv
    python3 full_read/verify_full_read.py /path/to/1-bit-summit-64e1945.zip /path/to/1-bit-summit-64e1945 full_read_mapped

Its output is then byte-identical to `full_read/coverage_verification.log` (682 of 682, PASS). The reading helpers need the same mapped copy in their original layout `full_64e1945/`; `read_chunks.py research_a` then lists its 65 chunks. For `support/coverage.py`, map the same two rows of `support/prior_full_read_manifest.tsv`; its rows for the two scripts then equal the filed rows of `support/coverage.tsv` under the map.
