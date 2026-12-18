# Track A: conversion plan

Every external model, dataset and code base this plan uses is listed in `inventory.md`. The plan for making Qwen3-1.7B work at strict 1 bit, then carrying the same formula to LFM2-1.2B and LFM3-1.7B. Read `shared-rules.md` first: its rules, data separation, hand-offs and owner decisions apply to every step here, and win where the two disagree.

Every step names the research it rests on. Row numbers (C) and source numbers (S) are those of `../../PLAN.md`. Ideas (I) are in `../ideas.md`, trials (S1 to S5, M1 to M4) in `../trials.md`, the ruler in `../ruler-spec.md`. Decisions the two reviewers settled are in `../research/rulings-1-comparison.md` and `../research/rulings-2-comparison.md`, section 9 of each.

## 1. The goal and the finish line

1. **Goal.** A frozen, repeatable formula takes Qwen3-1.7B to the strict format (one sign per weight, one non-negative FP16 scale per 128 weights along a row, 18 bytes a group, the tied embedding and every learned weight included) and keeps as much of the parent's score as the format can hold. The same formula, frozen on Qwen, is then applied to LFM2-1.2B and LFM3-1.7B.
2. **Finish line.**
   - 99% retention on the ruler, confirmed (trophy T8).
   - The frozen formula confirmed on both LFM targets (T5).
   - Both reproduced by a fresh agent from the repository alone: a T7 record for the T8 recipe and one for each claimed transfer (T7 is awarded per reproduced claim).
   - Every five-point step on the way is its own trophy and a candidate release.
3. **What is scored.**
   - The packed file, decoded by the project's reference decoder, which is tested on made-up inputs. Training-time weights are never scored.
   - A native kernel's score is a separate result.
   - Source: `../research/rulings-2-comparison.md`, section 9.

## 2. Trophies

A trophy is won only when its evidence file exists in the repository and was produced by a script (`../../PLAN.md`, section 5).

### 2A. The trophy table

Odds are judgments, not frequencies. Each cell gives the first reviewer's figure, then the second reviewer's, both after the plan review (`../research/plan-review-comparison.md`, section 6). They are unconditional unless marked.

| Trophy | Won when | Evidence | Depends on | Odds |
|---|---|---|---|---|
| T0, honest baseline | Three things on our rewritten ruler. (1) Two identical runs give identical per-item outputs. (2) Qwen3-1.7B, PrismML's 1-bit 1.7B and Boole-1.7B are each scored with every item recorded. (3) The rewritten ruler's integrity checks pass (repeatability, stored form, scorer fixtures, every item scored). Its two historical comparisons are reported with the protocol differences found (decision D9). | `results/T0/` | A1.1 to A1.3 | 80% and 72% |
| T1, format parity | All three parts. T1a: our packer and decoder round-trip PrismML's released 1-bit file bit for bit. T1b: our strict packer and reference decoder pass every byte fixture (row C65), malformed files included. T1c: a strict file our code writes loads and generates in a named, unmodified upstream runtime, with no fallback and no hidden higher-precision tensor. If no runtime loads a strict file (for example binary normalization gains), T1c stays open and the science continues on the reference decoder. | `results/T1/` | A1.2 | 40% and 38% (T1a and T1b alone: 90%) |
| T2, floor | The strict rounded file of the parent, with no training, is scored in two forms: sign with the group mean as scale, and sign with scales solved against input covariance. A measurement with no threshold. | `results/T2/` | A1.3, A4.1 | 90% and 90%. T2 needs the ruler's integrity, not T0's historical band |
| T3, recipe race | Every arm of step A4.4's published design is trained under matched data, exposure and seeds, cut by rules written before each stage, with every attempt in the ledger. A winner is chosen by the preregistered rule on V, without reading the ruler, and the choice replays from the records. | `results/T3/`, `PREREGISTRATION.md` | A1.4 to A1.6, A4.2, A4.3 | 85% and 72% |
| T4, match the answer key | Our 1-bit Qwen3-1.7B converted from the parent is non-inferior to PrismML's released 1-bit 1.7B. The 95% interval of the paired difference on the ten-benchmark mean lies above -1.4 raw points (not retention points: about 2.4 retention points at a parent mean of 58.24), over at least five independent runs named in advance (`../../PLAN.md`, section 6B, rule 7; `../research/rulings-2-comparison.md`, section 9). | `results/T4/` | A4.4, A4.5 | 50% and 58% |
| Steps F75 to F95 | Each rung of retention from the parent, won by the rung test of section 2B with the per-benchmark guardrail. | `results/steps/formula/` | A4.5 onward | F75: 55% and 53%. F90: 33% and 27%. F95: 12% and 11% |
| T6, frontier | A strict binary result PrismML has not published that beats its released 1-bit 1.7B, with the lower bound of the paired 95% interval above zero, or the same on an LFM model against its best public low-bit build. The comparators are a dated list frozen before the race. | `results/T6/` | A4.5 for Qwen; A5 for each LFM target, as its own predicate | 45% and 42% |
| T8, north star | Strict binary Qwen3-1.7B keeps 99% of the parent on the ruler: the lower one-sided 95% bound of macro(student) - 0.99 × macro(parent) is above zero, with the guardrail. | `results/T8/` | Any A4.5 confirmation; A4.7 supplies further candidates | 3% and 3% |
| T5a, transfer to LFM2-1.2B | The recipe frozen on Qwen, unchanged, applied to LFM2-1.2B. Its difference in retention from Qwen's passes the transfer test (section 2C). | `results/T5/lfm2-1.2b/` | A5 | 18% and 24% (given a qualifying Qwen freeze: 30% and 40%) |
| T5b, transfer to LFM3-1.7B | The same for LFM3-1.7B, under the same frozen version. | `results/T5/lfm3-1.7b/` | A5 | 20% and 20% (given a qualifying Qwen freeze: 33% and 35%) |
| T7, replication | Decision D7, per claimed result (T4, the T8 recipe, each claimed transfer): T7a, an exact replay of the locked runs with matching file hashes and per-item outputs; T7b, at least five fresh independent runs by a fresh agent holding only the repository, whose mean is equivalent to the claim's within a margin fixed in advance. Exact replay and equivalence of independent means are different results, and a cross-platform tolerance is not bitwise replay. | `results/T7/` | the claim it reproduces | 80% given T4; 40% and 32% |
| Steps R75 to R95 (recovery board) | Rungs of a model trained from a released 1-bit file, by the same rung test, scored and reported on their own board (section 4) | `results/steps/recovery/` | A3 | R75: 78% and 76%. R90: 30% and 30% |

**T6 comparators.** Each T6 predicate is scoped to one parent, one exact strict artifact and a preregistered, dated public comparator registry (graph node T6_REG): a finite list with mode, bit width and eligibility, whether the best file is chosen by held-out or same-ruler score, and a selection-aware test, all fixed before any challenger score is seen. The registry records each comparator's model lineage, bit rate, format exceptions and reasoning mode. Eligibility and actual score evidence are separate: each T6 predicate needs a valid matched full comparator score record (graph nodes T6_CMP and T6_CMP.{family}). If no verified comparable public low-bit artifact exists, that frontier comparison stays open; a no-training floor may be an internal reference, never renamed the public answer key. The lower paired 95% bound must be positive under the allocated error budget, with strict format validity. T5 is not required. The predicate needs actual comparator and challenger evidence, not merely A5 finishing. At submission each confirmation declares its T6 eligibility by a dated registry certificate or NO_REGISTERED_COMPARATOR; the latter permits all unrelated scoring and never awards T6. A challenger scored before the valid registry existed is never retrospectively eligible for a confirmatory T6, and retrospective comparator analyses stay descriptive. A missing registry never holds A4.5 scoring.

### 2B. When a step counts

From the rulings (`../research/rulings-2-comparison.md`, section 9) and `../ruler-spec.md`, section 8. The guardrail margin is decision D3, item 2 (`shared-rules.md`, section 9).

1. **Same everything.** Same teacher, suite, settings and scoring. The candidate is in its final packed form.
2. **Five classes of result.** Descriptive gain; confirmed preservation step; trade-off shown; regression observed and unresolved; guardrail inconclusive. Only a confirmed step advances the ladder.
3. **What a confirmed step needs.**
   - The rung test of decision D6 (`shared-rules.md`, section 9): the lower one-sided 95% bound of retention is at least the rung (75, 80, and so on). The gain over the predecessor is printed as its own field.
   - At least five independent runs, named in advance.
   - On every benchmark, the lower one-sided 95% bound of the mean change across runs is above minus 3 points. This holds against both the predecessor and the lineage anchor.
   - **Rung adjudication is separate from scoring.** Every candidate can be generated, confirmed and scored independently of unrelated comparator imports. An F or R rung joins three distinct typed records from the same frozen ruler: the cohort score of the registered fresh candidate cohort with paired item records, the anchor score of its exact lineage (graph nodes ANCHOR_F, ANCHOR_R.prism and ANCHOR_R.boole), and the predecessor score (PRED_F, PRED_R.prism and PRED_R.boole), together with validity, the allocated alpha and the guardrail evidence; never a generic step status. The first predecessor is exactly the anchor; later it is the preregistered sealed incumbent of the same lineage and ruler version. A separately registered folded anchor generator, if D15's option is taken, is its own anchor lineage. The formula anchor's construction (sampling generator, constraints, seed) is frozen at F0 and its actual admitted calibration manifest is bound before A4.1, with no score-driven change. The formula board's anchor is the covariance-solved strict floor (graph node A4.1cov), scored in its own record (T2score.cov), separate from the rounding floor's (T2score.rtn); T2 joins both, and a valid covariance anchor is consumed even when the rounding floor cannot be scored. A covariance solve that gives a scientifically poor but valid strict file is the anchor, not a reason to change it; only technical noncompletion leaves it open. PrismML's is its exact imported release (A1.3rel.prism); Boole's is its exact admitted tied projection (A3.anchor.boole), whose score is distinct from the original unprojected Boole baseline. No rung is issued from a candidate alone. These joins never block training, T4, T6 or unrelated score predicates; an absent or invalid anchor leaves the affected rung open and, where that exact anchor is required, QUAL. QUAL consumes the preregistered eligible strict formula-board Qwen cohort, the pinned parent's valid ruler denominator, the exact canonical formula anchor and the predeclared predecessor of that lineage (the anchor on its first qualifying submission). It requires the one-sided lower bound of retention at 70% or above (D3, item 3) and the per-benchmark guardrails of D3 item 2 and D5 against the anchor and the predecessor, under its allocated error budget. The parent is the retention denominator: the per-benchmark contrasts against the parent are all reported, and they are not a QUAL guardrail unless the owner makes a new explicit ruling. If the canonical anchor cannot be validly scored, QUAL and the affected rungs stay open under the predeclared retry policy; a rounding-floor score, a released-file result or a weaker anchor never substitutes. T4, T6, candidate training and scoring remain eligible meanwhile. T8's direct contrast against the pinned parent is measured on any valid confirmation independently of the anchor; the T8 award stays open until its D3 item 2 guardrails against the anchor and predecessor are established, and an absent anchor neither changes the direct contrast nor invalidates its report. F2 consumes FIRST_QUAL, an immutable private adjudicator record holding the exact passed cohort and recipe, the denominator, the anchor, the prior predecessor, the allocated test error, the ordered submission sequence and both target specifications. First means first in the private ordered request ledger: every earlier eligible request has reached a lawful terminal adjudication, a slower earlier candidate is never bypassed by a later one that finished first, and a skipped, exhausted or withheld earlier attempt is adjudicated under its predeclared rule, never hidden as a nonqualifier. F2 never needs T4, T6, T8 or the map, and never any A4.5 result beyond that record; a later qualifying version gets its own request and never overwrites F2's primary record. A sealed predecessor is a previously registered immutable evidence ID or the lineage anchor; the current cohort, or a reassignment made after scores are seen, is never its own predecessor. Awarding a rung is never a receipt that selects training text or candidate settings.
4. **Records published with the score.** The interval that treats items as a sample, and the lists of items gained and lost.
5. **Repeated attempts.** Each attempt at a rung on the ruler spends from an error budget fixed in advance (for example 0.05/2^j on the j-th attempt), or uses fresh confirmation items. Retention is 100 × macro(student) / macro(parent), never a mean of ten ratios.
6. **Inference changes.** Any change at inference is declared, scored on teacher and student alike, and not counted as a conversion result.

### 2C. The transfer test

From `../research/rulings-2-comparison.md`, section 9.

1. **The quantity.** The difference in ten-benchmark retention, each family against its own parent, as a mean over runs.
2. **Three labels, all computed for every result.**
   - Not worse: the lower one-sided 95% bound is above -5.
   - Equivalent: the 90% interval lies inside ±5.
   - Better: the lower one-sided 95% bound is above +5.
   - Near-chance flags are reported, and a preregistered chance-corrected sensitivity for eligible tasks beside the raw macro, never in its place.
3. **Both targets.** A claim for both LFM models needs both to pass, under a frozen hypothesis family and alpha rule: the joint claim is an intersection-union test, distinct from optional claims about either target alone, and the error allocation is stated explicitly.
4. **Floor for a first claim.** Qwen at 70% or above and the target at 65% or above, each with a one-sided bound. This is decision D3, item 3.
5. **Number of runs.**
   - For a spread s between runs, n = 2 × 3.29² × (1.56 s)² / 25 per family, never fewer than five. At s = 4 points that is 34 runs.
   - This is the size for the equivalence label: 90% power for both one-sided tests at a true difference of zero. The not-worse label alone needs (1.645 + 1.282)² in place of 3.29²: 27 runs at s = 4.
   - The number is fixed before confirmation, from a pilot, by simulation over runs and items. The 1.56 factor is valid only for the pilot size it was derived from.

## 3. What the research already established

Each line is a fact the steps below rely on. The line names where it is recorded.

