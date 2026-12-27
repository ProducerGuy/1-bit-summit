# S2 specification: fingerprint of the released 1-bit 1.7B against Qwen3-1.7B

Trial S2 of `../trials.md`. Weights and file metadata only. No model is run.

## 1. Purpose

Two published numbers describe how PrismML's released 1-bit Bonsai 1.7B differs from Qwen3-1.7B: 28.38% of signs differ, and group scales are 2.257 times the naive mean at the median. The sign figure is a total over the 196 block matrices; the scale figure is the median over those matrices of each matrix's median ratio. Both come from a script that skipped the embedding. The breakdowns were computed and never published.

This trial produces the breakdowns. They are descriptive fingerprints that rank competing hypotheses; a causal claim about training needs independent training evidence or a discriminating controlled experiment. They inform four things:

- Which of the competing readings of the scale growth (idea I8, a storage convention, or a trained property) the measurements fit, with residuals and what stays unidentified.
- Whether the pattern of changed signs fits displacement, a threshold, or rounding with compensation in column order better.
- Whether a per-group shift fits the changed signs (idea I2).
- Which settings differ between the two models' files, so that release's scoring aligns them before it is scored.

It also supplies the coordinate check that trial S4 depends on.

## 2. Inputs

- Qwen3-1.7B, full precision, as published by its authors.
- PrismML's released 1-bit Bonsai 1.7B, in every packaging PrismML publishes for it (the 1-bit GGUF file, the MLX package, and any unpacked form).
- Boole-1.7B's pinned released file (`../plans/inventory.md`, section 3), for step zero only: its coordinate and configuration check (`../plans/conversion-track.md`, A2.1, graph node A2.1cfg.boole).
- For each: exact source, revision and file hashes, recorded in the report.

Architecture facts the script confirms from the files before anything else: 28 blocks; hidden width 2,048; feed-forward width 6,144; 16 query heads over 8 key and value heads; head width 128; seven matrices per block (query, key, value, attention output, gate, up, down), 196 in all; one embedding matrix of 151,936 rows in Qwen3-1.7B, tied to the output matrix.

## 3. Step zero: the two models share coordinates

Each packaging and each comparable tensor domain is validated separately; section 4 is computed for a package and domain once its own lines here are confirmed and written into the report. A missing optional package (MLX, for example) leaves its part open and never blocks the verified GGUF branch.

- Tensor names and shapes of the two models, side by side.
- Vocabulary: the released model is reported to have 151,669 rows against 151,936. The script confirms the count, confirms that row i of the released matrix is token i of Qwen3's tokenizer for every row present, and lists the absent rows with their tokens.
- Whether the released model stores one matrix for both the embedding and the output role or two.
- Grouping: within each matrix, which axis carries the groups of 128. Tested directly: along the true axis every group has one absolute value; along the other it does not.
- Format: every group has exactly one magnitude. A zero-scale group is legal where the format permits it; its free sign bits are reported separately and it is excluded, with its count, from every magnitude and sign ratio. The effective parent is used for each role, with the stored unused head, the raw alias and the decoded function kept apart.
- The scale of a group is defined as the common absolute value of its dequantized weights. The MLX packing stores twice the scale and a bias of minus the scale per group, so a stored field is not the scale. The script decodes every packaging and reports whether they give identical weights; when they differ, they are recorded separately, never forced identical or substituted.
- Coordinates: parent and child coordinate identity is verified from the architecture, the vocabulary mapping, the actual tensor transforms and the exact packaging semantics. Sign agreement is a descriptive check, not proof: an invertible reparameterization close to identity can preserve most signs. A matrix near one half flags a suspected coordinate mismatch, which blocks the affected comparisons until resolved. Common vocabulary IDs are compared with missing rows reported explicitly.

- The parent's files store the tied matrix twice, as the embedding and as the output head. The two copies are compared first. If they differ, every later table says which copy it used.

## 4. Measures

All measures are computed for each of the 196 block matrices and for the embedding and output matrix, then summarized by matrix type, by block, and overall. "Base" is the Qwen3-1.7B weight at the same position.

### 4A. Sign change

