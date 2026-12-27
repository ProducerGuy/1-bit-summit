# Batch 15 comparison

The two reviewers' independent returns on the full-map track, checked against their sources. The first reviewer's findings are `batch-15-findings.md`. The second reviewer's return is `batch-15-second-reviewer.md`, with its script and output in `batch-15-second-reviewer-support/`. The script was rerun here and matched the filed output in every value except one rounding-level float (a 1.3e-15 maximum against 2.0e-15 for the same exact identity).

## 1. Where the two agree

1. **A remainder of zero proves nothing on its own.**
   - First reviewer (findings, section 1D): neurons as the dictionary, or error terms that cancel the gap, give zero with no explanation.
   - Second reviewer (section 1D): the same, plus a measure argument. With a finite dictionary and at most k < d active atoms, exact reconstruction covers a set of measure zero, so it cannot hold on any open region of activations. Splitting, scaling and permuting atoms leave the function unchanged, so the number of roles is not unique.
   - Both conclude that "complete" has to name the input domain, the size of the explanation, and intervention tests.
2. **The map's backbone is an exact ledger, with the unexplained share kept visible as its own named quantity.** First reviewer: items 1 and 3 of the definition. Second reviewer: M0 to M2 of his ladder.
3. **The cheapest first measurement is to load published dictionaries into the exact parent and measure, per layer and jointly, before training anything.** It is the same run in both returns (first, 1G; second, 1G).
4. **LFM short convolution is an exact gated polynomial, the most mappable operator in those models.** First reviewer: 61,440 trilinear terms in LFM2-1.2B. Second reviewer: the exact Jacobian, checked by finite differences, and the dictionary-level hypergraph T[d,f,g,h,r].
5. **What conversion destroyed needs more than one view.** A frozen parent dictionary can mistake a moved feature for a lost one, a crosscoder has known failure modes, and every count is set against a seed or null baseline.
6. **Map-guided conversion is a candidate to test, not an expected win.** Both specify an experiment with matched controls under the strict codec: no FP16 islands and no runtime modules.
7. **No change to the four retention probabilities.**

## 2. Where they differ, and the ruling

| Question | First reviewer | Second reviewer | Ruling |
|---|---|---|---|
| Fifth probability: can a complete map be built | Before 20%, after 10%. His definition adds a residual at the numerical floor (BF16 against FP32 KL). | Before 60%, after 60%. His definition (M3): at most 5% normalized residual energy per site, at least 95% cross-entropy recovery from joint replacement with no error terms, at most 1 point behavioral loss. | The second reviewer's 60% is not supported by his own evidence (section 4). Recorded: first reviewer 10%, second reviewer 60%, with the gap explained. |
| Universality across architectures | Mamba against Pythia features match at 0.74, against 0.76 for two Pythia seeds (Towards Universality) | Warns against universality, using arXiv 2609.24440: Jaccard 0.2343 to 0.4116 with no null, while an independent 0.6/0.6 null gives 0.4286 | Both stand. The warning is correct for 2609.24440, which was checked at source (no null; thresholds set from the observed range). The 0.74 result is the stronger evidence, and the second reviewer did not read its numbers. The transfer rule uses the second reviewer's frozen-procedure form (section 3). |
| Damage measure | Survival on a frozen parent dictionary, weighted by influence, plus a crosscoder for moved features | Three views (frozen parent dictionary, independent student dictionary, shared crosscoder), a role classification in six states, and bounds that keep unresolved roles in the denominator | The second reviewer's design is adopted. It contains the first reviewer's, and its handling of unresolved roles is better. The first reviewer's influence weighting is kept as the weighting. |
| Experiment for map-guided conversion | Two arms: KL, and KL plus a feature term | A diagnostic screen on released Bonsai and Boole first, then six arms (A to F), including a matched random-feature control and a generic activation control | The second reviewer's design is adopted. Without the random-feature and generic-activation arms, a gain cannot be credited to the map. |

## 3. Taken from the second reviewer

1. **More Qwen3-1.7B dictionaries than the first reviewer found.**
   - Hanna's transcoders: 163,840 features at each of the 28 MLP inputs. Checked against the registry; the model card is empty, so the checkpoint is not stated.
   - Karvonen's SAEs: three depths, 16K and 65K wide, L0 80 and 160, 500M tokens (checked).
   - BluelightAI's cross-layer transcoder on the Base model: 20,480 features per layer, about 115 active, about 23% of MLP-output variance unexplained, about 750M tokens (checked). The card says "20x" but 20,480/2,048 = 10.
   - The Qwen3-Instruct SAE study (arXiv 2606.26620): SAEs at every layer on the residual stream, the MLP output and the attention output of the instruction-tuned Qwen3-1.7B, 16K and 65K wide, L0 80 and 160, 5B FineWeb-Edu tokens (checked). Weights are not released ("in the coming months"). Its per-site values appear only in figures. The second reviewer's readings of those figures (single-site language-model recovery of about 0.06 to 0.50 for attention and 0.63 to 0.72 for MLP; variance explained 0.81 to 0.90) are his transcription and were not checked here.