1. **Where the released 1-bit model loses.**
   - MATH-500 and BFCL v3 carry 44% of the loss. MMLU-Redux carries another 14%.
   - Instruction following and short reasoning are nearly intact (`../damage-table.md`, section 3).
   - On that historical table, a five-point step is 29.1 summed points over the ten benchmarks (5% of the parent's 582.4); our own ruler fixes its own figure.
2. **The released 1-bit model scores differently on different harnesses.**
   - Its retention is 70.2% on PrismML's harness and 76.4% on an outside rerun.
   - BFCL alone differs by 32.5 raw points between the two (67.4 against 34.9), under different protocols; the gap is not shown to be repairable (`../../PLAN.md`, section 2C).
   - Our ruler fixes its own figure at T0.
3. **Rounding destroys a real model, and compensation saves it, on a proxy.**
   - Measured on SmolLM2-135M-Instruct read from a 4-bit GGUF file, by next-token accuracy, with width 576 (not a multiple of 128, so not the strict geometry) and a teacher that is itself already quantized: fitting each matrix on the student's own inputs, front to back, took accuracy to 16.2% against 3.5% for plain rounding, with the teacher at 33.8%. That start beat 76,800 tokens of training from plain rounding (11.1%) (`../../PLAN.md`, sections 2J, 2K and 2M). It is not a Qwen benchmark result or a strict-format result.
4. **One measured tied-matrix ordering on the proxy.**
   1. Fit it for its output role on the teacher's final states, each row against its original plus the mean row error.
   2. Convert the body from that binary lookup.
   3. Refit the final gain.

   Done this way, on the same proxy, the embedding cost 1.9 points of accuracy against 11.7 for rounding (`../../PLAN.md`, section 2L; the raw step-zero accuracies are 16.22% and 14.36%, a gap of 1.86, in `../../results/smollm2/main_comp.json` and `../../results/smollm2/c96_all.json`; rule 10).
5. **Compensatory interactions observed on the proxy.**
   - On the proxy, some restorations of an original part into a working student made it worse; matched interventions are compared before any such reading is used.
   - Any float rescue lies outside the strict board, so no block is kept in full precision as a rescue (`../../PLAN.md`, section 2M, U5).
6. **What training moves.**
   - Few signs move early in training, and the latent state behind the signs is a factor of its own.
   - Sequential sign updates improved the measured local fit where a single pass did not (`../../PLAN.md`, section 2M); that this holds for every target or legal optimizer is a hypothesis.
7. **Training text changed the reasoning score in one ternary experiment.**
   - In one open ternary run that matched on perplexity, GSM8K was 30 of 100; with the teacher's own mathematics and code answers as text, that run scored 69 (`../../PLAN.md`, section 2I). This is one run and setting, not proof that text alone accounts for every low-bit reasoning loss.
8. **KL screens and does not rank close candidates.**
   - In the measured close-pair table, KL ordered pairs outside the authors' silent zone with a gap of 2 to 5 points correctly 98% to 100% of the time; pairs both within 2 points of the best only 54% to 58%; pairs inside the silent zone 52% to 54% (`../research/batch-14-comparison.md`). This is not generalized to every pair 2 or more points apart or to our candidates; the reserve is validated before use.
   - Choice among close candidates is by paired correctness on the reserve (`../../PLAN.md`, row C154).
9. **The best surveyed binary result at this size keeps 89.2% of a 1.5B model.**
   - That is ParetoQ's per-row quantizer on the body only, with the embedding in full precision, not the strict tied 128-group target, and no claim is made that all literature was covered (`../../PLAN.md`, section 2I).
   - A counting argument bounds the recovery of independent equiprobable bits under Hamming distortion (`../research/batch-9-comparison.md`, section 4E); it does not bound benchmark retention, and no mapping from stored bits to accuracy on this suite has been proved. 99% stays an empirical target, neither guaranteed nor ruled out (`../../PLAN.md`, U2 and row C124).

## 4. Two boards, kept apart

1. **Recovery board.** Models trained from a released 1-bit file: PrismML's, or Boole-1.7B once projected into the format.
   - These are the cheapest steps and the best odds (`../ranked-work.md`).
   - A recipe that starts from a released file is a recovery recipe. It cannot convert a parent that has no such file, so it cannot carry to LFM.
2. **Formula board.** Models converted from the parent. Only this board earns T2 to T8 and T5.
3. **Lineage on every result.** Every result carries the starting file's hash, format, ancestor, and its score before and after on the same ruler (`../trials.md`, section 4).
4. **Four references, never mixed** (`../ruler-spec.md`, section 11):
   - PrismML's published figure;
   - its released file on this ruler;
   - the best released model verified in the format;
   - the project's own conversion from the parent.

## 5. Phases and steps

Each step lists the following:

| Field | Meaning |
|---|---|
| Goal | What the step is for |
| Rests on | The research behind it |
| Inputs | Files and results it needs |
| Work | The outcome required, not commands |
| Outputs | Files it writes |
| Passes when | The acceptance check |
| What the result changes | What each outcome decides |
| Depends on | Steps, hand-offs or owner decisions that must come first |

Steps in one phase run in the order given unless marked independent.

### Phase A1. Foundations: nothing is trained, and no candidate is scored

#### A1.1 Receive and check the parent

- **Goal:** one teacher, fixed by hash, loaded the way every later step loads it.
- **Rests on:** rows C9 and C92; `shared-rules.md`, section 4.
- **Inputs:** hand-offs X0 and X1 from Track B; the items of `inventory.md`, sections 2 and 3.
- **Work:**
  1. Check X0's manifest against the files on disk.
  2. Record which head the loader uses: stored head or tied embedding.
  3. Confirm that the tokenizer and chat template hashes match the manifest.
  4. On pinned fixtures for every prompt type, tool prompts included (a template may put the tool schema in a system turn), confirm the exact thinking-off token sequence, special tokens and stop ids.
- **Outputs:** `results/A1/parent-check.json`.
- **Passes when:** every hash matches, and the head question has one recorded answer.
- **What the result changes:** decision D8 governs. X0 reports the serialized facts; the effective teacher (which matrices its embedding and output operations actually use) is frozen from the pinned loader and verified on parity fixtures before any score. If it uses two different matrices, the strict student fits one tied matrix jointly to both roles against the teacher's outputs; if it uses the embedding for both, that tying is kept and the unused stored head recorded. The strict writer refuses a nonconforming artifact; it never refuses to convert a source that stores two matrices. The choice is recorded in the preregistration.
- **Order of parity, certificate and floor.** B1 records both stored tensors, their exact bytes and the candidate loader behaviour. Before any runtime parity, the reference loader version, graph, dtype and D8's conditional head policy are registered. If the stored tensors differ or the effective head is unresolved, parity is established separately on every candidate graph D8 needs, and their outputs are never conflated. B3.parity delivers fixture-level evidence per candidate graph, without D. A1.1 consumes the relevant parity evidence and D8's disposition and emits the unique frozen effective-parent certificate. The production floor (B3) consumes that exact certificate and admitted D; where parity already proves the same effective graph, this is a hash binding, not a duplicate job. A1.2layout validates legal layouts and both alias policies statically, while RTN and every actual packed conversion consume the resolved certificate. No production teacher, floor or score rests on a provisional graph.
- **Depends on:** X0 for the byte checks; X1's parity part (graph node B3.parity) and the reference parity authorization before any forward comparison, not X1's floor or the D corpus; D8 resolved (approved, or NOT_APPLICABLE on its recorded condition). The floor (B3) depends on A1.1, never the reverse.

#### A1.2 The format contract and the codec

- **Goal:** a packer and reference decoder that write and read only strict files.
- **Rests on:** row C139 (the contract), row C65 (acceptance tests), trophy T1, `../trials.md` section 4 (round-trip fixtures), batch 13 (the PQ1_0 fallback and stock `llama-quantize` behaviour).
- **Inputs:** PrismML's released 1-bit 1.7B file; synthetic tensors.
- **Work:**
  1. Write the contract as code.
     - A scale is a non-negative finite FP16 number, little-endian, rounded to nearest even, +0 canonical. Zero is allowed. Overflow is refused, not saturated. Each value has one stored form. A group is 18 bytes.
     - Sign bit i of a group is bit (i mod 8) of byte floor(i/8) after the scale, 1 for positive.
     - Every legal tensor layout is listed: type, alias, alignment, the tied matrix, folded parameter counts, and for LFM the tap-major convolution grouping and query and key gain pooling of D3, item 1. Payload size is checked from logical groups, never from file size.
     - Groups run along a row of 128.
     - A strict output with two independently learned stored vocabulary matrices, or any group not satisfying its approved layout, is rejected. A source whose serialized head and embedding differ is handled by decision D8. An approved logical kernel or pooled-vector layout follows D3; otherwise the affected tensor is unsupported. There is no fallback to PQ1_0 or a higher-bit type.
     - Normalization gains are under the binary rule in the strict track. The named track keeps gains in 16 bits, its rate computed from each model's actual learned counts, not a fixed 1.126 for every model.
     - Bits per weight are printed over the parent's count and over the count left after any fold.
     - NaN and infinite scales are refused. D3's pooled vectors and per-tap channels bind both the gather and its inverse scatter. An exact reparameterization is tested in finite precision separately from its real-arithmetic identity. Byte identity of an import may include opaque metadata; its provenance never substitutes for an independent decode.
  2. Build the fixtures:
     - all-positive and all-negative groups;
     - single-bit changes;
     - zero groups;
     - alternating signs, written as `003c` and sixteen `55`;
     - all zeros, written as `0000` and sixteen `ff` with canonical free sign bits;
     - negative zero;
     - ties at the scale's rounding;
     - subnormal and overflow scales;
     - padding at row ends;
     - the sign given to zero;
     - tied aliases;
     - tensor count on load;
     - cached decoding against a dense reference;
     - file bytes against the declared rate.
  3. T1a: import PrismML's released file losslessly and reproduce it byte for byte by rebuilding the container from its parsed records, opaque metadata included, never by copying the raw file; decode every group independently; check the decoded values separately. The canonical strict writer is a separate path. A group with zero scale decodes to zeros whatever its sign bits, so re-encoding decoded values cannot recover the original bytes and is not asked to. A released file that is not strictly conforming can still pass the lossless import; the import is never a strict result.
  4. T1b: run every fixture through the strict packer and reference decoder, malformed files included.
  5. T1c: write a strict file and run actual generation from it in a named, pinned, unmodified upstream runtime and format variant, on a deterministic approved input with a predefined output and parity requirement, checking that no tensor falls back to a higher-precision type and that no unsupported tensor or alternative kernel is substituted. A successful load or structural decoder agreement alone is not T1c. T1a is a per-package exact byte check; Boole's import never needs PrismML's.
  6. **Build specification, written first** (`shared-rules.md`, section 2E):
     - for A1.2import.prism's specification only: the exact staged PrismML file name, revision and expected hash (`inventory.md`, section 3), imported by a lossless importer for its real format and checked by an independent decoder; no raw-file copy passes. For A1.2build's generic synthetic fixtures the real parent and PrismML files are not inputs. A1.2build, import, layout and native-run tests are reported separately; T1 needs every literal predicate, and no aggregate build PASS awards it;
     - a versioned project-owned strict container: tensor manifest plus packed payload, independent of any GGUF export, with header and metadata encoding, tensor order, offsets and alignment, aliases, layout map, bit order, endianness, FP16 rounding, zero and overflow handling, checksums and the bits-per-weight denominator pinned. GGUF compatibility is a separate export adapter and test, never a reason to bend the strict layout;
     - every Qwen native layout, vector grouping and tied alias, and D3's LFM tap and query-key pooling, listed as explicit layouts; any unlisted or non-divisible tensor is rejected with no higher-precision fallback. The independent decoder checks every group, the positive bit convention, canonical zero (`0000` and sixteen `ff`), malformed cases, negative zero, subnormals and rounding ties. The lossless importer may keep non-canonical free sign bits that the strict writer never emits;
     - commands for the synthetic fixtures, the lossless import comparison, strict artifact validation and byte and parameter accounting, with the exact command line and schemas frozen in the specification.
  7. **Three parts, three failure scopes.** Generic build and synthetic tests use no actual model; each import needs its own staged admitted file and the passing generic codec; the layout needs X0, not any release; actual packed artifacts need the resolved effective teacher. T1a, T1b and T1c remain separate predicates. A1.2build is the generic codec and synthetic fixtures, needing no staged model. Each released file has its own import record (graph nodes A1.2import.prism, A1.2import.boole and, for the C55 diagnostic of A1.3 item 4, A1.2import.tern); one failing never blocks another. A1.2import tests the named released file after staging, by independent decoding. A1.2layout certifies the actual Qwen layout after X0, and the effective tied source policy before any parent-derived export. T1b records the canonical strict codec and the applicable real-layout evidence; T1a records the distinct imported format. Parent-only strict work needs T1b and its source identity, not a round trip of a release container that may be unavailable or malformed. Recovery from that release and T1 itself keep T1a. A1.2c consumes a concrete strict packed hash (the first is the parent's round-to-nearest file, graph node RTN), a valid layout and an approved runtime and graph parity scope, with no higher-precision fallback; a small verified artifact may be used for engineering, and the literal T1c is awarded on the approved strict model artifact. The generic codec and its synthetic fixtures run now. Certifying the full strict layout of Qwen consumes X0's actual parent layouts. T1c runs only after its upstream commit and build flags are pinned, a real strict artifact exists, and the reference parity authorization covers it; it checks that every learned tensor loads without fallback, the effective tied alias, the declared backend and decoded parity. If the upstream runtime cannot load binary gains, T1 stays open and the reference path proceeds.
- **Outputs:** the codec under `scripts/codec/`, its tests, `results/T1/`.
- **Passes when:** each part on its own record: A1.2build when every generic synthetic fixture passes; each A1.2import.{release} when its own T1a passes on its staged released file; A1.2layout when T1b passes on X0's actual layouts. T1c is reported on its own. No aggregate PASS is recorded, and no packed-model success is claimed from synthetic checks.
- **What the result changes:** a T1b failure stops every later step that writes a strict file. A T1a failure stops recovery from that release; it stops strict writes only if the defect is shared by the strict codec, which is tested separately. An isolated metadata-preservation failure in the importer does not block parent-only work. If T1c fails, T1 stays open and later steps use the reference decoder.
- **Depends on:** nothing for A1.2build; each staged released file for its own A1.2import.{release} (T1a for PrismML's); X0 for A1.2layout; for T1c, the RTN file, X0's effective teacher and a reference parity run authorization. The LFM layout for tensors with no row of 128 follows decision D3, item 1. Qwen's own vectors all divide by 128: its query and key gains are 128 long and its other gains 2,048 long, so each is one or more whole rows under the rule settled between the reviewers.

#### A1.3 Rewrite the ruler, accept it, win T0

- **Goal:** the one measurement every model is scored on, accepted before any candidate is scored. Our own baseline is the ladder's missing row.
- **Rests on:**
  - `../ruler-spec.md`. Its sections 1 to 10 are a draft to be rewritten to the rulings.
  - Row C140, with every addition from batches 10 to 14.
  - Trial M1.
  - The rulings of rounds 1 and 2.
- **Inputs:** the parent from A1.1; the codec from A1.2; PrismML's 1-bit 1.7B; Boole-1.7B (as a comparator outside the format, since its second set of tied-matrix scales is outside the format); a pinned harness that can score a local server with rule-only answer extraction (row C4). A1.3build's inputs are only its permitted pinned scorer code and synthetic fixtures; the models, datasets, tokenizers and reference decoder are inputs of later authorized scoring. A draft may use a proposed toolchain and named unresolved pin fields; execution needs their approved exact values. D4 is settled. The protected reference lock and model-run approvals come later and never delay synthetic ruler construction.
- **Work:**
  1. Rewrite the ruler to the rulings. That covers:
     - full BFCL v3 as the primary tool score, with the 13-subset single-turn score as a bridge;
     - chance values fixed before scoring;
     - the near-chance flag;
     - one policy for reasoning-mode breaks, fixed in advance, with template fixtures hashed;
     - scoring one sample at a time, since batched greedy decoding matched the serial run on 17 of 30 completions;
     - the runtime and its activation arithmetic named (llama.cpp's CPU path rounds activations to 8 bits per 32 values for Q1_0, while Metal keeps them in floating point);
     - one pinned revision passed to every loader and tokenizer;
     - code run in a container with no network, capped time and memory, and no host files;
     - golden scorer fixtures: parsing, invalid answers, tool execution, multi-turn, time limits, truncated prompts, with known per-item results;
     - the records of `../ruler-spec.md`, section 7, including the failure split, which is descriptive and sealed (`shared-rules.md`, section 3).
  2. Run the checks. Integrity checks must pass: repeatability, stored form, scorer fixtures, every item scored. The two historical comparisons of `../ruler-spec.md`, section 5 (teacher within 3 points of 58.24, reference retention within 3.5 of 70.2%) are reported with the protocol differences found. Two published runs of the released model already differ by 6.2 retention points (70.2% and 76.4%), so a miss is a recorded limit on comparability, never a target to tune toward.
  3. Score the three models with every item recorded.
     - Mark which answers ran out of budget, which loop, and which multiple-choice items gave no usable answer.
     - Sort every failed item into the descriptive classes of `../ruler-spec.md`, section 7. No cause is assigned from an output alone.
     - Report BFCL per subset.
  4. Measure the question-level correlation between PrismML's two released 1.7B models, so that the run count can be fixed (row C55). This is its own optional scored-artifact job after core integrity (graph node A1.3tern), on the verified import of the ternary file; it chooses and tunes nothing, and no unrelated score waits for it. The correlation is measured inside the isolated evaluator and kept restricted. Its use in confirmation sample sizing is a preregistered variance-only rule, blind to candidate identities and outcomes; development receives no item records and no score-dependent signal. V_pilot supplies every development choice. If a permitted sample-size disclosure depends on results, its scope is declared and logged under `shared-rules.md`, section 3.
  5. **The build, item 1, is specified first** (`shared-rules.md`, section 2E):
     - **the ruler item manifest** (graph node RULER_ITEMS): each benchmark's pinned revision, split and configuration, protected item IDs, selection, order and expected counts, produced and held by the data steward; the scorer and the exclusion lock consume the same protected identity. Development receives only an opaque manifest handle and an approved non-content aggregate coverage and count receipt: no rows, per-item identifiers, membership digests or mapping to public item order. Lock F0 and the exclusion lock need it (`shared-rules.md`, section 3, rule 5); the synthetic build does not, and screening never waits for the scorer build;
     - the local reference decoder and backend, and each official scorer source pinned by commit (BFCL full v3, EvalPlus, IFEval, MuSR, IFBench, the rest built in this step), with the exact split and configuration, item IDs, expected counts, prompt render, generation policy and versions written into the rewritten ruler;
     - the isolated evaluator reads its registered scoring inputs; the steward reads its registered exclusion inputs; a separately authorized path auditor reads only the scoped archived benchmark inputs and generations its approved B10 instance needs (`shared-rules.md`, section 3, rule 5, the exclusion lock). None of these permissions transfers to open development or to map effect-weight training, and development holds only the opaque handle and aggregate receipt. Synthetic scorer fixtures need no real benchmark download or terms. Full T0 needs all ten approved sets; if GPQA is unavailable, the ruler score is blocked, never replaced by nine tasks;
     - parser rules; invalid, timeout and truncation denominators; GPQA seeds and per-sample aggregation; serial generation, stop tokens and limits; full BFCL state, multi-turn and the bridge; deterministic tool mocks; chance values and near-chance flags; the equal-weight macro and parent denominator. No judge. Output reproducibility is kept apart from wall time, and the code-execution sandbox apart from the generator process;
     - the canonical strict reference decoder, native-kernel side results, Boole's packed and GGUF packagings, each model's tokenizer, positions, chat settings and loader, and the artifact hash, with a parity preflight frozen before F0;
     - the build's own acceptance: golden synthetic fixtures for every task family; exact parsing, aggregation and failure classes; sandbox abuse, no-network and no-host-file tests; deterministic replay; negative fixtures for unauthorized requests and wrong splits; a dummy evaluation and adjudication chain; leak tests. No real test text or answer is used.
- **Outputs:** the rewritten ruler specification; `results/T0/` with manifests, per-item outputs, the failure split and the table.
- **Passes when:** RULER_INTEGRITY_CORE passes on the parent; each released comparator has its scored record under its own F0rel lock, with repeatability evidence on its declared scope (per-item outputs compared, not only aggregates), or an explicit blocked or failed record; and the two historical comparisons are reported as descriptive comparisons, not acceptance bands (decision D9). A defect found after scoring makes a new ruler version, and every affected comparator is scored again.
- **What the result changes:**
  - It fixes our baseline row on both boards.
  - It chooses nothing else. The mix of training text, the probes and the value of on-policy training are chosen from S4 (A2.3), D and V_pilot (A1.4), never from the ruler's per-item results.
- **Depends on:** the build, items 1 and 5 with their fixtures, needs only D4 and runs before lock F0. A1.3build passing yields a versioned scorer contract, code hashes and fixture evidence; it is not RULER_INTEGRITY or T0, and an actual forward smoke test is a separate authorized job. The parent's scoring, items 2 and 3, needs A1.1, the strict codec, lock F0 (A1.6, part a) and the evaluator (D13); each comparator's scoring also needs its own F0rel lock. GPQA's sampled answers use seeds fixed per item and per sample, written into F0.
- **Core scoring and release-specific locks:** Under F0 and the isolated evaluator, score the pinned parent twice under the repeatability contract and establish RULER_INTEGRITY_CORE from complete ten-task coverage, synthetic scorer checks, native and reference parity and the actual stored-form checks appropriate to that parent. Before scoring any other artifact, separately verify its actual stored form, approved runtime and graph, template, complete evaluation protocol and frozen input certificate. Each released comparator is scored under its own F0rel-{asset} lock and the same core ruler; its compatible result, or a blocked or failed comparator, is recorded explicitly. A comparator problem that reveals a core ruler defect opens a new version and invalidates only affected evidence; no protocol is changed to improve historical comparability. A missing or unsupported comparator alone never changes the valid core ruler or blocks parent-only scoring.
  - T0 needs all its original named baselines and integrity evidence, and D9's reporting. T4 and the Qwen T6 predicate need the exact measured PrismML or other registered comparator evidence as applicable. Recovery guardrails need their own immutable anchor and predecessor score evidence. T2, parent-relative formula rungs, QUAL and T8 need core integrity, exact candidate conformance and every applicable anchor, predecessor and guardrail record, not T0 or unrelated release evidence. B10parent uses the verified sealed parent generations, its audit approval and its path lock. A missing comparator leaves its comparison predicates OPEN; it never turns an unavailable comparison into a pass. The core and every comparator score keep the same fixed ruler definition.

#### A1.4 The reserve set and the development measure

- **Goal:** a way to choose among candidates that never reads the ruler.
- **Rests on:** row C154 in full; U3; `../research/batch-14-comparison.md`.
- **Inputs:** none from the ruler. Items are written independently, in the ten benchmarks' formats.
- **Work:**
  1. Write the reserve V in the ten formats from separate sources.
  2. Run a pilot on V_pilot to measure discordance d between two fixed files, then size V at N = 10.5 d/δ² for the resolution δ wanted (90% power, two-sided 5%, D3 item 4; 7.85 d/δ² at 80%). This formula is for one paired binary difference; ties, several close candidates and the weighted ten-format selection are simulated for regret and coverage under the frozen branch and query policy. Allocate items across the ten formats by variance and cluster, not by raw count. The pair (graph node PILOT_PAIR) is the frozen effective parent and one legal, content-hashed fixed comparator: the parent's RTN file by default; a verified released file may be a specified additional comparison. Neither a counted score nor F0rel is needed. The pair's protocol and the admitted D development manifest are fixed by F1p. The parent and RTN pair calibrates gross failure and gives an initial discordance estimate, not an upper bound for close candidates: two candidates of equal accuracy can disagree on far more items than the parent and RTN do. Power is therefore planned with the paired weighted ten-format and cluster estimator against a conservative upper bound on the relevant candidate-pair discordance, measured from independent pilots of representative close candidates or bounded by 1 for binary disagreement, with its uncertainty reported and power checked under alternative score correlations. Every eligible verified comparator hash, RTN, PrismML's verified import or the packed covariance floor (A4.1cov), is a registered producer of PILOT_PAIR; none needs a T2 or R score, and A4.1 is never the default gate.
  3. Build the screen:
     - KL from logits against the original parent, as mean, median and 99th percentile;
     - top-token agreement;
     - the expected agreement under optimal coupling (one minus total variation);
     - the parent's distribution stored as its top 128 tokens plus one tail bucket. This gives a lower bound on full KL, so its error against full KL is measured before it is relied on;
     - the loop and cut-off check from the released QDA selector.
  4. Write the selection rule: the screen removes candidates that fail validity or a gross-damage limit set on V_pilot. Paired correctness on V_select chooses among the rest. Pairs V cannot separate are ties, kept or broken by a fixed rule (simpler recipe, then ID).
  5. Write the selector-regret test: the points given up by picking the screen's best against the best on outcome, measured on a third panel, V_audit, never used to tune the selector. The query limit counts every stage, recovery branch and optimizer choice.
- **Outputs:** V with its manifest and hash; `scripts/select/`; the rule in the preregistration.
- **Passes when:** V_pilot is admitted and the pilot has run on the pair (A1.4). The pilot then approves a sampling design without candidate outcomes (A1.4design). Separate generators, memberships, manifests and authorities in the steward's private context draw, screen and allocate the selection panel and the audit panel (V_ALLOC.1), which admit them separately (ADMIT_VSELECT.1 to development, ADMIT_VAUDIT.1 to the reserve auditor only); V_READY binds the admitted selection panel and its immutable query schedule. Development never receives the audit panel's content, IDs, a membership digest usable for probing, its sampling seed or its result; only the registered one-use regret report leaves the reserve auditor. F1s consumes V_READY and the approved selection and branch rules before any recipe choice. No candidate quality is used to choose which reserve items to keep. On the pilot pair the screen reports its validity and the initial paired discordance. Candidate-selection regret is estimated only on the preregistered comparable candidate set with independent V_audit outcomes, close-pair regret and its uncertainty included; selection validity is never inferred from the separation of the parent and RTN. Insufficient resolution yields a declared tie or a new version with the unused evidence, never a forced ranking.
- **What the result changes:** every later choice between candidates uses it.
- **Depends on:** independent of A1.3 and of the released-file imports; RTN and any other parent-derived comparator need their actual codec, layout and effective-parent evidence; lock F1's pilot part, an approved pilot run authorization for the pilot, and X1's floor (B3) before the KL screen of item 3 is used (`shared-rules.md`, section 5, X1). The pilot needs two fixed files scored on V_pilot and D, never on the ruler: files that exist without T2 (for example the released 1-bit file and the parent), or the packed covariance floor by hash, never a T2 score or a released comparator lock. V_pilot and the candidate reserve sources are written first (graph node A1.4write); V_pilot is admitted before use (ADMIT_VPILOT), and the selection and audit panels separately after the steward draws them (ADMIT_VSELECT.1, ADMIT_VAUDIT.1; `shared-rules.md`, section 3, rule 5). The pair needs no released file: with PrismML's import failed, the pilot runs on the parent and RTN.

#### A1.5 Training text and teacher targets

- **Goal:** clean text, and teacher targets stored the way training needs them.
- **Rests on:**
  - S1 and its specification;
  - `../ruler-spec.md`, section 9;
  - rule 11 (four kinds of text) and rule 12 (the teacher cache);
  - rows C64 and C158;
  - ideas I3, I9 and I18;
  - the rulings (text rendered in the ruler's mode).
- **Inputs:** the admitted prompt sources of `inventory.md`, section 6 (none is admitted yet; all are quarantined candidates); independently authored generators (item 8); the parent.
- **Work:**
  1. Run S1, the cleanliness screen of tool-calling sources against the pinned BFCL v3 files, and the same screen for every source against all ten benchmarks, teacher answers and student continuations included (`shared-rules.md`, section 3, rule 5).
  2. Build prompt quotas across mathematics, code, science, instructions, tool calls and knowledge, fixed before training.
  3. Have the parent answer them with thinking off, in each answer format the suite uses.
  4. Log the source of every prompt by benchmark family.
  5. Build the four text kinds for rule 11: generic, balanced task families, teacher-generated, and student-generated (made later, per candidate).
  6. Store targets as 32 to 50 token ids drawn with replacement from the teacher's distribution per position, so the sampled loss is an unbiased estimate of cross-entropy at fixed prefixes (KL up to the teacher's entropy, which does not depend on the student), with token ids, counts, prefix hash and sampling seed, and full distributions for a verification set.
  7. Keep the rollout dataset S205 quarantined unless it passes the overlap screen.
  8. **Our own generators, built in parallel** with external admission, so the training text never depends on an external set clearing the screen: programmatic mathematics, small executable code tasks, tool schemas and state machines, logic and instruction-constraint generators, each from independently authored grammars and seeds never taken from R; knowledge questions from source-attributed, independently chosen facts, never benchmark derivatives; science as dimensionally consistent synthetic problems with exact answers where possible, plus independently verified conceptual questions. Teacher-right and teacher-wrong strata are kept. Each template family and all its variants are recorded together, so no seed or near copy crosses T, V, D or H. New H items come from a separate authoring context. Generator outputs pass the same screen and manifest gates. The best text mix is a development experiment, not a declaration in advance.
  9. **What external sources give.** Only screened, provenance-traced problem statements are admitted. No external generated solution, chain of thought or selection prompt is imported; the parent writes the answers. Generic web text is used as generic text, never presumed to be questions.
- **Outputs:** T with manifests; `results/A1/s1/`; the teacher cache and its verification set.
- **Passes when:**
  - The restatement screen passes operationally: a calibrated detector under the frozen exclusion lock, not proof that no overlap exists.
  - Every prompt's source is logged.
  - On the verification set, the sampled targets' loss and gradient match the full targets' within a tolerance fixed in advance. A fixed finite cache can be overfit, so fixed samples, fresh resamples and full targets are compared. Cache keys include the teacher, tokenizer, prefix, positions and sampling law. Generated continuations are screened before reuse. Whether training on them tracks full-target training is tested in the first approved training pilot, since that is training.
- **What the result changes:** the text every training run uses.
- **Depends on:** A1.1, both for teacher generation and for A1.5's own loss and gradient verification against the effective teacher's targets (item 3; decision D8); an admitted prompt manifest (graph node ADMIT_PROMPTS) and a data-generation run authorization for teacher generation (A1.5gen); each generated batch screened and admitted (A1.5desc, ADMIT_TGEN); and lock F1's pilot part with the pilot run authorization for the loss and gradient verification, which is data-dependent and runs under that frozen pilot protocol (`shared-rules.md`, section 3, rule 5). Every target consumed later carries its own target certificate (`shared-rules.md`, section 3, rule 5); for on-policy work admission is rechecked per consumed batch. A rejected source blocks only itself; the generators and other admitted sources go on.

#### A1.6 Preregistration and records

- **Goal:** every choice that could flatter a result fixed before any result exists.
- **Rests on:** rows C14, C149, C150 and C142; section 6B of the plan; the rulings.
- **Work:** write `PREREGISTRATION.md`. It holds:
  1. the primary metric (the ten-benchmark mean);
  2. the T4 margin of 1.4 and its derivation;
  3. the precision rule: the paired standard error target derived from the allocated alpha and 90% power (0.432 raw points for T4 at a two-sided 95% interval; recomputed for the actual allocation), with the run, seed, document and item units, paired extraction, error spending and repeated attempts frozen. If R lacks precision, separate H or expanded independent evidence panels and their estimands are declared in advance; the fixed ten-task R is never enlarged, and any augmented ruler is a new, fully rescored version (`shared-rules.md`, section 3, rule 8);
  4. the selection rule of A1.4;
  5. the stage cut rules of A4.4;
  6. the run counts and how they are fixed from measured spread;
  7. the scoreboard rule (every attempt kept in a ledger that is never rewritten; a confirmed claim only from a rule fixed in advance and a fresh run);
  8. the reliability record (how often the frozen recipe gives a valid packed file, with every failed run and its kind);
  9. the text of the transfer rule (C142), written before any LFM student quality result and without access to Track B's sealed LFM parent audit (decision D14);
  10. three locks, written at three times, each with its hash. No lock waits for a later one, and a change makes a new version without editing an earlier manifest.
      - **Part a, F0, the core lock.** Before any Qwen ruler generation, freeze the effective parent, the canonical strict codec, the full ten-task scorer and data identities, access rules, the parent baseline schedule, margins, error and retry rules and the parent-derived anchor generator. Each released-lineage anchor generator and eligibility rule is registered before relevant outcomes; its later resolved artifact hash is not a prerequisite to locking the unrelated parent core. Early LFM parent auditing stays governed by D14 and its own family audit lock. Parent-derived construction needs F0 and the applicable calibration and admission evidence, not a released file. Each released comparator has its own lock, F0rel-{asset} (graph nodes F0rel.prism and F0rel.boole), needing its pinned, verified import and decoding and, for PrismML, S2's configuration check and runtime preflight on text that is not the ruler (A1.3, core scoring).
      - **Part b, F1,** in two pieces: F1_pilot (graph node F1p) before any data-dependent pilot (the pilot protocol); F1_select (graph node F1s) after the pilots and before the first V_select query (candidate design, stage rules, V query limit, run counts, the selection procedure and the fresh confirmation rules). No run chooses its own validation set after seeing outcomes.
      - **Part c, F2,** on the first qualifying Qwen recipe (decision D14), before any LFM student quality result: the whole recipe and the transfer rule. Track B's sealed parent audit under AUDIT_AUTH_LFM is the only earlier LFM parent generation, and nothing from it reaches Track A. The map procedure is frozen separately (map step B13), and a plain recipe never waits for it.
- **Outputs:** `PREREGISTRATION.md`, the attempt ledger and the reliability record.
- **Passes when:** both reviewers have checked it against the rulings and decisions D3 and D4 are recorded in it.
- **Depends on:** per lock, not one global pass. F0 fixes the core protocol and all anchor generators; each F0rel binds that comparator's own evidence; F1p precedes each data-dependent pilot; F1s fixes the admitted selection panels and branch rules; L_rec precedes recovery training; F2 binds the first qualifying Qwen recipe and both target specifications. The instance's locks are joined by exact hashes. The document as a whole needs D3, D4, D6 and D7.

#### A1.7 Training memory and throughput

- **Goal:** the cost of one training step of Qwen3-1.7B with latent weights, measured, so that runs are specified on facts.
- **Rests on:** row C10; `../trials.md`, section 4.
- **Work:**
  1. Measure peak memory and tokens per second for full latent-weight training of the 1.7B model on the training machine, with latents in FP32 or compensated writes (exported BF16 latents reverted 96% of a ternary fine-tune's code changes, S198).
  2. Measure the same with one block's gradients in memory at a time (H10).
- **Outputs:** `results/A1/c10.json`.
- **Passes when:** both figures are measured on the machine named in D1. No conclusion about quality is drawn from these runs.
- **Depends on:** D1, lock F1's pilot part, the pilot run authorization (a measured step is training), and for the real Qwen measurement the effective parent (A1.1), the actual backend and synthetic or explicitly admitted text that is not R, never an arbitrary staged file. It needs no T0.

### Phase A2. Diagnostics on released files: forward passes and weights only

The four scripts below run in any order; none trains. S4 runs together with Track B's first measurement (`map-track.md`, step B4), so the damage map and the map's damage audit read the same items in one pass.

#### A2.1 S2, fingerprint of the released file

- **Goal:** measure how PrismML's released file differs from the parent: sign changes, scale growth, the structure that separates the possible readings, and the file's settings.
- **Rests on:** `../specs/s2-fingerprint.md`; rows C76, C90 and C92; ideas I8 and I21.
- **Work:** run `../specs/s2-fingerprint.md` as written: its step zero, the coordinate check per release and package, first (graph nodes A2.1cfg.prism and A2.1cfg.boole), then the measures of its section 4.
- **Outputs:** `results/S2/`.
- **Passes when:** the synthetic oracle, grouping and scale decoding, identity and coordinate checks, and deterministic replay pass. PrismML's published fingerprint (28.38% sign change, median ratio A of 2.257) is a historical reproduction target for the identical pair, matrix selection and definitions only (S2, sections 6 and 8); a discrepancy opens a reproduction ticket naming the exact packaging, revision and weighting, never a forced match. Groups with zero scale are counted separately and do not imply a wrong format; their free sign bits are arbitrary. A suspected coordinate mismatch blocks the affected comparisons until resolved. Sign agreement near one half is a clue, not proof of rotation; agreement above one half is not proof of an identical basis.
- **What the result changes:**
  - Scale distribution and sign movement are descriptive. Concentration in residual-writing matrices, or growth everywhere, motivates controlled legal repairs; it is not causal evidence about the recipe.
  - A configuration difference found here (context length, position scaling, 151,669 against 151,936 vocabulary rows) is fixed in that release's scoring before it is scored. The release's coordinate and configuration check precedes its own F0rel lock, not core F0; the remaining fingerprints run independently.
  - Patterns are descriptive. They do not identify how the released file was trained.
- **Depends on:** S2's configuration check needs B1 and PrismML's verified import (A1.2import.prism); the forensics need that check. Graph nodes A2.1cfg.prism and A2.1.

#### A2.2 S3, grouping ceiling

- **Goal:** measure how much an exact reordering of columns before grouping could lower the strict format's error on the parent: the ceiling of idea I1.
- **Rests on:** `../specs/s3-grouping-ceiling.md`; rows C50 and C67; idea I1.
- **Work:** run `../specs/s3-grouping-ceiling.md` as written, every arm of its section 3C, the tied matrix as its section 3D says.
- **Outputs:** `results/S3/`.
- **Passes when:** S3's synthetic fixtures pass; identical tables reproduce under fixed seeds; legal shared transformations are verified algebraically (the tied matrix and norm vectors preserve both roles); FP16-rounded and real-scale results are reported separately. Independent sorted orders and free factors that cannot be folded are labelled oracle or heuristic diagnostics, not realizable strict variants. S3's bounded swaps give a heuristic reachable value, not a certified ceiling. The normalized error is the summed group error divided by the relevant original squared norm; a real-scale group's error is 128 times the population variance of its magnitudes.
- **What the result changes:** a small weight-error gain lowers I1's priority for that tested ordering and objective only; it does not close I1 for every method. A larger effect registers a parity-tested end-to-end legal arm. Weight error is not capability.
- **Depends on:** the generic codec (A1.2build); B1's pinned parent manifest. The script is written at once.

#### A2.3 S4, paired damage map, merged with the map's first damage measurement

- **Goal:** find, item by item, where the released file loses what the parent knows, and give the map its first damage view (X3a).
- **Rests on:** `../specs/s4-damage-map.md` with every addition in `../trials.md` (by matrix class, the opening-line probe, the answer-format probe, the recall, copying and composition probe, the margin-survival table); ideas I12, I15, I16 and I19.
- **Work:** run `../specs/s4-damage-map.md` with every addition listed under "Rests on". GPQA's items outside Diamond are used once the owner has accepted GPQA's terms on Hugging Face (`inventory.md`, section 5); without that, the trial runs on the MMLU items alone, as S4's section 8 says.
- **Outputs:** `results/S4/`, and the first view of the map's damage audit on the same items (X3a). S4 already uses no ruler item (`../specs/s4-damage-map.md`).
- **Passes when:** pinned coordinate, template, scorer and deterministic replay fixtures pass. The 99% top-token agreement with PrismML's runtime is a preflight screen, reported with paired logit, probability and cache discrepancies against tolerances fixed in advance; an unresolved backend difference stays named, never passed as equivalence. Accuracy far from outside figures is explained as a comparability limit or a genuine defect, never tuned toward. S4 is complete with its registered diagnostic items and outputs. X3a is completed separately by the compatible parent dictionary view on the same authorized D subset, with the exact X2 file hash.
- **What the result changes:** each reading below is a hypothesis to test against matched interventions before a cause is attributed.
  - Mostly narrow misses: scale training is expected to return knowledge.
  - Parting in the first layers: knowledge waits for sign training.
  - Layers that agree in direction: hidden-state matching enters as an arm. Layers that do not: it stays at lower priority. No arm is removed on a cosine or a swap alone.
  - Answers that change with arithmetic width: the runtime setting is fixed in the ruler.
  - Call damage placed mid-network: scale training gains an arm on those blocks.
- **Per release.** For each released file, its own import, coordinate and runtime preflight on admitted non-R fixtures (graph nodes A2.3pre and A2.3pre.boole), then the first damage view against its pinned effective parent and the fixed RTN control on the same immutable D diagnostic subset (B4d and B4d.boole). Neither release needs a counted ruler build or the other release. S4 has a per-file valid-evidence predicate joining that file's first damage view with its paired diagnostic records (S4.prism and S4.boole); missing comparator evidence leaves only that branch open.
- **Depends on:** per file: its coordinate check and runtime preflight, the floor (B3) and a diagnosis run authorization (graph nodes A2.3 and A2.3.boole). The preflight runs under the reference parity authorization; S4 proper waits for neither the full map nor X3b.

#### A2.4 S5 and the block swap

- **Goal:** measure where Boole-1.7B and the other open files moved from the parent, whether Boole's two scale sets can be tied into the strict format, and which blocks carry the damage.
- **Rests on:** S5 in `../trials.md`; rows C59 and C116; ideas I12, I17, I20 and I21.
- **Work:**
  1. Run the S5 measurements in the order of `inventory.md`, section 3A: the required core first (PrismML and Boole against Qwen3-1.7B), then the independent ternary reproduction once its transform and source identity are verified, then the optional contrast pairs. Each pair runs through its own approved identity and decoding adapter, which records parent and child revisions, tensor matching, transformations, group width, zero and asymmetric states, storage and scale definition, and refuses an unsupported geometry. The common measurement definitions apply unchanged only on a common valid domain; a statistic that is not comparable is reported as such. PrismML's historical numerical targets are never imposed on another pair. These observations diagnose candidate mechanisms and never enter the parent-only lineage as weights or deltas.
  2. Re-tie Boole's two scale sets by the rule fixed in advance: the single scale is (h_in u + h_out v)/(h_in + h_out), at a cost of h_in h_out/(h_in + h_out)(u - v)². The rule holds for scalar quadratic sensitivity with shared signs and positive weights; a general coupled sensitivity does not reduce to this average, and the nearest FP16 neighbours minimize only the separable local quadratic with other coordinates fixed. A zero total weight, opposite signs, or coupling across groups is solved jointly, with legal FP16 candidates and a non-negative scale checked, and the full model loss of both roles measured. The projection loss limit on V_pilot is frozen before the projection is evaluated.
  3. Run the block swap of C59: a parent block placed in the binary network, and the reverse, on identical contexts with matched random restoration controls and paired effects with uncertainty. Surrounding weights co-adapt, so a swap diagnoses; it never attributes damage to one destroyed block. Oracle swaps are never strict candidates.
- **Outputs:** `results/S5/`, `results/C59/`.
- **Passes when:** the required core pairs pass their identity and decoder fixtures and the applicable common measurements; optional pairs have their own terminal records. The re-tie reproduces a reference constrained objective on synthetic scalar and coupled cases, including zero total sensitivity and non-shared signs, before it touches Boole. A strict-audited Boole projection exists with its own full forward validation, or the reason none is admissible is recorded. Bidirectional block swaps run on every registered block with their controls. The step finishes even with an adverse scientific result; only a valid projected file that meets the frozen V_pilot admission limit opens its recovery lineage (graph node A2.4adm).
- **What the result changes:** where Boole's movement and scales differ from PrismML's is where its lead may lie (a hypothesis, not an attribution), and whether Boole projected into the format is an admissible recovery start, judged by a loss limit on V_pilot written before this step runs.
- **Depends on:** S5's required core is a join of the verified PrismML and Boole fingerprints in common coordinates (graph node A2.4core); each fingerprint finishes independently (A2.1, A2.4fp.boole), and optional tiers (A2.4fp.opt) never block the core. The Boole projection (A2.4) needs A1.1, Boole's own verified import, lock F1's pilot part, the reserve pilot (A1.4) and a diagnosis run authorization; its admission (A2.4adm) is a separate predicate with its own loss and format evidence, independent of the optional tiers and of PrismML's import. The block swaps (A2.4swap) need PrismML's import, the floor and a diagnosis run authorization. The required core never waits for an optional pair. If PrismML's file is unavailable, its part of the comparison stays open with the missing coverage reported, never implied complete.

### Phase A3. Recovery board: training from a released file

Steps A3.1 to A3.4 start at readiness, in parallel with the formula board: once both reviewers have approved the recovery campaign and the owner has launched it (D2), the codec passes T1b and its layout, the lineage's own admitted start exists (PrismML's verified import for that lineage, Boole's admitted projection for Boole's; PrismML's T1a gates only the PrismML lineage and T1 itself), and the training text exists (A1.5). Fixed training subjobs (A3.1, A3.3early and A3.4 from the original start; A3.2, A3.3late and A3.4b from a selected checkpoint) emit only packed candidate artifacts and their training records; none selects. Candidates and checkpoints are typed by recovery lineage, original imported or projected initializer, stage, checkpoint policy, frozen reserve selection version and actual artifact (graph nodes REC_CAND.prism and REC_CAND.boole; STAGE1.prism, STAGE2.prism and STAGE1.boole). Every intermediate checkpoint choice on V runs as a separate scoped selection subjob after F1s (A3.ckptsel.prism, A3.ckptsel.prism2, A3.ckptsel.boole), which issues a checkpoint certificate with the exact initializer, valid artifact and query-budget record: A3.2 (PrismML stage 2) accepts only the selected eligible A3.1 record (REC_CKPT1.prism); A3.3early is its own initializer; A3.3late accepts only the selected valid A3.2 record (REC_CKPT2.prism); Boole's A3.4b accepts only its own selected A3.4 stage-1 record (REC_CKPT1.boole). A checkpoint of another lineage, stage or origin is rejected at the join even with identical geometry and parent. Alternative on-policy or extended stages need their own registered recipes and predecessor policies. Final selection (A3.sel.{lineage}, REC_SEL.{lineage}) is per lineage, separate from intermediate selection, and binds the exact recipe and its independent cohort. The fixed stages consume the shared static training data through its component ports (TDATA.static.raw, TDATA.static.teacher) as their registered objectives need; each lineage's confirmation consumes its own context's component ports (TDATA.recconf.{lineage}.raw, .teacher, .onpol) from its own verified initializer (INIT.recconf.{lineage}), where an on-policy recipe regenerates its batches from the confirmation cohort's own students, never from the development stages' rollouts. Training or scoring a checkpoint never makes it an anchor or a predecessor. A D-only repair ticket from S4, if used, enters as a typed hypothesis with matched controls, never as a ruler instruction. The gain-only strict control states whether binary gain signs may change or only scales; a named FP16-gain track is a diagnostic or recovery result, never an eligible strict R rung. A per-lineage recovery selector runs after F1s on V_select (A3.sel.{lineage}) and names the chosen frozen recipe and checkpoint policy in REC_SEL.{lineage}. A registered independent confirmation cohort is then trained fresh from the original admitted release or projection (A3.confirm.{lineage}), scored by the isolated evaluator (A3.score.{lineage}), and compared with that lineage's fixed scored anchor (ANCHOR_R.prism: PrismML's imported release, scored in A1.3rel.prism; ANCHOR_R.boole: Boole's admitted projection, scored in A3.anchor.boole; the original unprojected Boole score never anchors the projected lineage) and its predecessor (PRED_R.{lineage}). Candidate rankings and counted evidence are distinct. A combined selector and confirmation campaign is permissible only with the same explicit locks and fresh runs. A3.score.{lineage} never runs on an empty lineage or an arbitrary packed hash. Each R rung refers to that campaign's preregistered independent run set and anchor, not an individual best seed. Training uses T only and does not wait for the ruler; D's development split and V serve only authorized screening and selection, and a counted rung score needs the core ruler integrity (RULER_INTEGRITY_CORE), the lineage's own anchor and predecessor score evidence, and the evaluator. The campaign runs under its own pre-data lock, which freezes its inputs, splits and outcomes (graph node L_rec). Choosing a checkpoint on V (the A3.ckptsel.{lineage} and A3.sel.{lineage} instances) waits for the reserve and lock F1's selection part. S4's result (A2.3) adds a later arm; it does not gate the start. No released weights, targets, scale patterns or learned repair deltas pass to the parent-only board. Boole is recorded in four states: its maker's figure, our ruler as released, projected into the format, and recovered. Each specification is written in full before its run and reviewed by both reviewers. Row C111 is settled on paper inside these specifications: the learning-rate schedule, the form of the budget on sign changes, the handling of the tied matrix's two roles, whether the scale is its own parameter, and the backward rule.

#### A3.1 Scales and gains, three drafts and a control

- **Goal:** measure how much training only the scales and gains of PrismML's released file recovers, and which of the three drafts recovers it.
- **Rests on:** trial M2 as split by round 1 of the rulings (scales alone with gains frozen; gains alone; both); row C141; the label-only control added on 27 November 2026; ideas I4, I9 and I17; rank 2 of `../ranked-work.md` (55%).
- **Work:**
  1. Train scales alone with gains frozen, gains alone, and both, from PrismML's released file, against the teacher's targets on the text of A1.5, on a ladder of token budgets.
  2. Run the label-only control in the exact format.
  3. Add an arm on the tied matrix's scales, its roles handled separately, if S4's exchange returns lost items.
  4. Add an arm on mid-network scales if S4 places the call damage there.
- **Acceptance checks:** the exact trainable mask frozen, separating unchanged dense signs, trainable binary gain signs, and any named 16-bit gain track; dense signs unchanged by checksum; decoded packed values, tied aliases and masks audited; scales rounded to FP16 and stored before scoring; the packed file passes the codec (an arm with 16-bit gains is the named track, never the strict board); the packed file's signs counted against the trained signs before any scoring. The tied matrix keeps one scale set, its two roles' gradients summed into it.
- **Passes when:** each arm and the label-only control finish their registered checkpoints, or a valid preregistered stop, with a full attempt record; an invalid technical attempt is not completion. Training completion needs no ruler score. A start with FP16 norms projects them before any counted evaluation. A selected recipe is confirmed by a fresh cohort (A3.confirm.{lineage}) and counted only by the isolated evaluator (A3.score.{lineage}) and its rung predicate (R-rungs.{lineage}), never from the training run that produced the candidate.
- **What the result changes:** a result is labelled by its actual retention and the rung test of section 2B, not called R75 by default. Extending an arm or moving to A3.2 follows the frozen development rule on T, D and V, never a slope read on the ruler. A failed arm stays in the ledger and blocks no independent recovery branch.
- **Depends on:** the recovery pre-data lock (T1b, A1.5, the recovery run authorization) and T1a for PrismML's file (A1.2import.prism). Counted rung scores: the core ruler integrity (RULER_INTEGRITY_CORE), the lineage's own anchor and predecessor score evidence, the evaluator (D13), an evaluation authorization and D6.

#### A3.2 Signs and scales

- **Goal:** measure what training signs and scales together adds on the recovery board, with movement recorded throughout.
- **Rests on:** trial M3, with every setting its row lists and the sources in `../research/batch-2-comparison.md`; ideas I13, I15, I22, I23 and I32; rank 1 of `../ranked-work.md` (78%).
- **Work:** train signs and scales from the content hash chosen under the recovery V_select lock, its query allowance and lineage. The specification fixes:
  - the estimator, compared at equal document exposure and, as a second question, at an equal rate of sign changes, with the compute ledgers; the two are separate estimands, not one matching constraint;
  - scales as a computed value times a learned factor starting at 1, or as their own parameter (I32);
  - the latent magnitudes and their rule at an exact zero;
  - the budget on sign changes with scales re-fitted (I13);
  - the tied matrix's two roles (I12);
  - the schedule.

  Arms: hidden-state matching (I15), a final-hidden-state term, the start from parent and child together (I22), and a next-token term (I23). Record movement at every checkpoint (share of signs changed, scale ratio, change by size of parent weight). Scores at checkpoints come from the packed file, with a fixed closed-book knowledge probe on a pinned development-only split, never R. The equal-exposure comparison and the matched sign-change-rate comparison are separately registered estimands, each with its own controlled settings and compute ledger. The selected starting checkpoint is a named valid A3.1 artifact chosen under the authorized recovery reserve and F1_select query allowance.
- **Passes when:** every registered arm reaches its scheduled checkpoint or a preregistered scientific stop under its frozen settings, with movement, separate compute ledgers, the matched sign-change estimand and packed codec validity recorded. Invalid runs follow the frozen technical retry rule. Adverse outcomes are reported, and no new arm is selected on R.
- **What the result changes:** a rung is won only by the rung test of section 2B (decision D6).
- **Depends on:** the selected A3.1 checkpoint certificate (REC_CKPT1.prism), which itself needs A3.1's valid terminal record with the required artifact, the A1.4 reserve and the applicable F1_select; and the scoped recovery run authorization.

#### A3.3 On-policy stage

- **Goal:** measure whether training on the student's own answers adds to training on fixed text.
- **Rests on:** idea I14 (52% that it adds at least a third of a step, the batch 4 judgment); H19; S29 and S30.
- **Work:** the student generates its own answers and the teacher scores its tokens, on screened training prompts only, beside a fixed-corpus control matched on prompts and processed tokens. It runs both as an early stage and as a late stage. The objective (forward KL, sampled cross-entropy, reverse KL) is named in the specification. No checkpoint is chosen on a ruler benchmark.
- **Passes when:** the early instance starts from its registered recovery initializer and the late instance from the named, valid recovery checkpoint selected by the authorized development procedure. Each matches prompts, processed tokens, seeds and exposure; declares teacher scoring prefixes, objective and support (no silent approximation of reverse KL) and the extra rollout compute; screens every generated continuation before reuse. Every on-policy step registers a versioned batch sequence: admitted prompts, generation from the frozen current student, target scoring by the pinned teacher, the steward's descendant screen and admission of all consumed material (graph nodes INIT, CKPT, ONGEN, ONDESC and TDATA, early and late), then the authorized loss and backward pass. Each stage is a pure on-policy training context with its own verified initializer (INIT.early from the registered recovery initializer, INIT.late from the selected stage-2 checkpoint), checkpoint versions (CKPT.early, CKPT.late), generation (ONGEN.early, ONGEN.late), descendant screen (ONDESC.early, ONDESC.late) and on-policy port (TDATA.early.onpol, TDATA.late.onpol): version 0 generates the first batch, and each later batch comes from that stage's own current version. The order of screening and teacher scoring is fixed so that no derived protected material enters a shared cache. A rejected batch never reaches a backward pass; a permitted resample gets a new ID under the frozen rule. The initial T admission never admits a generated continuation. Paired development intervals and every terminal attempt are recorded.
- **What the result changes:** a positive authorized development comparison makes a new parent-only on-policy arm a priority in A4.4, built from its own fresh weights, parent targets and approved T. Method knowledge crosses boards; no recovery-derived learned quantity or ruler decision does.
- **Depends on:** early instance: the recovery pre-data lock, PrismML's verified import and its admitted on-policy batches (graph node A3.3early). Late instance: the selected A3.2 checkpoint certificate (REC_CKPT2.prism), its admitted on-policy batches and lock F1's selection part (A3.3late).

#### A3.4 Boole projected into the format, as a second start

- **Goal:** test Boole's file, projected into the strict format, as a second start for recovery.
- **Rests on:** rulings round 1 (models outside the format are allowed as initializers, never as in-format results until projected and audited); A2.4.
- **Work:** if the projected file is valid and passes the registered admission limit (A2.4adm), run A3.1 and A3.2 from its immutable hash under its own recovery campaign and anchor (D15). If not, A2.4adm records NOT_ADMITTED with the measured reason and a legal projection repair or revival ticket; that completes the admission decision, not training or a rung. Non-admission does not show that recovery from it would fail.
- **Passes when:** the A3.1 and A3.2 arms from the projected file reach their valid terminal records with the same checks as A3.1 and A3.2.
- **Depends on:** stage 1 (A3.4): A2.4adm passed (the projected hash admitted), the recovery pre-data lock and the admitted training text and teacher; it needs no reserve. Stage 2 (A3.4b) additionally needs its selected stage-1 checkpoint certificate (REC_CKPT1.boole), which needs the reserve and lock F1's selection part. A missing or invalid projected file blocks only this branch; no other recovery waits for it.

### Phase A4. Formula board: conversion from the parent

#### A4.1 The strict rounded file and T2

- **Goal:** write and score the parent at strict 1 bit with no training (T2), then find where those files lose most.
- **Rests on:** rulings round 2 (for each parent, a strict rounded file with no training is made and scored); trophy T2; S33.
- **Work:**
  1. Write the two canonical unfolded strict files from the parent with no training: sign with the group mean as scale, and sign with scales solved jointly against input covariance, minimizing (w - Bs)ᵀH(w - Bs) over s ≥ 0 with H from the authorized calibration split of T, then checking legal FP16 values. The specification defines H per matrix and role, the coupled tied scales, a positive-semidefinite check, zero handling, signed and logical groups and the FP16 refit. The group mean is optimal only for an identity metric: with H = diag(1, 9) and magnitudes (1, 3) under shared signs, the weighted optimum is 2.8 against a mean of 2, at weighted error 3.6 against 10. Coordinatewise FP16 neighbours do not globally solve coupled discrete scales, so the KKT or constraint residual, or the objective gap, is reported where computable, and approximate rounded optimization is never called a certified optimum. Folded variants are separate named arms with exact pre-quantization parity, never the canonical floors (D15).
  2. Submit both canonical files for sealed scoring, each in its own record (graph nodes RTN and T2score.rtn for the rounding floor, A4.1cov and T2score.cov for the covariance floor); unscored floor files already feed A4.2 and the forward ladder. The covariance floor's score is the formula board's anchor (ANCHOR_F).
  3. Measure, on D's development split, KL from logits against the floor from X1.
  4. **Bottleneck ladder** on these legal files, in two parts: a forward-only ladder as soon as the floor files exist, and a retraining ladder once the common optimizer and its run authorization exist (graph nodes A4.1Lf and A4.1Lr) (`../research/independent-plans-second-reviewer/`, `02_CONVERSION.md`, A05). Relax one constraint at a time: gains, the tied matrix, layer groups restored to the parent, attention and MLP separately, teacher-state against converted-state inputs. Run each in both directions, beside size-matched random restorations, and as a retraining with the constraint relaxed as well as an instant swap. Rank candidate repairs by what a legal repair can recover, never by what a full-precision oracle recovers. The ladder runs on D, T and V_pilot only, and no oracle file is ever scored as strict.
  Calibration covariance damping, singular cases, the solver's tolerance and zero-scale handling are written in the specification.
  5. From the ladder, write a ranked ledger of named obstacles with effect intervals and controls, and a runnable repair ticket for each legal repair proposed. Items the teacher gets right and wrong are scored separately. A ticket reopens as new legal candidates arrive.
- **Outputs:** `results/T2/`; `results/bottleneck/` (the probe grid, the obstacle ledger, the repair tickets).
- **Passes when** (floors): both canonical files are valid strict files under the codec (T1b), calibrated solely on the authorized T split with fixed covariance, damping, solver, tied-role and FP16-refit rules. T2 is a separate predicate needing complete sealed scores of both.
- **Passes when** (ladder): the forward ladder has complete oracle-probe and control records; the retraining ladder has its registered legal repair tests and their negative results. No oracle's score is a strict result. Repairs are ranked by observed legal recovery with intervals, never by oracle restoration alone. The ladder need not find a winner to finish.
- **What the result changes:** it is the starting line of every conversion and a test of the harness.
- **Depends on:** lock F0, T1b, X1, the admitted calibration split of T (graph node CALIB_T: a calibration certificate naming the split, the effective parent and graph, not A1.5's whole training-data readiness), and a diagnosis run authorization (floor calibration and the forward ladder). The forward ladder (A4.1Lf) reveals relaxed-format repairs on D and V_pilot, never R; each probe names its file identity and matching control, and a relaxed experiment never counts on the strict board. The retraining ladder (A4.1Lr) is assessed with precommitted independent controls; a control returned to strict form is a packed artifact like any other. No throughput limit removes a scientifically plausible method. It waits for nothing on the recovery board.

#### A4.2 The compensating start on Qwen

- **Goal:** build start P1: the parent, rounded to strict 1 bit and compensated layer by layer for the rounding, with no gradient step.
- **Rests on:**
  - sections 2K, 2L and 2M of the plan;
  - rule 10's fixed order;
  - rows C84 and C85;
  - S72 (propagation strength).
- **Work:** build start P1, one of the starts the race compares (A4.4).
  1. Fit the tied matrix for its output role on the teacher's final states, each row against its original plus the mean row error. Run the sign search until fewer than 1% of signs change in a pass. That stop is a diagnostic, not proof of an optimum: every single flip can lose where a pair wins (A4.4, arm Q).
  2. Convert the body front to back from that binary lookup, each matrix fitted on the student's own inputs.
  3. Refit the final normalization gain against the teacher's logits with the per-position vocabulary mean removed.

  Rows C97 and C98 settle two choices first, on the small decoder (A4.3, items 7 and 8): propagation strength (0, 1/2, 1) and sign-search convergence. The final gain refit obeys the strict codec; a 16-bit gain is the named track.
- **Outputs:** the start file, packed, with `results/A4/start/`.
- **Passes when:** the P1 packed file passes strict codec and lineage audits; every matrix's fitting objective, covariance data, sign trajectory and stopping reason are recorded; the single tied matrix serves both roles and the final gains obey the strict track. Output-first and joint-role fits are compared where the specification calls for it. A1.5's calibration split of T supplies every fitted quantity; D's development split only screens fixed checkpoints, against the exact floor files by hash, never T2's scores. Valid diagnostics are reported even if P1 loses, other starts are kept, and the one-flip stop is never called a global optimum. If P1 cannot produce a usable legal start, that is recorded as failed feasibility: the arm is not silently removed, the registered surviving starts run, and T3 stays open unless a predeclared validity predicate covers that structural inapplicability.
- **What the result changes:** one of the starts of A4.4. On the 135M decoder the same start kept 48% of accuracy with no gradient step, against 10% for rounding, in one seed with the embedding and gains untouched, so it is a proxy, not proof of the best 1.7B start.
- **Depends on:** A4.3 items 7 and 8; the packed floor files of A4.1 by hash, not T2's sealed score; the race run authorization.

#### A4.3 Small-decoder pilots

- **Goal:** settle the open choices that rows C89, C93, C96, C97, C98 and C99 leave, on SmolLM2-135M, before the 1.7B race spends real budget. The questions do not change with size; the cost does.
- **Rests on:** those rows; section 2M of the plan.
- **Work:**
  1. Rotation inside the loop, as the runtime applies it.
  2. A scale-only control from the compensating start.
  3. Three seeds per arm, for the seed spread.
  4. The flip-cost latent magnitude as a third latent arm.
  5. Selection of signs in sequence in small steps, without latents.
  6. The tied matrix with a smaller epsilon and its own learning rate.
  7. Propagation strength.
  8. Sign-search convergence.
  9. The last block fitted to the teacher's logits through the binary output matrix.
- **Outputs:** `results/A4/pilots/`.
- **Passes when:** every registered pilot arm has its valid terminal record, with all planned seeds or explicit technical failures under the frozen retry rule, under the frozen pilot protocol (lock F1, pilot part), and each row it serves gets a written reading: settled, priority set, or still open with the reason. The arm grid, corpus, held-out panels, packing, seeds and outcomes are frozen before it runs.
- **What the result changes:**
  - Each pilot either fixes a setting of A4.4 or adds an arm to it. The specification of A4.4 cites which.
  - A pilot result on 135M never decides a 1.7B claim. It can expose a code defect or set priority. It never removes a route from the 1.7B race.
- **The proxy, labelled.** The exact pilot model and data are pinned. The earlier proxy evidence (`../../PLAN.md`, section 2K and row C81) used SmolLM2-135M-Instruct read from a 4-bit Q4_1 GGUF file, width 576, which is not a multiple of 128; a new base-model run is a different proxy. Any tail geometry (for example a 96-wide last group) and the true storage are labelled. No strict Qwen parity is claimed from it; codec paths use a compatible small model or a synthetic strict layout. Each alternative optimizer passes its own paper and synthetic check before its first pilot update. A valid pilot informs priority only, never elimination.
- **Depends on:** lock F1's pilot part, the admitted pinned pilot model, approved pilot data, the generic codec fixtures (A1.2build; not the PrismML import) and the pilot run authorization.

#### A4.4 The staged race (T3)

- **Goal:** find the best way to convert the parent to strict 1 bit by racing starts, optimizers and objectives under one preregistered design (T3).
- **Rests on:**
  - hypothesis H2 and its candidates;
  - rules 10 and 11;
  - row C144 and idea I34 (the fold);
  - the rulings: a transform newly required at inference is a separate track, and the fold is not the default;
  - rows C17 and C141;
  - ideas I24, I30, I31, I32 and I43.
- **Work:** generate and publish the design table described below, run its stages, cut and extend by the written rules, and record every run and every bottleneck ticket.
- **Starts are a factor of the race, not a fixed input** (`../research/plan-review-second-look.md`, section 3A):
  - P0, the two T2 files;
  - P1, A4.2's compensating start;
  - P2, P1 followed by cyclic joint repair of lookup, body, output and legal gains, the tied matrix updated as one parameter under a combined lookup and output objective, in forward and reverse sweeps, the packed whole model rechecked after each change (I12, C99);
  - P4, an exact function-preserving gauge and fold search on the parent (I1, I34, I37), checked for equal outputs in full precision before use.

  - P5, direct activation-aware fitting of signs and scales together, not scales alone on rounded signs.
  - P6, progressive compensation: blocks converted in turn while the unconverted blocks adapt, with all-binary checkpoints and a final full strict stage (`../research/independent-plans-second-reviewer/02_CONVERSION.md`, I5). P6 makes optimizer updates, so it is a training template with its own admitted objective-specific data, fixed stage schedule, authorized updates and temporary artifact class; it publishes a start candidate only when its final strict file passes the format verifier.
  - Arm Q runs from several initial sign patterns (that plan's I4), and the homotopy of its I3 is the cage and arms G, H and I30. Equivalent mechanisms are deduplicated by their run specifications, not by their names.

  - **Common reference baseline first.** Before starts are compared, a common baseline is registered and piloted on Qwen development data: plain straight-through training on the exact decoded binary forward, forward KL to the original parent, and the starting settings below. Alternative optimizers are piloted in parallel with building the starts, never after the start comparison.

  Starts, optimizers and objectives are crossed from the first comparison, in a balanced sparse design: every start meets at least two different optimization mechanisms, one latent (straight-through) and one discrete or compensating, before any start is cut. A champion of each mechanism is kept until the extension test has enough evidence. A late winner that needs a new start is a new candidate version, not a departure from the race. No start family is cut because another optimizer does better on a different start, and a family that loses one comparison keeps a registered revival path. A candidate with worse KL but a task-family advantage is decided on fresh reserve items.
- **Proposed starting settings** (`../research/independent-plans-second-reviewer/`, `02_CONVERSION.md`, A07 and A08), tuned only on authorized development data and grown when no regime works. No setting is put to the owner:
  - learning rate 1e-6, 3e-6, 1e-5, 3e-5; latent magnitudes 0.1, 1 and 10 times the group's reference; AdamW at 0.9 and 0.999, epsilon 1e-8, clipping at global norm 1; scales updated in log space or by positive projection, with a way out of zero;
  - objective weights: KL 1; cross-entropy on verified answers 0, 0.1, 0.3 or 1; activation and role terms 0, 0.1 or 1 times their pilot gradient-norm ratio;
  - arm Q's pilot: a candidate set of 16 and beam of 8, doubled on failure.
- **Arms:**
  - A, straight-through training with the teacher;
  - C, the OneBit start, adapted to one scale per 128 with no added normalization, or reported outside the strict board;
  - F, block-wise conversion with error feedback, with and without the on-policy stage;
  - G, the shrinking cage, closed by a fixed group norm (I24);
  - H, the vertex penalty as a first stage;
  - straight-through training with the scale as its own parameter (I32);
  - the blended forward weight (I30);
  - letting unconverted matrices absorb each conversion (I31);
  - the strict arm without the fold and the strict arm with it, both run, since the formula freezes one;
  - a verified-answer family: KL alone, verified cross-entropy alone, KL plus verified cross-entropy, and cross-entropy on the teacher's own answers as a control. Gold answers come from an independent oracle (exact mathematics, executable code tests, schema checks), never from ruler prompts or the released binary. Items the teacher gets right and wrong are scored separately; teacher agreement can fall while correctness rises, and only V and fresh confirmation decide;
  - precision continuation: G, H and I30 written with an explicit final stage at the strict endpoint, the intermediate never counted as a binary result;
  - Q, coordinated discrete repair: from P1 or P2, small sets of k interacting signs (k = 1, 2, 4, 8, extended through the locked branching rule), chosen by covariance and measured sensitivity on T. Every configuration is evaluated with all touched scales refitted jointly to legal FP16 values, and accepted only on the end-to-end loss against the original parent on T_inner, a disjoint part of T classed as adaptive development. D's development split screens fixed packed checkpoints only, V_select is read only at scheduled selection gates, and V_audit stays independent. Accepted and rejected flips, the tie rule and each role's conflict are recorded. Controls: single-sign greedy with identical refits, random multi-flip, gradient-chosen sets, plain straight-through. Reason: two sign changes can win together where each loses alone, even after the scale is refitted (`../research/plan-review-second-look-support/checks.txt`).

  The progressive squeeze (B) and migrate-then-snap (E) run if the pilots or the paper checks keep them. Rotation inside the loop (D) needs a transform at inference, so it runs in its own named track beside the strict one, scored separately (H3, C17).
- **Before the first arm runs,** the design is generated as an explicit table of starts, optimizers, objectives, seeds and exposure, with at least two mechanisms per start and one champion kept per mechanism. An arm registered but not run is listed with its reason and its revival trigger. Map-informed arms consume X4 certificates, stay optional for the plain race, and get their own selection and confirmation versions. The full design is published: every arm's ID, start, transform, mask, codec, gradient rule, closing schedule, objective with coefficients, text, optimizer, seeds and stage schedule, with the cut rule's numbers taken from the pilot. An arm without a complete specification is marked unspecified, never silently skipped.
- **Before any optimizer of our own runs,** two checks on paper and on a synthetic fixture:
  1. it moves off the parent once its constraint engages. A teacher-KL objective has zero gradient at the teacher itself, so a method that starts exactly at the parent, as the cage does, is checked at the first point where its constraint binds (`../../PLAN.md`, H20, batch 9);
  2. its end point is exactly representable in the format.
- **Stages.**
  1. Cheap starts are screened at 250 thousand to 1 million tokens.
  2. Arms are compared at cumulative checkpoints of 100 thousand, 1 million, 10 million and 100 million processed tokens, on the fully packed model.
  The cumulative checkpoints are frozen chronologically, and every earlier checkpoint is logged before any later choice. The start-only screen of step 1 compares starts and is distinct from the training-stage cuts of step 2; no arm gets hindsight at 100 thousand tokens from a screen taken at 250 thousand. No restart is chosen by outcome.
  **Execution.** Registered start generators emit legal start candidates by exact verified hash and parent-only lineage (graph node START_CAND): P0 rounding (RTN), P0 covariance (A4.1), P1 (A4.2), and P2 cyclic repair, P4 gauge and fold, P5 direct activation-aware joint fit and alternative initial sign patterns (A4.startgen, static, forward and packing work with no gradient update), and P6 progressive compensation (A4.startP6, a training template), each with its own legal, projected or diagnostic artifact class. A P2 or P5 variant that in fact trains is registered as a training template; a covariance or analytic scale solve is not training. Each arm's first stage is a fixed training instance from one start with its authorized inputs and stopping policy (A4.4arm0); fixed initial pilots never see V_select. Every V-dependent cut, extension, screening decision or next-stage choice is a distinct authorized selector after F1s (A4.4cut) that returns a versioned stage certificate (STAGE_CERT), which a later fixed stage consumes (A4.4armN). The final A4.4 selection joins all required stage outcomes and budgeted selections, never one arm's status. V_audit is an independent read-only selector audit (A4.4audit) on the frozen full set of compared candidates, with no feedback into that selector version. Excluding an optional or technically unsupported start needs a scientific infeasibility record, never a disappointing pilot.
  3. The field is cut at each stage by a rule written before the stage starts. A candidate is not cut for a slow start alone: its curve's slope counts.
  4. No candidate is cut on KL alone. A cut needs a loss on both KL and top-token agreement larger than the spread between seeds, confirmed on V. Hard failures (an invalid file, divergence) stop a run.
  5. The stages are checkpoints, not a ceiling. A promising arm continues past 100 million tokens under an extension rule written before the race. A cut says an arm lost within that budget, never that it cannot work.
- **Factors crossed in the first stages:**
  - the four kinds of text;
  - the hidden-state term, on and off;
  - the latent state, declared and controlled: restored magnitudes by default, constant magnitudes and flip-cost magnitudes as controls.
- **Logged for every run:** unique tokens, processed tokens and trainable parameters, kept apart; the four cost ledgers of `../trials.md`, section 4.
- **The winner** is chosen by the preregistered rule using the screen and V, never the ruler. The incumbent is kept while challengers are developed.
- **When a stage fails,** a bottleneck ticket names the incumbent, the failed check, the development strata affected, whether noise or real damage caused it, the hypotheses (sign inertia, tied-role conflict, scale saturation, weak teacher signal, missing prompts, missing interaction search), the tests that separate them and the repairs to try. The failure stays on record and independent branches go on.
- **Passes when:** every required start is compared under at least two registered mechanisms at matched exposure, and every required control and candidate reaches its scheduled stage or a precommitted valid cut; optional or technically unavailable arms are identified separately, with reason and revival condition. The design includes a nonempty matched race and one champion per required mechanism until its extension criterion is assessed. A cut is not a claim that an arm cannot work. Before dispatch a design inventory is frozen (graph node RACE_DESIGN): starts, optimizer mechanisms, treatments, matched controls, seeds, stage exposures, budgeted queries, expected artifacts and valid cut and disposition rules. The final selection consumes a complete-design join keyed by design version (RACE_COMPLETE) that records every required treatment, outcome or authorized cut, the raw-text arm included; one eligible checkpoint is enough to start a comparison, never to pass T3. A matched map mechanism's advantage needs its own complete treatment and control join, separate from the selection of an eligible candidate. No arm is excluded merely for cost or a discouraging proxy. An arm whose objective's data cannot be admitted is closed only by the design's registered infeasibility rule for that element, as UNAVAILABLE with its reason; the raw-text arm needs no teacher-generated target, teacher-dependent pilot or A1.5, only the objective-neutral baseline specification (A4.4spec) and its admitted raw text (TDATA.race.raw); a raw-text admission failure blocks it even when teacher targets exist. The winner replays from immutable V_select records under the approved query allowance and fixed selection rule. V_audit runs once, in its own reserve-auditor context (A4.4audit), on the locked compared set released to it (SELECTED_SET) and its own admitted panel (ADMIT_VAUDIT.1), never on V_READY; its regret evidence is restricted and never feeds any version's selection. A later use is logged as reserve exposure and needs a new selector and a fresh independent audit panel under its own query manifest, and the old audit is never called independent. T3 may report an unfavourable valid regret result, never a nonexistent audit record. T3 stays open if required comparisons never ran or the selection cannot be replayed. No sealed R evidence selects an arm. Arm Q's T_inner is adaptive development: a separately admitted split within T, never V and never a final validation split.
- **Outputs:** `results/T3/`.
- **Depends on:** the common baseline specification and its pilot (A4.3 finished, A1.7, approved T and a fixed pilot split; graph nodes A4.4spec and A4.4pilot), A4.2 and the forward ladder of A4.1 (A4.1Lf), each read when it ran or closed as UNAVAILABLE with its reason, lock F1's selection part, A1.5, the race run authorization. Each arm is its own authorized instance from one immutable legal start (graph nodes START_CAND, A4.4arm0, A4.4armRaw, and A4.4armN from a stage certificate issued by A4.4cut); plain starts run early, and the final T3 selection (A4.4) consumes the complete-design join (RACE_COMPLETE). An arm that uses a retraining-ladder ticket waits for that ticket's validated evidence, and only final selection waits for ladder results it needs.

#### A4.5 Scale the winner, confirm T4, climb

- **Goal:** confirm the race's winner on the ruler, test T4, and climb the rungs of retention.
- **Rests on:** section 6B of the plan; the rulings; trophies T4 and T6.
- **Work:**
  1. Train the winner fresh, at least five times with runs named in advance, at the budget the race curves point to. Packing and scoring follow the scoreboard rule.
  2. Test T4 against PrismML's released file at margin 1.4. The two-sided 95% interval is a one-sided test at 2.5%, so 90% power at a true difference of zero needs a standard error of at most 0.432 raw points (0.478 for a one-sided 95% bound). The older 0.50 figure was for 80% power.
  3. From there, each further rung is attempted as its own development cycle: a change chosen on V, trained fresh, confirmed on the ruler under section 2B, each attempt spending from the error budget. The recipe is locked before fresh training. During the sealed campaign development receives a receipt only; the owner-controlled adjudicator applies the frozen branching and trophy rules (`shared-rules.md`, section 3, rule 9).
- **Passes when:** for each frozen recipe, the valid-run target, attempt schedule, technical retry policy, alpha allocation and paired run, document and item estimator are fixed before training; every attempted run and the validity rate are reported; and each confirmation emits complete restricted evidence and separate T4, rung, T6 and QUAL predicates, never an aggregate task PASS. Fewer valid runs than the fixed target awards no trophy. The 0.432 standard-error target is recomputed for the actual allocated alpha and pilot variance, with run and item dependence. Each further rung is a new recipe version with its own locked error allocation and its own confirmation instance; completing one never certifies a later rung. A failed predicate is a result, not a failed step.
- **Outputs:** `results/T4/`, `results/steps/formula/`.
- **Input:** a selected recipe certificate (graph node RECIPE_SEL): the hash of a winner selected by an approved plain-race A4.4 instance, an approved enhanced-race A4.6 instance, an A4.7 candidate, or a later authorized version, with lineage, exact V selection replay, recipe hash and confirmation scope. Plain selection never depends on X4; an enhanced selection cannot borrow a plain recipe's certification. A4.5 produces T4, each eligible F rung, T6, QUAL and T8 evidence independently when their registered tests were performed.
- **Two templates.** Fresh training and packing (graph node A4.5train, under the race authorization) and isolated scoring (A4.5score, under an evaluation authorization) are separate; the training side never holds the evaluator's account or archive. Each confirmation cohort is a registered request (REQ.a45) whose restricted disposition (DISP.a45) records the valid scored record, or an independently authorized terminal operational certificate (blocked prerequisite, unusable artifact, unavailable asset, exhausted retry, owner stop) after the permitted attempts; waiting or temporary quiescence is never terminal, and the disposition is set once. A blocked scorer does not run and emits no score. Its receipt (RECEIPT.a45) emits the same fixed status-free schema at the registered slot either way (`shared-rules.md`, section 2C, item 9).
- **Depends on:** training (A4.5train): that certificate, the confirmation context's own component ports (TDATA.conf.raw, .teacher, .onpol, each required exactly when the selected recipe's registered objective uses it) and its verified initializer (INIT.conf, from the selected recipe's start), with on-policy batches regenerated from the cohort's own students, D6, the preregistered cohort and the race run authorization; it needs neither core ruler integrity, the evaluator nor A1.5. A recipe selected on one objective is never confirmed under another loss or admitted corpus. Scoring (A4.5score): the exact frozen cohort, its live request (REQ.a45), lock F0, the core ruler integrity (RULER_INTEGRITY_CORE), the evaluator (D13), D6 and an evaluation authorization per submission.

#### A4.6 The map-guided race

- **Goal:** test whether validated map roles improve conversion beyond matched controls.
- **Rests on:** row C164; `../research/batch-15-comparison.md`, sections 2 and 3; `../research/batch-15-second-reviewer.md`, sections 2C and 2D; ideas I44 and I45; CircuitTier (S246), where plain weight magnitude did as well as the interpretability signals and a matched random control was essential.
- **Arms:**
  - A: KL to the original teacher.
  - B: A plus native activation error.
  - C: A plus activation-aware sensitivity, including the weighted scale s* = max(0, bᵀHw / bᵀHb) with neighbouring FP16 values tested (I45).
  - D: A plus matched random feature directions.
  - E: A plus a map-weighted feature loss, with weights from logit influence on the project's own items.
  - F: E plus intervention targets.
  - E_shuffled: E with its weights shuffled within matched strata.
  - F_random: E plus matched random intervention targets.
  - G_sign, map-guided sign repair: arm Q with candidate sets and weights taken from X4's validated effects, the weight matrix H_eff = J_logitsᵀ F J_logits + β J_roleᵀ C J_role estimated by vector products on T, checked positive semidefinite (`../research/independent-plans-second-reviewer/`, `02_CONVERSION.md`, A10; idea I45).
  - E_init, an effect-targeted start built from the same weights.
  - G_sign searches exhaustively within a group when one is selected (8,128 pairs of 128 signs), then pairs and beams across groups (pilot candidate set 16, beam 8, grown when the search stalls), with every affected FP16 scale refitted and the legal forward pass checked. Moves are accepted on T_inner and monitored on a held-out training split; D's development split and V are never optimized in the inner loop.
  - Controls for G_sign and E_init: native-sensitivity weights, random signs and groups, magnitude and gradient sensitivity, generic activation-aware search, a shuffled map, and equal sign-search exposure and candidate evaluations. A map-derived advantage counts only if all of these lose.
- **Common to all arms:** same parent bytes, codec, corpus, exposures, schedule, seed protocol and validation. The strict codec holds in every arm: no FP16 islands and no runtime modules.
- **Work:** feature-loss and direct-repair arms use the same declared V-selected strict starting artifact, under lock F1, with matched random, shuffled and native-sensitivity controls. E_init is a separate effect-targeted initialization treatment: its constructed legal start is compared with matched non-map, magnitude, gradient, native-sensitivity and randomized initializers from the same parent, all then trained under the same approved optimizer, text exposure and seed schedule. Initialization search cost is logged and compared with matched search and compute controls separately. Any enhanced candidate is selected on the registered reserve and emits a version-specific recipe certificate to A4.5; the plain race is independent. Loss scales are normalized by frozen calibration statistics, and extra teacher and map compute is logged. The full damage audit (X3b) is a secondary measure.
- **Passes when:** each map arm and its preregistered matched non-map controls have valid terminal records with equal token exposure and a separately matched search and compute comparison (candidate evaluations counted), exact packed-format validity and independent V selection. G_sign and E_init each have their own decision predicate against magnitude, gradient, native sensitivity, random and shuffled-map controls; E and F against their feature and intervention controls. The frozen multiplicity and revival rules apply. The PSD check on H_eff validates a local approximation, not a global optimum.
- **What the result changes:** a positive, independently confirmed advantage of any registered map mechanism (E, F, G_sign or E_init) opens a new parent-only recipe version, even when the others lose. Otherwise the map stays a diagnostic. A plain recipe never waits on this race.
- **Depends on:** X4_READY for the roles used (B12: role, version, lineage and data ancestry), approved T (A1.5). Shared-start arms bind a fixed start chosen on V (a start certificate, graph node START_SEL, for a canonical floor or P1); the E_init arm binds its own registered start treatment and matched initialization controls (A4.6einit), never an unrelated selected start, so a failed common start selection does not block it. Map arms train as fixed instances; their candidates are selected on V_select by a separate selector after F1s (A4.6sel), which emits the recipe certificate only after the applicable controls have run. A4.1 and A4.2 emit immutable legal start candidates, not selection certificates; an authorized start-selection instance (A4.startsel) compares the registered starts on V_select after F1s, and its replayed result emits START_SEL with the exact file hash, allowed lineage, protocol, panel, alternatives and tie rule; the common baseline pilot and the race run authorization. Map data and learned effects are D-derived and lineage-compatible.

#### A4.7 Toward 95% and 99%

- **Goal:** push the formula toward 95% and 99% retention and test T8.
- **Rests on:** U2; row C124 (the capacity measurement); idea I14; T8.
- **Work:**
  1. Each step continues as in A4.5.
  2. The capacity measurement of C124 is specified with both reviewers' requirements and runs only with the owner's approval. It informs and never vetoes an observed T8.
  3. T8 is tested as C = macro(student) - 0.99 × macro(parent), lower one-sided 95% bound above zero. At a parent mean of 58.24 and a student equal to the parent, 90% power needs a standard error of about 0.20 points; the figure is computed from the measured parent mean, not fixed (`../../PLAN.md`, section 6B, rule 7).
- **Passes when:** each registered attempt reaches its valid terminal record under A4.5's campaign and rung rules, with the direct T8 contrast and per-benchmark guardrails adjudicated separately; power is computed from the actual parent mean, variance and alpha allocation. No failure of the capacity proxy or open research ticket substitutes for a measured T8 outcome or stops unrelated engineering. Each candidate goes to A4.5 as a recipe certificate. A4.7 is a further campaign, never a prerequisite for evaluating T8 on evidence A4.5 already holds. Reaching 99% is the trophy, not the step.
- **Depends on:** the A4.5 request's receipt (RECEIPT.a45), never the T4, rung or regression verdict, a successful scorer or a trophy; further candidates are trained as fixed instances and selected by a separate selector (A4.7sel). Before its first evaluation, the steward draws, screens, admits and locks a different selection panel from a design made from the reserve pilot only (A4.7design, V_ALLOC.2, ADMIT_VSELECT.2), with no overlap with any earlier queried selection or audit panel; the version-specific selection lock (F1s.v2) needs that admission. The selector advances the query and alpha ledgers and never reuses the exhausted panel; a same-panel repeat is a reused, exposed evaluation, never independent evidence. An independent regret claim for the new selector needs its own new audit panel. Each further recipe is a registered version (RECIPE_SEL's version chain) confirmed by its own A4.5 instance. The approved T and the race run authorization apply.

### Phase A5. Transfer to LFM

- **Rests on:** rows C142, C143, C63, C18 and C19; hypotheses H4 and H5; CH5; the rulings of round 2 on transfer, near-chance benchmarks, LFM3's reasoning mode and diagnostic arms; `../research/batch-7-findings.md` and `../research/batch-10-findings.md`.
- **Order:**
  1. **Freeze.** At lock F2 and before any LFM student quality result, freeze both targets together and hash the whole recipe with its numbers, and the procedure for every setting computed from the target. Exposure is counted in documents, with bytes and each model's own tokens reported. Name the transfer as "the same numbers" or "the same adaptive algorithm". Both LFM conversion targets' exact parents, effective loaders, format adapters, data and exposure rule and primary conversion recipe are fixed in F2 before any LFM student quality result and before Track A or recipe-selection roles can access any LFM parent or student quality evidence. The only earlier parent-generation exception is a separately approved, isolated Track B benchmark-audit campaign under AUDIT_AUTH_LFM (map step B13). It may produce and retain each pinned parent's ruler generations and any required audit scores under that family's frozen audit protocol. Neither the generations, scores, path explanations, sample-size hints nor result-dependent metadata flow into Track A development or F2 selection. Both first frozen transfer attempts use the same Qwen recipe. The scorer may reuse a pre-F2 parent archive only if model, tokenizer, template, graph, item, random-number, runtime and evaluator hashes exactly match the final transfer denominator; otherwise it makes a new separately versioned parent record without replacing the earlier audit evidence. Prior target-informed method versions are labelled, never called untouched transfer. Target structural facts obtained from the file, the pinned architecture code and preregistered correctness and parity fixtures may cross into the frozen graph adapter. Measurements of the target's learned features, activation distributions, sensitivity, D quality, convergence, causal effects or benchmark paths are classified family-map private and never enter Qwen selection or the primary transfer recipe, unless the exposure is declared and that version is not the untouched primary. A target input statistic may be recomputed only by the exact algorithm registered before F2, on the named admitted data and for its declared purpose; the raw statistic and any diagnostic plot grant no tuning discretion. Family map work and Track A's primary conversion use distinct contexts even before scoring, with separate registries and safe structural receipts. No family semantic result flows to Track A until both registered first transfer requests have terminal dispositions and the approved release rule applies. A change prompted by a correctness fault is a versioned correction tested on Qwen and both targets; no original result is overwritten. Later target-informed optimization is adaptation.
  2. **Pin the targets.** Pin LFM2-1.2B and LFM3-1.7B by the procedure of `shared-rules.md`, section 4, with no score visible to Track A. After lock F2, score each parent before its students, and measure the LFM3 parent's mode-break rate per benchmark with reasoning off, counting every break and filtering none.
  3. **Code check, first.** After F2 and before either primary conversion, run the exact F2-frozen implementation on LFM2-350M under its own authorization (graph node A5.check350), with its target asset admitted and a separately screened engineering fixture manifest (ADMIT_ENG); static shape fixtures may precede F2. It blocks both primary conversions, never the parent audits, to check format, shapes, packing, forward and backward passes, operators, cache and finite loss only. Its quality figures are not read for any choice. A candidate-specific correctness fix becomes a new version with evidence, rerun on Qwen and both targets; the failed run stays on record. Structural preparation may happen before F2 without reading target quality.
  4. **Floors.** Each target's strict floor with no training, in its own native grouping, is a mandatory attempted diagnostic (as A4.1 makes one for each parent), never a prerequisite of the frozen conversion. It is scored under the family's own integrity evidence after that family's primary attempt, and its failure is permitted and recorded; it decides neither the recipe nor the order of targets.
  5. **First target.** Score LFM2-1.2B on the ruler with the frozen recipe, using its own chat template and call syntax, chance values and near-chance flags. Apply the transfer test of section 2C.
  6. **Second target.** Score LFM3-1.7B under the same frozen version once LFM2's request has its terminal disposition and receipt, whether LFM2 passed, failed scientifically or was closed operationally. It is never scored under a version that LFM2's result has caused to be changed.
  7. **Kernels and gains.** The strict arm groups kernels across 128 channels for each tap (D3, item 1). Gains in 16 bits is the named track, and a kernel in 16 bits is its own labelled arm.
  8. **On a shortfall.** First check the format, the code, the optimization and the ruler. Then run the twelve diagnostic arms listed in advance (`../research/rulings-2-second-reviewer.md`, section 10B), each with a random relaxation of as many weights as control. A failed frozen transfer stays as the primary record. After the original transfer, adaptation is reported as adaptation or as a separately versioned transfer; independent evidence needs a genuinely untouched target or an appropriate fresh confirmation panel and a qualified claim. Both primary first results are kept. An H panel does not turn an architecture previously used for tuning into an untouched one.
- **The transfer contract per family** (graph nodes A5.{f}.pin, FAM_LOCK.{f}, ADMIT_PROMPTS.{f}, A5.{f}.gen, A5.{f}.desc, INIT.{f} and the component ports TDATA.{f}.raw, .teacher and .onpol, A5.{f}.parent, FAM_INTEGRITY.{f}, A5.{f}.conv, A5.{f}.score, REQ.{f}, DISP.{f}, RECEIPT.{f}, A5.{f}.floor, A5.{f}.floorscore, T6_CMP.{f}):
  - Before F2: pin both target snapshots, the effective parent and tie policy, the tokenizer and native thinking-off rendering, the exact family adapter, the allowed shape-derived operations, the target data-generation and admission rule, the format contract, and each target's scoring protocol (a static family scoring-protocol lock that never waits for Track B's causal work). F2 then binds the frozen Qwen recipe and seed schedule with both target specifications.
  - Each family's prompts are admitted before generation (ADMIT_PROMPTS.{f}); its own effective teacher generates the targets (A5.{f}.gen); each descendant batch is screened (A5.{f}.desc) and admitted with its target certificates before training consumes it, through the family's own component ports: admitted teacher targets (TDATA.{f}.teacher), the family's admitted raw text (TDATA.{f}.raw, from ADMIT_TRAW.{f}) and, for an on-policy recipe, batches generated by the family's own current student from its verified family initializer (INIT.{f}) and screened before reuse (TDATA.{f}.onpol). Each is required exactly when the frozen recipe's objective uses it. Every family generation operation requires that family's effective teacher, F2 and ADMIT_PROMPTS.{f}; every family calibration consumes that family's own admitted calibration manifest (CALIB_T.{f}).
  - The isolated evaluator scores each family's parent under that protocol (A5.{f}.parent), and a separate integrity predicate (FAM_INTEGRITY.{f}) passes only on valid repeatability, coverage and a nonzero denominator. Every student, floor, comparator and replication score of that family needs FAM_INTEGRITY.{f} with PASS; an item-level failure inside a valid parent evaluation stays in the denominator. A failed integrity test blocks that family's counted scores only, never the other family's work. A pre-F2 sealed parent archive is reused only under D14's exact identity match; otherwise a new independently authorized parent record is produced.
  - Each conversion emits its packed file before its score, so the file is available to its own family's map input (X2_FILE.{f}) at once. Each family's primary transfer is a registered request (REQ.{f}) with an immutable ID, frozen target, reserved release slot, independent disposition authority and preregistered operational retry policy. Its restricted disposition (DISP.{f}) records the valid scientific evidence, or, after the permitted attempts have ended, an explicit terminal operational disposition: blocked prerequisite, invalid parent denominator, failed conversion, unusable artifact, unavailable asset, exhausted retry or owner stop. A blocked scorer does not run and emits no score; the disposition authority records the operational disposition without one, under its signed certificate, never because the schedule went quiet, and the disposition is set once. Its receipt (RECEIPT.{f}) is a preallocated opaque ID in the same fixed status-free schema at the registered slot for every outcome. LFM3's own disposition is never set because it is waiting for LFM2. A member of a request's cohort is never audit-eligible: it is scored only through its request, and each family's audit-only scoring waits for that family's receipt. LFM3's primary score needs LFM2's request receipt and its own valid inputs, never LFM2's score or integrity, so an invalid LFM2 denominator or a failed LFM2 conversion never holds LFM3. An operational disposition is not a scientific failed transfer, awards nothing and leaves the joint transfer claim unestablished. LFM3's structural and training preparation proceeds without inspecting either outcome. Each family's floor and comparator scores need that family's own request receipt.
  - Each target is compared with the frozen Qwen cohort using its own parent denominator and run and item uncertainty. Adaptation and later versions receive separate IDs and never rewrite primary records. Optional LFM2.5 and LFM3 Base controls run after the primary freeze as a separately reported diagnostic arm, never part of the primary transfer.
  - No LFM student, floor or comparator quality is produced before F2; the only earlier quality-producing exception is Track B's separately authorized family-parent audit with no Track A access (D14). The order is fixed in F2: LFM2's primary attempt, then LFM3's, and each family's floor and comparator scores only after its own primary attempt. Each family's T6 predicate needs comparator eligibility registered before challenger scoring and its own registered comparators scored under the family protocol and integrity (T6_CMP.{f}); no comparison uses an invalid denominator. No comparator is registered yet (discovery leads are in `inventory.md`, section 3), which leaves T6 open, never grounds to use a floor instead.
- **Outputs:** `results/T5/`.
- **Depends on:** lock F2 on the first qualified Qwen recipe (FIRST_QUAL, D3, D14), each family's pin and scoring lock, the 350M check, the evaluator, a transfer run authorization and an evaluation authorization per target. LFM3's primary score also needs LFM2's request receipt (RECEIPT.lfm2); that order applies to the primary scored conversion transfer, not to Track B's earlier sealed parent audit. The evaluator keeps a separate sealed scheduling namespace, so Track A cannot infer that a target looked difficult from timing, job names or owner hints. No map step.

### Phase A6. Replication and release

1. **T7,** by decision D7, per awarded claim. A replication target per claim and family (graph nodes REPL_TARGET.T4, REPL_TARGET.T8, REPL_TARGET.T5a, REPL_TARGET.T5b) accepts only that claim's award certificate and binds the exact awarded result, original parent and teacher, recipe and data manifest, archive hashes, reference and score protocol, claim-specific margin and seed and replication rule; a Qwen award never authorizes an LFM replication. Exact replay (A6.replay.{claim}) and fresh replication (A6.fresh.{claim}) are distinct jobs that run in an isolated replication role and namespace, distinct from open development and the scoring account; each uses only the matching family, the authorized replay inputs or independent seeds, admitted data through the job's own component ports (exact replay and fresh replication are separate contexts: TDATA.repreplay.{claim}.* and TDATA.repfresh.{claim}.*, each with its own verified initializer and on-policy batches regenerated inside the replicator), the native teacher and cache policy, and packs its exact output files. The private award certificate (REPL_TARGET.{claim}, a typed award kind per claim) has only the replication workers as recipients; they receive no per-item outcomes or original score. Replica artifacts, timing, manifests and statuses stay restricted until the applicable release and exposure decision; a replica enters no open strict-file input or X4 before release, and its map runs only in a separately approved isolated context. Each score (A6.replayscore.{claim}, A6.freshscore.{claim}) consumes the matching cohort and that family's valid integrity. T7a.{claim} is the exact replay predicate and T7b.{claim} the independently powered equivalence predicate for that named award, never one common Qwen score. The replication target releases only the authorized material to a separately isolated replicator, not to development. Exact replay and fresh independent equivalence have different typed outputs: T7a, an exact replay of the locked runs; T7b, at least five fresh independent runs by a fresh agent given only the repository and no conversation history, equivalent to the claim's mean within a margin fixed in advance. Exact replay and equivalence of independent means are different results; a cross-platform tolerance is not bitwise replay. The fresh agent is also kept from choosing anything on the ruler.
2. **Releases** follow section 5A of the plan:
   - A release is frozen and pinned by hash.
   - Improvement ships as the next release, scored on the same ruler and compared by the paired test.
   - Each five-point step is a candidate release.
3. **The write-up** (row C24): hypotheses, protocol, every result including failures, code and manifests.
- **Depends on:** the claimed result it reproduces, D7, its own replication run authorization, and an evaluation authorization scoped to each replicate's hash; the race authorization never covers fresh replication by transitivity, and the evaluator being installed is not that authorization.

## 6. Stop rules

1. **Missing input.** A step stops and reports when its acceptance check fails, or when an input is missing or does not match its manifest. A result that contradicts a fact in section 3 is investigated as a defect, a stale research claim or a real negative result. A scientific FAIL triggers only its own branch.
2. **No ruler, no score.** No score from an unaccepted ruler is used.
3. **No training without a specification.** No training run starts without its written specification reviewed by both reviewers.
4. **Seeds.** No run is added, dropped or repeated because of its score.
5. **Broken format.** A file that fails the codec's checks is not scored.
6. **Map defect.** If the map track reports that a Track A result rests on a defect (a wrong hook, a wrong tap order, a template fault), the result is held until the defect is resolved.

## 7. What this agent never does

1. **The ruler.** It never reads the ruler to choose anything, and never trains or calibrates on a benchmark item or its restatement.
2. **Exemptions.** It never keeps a tensor in higher precision in a strict file, adds a runtime module, or counts an inference change as a conversion result.
3. **Reporting.** It never reports a training-time weight score as a file score, and never reports an observed gain as a confirmed step.
4. **The map.** It never edits Track B's outputs or dictionaries.
5. **Public actions and credentials.** It never pushes, publishes or touches credentials (`shared-rules.md`, section 2).

## 8. Open items this plan carries, and where each closes

| Item | Closes in |
|---|---|
| Head against embedding bytes (C9) | X0, A1.1 |
| Format contract (C139), codec tests (C65) | A1.2 |
| Ruler rewrite (C140) | A1.3, once the rewritten ruler is accepted and its fixtures pass |
| Per-benchmark test (C143) | A1.6, under decisions D3 item 2, D5 and D6 |
| Scoreboard (C149), reliability record (C150) | A1.6 |
| Development measure (C154), U3 | A1.4 builds it; it closes when the selector's regret is measured on independent outcomes |
| Training text (C158), teacher cache (C64) | A1.5, clean in the operational sense of `shared-rules.md`, section 3, rule 5 |
| Memory and throughput (C10) | A1.7 |
| Weights audits (C76, C90, C92), block swap (C59) | A2 |
| Settings for sign training (C111), draft specifications (C141) | A3, A4 |
| Open work on the small decoder (C89, C93, C96 to C99) | A4.3 |
| The fold (C144), rotation (C17) | A4.4 |
| Map-guided race (C164) | A4.6, once the whole controlled race is complete, not on one arm's success |
| Capacity (C124) | A4.7 |
| Transfer (C142, C63, C18, C19) | A5 |