- Share of weights whose sign differs from the base. Positions where the base weight is exactly zero are counted apart.
- By decile of the base weight's absolute value within its matrix.
- By rank of the base weight's absolute value within its own group of 128, in eight bins of 16.
- By group index along the row, and by position within the group, each with a fitted trend.
- Dispersion across rows and across columns: the variance of the per-row and per-column sign-change rate divided by the variance expected if changes were independent with the matrix's overall rate.
- Sign balance: for each group, the share of positive signs in the released model beside the same share in the base.
- Curve test: sign change in twenty bins of the base weight's absolute value divided by its group's root-mean-square, each bin's rate passed through the inverse of the bell curve's cumulative function. Reported per matrix: the fitted slope and intercept of that transformed rate against weight size, the largest departure of any bin from the line, and r, the reciprocal of the slope's magnitude. Bins whose observed rate is exactly 0 or 1 have no inverse and are handled by a defined binomial endpoint rule, with counts and uncertainty. Only a conditional bell-shaped displacement fit justifies reading the slope as r; real groups need not be normal, and correlated, heteroskedastic and order models are fitted beside it, with exact synthetic controls. Under independent zero-mean Gaussian displacement with common relative variance across the normalized groups, the conditional population curve is a straight line through zero (`../research/fingerprint-displacement-reading.md`).

### 4B. Scale

- Ratio A, the published one: group scale divided by the mean absolute base weight of the group. Median, quartiles, 5th and 95th percentiles.
- Ratio B: group scale divided by the least-squares non-negative scale for the released signs b against the base weights w, which is max(0, bᵀw/128). This says how far the scale sits from the best weight-space fit for the signs actually stored.
- Ratio C: group scale divided by the root-mean-square of the base group. A scale that keeps the group's norm gives 1.
- Ratio D: group scale divided by the sum of squared base weights over the sum of released sign times base weight. A zero or negative denominator bᵀw makes ratio D invalid for that group, and a small one inflates it.
- Every ratio is reported only on its valid nonzero denominator domain, with all-zero, negative signed dot, missing and overflow cases counted separately. A group whose parent values are all zero has no scale ratio. The actual scale storage dtype and sign convention are reported, and FP16 and BF16 representability are measured as independent predicates. A scale that keeps the size of the group's projection onto the base, that is, the amplitude of what the group passes on, gives 1.
- For each of ratios A to D: the median, and the spread as the interquartile range divided by the median, per matrix and per matrix type. Report which candidate descriptive assignment rule best fits these ratios (center near 1 and smallest spread); this does not identify the training history.
- Ratios A and B by group index along the row.
- Ratio test: for each matrix, the median of ratio A multiplied by the cosine of pi times that matrix's share of changed signs. Under the specified Gaussian displacement model and fixed scale statistic, with comparable group distributions and weighting, this may be a common constant between 1 (mean magnitude) and approximately 1.25 (root-mean-square); test the assumptions rather than treating it as a universal identity.
- Group test: per matrix, the fitted line of released scale squared against the base group's mean square, over groups: slope, intercept, and the share of variance explained.
- For the output matrix: the norm of each token's row in the released model divided by the same in the base, with the 100 largest and 100 smallest ratios listed with their tokens.

### 4C. Structure that separates the readings

- Residual writers against the rest: the scale ratios of the matrices that write into the residual stream (attention output, down, embedding) beside those that do not (query, key, value, gate, up).
- Normalization gains: every gain vector of the released model divided elementwise by the base's, summarized per block, and the final normalization's.
- Products along exact symmetries, per block: median ratio A of value times attention output; of up times down.
- Per-group threshold test: for each group, the fewest sign disagreements that any single threshold on the base weights can reach, that is, how well "released sign equals the sign of base weight minus one shift per group" fits. Reported as the share of groups fitted exactly, the distribution of remaining disagreements, and the overall share of changed signs left unexplained. The same statistic is computed on a control in which each matrix's sign changes are shuffled among positions of the same magnitude decile.
- Row position, second ordering: the row-position measure of 4A repeated with columns taken in order of parent column size, largest first. A compensation that visits columns by importance hides from file order and shows here.
- Stored precision: the share of stored scales that are exactly BF16 values.

### 4D. File settings

