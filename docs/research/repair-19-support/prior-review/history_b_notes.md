# Scheduling and scientific audit notes, 5a4a999
No model runs. References to repository files are the extracted 5a4a999 archive.

## Reject N16-R01: wrong-sign cage projection certificate
`scripts/cage_projection_check.py:84` tests signs by multiplying u*y and checking negativity. A true negative product underflows to negative zero, evading the test. See history_b_cage.py/log: nonzero y = smallest positive binary64 subnormal, cap=1, radius squared=1e-20 and candidate w=-1e-10 pass the certificate despite violating sign alignment. Compare sign bits on entries where u and y are nonzero; do not multiply. Add a planted nonzero-subnormal test. This is a real failing certificate, not a scientific design disagreement.

## Reject N15-07: false-null flip-price certificate
`scripts/flip_price_check.py:17-19,42-56` treats positive covariance d as exactly null based on magnitude relative to the matrix scale. This is not the least-loss legal FP16 scale claimed by ideas.md I13. See history_b_flip.py/log: H=[[1e12+ulp,-1e12],[-1e12,1e12+ulp]], signs=(1,1), w=32768*signs; d=.000244140625, r=8; scale=0 gives computed error 131072; exact legal scale 32768 gives zero. Use stable factorized computation or higher precision to distinguish exact null from cancellation. If unresolved, emit an inconclusive numerical certificate rather than claim equality of costs. Add this PSD planted test.

## Other plain inconsistency
PLAN.md line 1012/C6 describes both forks' read status as Done despite explicitly stating the llama.cpp fork kernel audit was not completed. Split the MLX and llama.cpp statuses, with remaining audit route specified.

## Decision C: scheduling semantics
Adopt route-scoped independence and immutable primary transfer requests (FR-322/332). Required evidence remains conjunctive per route, including the formal RACE_COMPLETE. No existential intersection of dependencies across alternatives and no artificial UNAVAILABLE to bypass a pending approval. For a genuinely independent raw-only path, give it its own preregistered selector, confirmation, eligibility, seeds and error allocation; do not award it the original full-race T3. Likewise separate native-label from model-assisted label routes. LFM3 waits for the LFM2 receipt, not scientific success. Across Qwen versions, a primary transfer request is immutable and either resumes under its exact ID and remaining retry budget or stays terminal. Later authorized retransfer uses separate versioned ID. First F2/T5 records cannot be replaced. Direct witness history_b_schedule.py/log exposes current pending raw, label and earlier family scorer waits and the reissue of the primary transfer nodes across Qwen versions.

## Decision D: scientific rulings
Adopt FR-329 not-worse plus both absolute retention floors for T5; other labels separate. Use intersection-union tests for joint claim and preallocate alpha across permitted repeated looks. FR-323 tests; FR-326 matched-rank PCA on D (dictionary-fit classification) with the numerical floor; FR-327 scoped owner approval; FR-328 frozen P1 defaults only if A4.3 is lawfully UNAVAILABLE, never tune after the fact.

FR-333: T8 seed count must use the actually preallocated one-sided alpha, a specified alternative strictly above 99% (not the threshold itself), a pinned parent macro and independent pilot SD. At historical parent 58.24%, true 100% retention implies Delta=.5824 points. Exact noncentral t with 90% power and at least five independent seeds: SD .2/.5/1 gives 5/8/27 at alpha .05, 5/10/33 at .025, 5/12/40 at .0125. At true 99.5% alpha .05 gives 6/27/103. At exactly 99%, rejection probability is alpha; there is no finite n for 90% power. The upper interval formula must use t.ppf(1-alpha), and scripts/tools/paired_evidence.py:58-61 currently hard-codes t.ppf(.975), so parameterize alpha while retaining .025 as explicitly labelled historical default. See history_b_science.py/log. Preserve independent pilot uncertainty and no arbitrary cap.

FR-334: H13 remains an unregistered hypothesis, not an executable intervention under D4; mixed-width comparator may only be separately authorized by owner as labelled non-strict, not binary-rung evidence, regardless of averaged bits.

Historical records should not be used as current claims when explicitly superseded. Full-read coverage is separately logged; this note does not certify unread assigned files.
