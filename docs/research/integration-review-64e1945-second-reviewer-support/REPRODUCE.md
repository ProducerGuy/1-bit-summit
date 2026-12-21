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