Side by side for the two models: context length, position-encoding settings including any scaling, vocabulary size, special tokens, end-of-sequence tokens, chat template text, and the arithmetic type of the non-binary tensors (normalization gains, any biases). The published config files give, for the released model against Qwen3-1.7B: vocabulary 151,669 against 151,936; maximum positions 32,768 against 40,960; position scaling of the YaRN kind with factor 4.0 over an original length of 8,192 against none. The script confirms these from the files it loads and reports the same fields from the GGUF and MLX packagings.

## 5. Outputs

| File | Content |
|---|---|
| Report | Sources and hashes; step zero line by line; every acceptance check; the readings of section 7 applied to the results |
| Per-matrix table | One row per matrix: every measure of 4A to 4C that is a single number |
| Decile and rank tables | Sign change by magnitude decile and by rank within group, per matrix type |
| Position tables | Sign change and both scale ratios by group index and by position within group, per matrix type |
| Output-row table | Row-norm ratios with tokens |
| Settings table | Section 4D |

No weights are committed.

## 6. Acceptance of the script

- On a synthetic pair where the "released" matrix is the sign and group-mean rounding of the base: 0% sign change, ratio A and ratio B equal to 1.
- On synthetic pairs whose scales are set by the norm rule and by the projection rule: ratio C and ratio D equal to 1 respectively, with zero spread.
- The same with 10% of signs flipped at random, from a fixed seed: the sign change and the decile and position profiles match the exact deterministic synthetic values within a frozen tolerance, dispersion ratios near 1, threshold test no better than its shuffled control.
- The same with signs taken after subtracting a planted per-group shift: the threshold test fits every group exactly.
- On the real pair, over the 196 block matrices: the published 28.38% sign change and median ratio A of 2.257 are a historical reproduction target for the identical pair, matrix selection and definitions, not a pass band. A discrepancy opens a reproduction ticket naming the packaging, revision and weighting; the likeliest causes are the reading of the stored scale field and the choice of packaging.
- A second run gives identical tables.

## 7. How each outcome is read

Fixed before the run. Each reading below is a hypothesis to rank, fitted against competing displacement, threshold and compensation explanations with residuals and nulls; what remains unidentified is labelled. Identical rounded rows establish byte and decoded agreement, not that no training ever touched the matrix. Odds revisions are judgments, never pass bands.