2. **An integration trap in the dictionaries the project would use.** The Llama Scope 2 commit `ebc8c39` is titled "Fold RMS norm weight into encoder weight, changing hook point from attn/mlp in to ln1.hook_normalized/ln2.hook_normalized" (checked). Loading these dictionaries on the wrong hook, or applying the gain twice, produces fake damage.
3. **CircuitTier** (Findings of AACL 2026; checked):
   - On Llama-3-8B with 2,133 neurons kept in 16-bit, uniform 4-bit scores 77.1% and a random skeleton 77.0%. EAP scores 90.6%, magnitude 91.4%, gradient 91.9% and the six-signal consensus 91.5%.
   - Plain weight magnitude does as well as the interpretability signals.
   - On Gemma-2-2B, keeping attention at 8 bits with no skeleton already reaches 98.1% to 100%.
   - Lesson for the project: precision allocation, not the map, did most of the work, and the matched random control is essential.
4. **The three remainders** (variance unexplained, residual energy, loss recovery) are reported separately, unclipped, with tail percentiles. Adopted for the first measurement.
5. **Coverage bounds.**
   - Seeing no event in n independent draws bounds its rate at 1 − 0.05^(1/n) (2.95% at 100 draws, 0.03% at 10,000).
   - Seeing a feature that fires once in a million at 95% confidence needs 2,995,731 independent draws, and 16,725,137 for 917,504 such features at once.
   - So a census of rare roles is a sampling claim with a stated floor, never exhaustive.
6. **The transfer rule for maps:** freeze the map-building procedure and the role ontology, not Qwen's feature coordinates. Align across tokenizers on character spans. Branch the code by architecture.
7. **LFM3's kernel is 7 taps** (plan section 2, batch 10). The first reviewer derived only LFM2's kernel of 3. For LFM3, 13 layers × 2,048 channels × 7 taps gives 186,368 exact terms, and the convolution layers alone reach 1 + 13 × 6 = 79 tokens back.
8. **The scale optimal under a weighted error, for fixed signs,** is s* = max(0, bᵀHw / bᵀHb), with the neighbouring FP16 values both tested. On his synthetic group it beat the mean-magnitude scale, 1398.53 against 1406.77. The map-aware weighting H_eff = αJᵀFJ + βJ_fᵀCJ_f + λI keeps the stored format strict.
9. **New work:** arXiv 2612.11691, "Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own". Submitted 7 December, announced 8 December; opening pages only. It bears on distillation: copying the parent copies its errors.

## 4. Second reviewer: mistakes

1. **He read a stale plan again**, the copy served on 24 November. That is the second batch running. Everything after it, including the full-map paragraph his brief was built on, he saw only through the brief.
2. **Nearly every source is "read in part" again.** The brief made full reading a condition of return. He says so at the top, which is honest, but the condition is still unmet.
3. **His fifth probability contradicts his own evidence.**
   - His M3 requires at most 5% normalized residual per site and at least 95% cross-entropy recovery from joint replacement with no error terms.
   - His own figure readings for the instruction-tuned model show single-site variance explained of 0.81 to 0.90 (10% to 19% unexplained, two to four times his limit), and single-site attention recovery of 0.06 to 0.50.
   - Joint replacement compounds those errors. The best published 18-layer cross-layer transcoder matches the top token half the time.
   - Holding 60% unchanged after reading this is not a judgment the evidence supports.
4. **He misdescribed the attribution-graph scores.** He called completeness 0.80 and replacement 0.61 "an illustrated single-prompt comparison… examples, not population means". The methods page reports them as average unpruned scores over its pretraining prompts (checked).
5. **He built his universality warning on the weaker paper.** He listed Towards Universality without reading its main result: 0.74 across architectures against 0.76 across seeds. The warning about 2609.24440 is right, but the conclusion that "no evidence inspected establishes shared roles" rests on not having read the stronger source.
6. **He missed the largest parameter decomposition** (arXiv 2610.20748, a 67M model: 8% to 27% of compute recovered with only the important parts kept), the evidence on seed dependence (30% of features shared in a 131K SAE), WriteSAE's recurrent-state decomposition, and Lorsa's 11% unexplained variance.
7. **He missed that Llama Scope 2's file sizes pin its layout.** He called the 339 GB total "the entire multi-variant repo, not size of one map", which is correct. But the per-folder sizes fix it exactly (transcoders 22.6 and 90.2 GB, Lorsa with 16 × expansion query-key heads), and they show that one 8x replacement is four times the model's block parameters.

## 5. Second reviewer: kudos

1. **Every dictionary family above** was found and described. The instruction-model SAE study is the only source of fidelity numbers on this project's exact parent.
2. **The hook and gain trap** in Llama Scope 2 would have corrupted the first measurement.
3. **The measure-zero argument** against exact sparse reconstruction, and the non-uniqueness of role counts, give the cleanest proof in either return of why "zero" needs a contract.
4. **The null analysis of 2609.24440**: an independent 0.6/0.6 pair scores above the paper's best match, and the paper's matrix product does not multiply as written. Both checked at source.
5. **CircuitTier read to the table**, with the right reading: 62.88% of lost points recovered on the parent-correct subset, and magnitude alone matched the interpretability signals.
6. **The convolution Jacobian**, the RMSNorm Jacobian and the softmax Jacobian, each checked by finite differences, plus the dictionary hypergraph for the convolution.
7. **The three-view damage audit, the six-state role classification and the six-arm race:** the most complete design in either return.
8. **Nothing fabricated.** Unknowns are left unknown, figure readings are labelled as approximate, and the script reruns to his output.

