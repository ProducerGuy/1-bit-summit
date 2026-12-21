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
