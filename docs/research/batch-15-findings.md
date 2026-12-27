# Batch 15 findings, first reviewer

The first reviewer's independent pass on the three items of `docs/research/batch-15-prompt.md`: what a complete map of Qwen3-1.7B takes, using a map to convert and to measure what conversion destroys, and mapping the LFM hybrids plus new work since 8 December 2026. Scripts and their output are in `batch-15-findings-support/`.

## Not read in full

Every source below was read through a text extraction of its HTML or PDF. None of the figures were viewed as images, so any number that appears only in a figure is marked as not read. The labels in each section say which parts were read.

| Source | What was read | What was not, and the routes tried |
|---|---|---|
| Shu et al., "Bridging the Attention Gap: Complete Replacement Models" (OpenMOSS, Feb 2026), the post that describes the Qwen3-1.7B replacement models | Search snippets only | The page itself: two fetches failed because its robots file could not be read. No arXiv version exists. A code search of GitHub found no repository holding the post. Its framework repository and the hosted explorer were read instead (sections 1A and 1B). No conclusion here rests on the post's numbers. |
| Ameisen et al., "Circuit Tracing" methods (transformer-circuits.pub, 2025) | Text of the whole page, in three parts | Figures, including normalized error against dictionary size |
| Lindsey et al., "On the Biology of a Large Language Model" (2025) | Its "about a quarter of prompts" statement, through two secondary summaries | The page itself, which was not fetched |
| Bushnaq et al., "Interpreting Language Model Parameters" (arXiv 2610.20748) | Characters 0 to 200,000 of 842,250 (method, model, decomposition statistics, reconstruction, the comparison with transcoders, feature splitting, part of the attention section) | The rest, including appendix B.1 and the limitations section |
| Duan, "Perplexity Can Miss SAE Feature Damage Under Quantization" (arXiv 2606.03002 v2) | Text, tables and appendices | Figures; the anonymized code repository |
| He et al., Lorsa (arXiv 2504.20938) | Text and tables | Figures 9 and 12 to 14, which hold the scaling law and the per-layer error |
| Qwen-Scope (arXiv 2605.11887) | Characters 0 to 100,000 of 133,856 | The rest |
| Wang et al., "Towards Universality" (arXiv 2410.06672 v2) | Text | Figures |
| WriteSAE (arXiv 2605.12770) | Text and tables | Figures; code |
| TaCQ (arXiv 2504.07389 v2) | Text and tables | Figures; code |
| Borobia et al. (arXiv 2603.25325) | Abstract, plus the highlights of its journal version | Body. Its one result used here (rare features survive pruning best, with rho = -1.0 in 11 of 17 conditions) comes from the abstract and is marked as such |
| Paulo and Belrose, SAE seed dependence (arXiv 2501.16615) | Abstract and the passages surfaced by search | Body |
| Gao et al., weight-sparse transformers (arXiv 2511.13653) | Abstract and the results passage | Body |
| Meta Circuit Distillation (NeurIPS 2026 poster 153589) | Abstract | No paper or code was linked from the page |
| Reasoning Circuit Distillation (arXiv 2612.03091) | Abstract page | Body: two fetches hit the fetch service's rate limit, so no further try was made |
| arXiv 2612.08461, "Causally De-duplicated On-Policy Distillation" | Title only, from the 8 December listing | Abstract: two fetches hit the same rate limit |

Read in full from the primary file:
- the OpenMOSS framework repository `OpenMOSS/Language-Model-SAEs` at 544b2f9: the docs for Lorsa and transcoders, and the example `examples/attribute_with_qk_trace.py`;
- the Hugging Face tree pages of `OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B` (folders and sizes);
- `transformers` `models/lfm2/modeling_lfm2.py`: the short-convolution block and the decoder layer.

## 0. Before starting: problems with the brief

- **The brief forbids evaluating a language model, yet the cheapest first measurement it asks for is an evaluation.** Item 1 asks how far existing tools already get on Qwen3-1.7B. That can only be measured by running the model with the published dictionaries spliced in. Section 1G therefore specifies that run as a project task. Neither reviewer can run it.
- **"Zero remainder" is not a goal unless something else is held fixed.** A zero remainder costs nothing to reach: keep the model's own neurons as the dictionary, or add error terms that cancel the gap exactly (section 1D). The brief needs a second axis, such as size of the explanation or sparsity. Section 1D gives a definition with both.
- **"Every unit" names the wrong basis.** Units in the brief's sense are neurons and heads. The evidence says the parts worth labeling are directions shared across neurons, not the neurons themselves (section 1F).

## 1. Item 1: what a complete map of a 1.7B model takes

### 1A. What already exists for Qwen3-1.7B

This pass found three families of published dictionaries for Qwen3-1.7B. Of these, only one is trained on the model this project converts.

