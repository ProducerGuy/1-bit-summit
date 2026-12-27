# Repair 23 completion review

This is the second reviewer's continuation of the Repair 22 checkpoint. Roles only. No model jobs. Planning remains open. Findings are resolved against the adopted P1–P9 and governing plan without new scientific requirements.

## Erratum (Repair 23): batch-10-findings.md lines 128, 168 and 256, tied embedding precision

The dated record overstates the exclusion of the tied vocabulary matrix from Liquid AI's low-precision work. The workshop paper describes a six-bit tied embedding in its forward quantizer and released file (batch-10-findings.md line 134; batch-10-followup-comparison.md section 3D), whereas its public training code leaves the tied matrix floating point and exports it in 16 bits. Neither establishes a strict one-bit tied matrix, or whether that tensor was updated in training. The precise limitation concerns strict binary conversion, not all low-bit conversion. This correction changes no strict-format requirement or diagnostic arm.

## C144 evidence precision (N20-04)

The current PLAN.md C144 statement about S177 said every functional measure improved. Batch-10-findings.md lines 135–139 explicitly report improvement in the aggregate seven-benchmark mean and original-parent divergence, with GPQA Diamond declines of 1.25 points at 230M and 1.12 at 1.2B; the 350M control's weight error changed by -0.01%. The current row is corrected to those scoped observations. No acceptance threshold, candidate rank or experiment changes.

## Erratum (Repair 23): batch-11-recovery-comparison.md lines 38 and 72, fixed-sign nonnegative scales

The comparison rejects clipping a negative continuous optimum to zero on the assumption that group sign reversal is allowed. Under the addendum's explicit fixed-sign nonnegative-scale problem (batch-11-recovery-second-reviewer.md, section 1B), clipping is correct, followed by selection on the legal scale grid. For scalar target -1 and fixed sign +1, minimizing the squared residual over nonnegative scale gives zero; changing the sign leaves that arm. Sign reversal with a positive magnitude is equivalent to a negative scale only when changing signs is allowed. A joint linear solve attains the continuous unconstrained optimum under its stated matrix conditions, not an automatically legal FP16 constrained optimum; the coupled legal choices need their specified verification. PLAN.md section 2M states the fixed-sign nonnegative-scale and PSD-null requirements. No design change.

## Erratum (Repair 23): batch-12-findings.md lines 36, 68 and 70, Triolet vocabulary and exceptions

Embedding inclusion means the reduced engine vocabulary, 80,000 of the original 128,000 rows (reported probability mass dropped 0.2%), not the full original coordinates. Its GGUF embedding is BF16. Only the floating-point normalization gains match the project's named gain-exception track; a kernel exception is a separated diagnostic arm and the floating attention gate is not authorized by the gain exception. PLAN.md section 2F now identifies the vocabulary reduction explicitly. Triolet remains a ternary, non-ruler comparator rather than an achieved strict conversion.

## Erratum (Repair 23): batch-9-findings.md lines 13, 104-105, 107, 131-132, 147 and 151, capped sign movement

The sign budget removes a latent-crossing prerequisite; it permits zero accepted flips and cannot guarantee an update or score improvement. The record itself describes warm-up steps with no flips; zero gradients, rejected proposals or unchanged legal FP16 cells can leave a deployed model unchanged. The fixed common nonzero magnitude formula at line 105, 2 sqrt(k/n), is conditional, so the illustrative 35,000 and 11,200 body flips are not general grouped-model guarantees. With unchanged but group-dependent scales a_i and a nonzero denominator, the exact relative Frobenius displacement is 2 sqrt(sum_flipped a_i^2 / sum_all a_i^2); if scales change, evaluate the full coefficient differences. A nontrivial sharpening schedule can move the smooth representation, but an exactly stationary objective does not compel an optimizer step. The existing cap, acceptance test and legal grid are unchanged (PLAN.md and docs/ideas.md I13; batch-9-second-reviewer.md lines 84, 187 and 198).

## Erratum (Repair 23): fingerprint-displacement-reading.md lines 14-55 and 69-75, conditional displacement model

A cosine close to the Gaussian benchmark does not establish Gaussian group distributions. The formula and the reported ParetoQ movement comparison are conditional fits; the published movement definition and coordinates need verification before comparing them. Let Gaussian parent and independent displacement variances in group g be v_g and d_g. The expected RMS-scale square is v_g+d_g; slope one with positive intercept is the common absolute displacement-variance case. With constant relative r, d_g=r^2 v_g, so the expected slope is 1+r^2 and the intercept zero. The large-group mean-absolute-scale limit multiplies this prediction by 2/pi. Straight, curved or scattered plots do not identify a unique training history. Compare the fitted alternatives, nulls and verified coordinates under S2; nonbinary states need separate handling. A fitted r is not an additive movement budget: independent Gaussian increments combine in variance, and correlated movements can cancel. S2's interpretive rows are narrowed accordingly; no trial or scientific threshold changed.