## 6. First reviewer: mistakes

1. **Missed four of the six dictionary families for Qwen3-1.7B**: Hanna's transcoders, Karvonen's SAEs, the instruction-model SAE study, and the BluelightAI card's numbers.
   - He wrote that only one family was trained on the model this project converts. That stands only for released weights confirmed on the instruction model. The instruction-model study's weights are unreleased, and Hanna's and Karvonen's cards do not name the checkpoint.
2. **Missed the Llama Scope 2 hook and gain trap.**
3. **Missed CircuitTier**, the closest published test of interpretability-guided quantization with a random control.
4. **Derived only LFM2's convolution.** LFM3's 7-tap kernel, already in the plan, was left out, and he did not derive the Jacobian.
5. **Reported "no new paper" in the window after scanning about 60 listing entries.** The second reviewer found arXiv 2612.11691 in the same day's announcements.
6. **Lost two arXiv reads to the fetch service's rate limit** (2612.03091 and 2612.08461) without a second route.

## 7. Probabilities

| Goal | First reviewer | Second reviewer |
|---|---:|---:|
| LFM2-1.2B transfer within five points | 30% | 40% |
| LFM3-1.7B transfer within five points | 33% | 35% |
| Qwen3-1.7B 1-bit reaches 90% | 37% | 40% |
| Qwen3-1.7B 1-bit reaches 99% | 3% | 5% |
| A complete map, each by his own definition | 10% | 60% |

The two definitions of a complete map differ (section 2), so the last row is not a disagreement over one event.

## 8. What changes in the plan

1. **The full-map paragraph (section 1B) records the proposed definition of complete.** It has four parts:
   - an exact ledger;
   - a residual measured against the numerical floor, on a stated input set;
   - the explanation's size stated;
   - every label tested by intervention.
   It also records the second reviewer's ladder, M0 to M5. Owner's ruling, 8 December 2026: the map is finished only when all six levels are complete with no gap and no open question; the four checks are how each level proves it, and the ladder M0 to M5 marks waypoints, all of which are required.
2. **New row C163: the first measurement.** A read-only grid on the exact parent:
   - published dictionaries loaded at their stated hooks and gain convention;
   - the three remainders per site and jointly;
   - KL from logits against the BF16-to-FP32 floor;
   - top-1 agreement;
   - graphs on a stratified sample of the project's own items, not the ruler's.
3. **New row C164: the map-guided conversion race.** The second reviewer's six arms, with the first reviewer's influence weighting for arm E, and the three-view damage audit as a secondary measure.
4. **C161 records the LFM convolution decomposition** (kernel 3 for LFM2, 7 for LFM3) and the transfer rule for maps.
5. **Ideas: I44** (a sign-level loss map from the 1-bit format) and **I45** (a map-aware weighted scale objective).
6. **Sources S230 to S252 added.**

**Erratum (consensus 18).**

- Line 46 and `batch-15-findings.md`, line 255: the convolution layers span windows of 21 and 79 positions, that is 20 and 78 tokens back (the receptive field is 1 plus the sum of the kernel lengths minus 1, `batch-15-second-reviewer.md`, line 408).
- Line 3: on a rerun, `verify_map_math.py` differs from the filed `map_math_results.json` in four values, not one, all at rounding level: three differ by at most 1.6e-16 relative, and the fourth, the gauge identity's residual (zero in exact arithmetic), is 1.55e-15 against 2.0e-15; the last digits depend on the platform's arithmetic.
- Filing: in the filed return, names were replaced by descriptions (lines 25, 82, 86 and 112), a link was rewritten as a repository path (line 13) and a support path was rewritten to `batch-15-second-reviewer-support/` (line 461); the text is otherwise as delivered.


## Erratum (consensus 20): the influence weighting adopted at lines 24 and 111

Line 24 keeps "the first reviewer's influence weighting" as the damage measure's weighting, and line 111 gives arm E of C164 "the first reviewer's influence weighting". That weighting is defined in `batch-15-findings.md`, section 2D, step 2 (line 211): logit influence on the reserve items. Section 2D's reserve-derived weighting is superseded (`batch-15-findings.md`, consensus 19 erratum). Influence weights are fitted only on permitted D splits, the effect-weight split of `../plans/shared-rules.md`, section 3 (as `../plans/map-track.md`, B11, step 3, states for the damage measure). The reserve V is not a weighting source, and nothing from V_audit, R or H, nor any feature label, ranking, teacher output or per-item decision derived from them, enters training or selection. Read lines 24 and 111 with that weighting. C164, A4.6 and B12 cite sections 2 and 3 of this record; this correction applies to those citations.