| Result | Reading |
|---|---|
| The packagings disagree on a group's magnitude | A storage convention is in play. It is resolved before any other reading. The published figure was computed from the unpacked release with the scale taken as the released magnitude, so this is not expected |
| Ratio D at 1 with a spread under a tenth, in most matrix types | Supports a local descriptive scaling relation: the scales keep the amplitude of what each group passes on. It identifies no unique recipe and measures no scale-only headroom; the original conditional judgment was 55% to about 45%; it is historical after withdrawal of the unsupported 55% base (`../ranked-work.md`, rank 2 now 53%). No revised numerical forecast is inferred |
| None of ratios A to D at 1 with a spread under a tenth | Compatible with scales carrying information of their own; many algorithms can fit the same ratios. The original conditional judgment of moving above 55% is historical; that base was withdrawn. No new numerical forecast is inferred |
| Ratio A near 2.26 from dequantized weights, in residual writers only, with the rest near 1 and normalization gains unchanged | Fits I8's by-product reading, within its idealization (`../ideas.md`, I8); it does not show that the figure carries no recipe |
| Ratio A near 2.26 in every matrix type, with products along symmetries far from 1 | Fits scales that carry part of how the model was made. Scale-only training may have less headroom than assumed |
| Ratio B far above 1 everywhere | The scales are not a weight-space fit to the base for the stored signs. Compatible with end-to-end training, among other histories |
| Sign change rising along the row by more than a tenth of its mean from the first quarter of columns to the last, in at least four fifths of matrices | Fits compensation in column order, as error-compensated rounding produces. It raises the judged odds of a training-free rounding route without identifying how the released file was made, and trial M4 gains priority |
| Sign change flat along the row | This order statistic gives no support to column-order compensation; it does not exclude compensation, which can be order-insensitive, use a hidden order or average flat |
| The threshold test leaves under a quarter of changed signs unexplained, and its shuffled control does not | A per-group shift fits most sign changes. Idea I2 becomes a first arm of sign training, tested by a controlled arm, never assigned as the cause by the fingerprint |
| Row-norm ratios of the output matrix with a tail above 3 on a small set of tokens | The signature of the output-matrix growth described in "Linger and Lose". Idea I12 gains weight, and S4's arithmetic-width check is read with these tokens in view |
| The tied matrix shows sign agreement near 100% and ratio A near 1 over all rows | Its rows agree with the plain sign-and-mean conversion, as an outside analysis found on a sample of rows; its training history is not identified. Scale training of that matrix, its two roles handled separately, gains priority in the scale-only trial |
| The tied matrix is the plain conversion in most rows and not in a set of rows | The set is listed with its tokens and read beside the output-row table; how those rows came to differ is not identified here |
| The curve test is a straight line through zero in most matrices | Fits an independent bell-shaped displacement of size r behind a sign function; other histories are not excluded. Record the conditional fitted r per matrix as a descriptive comparison for I13, not a measured training trajectory or additive flip budget |
| The curve test bends: more changes among small weights than the line allows, or a floor among large ones | Evidence against this particular independent bell-shaped model, compatible with a weight-size-dependent rule or other displacement distributions; the threshold test is read first |
| The ratio test gives a common constant across matrices, and the group test fits a stated displacement variance and scale statistic | A slope near one with positive intercept is the RMS-scale, constant absolute displacement-variance case. Fixed relative r instead predicts slope 1 + r squared and zero intercept; a Gaussian mean-magnitude rule has a different factor. These are conditional fits, among other histories. Read with ratio D's row above |
| The ratio test scatters across matrices | The proposed common scale rule does not fit those data; compatible with freely trained scales, heterogeneous distributions or other assignment rules |
| Sign change rising along columns ordered by parent column size and flat in file order | Fits compensation in an importance order. Read as the row above for column order |
| The group test gives a slope near zero: stored scale does not track the parent's group size within a matrix | Fits a shell, magnitudes pushed to one level per matrix. Idea I5 gains weight |
| Nearly every stored scale is BF16-representable inside its FP16 code | Consistent with scales produced in BF16, as an outside study found; FP16 storage and BF16 representability stay separate predicates. Our strict export stores FP16 with no implicit BF16 rounding; a BF16-before-FP16 training variant is a separately labelled arm |
| Any difference in file settings | Fixed in that release's scoring before it is scored. Each model runs with its own position settings |

Trained against rounded is not decided here; rank, threshold and symmetry hypotheses are tested by controlled intervention or training arms, never assigned as causes by fingerprint alone. The breakdown by magnitude decile is recorded for trial M4, which computes the same tables for public rounding methods.

## 8. Running constraints

- Runs on the project owner's hardware. No paid model APIs.
- Downloads that require an account or a token are the project owner's to perform. The agent does not request, read or print any credential.
- Installing software is the project owner's step. The agent lists what it needs before starting.
- Downloaded files are untrusted data: parsed by scripts, never executed.
- The agent writes and runs scripts and reads script output. It does not inspect raw tensors by hand.
- An outside audit script exists for part of this (the reproduction study's fingerprint routine). It reads PrismML's unpacked release, skips the embedding by name, takes the scale as the largest released magnitude in the group, and reports the median over matrices of each matrix's median ratio A. The acceptance figures of section 6 are computed with those same definitions first; a discrepancy opens the reproduction ticket of section 6 and does not stop other definitions being reported.
- Disposable diagnostic logs prune themselves within three days; registered evidence, manifests and per-item records follow the evidence-retention policy (`../plans/shared-rules.md`, section 2A, rule 5).
- Nothing from the machine (paths, account names, hostnames) enters results, code or commit messages.
- Work is done on a local task branch. Nothing merges without the project owner's approval.

## 9. Gaps

- The thresholds in section 7 are judgments set in advance, not derived.
- A by-product reading of the scales rests on the normalization dividing growth out. Under a verified whole-graph real-algebra symmetry, positive common scaling may cancel in an idealized zero-epsilon normalization. Finite epsilon, other residual contributions, readouts and native arithmetic need parity tests (at x = 0.001 with epsilon 1e-6, RMSNorm gives 0.7071 for x and 0.8944 for 2x); the per-block ratios are descriptive.
- Weights alone cannot say what text or loss produced them.
