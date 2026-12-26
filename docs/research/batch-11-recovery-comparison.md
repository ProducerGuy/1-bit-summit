# Batch 11 recovery: the second reviewer's addendum compared

The second reviewer's addendum is filed as `batch-11-recovery-second-reviewer.md`, with its arithmetic check in `batch-11-recovery-second-reviewer-support/`. At the project owner's request it revisits the sources its Batch 11 return left unread or called blocked. On the same day the first reviewer opened the same list on its own; its results are in the plan (C9, C140, C155, C156, S190) and in `batch-10-findings.md`. Every claim below was checked at its source before anything was taken.

## 1. Result

- **Two sources the addendum calls breakthroughs were already open to the project.** The ARB-LLM supplement in the ICLR proceedings is the route `batch-11-comparison.md` named as missed; the first reviewer read it in Batch 11. CEWT's quantizer was read in Batch 11 from the same file. The addendum's reading of both is careful and mostly right.
- **Its best contributions are a storage count, a harness rule and a caveat.** From the supplement's own equations it shows that ARB-LLM's row-and-column form costs about 2.6 bits per weight, so the column-factor gain the project quotes is measured inside a 2.6-bit scheme. From the forensics project's failure register it turns two retracted results into a concrete rule for keeping training and held-out text apart. From OpenBonsai's README it brings back a selection caveat the plan had dropped.
- **Its one new technical proposal is already in the project's scripts, in a stronger form, and its version has a flaw.** See 4A.
- **It does not change the odds.** Neither reviewer moves its four probabilities.

## 2. Depth of the addendum

| Item | What it did |
|---|---|
| Read in part | ARB-LLM supplement (appendix E storage equations, tables 4, 5, 8, theorem passages; figure pages 16 to 18 not seen); CEWT `base_linear.py` (active classes and the final linear layer); S19's `results.json` and report; S73's failure register (F11) and white paper; OpenBonsai's README; S35 and Nemotron Bolt pages; Precision Numerics' listing; Pipette's three repositories |
| Not read | PrismML's five whitepapers; the WO publication; the LFM tokenizer files; the model file headers; Pipette's quality rows; the LFM3 report beyond its date; every figure source in its Batch 11 ledger |
| Its own mathematics | Checked: the ARB storage ratio (2.608 and 2.859 bits per weight at n = m = 4,096, k = 128, c = 410), the coordinate optimum for one group's scale, the gradient of CEWT's norm restoration, and the six ratios in its script |
| Odds | Left at 40%, 35%, 40%, 5% |

## 3. Checked at source and confirmed

| Claim | Source | Result |
|---|---|---|
| ARB-RC stores 2nc + 16(2ng + 2c) + n(m − c) + 32(ng + m − c) + nm + m bits; CGB doubles the second-order scale term | Supplement, appendix E, equations 137 to 142 | Confirmed term by term; per weight this is 2 + c/m + 64/k + 33/n |
| Tables 4, 5 and 8: OPT-1.3B C4 perplexity 16.07 FP, 64.14 BiLLM, 47.60 ARB-X, 28.19 ARB-RC; OPT-2.7B 14.34, 44.77, 34.97, 21.46; seven-task means without a full-precision row; Phi-3-mini 5.82, 21.03, 18.32, 17.32 | Supplement | Confirmed |
| CEWT's `QuantizedLinear` rescales every non-LSQ weight to the matrix's original Frobenius norm and every activation to its token's original L2 norm | `src/models/quantization/base_linear.py`, final class | Confirmed |
| CEWT's PQN quantizers add uniform noise in training and round only in evaluation | Same file, `QuESTPQN`, `BBQPQN` | Confirmed |
| The 1-bit QuEST level is 0.798 times the row's root mean square | Same file, `OPTIMAL_GAUSSIAN_SCALES[1]` | Confirmed; matches the first reviewer's Batch 11 reading, which also gives BBQ's 0.847 |
| The gradient of y = ‖w‖ q / (‖q‖ + ε) | Derivation | Confirmed; at ε = 0 the part through q is orthogonal to q |
| F11: 1.103 was scored on training windows; the first fix excluded 512-token windows and scored 2,048-token windows, so the excluded range [16384, 18432) and the scored range [65536, 73728) did not meet; the clean eight-region baseline is 2.0855 (1.546 to 2.711) | S73 `docs/FAILURES.md`, F11 | Confirmed. The project already held this from batch 5 and the plan quotes 2.09 |
| OpenBonsai's 34 of 50 HumanEval was picked from four runs on the same 50 problems, and its training prompts reword at least six of them | OpenBonsai README | Confirmed |

## 4. What the addendum gets wrong, or adds nothing to

### 4A. The scale refinement is already the project's solver