## Erratum (Repair 23): pipette-quality-rows.md lines 3, 31–33, 37, 40 and 76, between-file differences and format scope

The selected device and engine define the recorded slice; device invariance was not verified. Q8_0 differs from unquantized full precision. Quantized-versus-full-precision and between-packing score differences do not isolate or bound pure sampling noise, even if two packings contain the same decoded weights. Retain the observed differences as descriptive comparisons, not repeat-noise estimates. The current C140 now says so; the project's existing matched repeat measurements remain the noise calibration. Pipette's Q1_0 label and the 128-sign/16-bit-scale layout (pipette-quality-rows.md, line 37) do not establish an all-learned-tensor strict artifact, its tied aliases, or parity under T1c and D3. Its tabulated Ternary-Bonsai-4B is the sole non-thinking row in that first slice (lines 31–33); the 27B comparison remains reasoning-on. C156 now states both distinctions.

## RoBERTa prototype evidence precision

PLAN.md section 2J preserves the reported historical rows and figures but narrows their interpretation. The per-row output metric does not establish that training is necessary; the uniform token/position comparison does not isolate text structure; final-state cosine is not downstream functionality. The prototype scripts real/extract.py, real/real_acts.py, real/real_fn.py and real/real_whole.py use manual tokenization, a contiguous tensor reconstruction and continuous unconstrained fit scales; neither native parity nor the strict packed format was established. Preserve the original code and measurements; current A4 and B3 controls, not this proxy, govern future accepted runs.

## Trial wording precision

The S2 curve signature explicitly assumes independent zero-mean Gaussian displacements with common relative variance after group normalization. The straight-through latent margin example in docs/trials.md is conditional on a constant opposing increment, not a guarantee of movement. No additional requirement or trial was introduced.


## Ideas-register scope precision

The cells of docs/ideas.md section 1 are kept as dated proposals under their own section 2 historical-record rule. For I5 (batch-6-findings.md sections 2B and 2G), the cited overparameterized linear mirror-descent theorem minimizes Bregman divergence under its assumptions; the nonlinear result is local and approximate. Exact parent-matching teacher distillation has zero gradient at an unperturbed start; equal nonzero magnitudes give a group-rate first-order update, not a global equivalence. For I28–I29, one channel cannot independently make its tap near zero while other channels sharing its tap-group scale remain nonzero; a tiny or zero shared group scale is legal. For historical I24, post-normalization common positive scale cancellation is a zero-epsilon real-arithmetic idealization; the active I24 route already distinguishes finite epsilon. For I30, a nonzero step or a change to a training latent need not change the deployed coefficients; active first-update checks govern. These qualifications preserve the proposals and require no different route, estimate or format.

## Further scope qualifications

S5's descriptive fitted r is not a sign-movement budget; the input and feed columns of the trial row now agree with its decision column.

## Engineering corrections

- P2/N20-03: generation of the crosswalk labels the conditional CALIB_T family readers by registered start kind instead of objective, matching shared-rules section 2C item 9 and conversion-track A5. No dependency edge was added.
- P8/FR-319: conversion-track A1.2 explicitly names the built-codec task A1.2build, which the pre-existing A1.2layout task already reads. The reviewed row points to that directed clause rather than an unrelated co-mention. This does not change the execution graph.
- The warm static preflight cache reused a scheduling result after a citation register or recorded contract changed or disappeared, and the loaded contract/catalogue identity was not checked again. The same live import now incorporates the relevant record identity in its cache key and requires recorded and current contract bytes to match the loaded contract. The loaded catalogue must still match its file. This enforces the existing checker and register identity rule, not a new authorization or scientific requirement. The red and green witnesses change actual files, check refusal, then restore identical bytes and check acceptance.
- FR-330: six new source-scoped amendment bindings and their actual reuse dispositions are mandatory; each binding and a representative review and reuse are individually removed in an adversarial test. Three carried dispositions now name their actual signed-scale and unmatched-size correction rather than an unrelated erratum; the OPEN description identifies the superseded claim.

The coordinated source-diversion attack also reproduced on the older Repair 22 cross-record binding (batch-3-findings.md line 244). Both generations now enforce their seven exact reviewed source/place identities; changed-target and changed-place attacks retain the corresponding binding, rebuild its reuses, and must refuse.

The fresh rereading of previously credited exact-content sources found two related narrative residues: inventory section 1A now says conditional readers can depend on an objective or a start kind; PLAN section 4A narrows the mirror-descent statement to an overparameterized linear model under the cited theorem assumptions, with the nonlinear result local and approximate. These close the N20-03 and N20-04 wording issues without new dependencies or mathematical claims.

The closing trials section 4 lineage instruction now requires before/after ruler scores only for an authorized counted ruler comparison in restricted evidence; other results keep their admitted metrics, so the sentence no longer implies premature protected scoring (shared-rules D2 and section 9; trials section 3).