| Artifact | Model it was trained on | What it covers | Sizes | Link |
|---|---|---|---|---|
| Llama Scope 2 (OpenMOSS) | Qwen3-1.7B, the post-trained model this project converts | Every MLP has a transcoder and every attention layer has a Lorsa, all 28 layers. Together they form a "complete replacement model". | Two widths, 8x (16,384) and 32x (65,536), each with top-k 64, 128 and 256. Transcoder folder 113 GB, Lorsa folder 227 GB. | [host tree](https://huggingface.co/OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B/tree/main), [explorer](https://www.neuronpedia.org/llama-scope-2) |
| Qwen-Scope (Qwen team) | Qwen3-1.7B-Base | One residual-stream SAE per layer, all 28 layers | 32K width, top-k 50 and 100 | [arXiv 2605.11887](https://arxiv.org/abs/2605.11887) |
| BluelightAI cross-layer transcoders | Qwen3-1.7B-Base and Qwen3-0.6B-Base | Cross-layer transcoders | Not read | [post](https://www.lesswrong.com/posts/cW9AdDm2DZtbXBnvt/cross-layer-transcoders-for-the-qwen3-llm-family) |

**Tools.** The hosted explorer can generate replacement-model attribution graphs for Qwen3-1.7B on demand ([docs](https://docs.neuronpedia.org/circuit-tracing/attention-lorsa)). The framework repository loads all 28 transcoders and all 28 Lorsas from the host and runs attribution with query and key tracing enabled (`examples/attribute_with_qk_trace.py` at 544b2f9, with `exp_factor=8, topk=64, include_lorsa=True` over `range(model.cfg.n_layers)`).

**Sizes checked against the host.** `b15_counts.py` assumes FP32 storage, 28 layers and three k values per width.
- Transcoders: 22.6 GB at 8x and 90.2 GB at 32x, both exactly as shown on the host; 112.8 GB in total against the 113 GB shown.
- Lorsa: 225.5 GB against the 227 GB shown, when it uses 16 x expansion query-key heads per layer, the default the framework docs recommend. With only 16 query-key heads the figure would be 118.4 GB, which rules that layout out.

**What the checked sizes show.**
- A single 8x replacement (28 transcoders plus 28 Lorsas) has 5,638,176,768 parameters. That is 4.00 times the model's own 1,409,408,000 block parameters.
- So the smallest existing complete replacement is four times larger than what it replaces, and it still leaves a remainder. The first number the project needs is what that remainder is (section 1G).

**Fidelity is not published.**
- Qwen-Scope reports no explained variance, no normalized error and no change in language-model loss. It says only that "almost all" of its SAEs have negligible dead features. Its section 3 was read.
- For Llama Scope 2, the model card is empty. The one fidelity statement available is a snippet from the post: under the same node budget, the complete replacement model "consistently yields a strictly lower replacement score than the Transcoder-only replacement model" ([post, snippet only](https://interp.open-moss.com/posts/complete-replacement)).

**Lorsa's own numbers**, read in part ([arXiv 2504.20938](https://arxiv.org/pdf/2504.20938)):
- About 11% of variance is unexplained on Pythia-160M (11.2% to 12.4% depending on how query and key are initialized; Table 3).
- Lorsa has 8 times the parameters of the attention it replaces (Table 1).
- Its error is generally higher than an SAE's on the same layer. That error is shown only in figures, which were not viewed.

### 1B. Methods, coverage and remainder

"Remainder" below means the share of the computation the method does not explain, in whatever unit that method reports it.

| Method | What it decomposes | How the remainder is measured | Best published remainder, and model | How claims are checked | Link |
|---|---|---|---|---|---|
| Residual-stream SAE | One activation space per layer | Fraction of variance unexplained; loss when spliced in | Per-token error follows a power law plus a constant floor as the SAE grows. About half the error vector, and over 90% of its norm, is linearly predictable from the input. | Feature ablation and steering | [Engels et al., arXiv 2410.14670](https://arxiv.org/pdf/2410.14670) |
| Transcoder (per layer) | Input to output of one MLP | Normalized error of the MLP output | Underlies the graph scores in the next row | Graph-level checks | [Dunefsky et al., arXiv 2406.11944](https://arxiv.org/abs/2406.11944) |
| Cross-layer transcoder plus attribution graph | All MLPs; attention patterns frozen per prompt | Normalized error; top-1 agreement of the spliced model; completeness and replacement scores | 18-layer model, 10M features: about 11.5% normalized error, average L0 88, top-1 agreement on 50% of prompts. Larger production model (Haiku), 30M features: 21.7% normalized error. Completeness 0.80, replacement 0.61. With per-layer transcoders instead: 0.78 and 0.37. | Graph influence against ablation effect: Spearman 0.72 over 20 prompts. A perturbation one layer down: about 0.8 cosine and 0.4 normalized error, compounding with depth, worse for larger dictionaries. | [methods](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) |
| Lorsa | Attention, query-key and output-value both | Fraction of variance unexplained | About 11% on Pythia-160M | Autointerp: Lorsa better in 6 of 24 layer comparisons with SAEs, worse in 3, tied in 15 | [arXiv 2504.20938](https://arxiv.org/pdf/2504.20938) |
| Complete replacement model (transcoders plus Lorsa) | Every MLP and every attention layer | Completeness and replacement scores | Not read (section 1A) | Not read | [post](https://interp.open-moss.com/posts/complete-replacement) |
| Linear parameter decomposition (APD, then SPD, then VPD) | The weights themselves, as sparsely used rank-1 parts that sum exactly to the original weights | Compute recovered when only the parts marked important are kept | 67M-parameter, 4-layer model; the largest full decomposition found: CE 2.71 for the model. Keeping all parts (plus the leftover Δ term) gives CE 2.72, 82.4% recovered. Keeping only the important parts gives 8.0% to 26.9%. Adversarial KL rises from 0.83 at 20 steps to 40.2 at 320 steps, against 67.2 when every matrix is zeroed. | Ablating parts; intruder tests | [arXiv 2610.20748](https://arxiv.org/html/2610.20748), code [goodfire-ai/param-decomp](https://github.com/goodfire-ai/param-decomp) |
| Bilinear weight decomposition | MLP layers with no elementwise nonlinearity | None: the decomposition is exact by construction | Toy models and small language models; TinyLlama-1.1B was fine-tuned into a bilinear variant | Eigenvector ablation | [arXiv 2410.08417](https://arxiv.org/abs/2410.08417), [arXiv 2406.03947](https://arxiv.org/abs/2406.03947) |
| Crosscoder model diffing | Two models in one shared dictionary | Latent Scaling, which measures each latent's presence in each model | Gemma 2 2B base against chat. The standard L1 crosscoder misreads shared concepts as chat-only; BatchTopK removes most of the error. | Causal tests on the chat-specific latents | [Minder et al., arXiv 2504.02922](https://arxiv.org/abs/2504.02922) |
| Weight-sparse training | Replaces the model: trained sparse from scratch | Circuit size at a matched loss | Circuits about 16 times smaller than in a dense model of the same loss | Ablating the circuit's nodes | [arXiv 2511.13653](https://arxiv.org/abs/2511.13653) |
| Prompt-specific attention circuits (ACC++) | Why each head attends where it does, from one forward pass | Not read | Not read | Not read | [arXiv 2602.13483](https://arxiv.org/html/2602.13483) |

Evidence against treating any single dictionary as the true map:
- **Different seeds find different features.** In a 131K-latent SAE on a Llama 3 8B MLP, only 30% of features were shared across seeds. TopK SAEs depend on the seed more than L1 SAEs do ([arXiv 2501.16615](https://arxiv.org/abs/2501.16615)).
- **Larger dictionaries split features rather than converging.** Under parameter decomposition, the number of live parts stays near 6,500 to 7,000 while the part budget grows from 0.5 to 4 times. Transcoders at 4k and 32k grow roughly linearly with width ([arXiv 2610.20748](https://arxiv.org/html/2610.20748), section 3.5).
- **Graph-level methods are useful only part of the time.** The authors of the attribution-graph work report useful insight for about a quarter of the prompts they tried (secondary summary of the biology paper, [aiwiki](https://aiwiki.ai/wiki/biology_of_a_large_language_model)).

### 1C. How the remainder behaves as dictionaries grow

What the sources show:
- **SAE error approaches a constant floor**, not zero, as width grows ([arXiv 2410.14670](https://arxiv.org/pdf/2410.14670)).
- **Error compounds through the depth of a spliced model.** Perturbation fidelity decays layer by layer, and more so for the largest dictionaries ([methods](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)).
- **A sparse parameter decomposition recovers much less than its unmasked version.** It recovers 8% to 27% of pretraining compute when only the parts marked important run, against 82% when all parts run. The paper sets this next to about 10% for a 16M-latent SAE on one GPT-4 layer, and warns that comparisons across models may be confounded ([arXiv 2610.20748](https://arxiv.org/html/2610.20748), section 3.2).

Inference: on every published route, the remainder of a sparse, labeled map shrinks slowly and levels off. None of them reaches the size of numerical noise. Closing it is research the project would be doing itself, not an existing tool to apply.

### 1D. Is zero reachable, and a definition of complete that can be proven

**Zero is trivial on its own.**
- The model's own neurons are a dictionary with zero remainder.
- A replacement model with error terms set to cancel the gap is exact by construction.
- A parameter decomposition whose parts sum to the weights, with every part active, gives CE 2.72 against 2.71 (section 1B).

So "remainder zero" says nothing unless it is paired with how simple the explanation is.

**Definition proposed: complete at a level, for a stated distribution.** A level of the map is complete for a stated input distribution D when all four of the following hold.

1. **Exact ledger.** Every parameter and every activation at that level is assigned to exactly one named part, or to a single named residual part. Parts and residual sum exactly to the model, so nothing is unaccounted for. This can always be built, and it is checked by arithmetic.
2. **Residual at the floor.** Remove the residual part (replace it with its mean over D) and run the model. Its KL to the original model, computed from logits as the plan requires since Batch 14, is no larger than the model's own numerical floor. The floor is the KL between the same weights run in BF16 and in FP32 on D.
   - Because the floor is measured on the model itself, this is a proof criterion, not a claim.
   - The project already measures this kind of floor: identical weights in three packings scored 0.37 points apart.
3. **Size stated and minimal.** The map reports the description length it needed: number of parts, active parts per token, and bits for the labels. Completeness is always reported as a pair, residual against size, and "complete" means the smallest size at which item 2 holds.
4. **Every label tested by intervention.**
   - Each part's label predicts the effect of removing or scaling that part on held-out inputs from D.
   - The test is a pass or fail with a stated threshold: the share of predicted effects with the right sign and within a stated factor of the measured size.
   - The share of parts that pass is reported per layer, and a part that fails counts as residual.

**Which distribution.** D is not optional. A complete map exists only for a stated D. For this project D should be the project's corpus, plus the ten benchmarks' items, plus the reserve set. A map can be complete on D and still incomplete off D, and the definition says so.

### 1E. Design of the complete map of Qwen3-1.7B

| Level | Content | Method | Completeness measure | How claims are tested | Data |
|---|---|---|---|---|---|
| L0, file | Every tensor: name, shape, type, byte offset, hash | Header reader, no model run | All bytes accounted, with hashes. The parameter total closes exactly: 2,031,739,904 counting the separately stored head (`b15_counts.py`). | Re-reading reproduces identical hashes | The model files |
| L1, numerics | Per-layer error of BF16 against FP32 kernels; the KL floor | Run both precisions on D | The floor itself | Repeat across seeds and batch sizes | D |
| L2, parts | Per-layer dictionaries for MLP and attention, with a residual part per layer. Start from Llama Scope 2 at both widths; the open gap is refined by parameter decomposition run against the same layer. | Transcoders plus Lorsa, then parameter decomposition of the leftover | Per-layer variance unexplained, and the KL with that layer's residual removed (section 1D, item 2). Reported at 8x and 32x, so the effect of splitting is visible. | Seed agreement: train two seeds and match features with the Hungarian method. A part counts only when it appears in both seeds, or is merged into one that does. | Tokens from D; Llama Scope 2's own training data is not documented |
| L3, roles | A label per part, with evidence | Automated explanation, then detection and fuzzing scores, then hand checks on a stratified sample | Share of parts whose label passes detection above a stated score, per layer | The intervention test of section 1D, item 4 | Top and random activations on D |
| L4, wiring that holds for any input | Linear paths: residual, attention output-value, and products of decoders with encoders. Exact where the operation is linear or bilinear. | Weight products; virtual weights with their interference measured | For linear paths, exact. For paths through nonlinearities, the share of each edge's effect on D that the weight-only estimate predicts. | Ablate an edge and compare with the prediction | Weights, plus D for the nonlinear share |
| L5, wiring that depends on input | Query-key routing and the gating of MLP nonlinearities | Lorsa query-key tracing, per prompt | Share of attention-pattern variance explained by the traced query-key pairs | Patch query and key features | D |
| L6, behaviors | For every benchmark item, a graph for every generated answer token, not only the first | Complete-replacement attribution graphs, pruned at stated thresholds | Completeness and replacement scores per item. The pruning threshold is stated, because pruning to 0.8 alone drops completeness to about 0.70 in the published setting. | Perturbation experiments on a stratified sample of items | The ten benchmarks with thinking off, plus the reserve |
| L7, closure | The run of section 1D, item 2, on the whole model at once | Splice all levels and remove all residuals | Whole-model KL against the L1 floor | This is the proof step | D |

### 1F. Where the six-level definition is wrong, incomplete or unmeasurable

1. **Level 2, "every unit".**
   - Neurons are not where meaning sits. In the universality study, raw neurons correlate near zero across architectures, while SAE features correlate at 0.74 ([arXiv 2410.06672](https://arxiv.org/html/2410.06672v2)).
   - Fix: map dictionary parts, and keep neurons only as the ledger in L0 and L2.
2. **Level 3, roles of shared units.** How many roles there are depends on dictionary width (feature splitting) and seed (30% shared). Fix: the role catalogue is versioned by dictionary and reported at two widths, and a role counts only if it survives a second seed.
3. **Level 4, connections derived from the weights alone.**
   - This is exact only for linear and bilinear paths.
   - For parts joined through an elementwise nonlinearity, weight products pick up interference from features that never fire together. The published fix "is not a perfect solution" ([methods](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)).
   - Attention routing depends on the input by construction.
   - Fix: split the level into weight-exact paths and input-conditioned paths, each with its own coverage number (L4 and L5 above).
4. **Level 5, every behavior.** Answers on MBPP+, HumanEval+, MATH-500 and BFCL run to many tokens. A path per item has to be a path per generated token, or the map explains only the first step of each answer.
5. **Level 6, remainder zero.** Trivial on its own (section 1D). Fix: the residual-at-floor test, at a stated size.
6. **Missing: the numerical level** (BF16 rounding, RMSNorm, softmax, rotary positions). A 1-bit model's map differs from the parent's partly through kernels, not weights. That share has to be separated out or it will be blamed on conversion.
7. **Missing: the distribution.** Every activation-based level is complete only on a stated D (section 1D).
8. **Missing: the tokenizer and chat template.** These are part of the computation, and they differ between Qwen and LFM (section 3C).

### 1G. The cheapest first measurement

The run uses only public files and needs no training. It is a project task, since neither reviewer may run a model.

1. Load Qwen3-1.7B and the Llama Scope 2 replacement at 8x with top-k 64, and again at 32x with top-k 256.
2. On a fixed text set and on the ten benchmarks' prompts, report the following per layer and for the whole model:
   - variance unexplained, for each MLP and each attention layer, with only that layer replaced;
   - KL to the parent, computed from logits, and top-1 agreement, with every layer replaced (the full replacement);
   - the same numbers with error terms kept but frozen at their mean, which shows how much the residual carries;
   - the numerical floor: the parent in BF16 against FP32.
3. Generate attribution graphs for a stratified 100 of the benchmark items and record completeness and replacement scores.

This gives the project its first numbers for how far existing tools already get on Qwen3-1.7B. It also tests whether the published dictionaries are good enough to use as the measuring basis for item 2.

## 2. Item 2: using a map to convert, and to measure what conversion destroys

### 2A. Studies that track features through compression

| Study | Models | Compression | What was measured | Numbers | Limits |
|---|---|---|---|---|---|
| Duan ([arXiv 2606.03002](https://arxiv.org/html/2606.03002v2)) | Pythia-70M (layer 4), Gemma-2-2B (layer 12) | Round-to-nearest, per output channel, INT8 to INT4; matched-perplexity magnitude pruning as a comparison | Per-feature correlation of a frozen SAE's activations, full precision against quantized, on identical tokens. "Survived" means a correlation above 0.9. | Survival, Gemma: 99.09% at INT8, 81.26% at INT7, 51.30% at INT6, 27.72% at INT5, 12.40% at INT4. At INT6, sliding-window perplexity improves by 3.45% while half the features fall below 0.9. Survival is predictable from full-precision statistics (AUC 0.924 Pythia, 0.971 Gemma), with peak activation the strongest single predictor. Quantization and pruning damage the same features (Jaccard 0.79 to 0.86). | No causal tests; INT3 and below not tested; no GPTQ or training; one layer per model |
| Borobia et al. ([arXiv 2603.25325](https://arxiv.org/abs/2603.25325)) | Gemma 3 1B, Gemma 2 2B, Llama 3.2 1B | Magnitude and Wanda pruning, 0% to 60% | SAE features surviving, by firing rate | Abstract only: rare features survive best (rho = -1.0 in 11 of 17 conditions). Wanda preserves structure up to 3.7 times better than magnitude pruning. Geometric survival does not predict causal importance. | Body not read |
| Mechanistically interpreting compression in VLMs ([arXiv 2603.25035](https://arxiv.org/html/2603.25035v1)) | Vision-language models | INT4 quantization; 50% Wanda | Circuits and crosscoder features | Snippet only: pruning keeps circuit structure but rotates features; quantization changes circuits at a higher level but leaves surviving features better aligned | Not read beyond the snippet |
| What survives distillation ([arXiv 2610.37157](https://bytez.com/docs/arxiv/2610.37157/paper)) | GPT-2 against DistilGPT-2 | Removing layers | Two named circuits | Snippet only: the indirect-object circuit collapses (35.2% against 94.8% accuracy). The greater-than circuit survives at 87.7%, remapped from teacher layer 9 to student layer 4 (r = 0.945). | Not read beyond the snippet |
| Saying, not knowing ([arXiv 2610.04403](https://arxiv.org/pdf/2610.04403), already S-listed) | Includes LFM2-1.2B and LFM2-700M | Aggressive GGUF quantization | Writing a rare word, against defining it | LFM2-1.2B: inclusion falls from .95 to .92, definition from .72 to .51 | Read through the surfaced table only |

### 2B. Methods that use interpretability to guide compression or training

| Method | What it protects or matches | Results | Limits | Link |
|---|---|---|---|---|
| TaCQ | Keeps about 0.35% of weights in 16-bit. Each weight is scored as \|W\| · \|dL/dW\| · \|W_q − W\| on task data. | Llama-3-8B-Instruct at about 2.1 bits: GSM8K 36.11 against 20.12 for SliM-LLM and 2.86 for GPTQ; MMLU 49.19 against 34.84. At 3 bits the gap narrows (GSM8K 67.07 against 66.24). | The score is a first-order estimate of loss change, a saliency measure rather than a map. Keeping 16-bit weights is not allowed in this project's format. | [arXiv 2504.07389](https://arxiv.org/html/2504.07389v2) |
| Reasoning Circuit Distillation | Matches the logit change when each model's own reasoning circuit, found by edge attribution patching, is weakened | Abstract: beats strong distillation baselines on math and code | Body not read (section "Not read in full") | [arXiv 2612.03091](https://arxiv.org/abs/2612.03091) |
| Meta Circuit Distillation | Aligns transcoder attribution graphs of teacher and student with an optimal-transport loss | Abstract: consistent gains, largest under aggressive compression | Abstract only | [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/153589) |
| Qwen-Scope, sparse-feature-aware fine-tuning | Penalizes named SAE features during fine-tuning | Qwen3-1.7B-Base: Chinese code-switching falls from 0.81% to 0.22% | A narrow behavior, not compression | [arXiv 2605.11887](https://arxiv.org/abs/2605.11887) |

### 2C. Comparing a parent's map with a 1-bit model's map

There are three ways to compare. Each has a known failure mode.

1. **Frozen parent dictionary, read on both models.** This is Duan's method, and the cleanest.
   - Same basis, same tokens, a correlation per feature.
   - It measures whether the 1-bit model still writes the parent's directions.
   - It cannot see a feature the 1-bit model computes in a new direction, which training can produce. Such a feature reads as "destroyed" when it was moved.
2. **Crosscoder trained on both models.** It sees moved features and new ones.
   - Failure modes ([arXiv 2504.02922](https://arxiv.org/abs/2504.02922)): complete shrinkage, and latent decoupling, which misreads shared features as unique to one model.
   - Fix: BatchTopK training, plus Latent Scaling to check each latent's presence in each model.
3. **Separate dictionaries, then matching.** Hungarian matching on decoder cosine, or the max-correlation measure of the universality study ([arXiv 2410.06672](https://arxiv.org/html/2410.06672v2)). This is noisy at the same scale as the effect: two seeds on one model share only 30% of features at large width ([arXiv 2501.16615](https://arxiv.org/abs/2501.16615)). Any count of "lost features" has to be set against that seed baseline.

### 2D. Answer

**Will map-guided conversion beat conversion judged by output agreement alone?** Possibly, but nothing published shows it at 1 bit with training.
- The positive evidence is post-training quantization at 2 to 3 bits (TaCQ) and distillation (two circuit-matching papers, abstracts only).
- The negative evidence is that geometric feature survival does not predict causal importance (Borobia, abstract).
- A loss that protects a feature which does not matter spends capacity for nothing.

**The measure of "what was destroyed" the project should adopt:** survival weighted by importance.
1. For each parent feature f at each layer, compute the correlation c_f between its activation on the parent and on the 1-bit model, using the frozen parent dictionary on identical tokens.
2. Weight each feature by its logit influence on the reserve items, taken from the parent's attribution graphs (section 1E, L6).
3. Report the weighted share of influence carried by features with c_f below 0.9, per layer and per benchmark.
4. Alongside it, report the crosscoder count of features that moved, so that moved features are not counted as destroyed.
5. All counts are reported against the seed baseline.

**The cheapest experiment.** Two training runs, identical except for the loss, on tokens and steps already planned:
- one with KL to the parent (the plan's distillation);
- one with KL plus a feature-preservation term on 4 to 6 middle layers, using the frozen Llama Scope 2 transcoders (sum over features of influence weight × (parent activation − student activation)²).

The test is whether the second run raises retention on the reserve items by more than the project's noise floor of 0.37 points (pooled SD). Importance-weighted survival is reported for both. Running this needs only public dictionaries and existing training code.

**Erratum (consensus 16).** The 0.37 points is a between-packing spread on Pipette's separate configuration, not a measured noise floor of the project's ruler; the threshold for this test comes from paired repeated runs on the project's preregistered development panel. The same applies to the floor named in section 1D, item 2.

## 3. Item 3: mapping the LFM models, and new work since 8 December 2026

### 3A. Interpretability of recurrent, state-space, convolutional and hybrid models

| Work | Architecture | What it explains | Remainder | What breaks | Code |
|---|---|---|---|---|---|
| Towards Universality ([arXiv 2410.06672](https://arxiv.org/html/2410.06672v2)) | Mamba-130M against Pythia-160M | Residual SAE features across architectures; the induction circuit | Mean max-correlation from Pythia to Mamba is 0.74, against 0.76 for two Pythia seeds and 0.81 for two SAE seeds. Over 30% of features match above 0.95. Pythia layer l matches Mamba layer about 2l. | In Mamba, a token's information is written into the state one position late, done by the local convolution | OpenMOSS framework |
| Do transformer interpretability methods transfer to RNNs ([AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/34969)) | Mamba, RWKV | Steering, the tuned lens, eliciting latent knowledge | Abstract: most techniques transfer | Not read beyond the abstract | Not read |
| WriteSAE ([arXiv 2605.12770](https://arxiv.org/pdf/2605.12770)) | Gated DeltaNet (Qwen3.5-0.8B), DeltaNet, Mamba-2, RWKV-7 | Writes to the recurrent matrix state, as rank-1 parts | Validation error 2.2e-5 (0.8B). 32% dead features against 80% for a flat SAE. | Substitution is at chance on the 4B model, Mamba-2's logit formula fails (R² = -0.07), and RWKV is near chance. LFM is not covered. | [repository](https://github.com/JackYoung27/writesae) |

No interpretability study of LFM2 or LFM3 was found. The searches used were "LFM2 Liquid AI interpretability short convolution features circuits analysis" and "interpretability hybrid language model gated convolution LFM2 or Mamba sparse autoencoder transcoder state space", on 8 December 2026.

### 3B. LFM2's short convolution is an exact polynomial, which makes it easier to map than attention

Read in full from `transformers` `modeling_lfm2.py` (Lfm2ShortConv and Lfm2DecoderLayer):

- `in_proj` maps the normalized input u_t to three vectors B, C, x.
- The block computes h = B ⊙ x, then a depthwise causal convolution with kernel 3 (`conv_L_cache` = 3, no bias by default), then y = C ⊙ conv(h), then `out_proj`.

Written out per channel c, with readout rows b_c, c_c, x_c of `in_proj`, tap weights w_{j,c} and output column o_c:

y_t = Σ_c o_c (c_c · u_t) Σ_{j=0..2} w_{j,c} (b_c · u_{t−j}) (x_c · u_{t−j})

What follows from this:
- Every term is a product of three fixed linear readouts of the normalized inputs at positions t and t−j.
- The layer is a degree-3 polynomial in a 3-token window. It has no softmax, no elementwise nonlinearity and no hidden state that carries beyond two tokens.
- `b15_counts.py` counts 61,440 such terms across the 10 convolution layers of LFM2-1.2B (2,048 channels × 3 taps × 10). It also confirms the LFM2-1.2B parameter total of 1,170,340,608 from the config dimensions (feed-forward 8,192 after the auto-adjust, head dimension 64).

Inference:
- The convolution layers admit an exact decomposition from the weights alone, with zero remainder by construction, the same way bilinear MLPs do ([arXiv 2410.08417](https://arxiv.org/abs/2410.08417)).
- The polynomial does not make the layer readable. Its 61,440 terms are exact but not yet interpretable, and they still need a sparse, labeled basis on top. That basis can be built from the weights, not from activations, so for these layers the map's L4 is exact where it is only approximate for Qwen's MLPs.
- The 10 stacked convolution layers alone reach 21 tokens back. Anything longer passes through the 6 attention layers.

### 3C. Whether a Qwen3-1.7B map can transfer to the LFM models

- **The evidence says features largely transfer across architectures.** Mamba and Pythia match nearly as well as two Pythia seeds do (0.74 against 0.76). That study matched two models that share a tokenizer and training data ([arXiv 2410.06672](https://arxiv.org/html/2410.06672v2)).
- **A blind spot: Qwen3 and LFM do not share a tokenizer.** Vocabularies are 151,936 and 65,536 (LFM3's own tokenizer was checked in Batch 14). Correlating activations requires aligning them on character spans, not tokens. No published study was found that matched features across models with different tokenizers. The search behind this was the universality query above; it is not exhaustive.
- **What the transfer rule would need to say about maps:** a transfer is judged on behaviors (L6) and on importance-weighted feature survival (section 2D) measured within each model against its own parent. Matching parts across architectures is used only as a diagnostic, never as a pass criterion.

### 3D. What mapping LFM2 and LFM3 needs that Qwen does not

1. **Exact weight decomposition of the convolution layers** (section 3B). This replaces transcoders and Lorsa for those layers.
2. **Dictionaries for the attention layers trained from scratch.** No Llama Scope or Qwen-Scope equivalent exists for LFM.
   - LFM2-1.2B has 6 attention layers with 32 heads of dimension 64.
   - LFM3 adds sliding-window layers and a sigmoid gate per head. The gate is one more input-dependent multiplier, which goes in L5.
3. **A tokenizer-independent alignment** for any comparison with Qwen (section 3C).
4. **Tooling.** The explorer allows graph generation for four models, none of them LFM (allowlist `['gemma-2-2b','gemma-3-4b-it','qwen3-4b','qwen3-1.7b']`, quoted from a third-party source audit, [ai-inference investigation](https://github.com/alejandroJaramillo87/ai-inference/blob/b6402ab456f89dcdf15a8f5bafeebf26fb8ad9d0/docs/interp/investigations/neuronpedia_replacement_investigation.md)). LFM graphs need the project's own code.

### 3E. New work since 8 December 2026

Where the search went, on 8 December 2026:
- the arXiv cs.CL new listing for Tuesday 8 December, first 45 of 133 entries;
- the arXiv cs.LG new listing for the same day, first 59 entries;
- five web searches on 1-bit, ternary, binarization, SAE and quantization, and interpretability terms.

The listings were truncated by the fetch service, so this is not a complete scan.

| Date | Item | What it shows | Bearing on the plan |
|---|---|---|---|
| 8 Dec 2026 | arXiv 2612.08461, "Causally De-duplicated On-Policy Distillation" | Title only | Possibly bears on the on-policy distillation stage. Read before Batch 16. |
| 8 Dec 2026 | arXiv 2612.08430, trust-region constraint for continual self-distillation fine-tuning | Title only | Same |
| 2 Dec 2026 (before the window, found while searching) | arXiv 2612.03091, Reasoning Circuit Distillation | Abstract (section 2B) | Adds a circuit-matching loss candidate for item 2's experiment |

No new paper on 1-bit or ternary language models, or on interpretability under compression, was found in the window searched.

## 4. Probabilities

The "before" figures were written into the notes before any reading this batch.

| Goal | Before | After | Reason |
|---|---:|---:|---|
| LFM2-1.2B transfer within five points | 30% | 30% | Nothing this batch bears on whether the recipe transfers. The universality result concerns features, not retention. |
| LFM3-1.7B transfer within five points | 33% | 33% | Same |
| Qwen3-1.7B 1-bit reaches 90% | 37% | 37% | Map-guided protection is plausible: survival is predictable from full-precision statistics, and saliency-guided quantization nearly doubles GSM8K at 2 bits. But nothing tests it at 1 bit with training, and pure 1 bit cannot keep 16-bit weights. |
| Qwen3-1.7B 1-bit reaches 99% | 3% | 3% | Same |
| A map of Qwen3-1.7B meeting the definition in section 1D can be built | 20% | 10% | Every published route levels off well above the noise floor. The 67M parameter decomposition recovers 8% to 27% sparse. The 18-layer replacement agrees on the top token half the time. Error compounds with depth, and more so for larger dictionaries. The smallest existing complete replacement for this model is already four times its size. The ledger part of the definition (items 1 and 3) is certain to be buildable; the residual-at-floor part (item 2) for a sparse, labeled map is what sets the 10%. |

## 5. What the project should do differently

1. **Run the measurement in section 1G before any other map work.** It turns the first open question into numbers using only public files.
2. **Adopt the four-part definition of complete in section 1D, with D stated.** "Remainder zero" alone cannot be proven, because it is trivial.
3. **Make the exact ledger (L0, L2 residuals, L7) the backbone.** Every level then accounts for everything, the unexplained share is one named, measured number, and nothing is hidden. The owner's standard of no partially known quantities is met in the sense that the unknown is always measured and located, even while it is not yet zero.
4. **Use importance-weighted survival (section 2D) as the project's measure of what conversion destroyed**, beside benchmark retention. It catches damage that retention misses at matched perplexity.
5. **Run the two-arm loss experiment of section 2D** as the test of map-guided conversion.
6. **For the LFM models, decompose the convolution layers exactly from the weights** (section 3B). They are the most mappable part of those models, not the least.
7. **New idea: use the 1-bit format's own discreteness as a mapping aid.**
   - In the converted model every weight is a sign, so a part's weight footprint is a set of signs.
   - Comparing which parent parts depend on which sign flips gives a sign-level map of loss, which no full-precision study can produce.
   - This is untested and is offered as an idea, not a finding.

**Erratum (consensus 18).**

- Sections 1D (line 122) and 1G (lines 159 and 164) put the ten benchmarks' items into corpus D and into the first measurement. That is superseded: the ruler never enters D, labelling or selection (`../plans/shared-rules.md`, section 3, rule 1), and the first measurement's graphs and KL run on the project's own items (`batch-15-comparison.md`, section 8, item 2; `../plans/map-track.md`, step B4). Section 1E's L6 (line 134, every benchmark item's path) is map level 5: it runs only in step B10's separate audit context and never feeds D, labelling or selection (`../plans/shared-rules.md`, section 3, row R and rule 3; `../plans/map-track.md`, step B10).
- Line 106 is not an example of a zero remainder: with every part active the decomposition recovers 82.4% (line 81), so it does not belong in that list.
- Line 260: the vocabularies are Qwen3 151,936, LFM2 65,536 and LFM3 128,000 (LFM3's configuration). LFM3's `tokenizer.json` was not read in batch 14 (`batch-14-findings.md`, line 61), so it was not checked.
- See also the erratum in `batch-15-comparison.md` (consensus 18) for line 255.


## Erratum (consensus 19): section 2D reserve evidence

Section 2D is historical exploratory evidence only. Its reserve-derived importance weighting, tuning and selection instructions are superseded. Fit map-derived effects only on permitted D splits; train conversion on admitted T and its authorized teacher streams only; select on approved V_select and authorized D diagnostics only under the frozen task-specific rule. V_audit, R and H, and derivative feature labels, rankings, teacher outputs or per-item decisions from those contexts, never enter training or selection. H is opened only under its confirmation contract. Only the approved release ports described in shared-rules can leave an audit. This erratum does not prohibit map-guided training on independent admitted development/training material under A4.7. Together with the earlier 1D and 1G erratum, it identifies the correction for the affected historical citations, subject to independent reviewer acceptance.


## Erratum (consensus 20): the step named in the section 2D erratum

The consensus 19 erratum's last sentence permits map-guided training "under A4.7". Map-guided training is A4.6, the map-guided race, in `../plans/conversion-track.md`; A4.7 ("Toward 95% and 99%") has no map-guided arm. The sentence should read "under A4.6".


## Erratum (Repair 21 final archival pass): line 249

The gated short-convolution has two elementwise products, so it is nonlinear. It has no separate pointwise nonlinear activation function in the stated bias-free polynomial sublayer. Its degree-three expression is for the sublayer as a function of the normalized inputs; it does not make the entire residual block or input normalization polynomial.