The addendum derives the best scale for one group with the other groups held fixed, alpha = (b_g^T S t) / (b_g^T S b_g), and proposes it as a new hypothesis. The project's scripts have solved all group scales of a row at once since the first real-model runs: (B^T S B) alpha = B^T S w in `real_acts.py`, `real_fn.py`, `real_ordered.py` and `real_whole.py`, and the row "scales solved on the teacher's inputs" in section 2J is its result. The joint solve is the exact optimum that repeated single-group updates only approach. The addendum also projects a negative optimum onto zero. A negative group scale is the same function as a positive scale with that group's signs flipped, so the right step is to flip the signs and keep the magnitude; clipping to zero throws the group away.

### 4B. Other errors

- **CEWT's file is 1,661 lines, not 1,524** (blob 4244eaf on main); the line ranges it cites do not fit that file.
- **"The model hub's expanded metadata request failed."** The hub's model API returns totals read from each file's header: LFM2-1.2B 1,170,340,608, LFM2-350M 354,483,968 and LFM3-1.7B 1,728,801,536, all BF16, equal to the project's computed tables. The first reviewer recorded them in C9.
- **OpenBonsai "does not compare with a full-precision teacher in those cells."** The same README paragraph gives BF16 at 77 of 100 and 44 of 50. It also misses that README's confirming run: on the 114 HumanEval problems that played no part in the choice, 62 against 45, about half the gain on the 50.
- **F11 is presented as a correction to Batch 11.** The plan already uses the clean 2.09 and has never quoted 1.103 or 1.219. What the plan did lack is the selection caveat on its 1.137 row, which the addendum's reading of the register points to.
- **The LFM3 report was reopened only for its date.** Its sections 3, 5 to 7 and appendices A and B were read by the first reviewer the same day: the model reasons by default and follows an empty reasoning block less consistently on reasoning-heavy tasks, and every text score it publishes is with reasoning on.
- **The tokenizers are "wrappers only."** LFM2's `raw` tokenizer file returns its JSON in parts; its post-processor adds the start token and its template writes it again, so a templated prompt encoded with special tokens on carries it twice. The ruler now checks for exactly one. LFM3's file is a large-file pointer whose download leaves the host, which neither reviewer could follow.

## 5. Errors of the first reviewer

- **Batch 11 cited CEWT's file without its `src/` directory.** The path is corrected in `batch-11-findings.md`.
- **The plan's 1.137 row carried no selection caveat**, although batch 1 recorded that the forensics project picked its best checkpoint on its evaluation signal. Added.
- **The plan's OpenBonsai row quoted 65 and 34 without the selection and overlap caveat** the README gives. Added, with the confirming result.
- **Idea I34 quoted ARB-LLM's 22.67 against 14.03 without saying both variants carry BiLLM's salient columns and bitmap.** Added, with the storage count.
- **Neither reviewer said that CEWT's QuEST and BBQ quantize in a Hadamard basis of 128-wide blocks applied to both weights and activations.** Their results rest on that transform being applied to the activations at inference, which the project's format does not do.

## 6. Kudos

- The ARB storage count is the right way to read a "1-bit" label: from the authors' own equations, term by term, with a script.
- The explanation of the second leak, two window lengths turning one index into two disjoint token ranges, is clear, and the rule built on it (one function writes the intervals, both exclusion and scoring use them, synthetic tests recreate both leaks) is the kind of safeguard the development contract needs.
- The norm-restoration gradient is correct, and the warning that a global norm restore removes the overall scale from a scale-only run is sound for any arm that borrows CEWT's layer.
- Every route it tried is named with its result, and nothing unread is called read.

## 7. What is adopted

- Plan row on the independent ternary 1.7B conversion: its 1.137 is selected on validation (the next evaluation read 1.183), with the two withdrawn figures and why they were withdrawn.
- Plan row on OpenBonsai's reasoning scores: the selection and overlap caveat and the confirming result on 114 untouched problems.
- C154: the interval-manifest rule for keeping splits apart, with synthetic tests of both leaks.
- Idea I34: ARB-LLM's column-factor gain is measured inside a scheme of about 2.6 bits per weight.
- `batch-11-findings.md`: CEWT's path and length.

Not adopted: the group-scale coordinate update (the joint solve already in use is exact) and its projection to zero (flip the signs instead).

## 8. Odds

Unchanged. First reviewer: LFM2-1.2B within five points of the Qwen result 30%, LFM3-1.7B 30%, 90% on Qwen3-1.7B 37%, 99% 3%. Second reviewer: 40%, 35%, 40%, 5%. Nothing in either recovery pass is a measurement of the strict format.

## 9. Still open

- Pipette's quality rows, which need a browser; its only files under 2 bits are 27B models.
- The WO publication's drawings.
- LFM3's tokenizer file and the per-tensor names and shapes in the model headers.
- The figures of the sources listed in Batch 11 as not seen, and the second reviewer's own unfinished readings.

**Erratum (consensus 18).**

- Line 3: `batch-10-findings.md` should read `batch-12-findings.md` (lines 151 to 154).
- Filing: in the filed addendum, the file name of the Batch 11 return was rewritten as `batch-11-second-reviewer.md` (line 3); the text is otherwise as delivered.
