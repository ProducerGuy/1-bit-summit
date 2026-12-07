# 1 Bit Summit: Batch 12 recovery and completion addendum

7 December 2026. Independent reviewer. This document adds to Batch12.md; it does not silently replace the original source labels or change PLAN.md. No language model was loaded, trained or evaluated. Computations below concern published scalar observations, synthetic arrays, storage accounting and mathematical identities only.

## Not read in full

The original full-reading condition remains unmet. This pass recovered new primary material and inspected additional images and implementation paths. It is not an exhaustive certificate of the source registry. An accessible but unfinished file is not an access failure. An image not actually rendered is not an inspected figure. The following table records the *delta* from Batch12.md §§3 and 5E–5G; all obligations not expressly closed here survive. New numerical observations from partially read sources are evidence leads to verify, not grounds for a strict-binary performance claim. No owner action requested.

| Asset | Reading status and actual recovery route | Remaining |
|---|---|---|
| S34 Sigma-delta sampler | Read in part: versioned arXiv HTML/PDF v1; unversioned PDF resolves v2; v2 HTML; public SD-SA repository, LLM README and selected core implementation lines | Full 54-page image audit, all proofs, complete code and run artifacts |
| S145 Nemotron Bolt | Read in part: original arXiv v1 plus NVIDIA author-hosted 19-page PDF, bibliography and relevant tables | Separately promised appendix not located; no claim it cannot exist |
| Small-model Bolt companion | Read in part: arXiv 2611.20771, Figure 1 actual and selected text | Remaining sections, figures, exact paired evaluation and code |
| LFM3 report | Read in part: unversioned PDF actual page images 17,19,24, plus HTML and previous Batch12 figures | Remaining figures and full §§3,5,6,7/A/B audit |
| S22 FPTQuant | Read in part: unversioned PDF Figure 2 actual page image | Other figures, full paper and code |
| S191 Displacement Is Not Direction | Read in part: actual appendix page 11, Tables 9–11, previous main figures | Remaining appendix/code and underlying internal data |
| S184 ARB supplement | Read in part: ICLR primary PDF text and newly located OpenReview attachment text via fragment URL | Actual supplementary figure images not retrieved; all implementation provenance not closed |
| S185 Quamba2 | Read in part: repository gitlinks, complete .gitmodules, public submodule roots | Exact pinned submodule source trees and main implementation not fully audited |
| llama.cpp | Read in part: primary pinned-prefix LFM3 converter, text/vision/audio branches; earlier quantizer/base sections | Complete line-by-line quantizer and base audit; pin full SHA |
| HF tokenizer and weights | Read in part: actual LFM3 tokenizer_config JSON in blob viewer; three actual model pointer records | Entire tokenizer.json and actual Safetensors headers; no inferred manifest substituted |
| S12 LFM2 technical report | Read in part: versioned HTML text; tested PDF and pinned HF mirror | Actual figure images and full source/code audit |
| Project research queue and whole repository | Not read queue: raw refs/heads and GitHub contents API routes in this pass, previous raw/blob/CDN/tree failures | Exact §6 and all project research-document claims at pinned HEAD |
| S7/S9/S14/S15/S17/S23/S33/S36/S44/S52/S55/S61/S71/S74/S75/S135/S136/S137/S155/S169/S47/S24/S51 and Comprehensive Evaluation | Prior partial reads remain partial unless expressly extended below | Uninspected figures, remaining proofs, data and code; no full-reading credit from opening a PDF |

## 0. Scope and prior probabilities

Before this recovery pass: LFM2 transfer 40%; LFM3 transfer 35%; Qwen strict 90% 40%; strict 99% 5%. These are the fixed Batch12 judgments, conditional on an established useful Qwen formula for transfer. A newly accessible paper, implementation or figure is not by itself an observed improvement in the target metric. No training cost or time is a reason to reject a research direction.

Recovery principle: identify the source object and its version first. Treat paper text, rendered figure, source file, repository tree, binary tensor header, experiment log and reproduction as distinct assets. Opening one does not prove the others were inspected. Prefer exact version URLs, authors' distribution channels, conference archives, alternate primary HTML, public code trees, raw source paths, immutable model pointers and documented metadata mechanisms. Local DNS tests on public hosts failed, and no HTTP proxy was configured. The web reader still successfully opened many of those sources. Consequently local DNS failure is not a justification to stop searching for an alternate web-readable object.

## 1. S34 recovered: Sigma-delta sampler and released low-bit optimizer

### 1A. The actual access correction

Read in part, primary files. The prior unversioned PDF failure is superseded by successful access to [v1 PDF](https://arxiv.org/pdf/2610.22621v1), [v1 HTML](https://arxiv.org/html/2610.22621v1), [current PDF](https://arxiv.org/pdf/2610.22621) and [v2 HTML](https://arxiv.org/html/2610.22621v2). The unversioned publication served v2, dated November 11, 2026. The versioned HTML is especially useful for equations and supplementary tables. The v1 availability wording promised code upon acceptance; v2 gives a public release: [aimlab-wustl/SD-SA](https://github.com/aimlab-wustl/SD-SA). The repository tree exposes an LLM implementation. This is a real acquisition, not another link to a paper abstract. Exact repo release timestamp relative to November 15 has not been established. Mark as an older shortcut discovered now, not definitely newly released in the Batch12 window.

Actual [LLM README](https://raw.githubusercontent.com/aimlab-wustl/SD-SA/main/llm/README.md), 167 lines; [core LLM implementation](https://raw.githubusercontent.com/aimlab-wustl/SD-SA/main/llm/matmulfreellm/mmfreelm/ops/fusedbitnet.py), 1,140 lines; [vision implementation](https://raw.githubusercontent.com/aimlab-wustl/SD-SA/main/sdsampler/sa_layers.py), 1,018 lines. LLM core excerpts examined at lines 1–100, approximately 748 onward, 909–1073 and 1095–1135. Repository root MIT; the LLM README identifies derivative components under MIT and Apache-2.0; preserve their individual notices. The raw LLM training-loop candidate `llm/flame/flame/train.py` failed and tree traversal was incomplete. PDF figure screenshots on versioned pages 13–15 and current pages 13–14 failed; direct HTML figure asset attempt `https://arxiv.org/html/2610.22621v1/Figures/fig4.png` failed. Numerical tables below are text-layer readings, not fabricated visual observations. Full source reading not certified.

### 1B. The most relevant published experiment

The v2 supplementary Table S5 reports continuing pretraining of an already ternary model identified in the paper as 0.13B parameters, for 100 steps. README references `ridger/MMfreeLM-370M`; the difference must be resolved by the checkpoint and parameter manifests before treating the command as an exact reproduction. The published held-out losses are:

| Update rule | Initial loss | Final loss | Change | Final PPL / initial PPL (if natural-log token CE) |
|---|---:|---:|---:|---:|
| STE | 3.1721 | 3.1644 | -0.0077 | 0.99233 |
| SA cap 1e-5 | 3.1951 | 3.0800 | -0.1151 | 0.89128 |
| SA cap 1e-4 | 3.1950 | 3.0241 | -0.1709 | 0.84291 |
| SA cap 1e-3 | 3.1951 | 3.0913 | -0.1038 | 0.90141 |
| SA cap 1e-1 | 3.1950 | 7.1105 | +3.9155 | 50.17415 |

The formula for a PPL ratio is exp(final CE minus initial CE), provided loss is token-averaged natural-log CE. The difference-in-differences between cap 1e-4 and STE is -0.1709 - (-0.0077) = -0.1632 nats. The final loss difference is -0.1403 nats, hence exp(-0.1403) approximately 0.8691. Initial losses are not identical; do not claim identical starting logits or interpret final differences alone as a controlled causal effect. At cap 1e-1 the endpoint deteriorates severely: a direct reason to test update rates as a scientific variable, not to assume more discrete changes improve conversion. This experiment is already-ternary continued training, not conversion of a dense Qwen parent, and reports no ten-benchmark retention. It is also not a paired BF16-to-strict-binary experiment.

Supplementary Table S4 provides from-scratch tail-100 training-loss summaries:

| Model scale | Uncapped | Cap 1e-1 | Cap 1e-2 | Cap 1e-3 |
|---|---:|---:|---:|---:|
| 370M |6.7011|6.1271|6.1819|6.4544|
| 1.3B |6.5612|6.1921|not transcribed|5.9684|
| 2.7B |not transcribed|6.6201|not transcribed|5.9846|

Do not fill missing cells from neighboring scales. The preference changes with scale and task: e.g., 370M favors the higher cap among displayed endpoints, while the larger models favor the lower cap. These are not comparable to the previous held-out-loss table. Architecture, batch and continuous parameter fractions differ. Reported discrete counts are 308.3M/1.233B/2.538B (82.4%/90.3%/93.9% of parameters). Remaining parameters are continuous, and the underlying discrete alphabet is ternary. The paper uses FP32 for the fair STE comparison. All these facts preclude an exact-format record.

Supplementary Table S3 provides settings worth carrying into a reproducible comparator: initial temperature 2; schedule T0/(1+n/tau), tau=0.5; T-squared feedback; warmup 20; beta EMA .95; threshold time constant 10,000; rho schedule .2 to .7; adaptive clipping parameters .3 and .99. The public README includes paired stochastic/deterministic cap settings, continued-training seed 42, a 100-step command, sequence length 1024 and two batch/accumulation factors of 8. Multiplying these gives 6,553,600 nominal token slots for one such effective batch stream over 100 steps; world size, actual nonpadding positions, repeated data and token accounting must be established before calling this the actual token budget. Do not infer a complete train recipe from those command fragments.

### 1C. What the released code actually does

Source: [fusedbitnet.py](https://raw.githubusercontent.com/aimlab-wustl/SD-SA/main/llm/matmulfreellm/mmfreelm/ops/fusedbitnet.py), cited regions above. The activation quantizer uses per-token 8-bit scaling. The weight quantizer uses a tensor absmean to produce ternary weights. In the direct discrete path, two boolean state buffers form an effective difference. The forward sends the effective weight to the fused norm-linear path without reapplying the weight quantizer. The code also updates `self.weight.data` by copying into its dtype (around lines 1014–1017). Thus the claimed discrete-state memory arithmetic does not automatically equal allocated training memory; the implementation can retain a dense tensor holding discrete-valued weights. Distinguish state representation, gradient storage, optimizer state, actual allocated memory and exported model bytes. This is not an argument against the algorithm.

The deterministic update cap constructs an integer quota from a fraction times the element count and takes a top-k threshold, then compares with >= (roughly lines 950–959). Equal-magnitude signals at the threshold can admit more than k coordinates. Exact synthetic example: four candidate magnitudes [1,1,1,1] with k=1 give threshold 1; all four satisfy >=1. A cap on stochastic probability is not an exact count cap either. If strict cardinality is intended, enforce deterministic index-based tie breaking or select precisely k indexed candidates with reproducible tie resolution. At small tensors, floor(fraction*N) can be zero; define behavior at zero rather than assume a uniform change rate across parameter classes.

Two on/off mask updates are separately selected; actual change of the ternary difference is not equal to the sum of component updates. Simultaneous flips of both bits can cancel or change the signed difference by two depending on their previous states. Count actual discrete symbol changes via `old_effective != new_effective` after the update, and separately count component flips, magnitude changes and per-tensor scale changes. A one-bit conversion can represent sign flips with a single boolean state; there is no ternary zero state. Code counters cannot be transplanted without this distinction.

### 1D. Independent mathematical audit: feedback and changing scale

The direct implementation contains scale-aware feedback and temperature-dependent feedback weighting. Its comments distinguish the unweighted telescoping case. The following is an independent algebraic check rather than a new theorem attributed to the authors.

Let z_t be the effective quantized scalar at step t, c_t the feedback coefficient, and g_t the integrated driving signal. Consider one of the difference-state accumulator conventions with factor 1/2:

    omega_t = omega_(t-1) + g_t - 0.5*c_t*(z_t-z_(t-1)).

Summing from 1 to n gives

    omega_n-omega_0 = sum(g_t) - 0.5*sum(c_t*(z_t-z_(t-1))).

If c is constant, the second sum is c*(z_n-z_0). If c varies, discrete summation by parts instead gives

    sum(c_t*(z_t-z_(t-1)))
      = c_n*z_n - c_1*z_0 + sum_{t=1}^{n-1}((c_t-c_(t+1))*z_t).

The extra path-dependent term need not vanish. Do not invoke an unweighted telescoping bound unchanged after using T^2 feedback. A related issue in a strict binary row group is z_t=a_t*b_t, b_t in {-1,+1}. The exact change is a_t*b_t-a_(t-1)*b_(t-1), not a_t*(b_t-b_(t-1)) when the scale changes. With unchanged signs a change in a still changes the effective weight. On a flip at fixed scale the jump is ±2a. Hence both the feedback convention and scale precision matter. For deployment-faithful experiments use the exact rounded FP16 stored scale in z_t and separate optimization of any latent scale from exported-codec behavior. A proposed adaptation could have one accumulator per sign and independently update group scales, but convergence and ability preservation under this restricted codebook are unresolved. No theoretical guarantee from the ternary method is transferred automatically.

## 2. LFM3 technical report: additional actual figures and text-model constraints

Read in part, [unversioned PDF](https://arxiv.org/pdf/2612.00514) and [versioned HTML](https://arxiv.org/html/2612.00514v1). Versioned PDF text opened but image calls failed. The unversioned PDF produced actual images of printed pages 17,19,24. Batch12 already covered other architecture figures and Table 28; this section records new observations only. Page indices are zero-based in image requests, so printed page 17 is request 16.

### 2A. Figure 9, printed page 17: training stages

Seen in image. This is a stage diagram with annotated amounts and context lengths, not a measured retention plot. Blocks read: 15T web plus synthetic text at 4K context; 3T code/math/science at 4K; 3T agentic at 32K; 500B at 128K; 50B at 256K. Sum 15+3+3+0.5+0.05 = 21.55T, consistent with an approximately 22T account. The last three sum 3.55T. These labels do not establish the exact token accounting of any proposed Summit conversion corpus. Context extension and agentic training explain why text-only conversion diagnostics should not implicitly assume all inputs are short independent completion sequences.

### 2B. Figure 10, printed page 19: post-training flow

Seen in image. Base → supervised fine-tuning → mixed RL → multi-teacher on-policy distillation (MOPD) → agentic RL. Six teachers branch from the mixed-RL stage rather than from the original base. This is a graph of training provenance, not evidence that a single teacher or stage is sufficient. The source's Table 9 text provides two SFT schedules. Full mixture: 296 sources, 46M samples/epoch, five epochs, 64K/128K contexts, 1.31T tokens including padding, 12.6M batch tokens, peak LR 1.8e-5. HQ mixture: 155 sources, 13M samples/epoch, four epochs, 192K contexts, 437B tokens, 15.7M batch tokens, LR 2e-5 to 1e-7. Record padding and token slots separately; multiplying examples by a nominal maximum sequence length would badly misstate the actual training exposure.

Report text says repetition loops declined from 20.5% to .4%; eight of nine reported tasks improved, mean gain 5.76, and AIME response length fell from 31,561 to 12,254. Relative loop-rate reduction (20.5-.4)/20.5=98.05%; AIME length reduction (31561-12254)/31561=61.17%. These concern post-training behavior, not strict weight conversion. They motivate monitoring runaway generation and response length independently of next-token fidelity. Do not present these as thinking-off benchmark scores.

### 2C. Figure 11, printed page 24: response length is stage-dependent

Seen in image. Vertical axis mean response length in tokens, ticks 0/4K/8K/12K. Four bars annotated 8.2K,7.4K,9.6K,9.9K. Consecutive relative changes are -9.76%, +29.73%, +3.125%. The changes agree with the paper's stage narrative. These are rounded reported values, not independently sampled lengths. A fixed maximum output length can change which stage appears strongest; preserve length distribution and truncation fractions in evaluation. It is especially important not to substitute a thinking-on benchmark for the thinking-off ruler.

### 2D. Section 6 text and evaluation implications

Primary text read in part. LFM3 uses XML-style tool syntax. The reasoning-off prompt can prefill an empty thinking block, but the report does not assert perfect behavioral compliance. Prior reasoning may be removed from subsequent context; deferred tools can appear via `additional_tools`. Native template handling must therefore be preserved even when the scientific objective is no reasoning output. The reported recommended sampling differs by domain, e.g. chat temperature .1/top-k 50/repetition penalty 1.1 versus mathematics temperature 1/top-p .95/top-k 20. These are author recommendations, not a mandate to change the frozen Summit evaluator. Freeze per-task settings, native tokenizer/template version, stop conditions, parsing rules and reasoning compliance; publish deviation diagnostics. A Qwen template pasted onto LFM is not recipe transfer under the intended rule.

## 3. S22 FPTQuant: actual Figure 2, not merely its caption

Read in part, [primary PDF](https://arxiv.org/pdf/2506.04985), printed page 5 (zero-based image request 4). Actual image opened. The panels show activation extrema over token positions 0–500 (ticks every 100) in FFN intermediate activations for Llama3.2-3B-it, excluding BOS. Blue minima and orange maxima are separate curves. Approximate extrema from the displayed axes:

| Panel | Negative extent | Positive extent | Printed kurtosis |
|---|---:|---:|---:|
| (a), block 0 | -4.8 | 1.7 |3128|
| (b), block 1 | -6.5 | 2.4 |2278|
| (c), dynamic S_n | -38 |34 |544|

Relative kurtosis reduction from (b) to (c) = (2278-544)/2278 = 76.12%. Absolute plotted extrema are larger in (c), not smaller. The figure uses different y-axis ranges, so a reduced peak appearance in pixel space is not comparable in original units. The figure supports a reduction of relative concentration/outlier statistic, not a blanket assertion of reduced absolute activations. Other figures and full code remain unread. Dynamic rescaling at inference is a separate track in Summit unless an exact offline reparameterization is demonstrated. Even homogeneous rescaling through RMSNorm needs to account for epsilon: RMSNorm(cx)=cx/sqrt(c^2 mean(x^2)+epsilon) for positive c, which generally differs from RMSNorm(x) for nonzero epsilon. The epsilon must be compensated where mathematically permitted; no approximate equivalence counts as exact folding.

## 4. S191: reproducible 69-artifact rank audit

### 4A. Appendix pages and cohort reconstruction

Read in part, [primary paper](https://arxiv.org/pdf/2606.19558), printed pages 11 and 12, actual page images. The previous batch inspected selected main figures; this pass adds the actual appendix data tables. Table 9 identifies the internal validation data: 1,662 Qwen and 1,364 Devstral scored samples; median response lengths 174 and 168 tokens; tool-bearing samples 9.3% and 20.8%; Qwen thinking samples 24.8%, Devstral thinking fraction not reported. These are neither our exact ten-task suite nor a strictly thinking-off cohort. The underlying internal corpus is not released in the paper. Prompt-level losses are not provided by the aggregate model table. This prevents exact reproduction of all bootstrap and per-prompt routing experiments from the published table alone. Public GGUF releases are named in Tables 11–12. No artifact was downloaded or evaluated.

The 28 rows of Table 11 and 41 of Table 12 were manually transcribed from the actual printed images into `batch12_addendum_support/s191_table11_12_transcribed.csv` (69 numeric rows, source order and zone retained). This is a derived transcription, not authors' raw data. The associated standard-library script `checks.py` calculates average ranks for ties, then ordinary Pearson correlation of those rank vectors. For any vector x, rank_i = count(x_j < x_i) + (count(x_j = x_i)+1)/2. Spearman rho = corr(rank(KLD),rank(composite)). There are ties because the published observations are rounded. The source uses thresholds .064 (Qwen) and .027 (Devstral); first 17 and 16 rows respectively lie in the silent zones. Check results:

| Cohort | Number | Recomputed rho from printed values | Paper's rho |
|---|---:|---:|---:|
| Qwen overall |28|-0.72055|-0.72|
| Qwen silent |17|-0.01722|0.00|
| Qwen lossy |11|-0.80823|-0.80|
| Devstral overall |41|-0.86120|-0.86|
| Devstral silent |16|-0.21191|-0.24|
| Devstral lossy |25|-0.94476|-0.94|

The differences in the silent zone are small and compatible with printed rounding/ties, not a demonstrated error in the source. The manuscript's actual full-precision observations are needed to reproduce its exact ranks. This is a much more specific check than stating that the abstract reports a weak relationship. It confirms that strong negative aggregate correlations can coexist with very poor local ranking.

### 4B. The actual uncertainty, and what the table can check

Appendix Table 10 reports model-level bootstrap intervals (10,000 resamples). Transcribed values below are published intervals, not recomputed CIs. This pass does not replicate resampling from the original unrounded data.

| Quantity | Qwen rho (95% CI) | Devstral rho (95% CI) |
|---|---|---|
| All quantizations, score vs KLD |-.72 [-.89,-.39]|-.86 [-.95,-.68]|
| KLD-defined silent subset |.00 [-.53,.54]|-.24 [-.63,.33]|
| Lossy subset |-.80 [-1,-.29]|-.94 [-.99,-.81]|
| Score-defined silent subset |-.07 [-.55,.47]|-.23 [-.63,.29]|
| Silent-zone disagreement volume |.94 [.75,1]|.55 [.01,.88]|
| Partial correlation controlling volume |-.35 [-.75,.32]|-.20 [-.61,.47]|

The broad intervals matter. Near-zero point estimates are not a proof that a metric has zero predictive value, nor a proof of equivalence. The effect-size resolution of these cohorts is limited by the actual number of models and heterogeneity of quantizers. They also contain much larger parents than Qwen3-1.7B and mixed effective widths. Do not use the number of tokens as the independent count of recipe-level observations.

### 4C. A direct selector regret diagnostic from the actual printed rows

In the Qwen silent subset, KLD ranges .0082–.0582, composite .707–.731. Selecting the smallest KLD yields composite .724; the highest displayed composite is .731, a .7 raw score-point difference. In Devstral, KLD .0008–.0266, composite .690–.711. The lowest-KLD model yields .696; best composite .711, a 1.5 raw score-point difference. These are retrospective point regrets conditional on these published rounded samples, not guaranteed regret bounds on new models. The full lossy subset ranges are .654–.721 and .089–.698. A gross failure discriminator can look impressive precisely because of those broad ranges. It need not distinguish two credible models within the same format.

For Summit's U3, propose a precise diagnostic on protected recipe-development candidates: predefine the same-format, same-parent decision set and measure selector regret relative to a prespecified reference selector or held-out outcome rank, including uncertainty from independent training runs and sampled items. Report both ranking and pairwise decisions at the actual 5-point retention increment. Do not fit a silent-zone threshold on confirmation data or select the best benchmark after seeing it. The score-defined subset is a useful retrospective robustness diagnostic but cannot be used as a prospective selector without access to the outcomes. An acceptable gross-failure filter can coexist with a separate selector that is not yet validated. The existing 135M pilot and four-bit QAD study remain insufficient to close the project-specific gate. This is a methodological recommendation from the reconstruction, not a newly established strict binary result.

## 5. Code, tokenizer and tensor metadata recovery

### 5A. llama.cpp vision/audio source: what is actually in the converter

Read in part, [conversion/lfm3.py at 0e4e925](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/conversion/lfm3.py), 568 lines. Inspected text and multimodal ranges 1–52, 179–241, 268–324, 350–404, 441–498 and 516–568. This expands the vision/audio audit in Batch12; it does not close the requested whole-file audit of `src/llama-quant.cpp` and `conversion/base.py`. The short SHA resolves source text, but the full commit ID has not been independently obtained. Source must ultimately be pinned to the full hash and matching GGUF mappings.

Vision conversion explicitly uses F16 for patch weights and F32 for a spatial-convolution path needed by the CUDA depthwise implementation. The temporal patch path separates two temporal slices. The multimodal projector has norm, linear, GELU, linear structure. Video configuration emits fps 2, minimum frame count 4, temporal patch size 2, minimum pixels 4096, maximum pixels 25165824 and maximum frames 768; an omni configuration changes the maximum to 384. These are metadata/implementation constants, not measured capability claims. The exceptions are reasons to distinguish runtime eligibility from the abstract text codec.

Audio handling is separate from the text artifact. The text converter filters names beginning with `encoder.`, `mlp.`, `codebook_embedding.`, `depth_embeddings.`, `depth_linear.`, `depthformer.`, `mask_embedding`, `model.codebook_embedding.` and `model.depth_decoder.` in relevant classes; it strips architecture prefixes. This is not evidence that such tensors are missing from a text-only checkpoint or that omitted audio tensors are legitimate exceptions to a strict text model. The audio conversion includes levels [8,7,6,6], 12 quantizers, quantizer dimension 256, encoder dimension 512, FFT 1280, hop 320, stack 6, decoder window 30 and sample rate 24000. It maps depthformer weights and a separate audio codec path, with convolution squeezing where required. Audio RoPE base 1e6, bidirectional depthformer and no sandwich norm in that path are separate architecture choices. Omni mapping adds renames. Never treat these source branches as actual entries in the LFM3-1.7B text model tensor header.

Important implication: define the model scope from the actual input checkpoint manifest, not from all tensor names supported by a generic multimodal converter. A text-only strict artifact has to count every learned text parameter, including tied vocabulary, convolutions, gates and gains, regardless of whether upstream runtime can encode them. Multimodal weights present only in other checkpoints are neither counted nor treated as compressed by the text result. A physically encoded artifact with runtime dequantization for a supported operation is a distinct deployment claim from a native binary kernel. Current stock exceptions in earlier quantizer audit still stand.

### 5B. Quamba2: exact gitlink prefixes instead of moving branches

Read in part, [main repository](https://github.com/enyac-group/Quamba), [complete .gitmodules](https://github.com/enyac-group/Quamba/blob/main/.gitmodules) and [3rdparty tree](https://github.com/enyac-group/Quamba/tree/main/3rdparty). The latter actually returned the pinned gitlinks, not merely names from README. Public root of the fork [enyac-group/mamba](https://github.com/enyac-group/mamba) also opens. The following prefixes and remotes were observed:

| Submodule | Gitlink prefix | Public repo route |
|---|---|---|
| Megatron-LM |7ee599a|https://github.com/NVIDIA/Megatron-LM|
| cutlass |bbe579a|https://github.com/NVIDIA/cutlass|
| fast-hadamard-transform |d1a56ee|https://github.com/Dao-AILab/fast-hadamard-transform|
| lm-evaluation-harness |4600d6b|https://github.com/EleutherAI/lm-evaluation-harness|
| mamba |40218e3|https://github.com/enyac-group/mamba|

The mamba submodule's declared SSH transport can be replaced by the corresponding public HTTPS repository for reading; no account/key needed for a public read. Do not read the current default branch and attribute it to an older gitlink. Complete submodule source trees, exact full SHAs and the complete main Quamba2 training/runtime call graph remain obligations. The Hadamard submodule is specifically worth checking for inference-time transformations before any format equivalence claim; its presence is not proof that every Quamba path uses it.

### 5C. LFM3 tokenizer configuration actually read in full

**Read in full from the primary file as rendered in its repository blob viewer**, [tokenizer_config.json](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/tokenizer_config.json), 1.55 KB, commit prefix 40ebe0a, displayed JSON lines 257–310. This closes the semantic reading of this particular config file only; original bytes and hash were not downloaded. Earlier raw and resolve failures are not evidence that the configuration itself is unreadable. The complete tokenizer.json remains unacquired. Observed fields: backend tokenizers, class TokenizersBackend; BOS `<|startoftext|>`, EOS `<|im_end|>`, padding `<|pad|>`, image `<|image|>`, video `<|video|>`, audio `<|audio|>`, audio output `<|audio_out|>`, vision start/end markers, empty extra_special_tokens. The model_max_length is an approximately 10^30 sentinel and not a physical supported context limit. Do not confuse it with the model config's actual maximum context.

The response parser is part of this config: default assistant role, anchor for assistant role start, separate reasoning field bracketed by think tags, repeating XML-inline tool calls, function names and parameter value parsing with whitespace stripping explicitly disabled, and a final content field ending at the EOS marker. It transforms the parsed name and arguments into the function record structure. This is direct evidence for using native parsing and retaining whitespace-sensitive tool arguments and code. There is no vocabulary table or token-ID mapping in this file. It cannot prove what IDs the markers occupy, whether an extra token is indivisible, or that the vocabulary/merges are unchanged from LFM2. That requires tokenizer.json, the native template and actual fixture tests later. No tokenizer was instantiated or model loaded in this reading pass.

### 5D. Model pointers: verified identities, not header contents

Read in part from the three primary file pages: [LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/model.safetensors), [LFM2-350M](https://huggingface.co/LiquidAI/LFM2-350M/blob/main/model.safetensors), [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/model.safetensors). Actual displayed LFS SHA256 identifiers:

| Model | Displayed file size | SHA256 identifier |
|---|---:|---|
| LFM2-1.2B |2.34 GB|60fef6ef4481c533ce7427793bed50200b55b3c68d0d00c52bc56f207a9acecd|
| LFM2-350M |709 MB|387638dc889ff1a1395c3c2ab9605211e4c7e16f2d375361dd4e423b909a254e|
| LFM3-1.7B |3.46 GB|135922caef64e81e52af88ede8b7c3ddaa9d6da220a9737fb3065275dbfb4330|

These were read from the repository pointers, not computed by hashing downloaded weights. The displayed Safetensors tensor table did not expose the requested entries. Expanded metadata requests failed. Raw tokenizer JSON and resolve-with-download alternatives failed. Direct local network DNS failed. A binary metadata-only read remains the correct acquisition, not a reconstructed config-derived tensor list. The first eight bytes contain a little-endian header length; a second bounded range retrieves the header JSON; validate HTTP 206 and exact Content-Range, byte lengths, tensor dtype, offsets, shape product, duplicate or overlapping ranges and total payload bounds. Never accidentally accept a full gigabyte body when a server ignores the range. Compare the header to the displayed revision and pointer; do not claim a full SHA match from reading only the header. Existing header utility from Batch11 is relevant. No actual names, shapes or dtypes from these headers are claimed recovered.

### 5E. Subsequent exact submodule recovery

Following the actual gitlinks in §5B, not guessing the revisions, recovered all five full identifiers:

- [Megatron-LM 7ee599a25ca15f042c1087176b73ebddb0566d02](https://github.com/NVIDIA/Megatron-LM/tree/7ee599a25ca15f042c1087176b73ebddb0566d02): exact URL exposed; tree request failed.
- [cutlass bbe579a9e3beb6ea6626d9227ec32d0dae119a49](https://github.com/NVIDIA/cutlass/tree/bbe579a9e3beb6ea6626d9227ec32d0dae119a49): exact pinned tree opened.
- [fast-hadamard-transform d1a56eee9d502e67faacf61b7b947180d66b32a0](https://github.com/Dao-AILab/fast-hadamard-transform/tree/d1a56eee9d502e67faacf61b7b947180d66b32a0): exact pinned tree opened; candidate raw interface path `fast_hadamard_transform/fast_hadamard_transform_interface.py` failed.
- [lm-evaluation-harness 4600d6bf73ba2cf7037ae7feada03315839ef185](https://github.com/EleutherAI/lm-evaluation-harness/tree/4600d6bf73ba2cf7037ae7feada03315839ef185): exact pinned tree opened.
- [mamba 40218e353f2a3645c127c5bf7c5edc2392900599](https://github.com/enyac-group/mamba/tree/40218e353f2a3645c127c5bf7c5edc2392900599): exact pinned fork tree opened; [actual Mamba2 module](https://raw.githubusercontent.com/enyac-group/mamba/40218e353f2a3645c127c5bf7c5edc2392900599/mamba_ssm/modules/mamba2.py) opened as 365 lines of text, beginning and constructor inspected.

Mamba2's constructor explicitly separates input projection, convolution, state dimension, SSM dimension, groups, heads and gated normalization. Its input projection width is 2*d_inner + 2*ngroups*d_state + nheads, with a possible sharded projection. Defaults include state128, conv4, expansion2, head dimension64, optional SSM subdimension and gated RMSNorm. These are source defaults, not the actual Quamba model configuration. Actual Quamba-specific replacements, scale layouts, state/cache arithmetic and kernel callers remain to be traced; neither the presence of the fork nor the constructor proves its quantized behavior. The exact gitlinks are nevertheless enough to remove ambiguity over which external revisions should be audited. Do not count five accessible trees as five fully read codebases.

## 6. NVIDIA Bolt: alternate primary route and a genuinely new small-model result

### 6A. S145 missing appendix, revised acquisition diagnosis

Read in part. In addition to [arXiv PDF](https://arxiv.org/pdf/2610.33039), [v1 HTML](https://arxiv.org/html/2610.33039v1), the version history, author page search and failed v2 HTML candidate, an actual [NVIDIA-hosted PDF](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-Technical-Report.pdf) opened. See also [author landing page](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Bolt-24GB/). It has 19 pages; the relevant training-data table is on printed page 14, and the publication ends with bibliography on page 19. Table 3 refers to additional data-split details in an appendix that is not included in this copy either. The separate appendix is not located. Screenshot of the author-hosted last page failed; the page count and terminal bibliography are primary text-layer observations. No fabricated appendix is supplied. This is materially different from being unable to open the entire paper. The alternate author file supports the inference that the public copies available in this pass omit the promised material, not that no additional file can exist. Search terms included exact title and model identifier, appendix, supplement, author's site and arXiv revisions. The unresolved link is specifically the split-detail appendix, not the main paper.

The primary Table 3 training-domain counts concern the speculative drafter; total prompts 6,324,762 across 12 domains. The reported 7.55M responses, 19.14B input tokens, 14.06B supervised tokens are likewise drafter data. Do not transplant those quantities into the main target model's QAT/distillation prescription. Reported acceptance lengths 4.736 to 4.681 greedy and 4.288 to 4.248 sampled compare a drafting configuration, not a strict binary target's benchmark retention. This corrects the potential category error of treating the drafting budget as the low-bit target budget. The 74B mixed MoE result remains outside the strict same-parent small-model experiment. Missing appendix details cannot be supplied by another model's table.

### 6B. New source: Nemotron 3.5 Bolt E4B 4GB

Read in part from [arXiv:2611.20771](https://arxiv.org/pdf/2611.20771), 18 pages, header date October 23 but arXiv publication November 16, 2026. Distinguish document date and publication date. Actual Figure 1 and Table 5 page images inspected. Add this source to the discovery register if absent from pinned PLAN, rather than confuse it with S145. Author PDF candidate failed; arXiv original worked. Complete figure/implementation/data audit outstanding.

The model is further post-trained from Gemma4-E4B-it. It includes both reasoning and non-reasoning samples during post-training. Its Q4_K_M deployment uses roughly one million tokens of RL rollouts from the selected BF16 checkpoint for importance matrix calibration. This is an unusually relevant separate observation about calibration distribution in small conversational agents, but a four-bit PTQ result after full-precision post-training, not strict binary conversion. The target parent is not Qwen3-1.7B.

Figure 1 plots average of six conversational benchmarks vs first-token latency; x axis 0–1200 ms in 200-ms ticks; y axis approximate 25–85 score. The Bolt point is approximately 70.2 near 295 ms. Approximate other readings: Gemma4 E4B 63.2 near 290 ms; Qwen3.5-4B 59.1 near 277 ms; Gemma4 E2B 52.1 near 146 ms; Qwen3.5-2B 48.0 near 120 ms. The larger 26B point is around 72.8 at 577 ms, 27B around 67 at 1090 ms. These are visual estimates of positions and labels, not raw timing logs. The local measurements use RTX 5090, Q4_K_M and approximately 3,000/50 input/output tokens. Different parent capabilities and architectures confound any pure quantizer comparison. Six-task figure mean is not Table 5's 21-task mean.

Table 5, printed page 9, actual image, reports four quantization variants of the same Bolt BF16 checkpoint. Transcribed row arrays and arithmetic are in `checks.py`. Unweighted arithmetic means across all 21 printed tasks:

| Variant | Mean | Difference vs ordinary Q4_K_M |
|---|---:|---:|
| Q4_K_M with imatrix |63.58333|+2.57762|
| Q4_K_M without imatrix |61.00571|0|
| IQ4_XS |62.05095|+1.04524|
| IQ4_NL |62.87952|+1.87381|

The imatrix variant wins 18/21 against ordinary Q4_K_M. In the overlapping task names BFCL-v3, 67.31 vs 64.32; IFBench 64.00 vs 59.79. It loses in RoleMRC (79.12 vs 80.36), IHEval (82.40 vs 83.50) and AgentIF (22.95 vs 24.33). IQ4_NL even exceeds the imatrix variant on BFCL-v3 (67.68 vs 67.31), illustrating why a single benchmark and average can prefer different candidates. The table explicitly uses reasoning mode except EQ-Bench v3, RoleBench Custom and RULER. No comparison to the exact Summit non-thinking ten-task parent is justified. Do not report 63.58/61.01 as parent retention: the denominator there is already a quantized variant. The observed mean supports investigating checkpoint-native rollout calibration as a separate arm, with protected evaluation prompts excluded. It does not validate that a 4-bit imatrix procedure can simply be reused at 1 bit.

## 7. S51: a substantially expanded official version recovered

### 7A. Source identification and access

Read in part from [NeurIPS 2024 official proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0e956681b04ac126679e8c7dd706b2e-Abstract-Conference.html), [44-page conference PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/e0e956681b04ac126679e8c7dd706b2e-Paper-Conference.pdf), and earlier [26-page arXiv v1](https://arxiv.org/pdf/2407.09141). The final conference version is a much larger primary document than the preprint consulted in Batch12, and actual printed page 23 rendered. This recovers primary appendix material inaccessible in the earlier image route. The official [separate supplemental ZIP](https://proceedings.neurips.cc/paper_files/paper/2024/file/e0e956681b04ac126679e8c7dd706b2e-Supplemental-Conference.zip) is identified but retrieval failed; two other conference screenshot requests (printed pages 28 and 33) failed. Alternate [OpenReview document](https://openreview.net/attachment?id=QVG7j29Sta&name=pdf#page=40) and publisher-hosted copies were located through search; no claim to have downloaded or visually checked every page. The conference checklist states that the authors relied on existing public tools and did not require private code, but does not itself provide a separately verified runnable author evaluation release. The ZIP contents remain unknown. The checklist also says no significance intervals were given. Its explanation concerning deterministic decoding does not eliminate sample-to-sample generalization uncertainty. Nothing here licenses replacing independent confirmation with point estimates.

### 7B. Appendix Table 25 actual image and interpretation

Printed page 23 shows the fraction of questions affected by 0,1,2,3,4,5,6 schemes as 84.0,7.7,4.2,2.5,1.1,.3, approximately zero percent, and corresponding top-margin summaries .73,.23,.14,.10,.06,.06, approximately zero. Rows sum 99.8% due rounding. Approximately 16% of questions are affected by at least one scheme. Using printed rows, E[number of schemes changing answer] = (1*7.7+2*4.2+3*2.5+4*1.1+5*.3)/100=.295. This is a per-question multiplicity, not 29.5% of questions uniquely damaged. If all six schemes are compared on the same items, the average marginal affected fraction is .295/6≈4.92%; not a claim that every scheme has that rate. The top-margin relationship suggests low-margin decisions are vulnerable, but the partition uses observed flips; it is a retrospective stratification. A prospective classifier needs a threshold fixed before the outcome is known, test calibration, and separate accuracy/flip uncertainty.

Table 26 on the same image shows pairwise overlap coefficients .50 (BnB W8A8 vs BnB W4A4), .39 (BnB W8A8 vs GPTQ W4A16), and .44 (BnB W4A4 vs GPTQ W4A16). These are the paper's overlap metric, not necessarily Jaccard indices. They establish incomplete overlap, not complementary independent errors or an ensemble improvement guarantee. Table 27 reports correct/wrong top margins by model and task. For example Llama2-7B chat MMLU .715/.493, HellaSwag .097/.043, ARC Easy .112/.018, ARC Challenge .042/.039. The scales are radically task-dependent; a universal raw margin threshold would need separate validation. The source text's MMLU KL-vs-flip rank correlation .981 measures agreement between two distance quantities. It does not contradict S191's weak local correlation of KL and downstream score. Different estimands are involved.

Independent derivation: let L be the proportion parent-correct/student-wrong and G parent-wrong/student-correct, measured on the same binary-scored items. Accuracy difference Δ=G-L and flip rate F=G+L. Then L=(F-Δ)/2, G=(F+Δ)/2 and F≥|Δ|. On a hypothetical 100-item fixture where parent and student both achieve 60%, but 10 original successes are lost and 10 failures are corrected, retention is 100% while F=20%. Thus scalar retention cannot certify behavioral identity; conversely large F does not necessarily imply poor scalar retention. The project should preserve both, with correct-to-wrong loss and wrong-to-correct gain individually reported, not allow an added metric to secretly redefine the ten-task ruler. For code, tool use and structured output with fractional scoring, exact correctness flips must be defined separately from answer string mismatch. Model-wise and item-wise confidence intervals should reflect their respective sampling levels. This conclusion follows from the identity, not a claim that an unread appendix proves the strict-binary gate.

## 8. Additional acquisition ledger and explicit remaining obligations

### 8A. ARB supplement: independent primary attachment route found

Read in part. The [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/file/ea5ffdf7da91256ecd2770f9fd2dade9-Supplemental-Conference.pdf) provides the text recovered in Batch11. The [OpenReview original attachment with page fragment](https://openreview.net/attachment?id=ZU8OdDLTts&name=supplementary_material#page=18) also returned a 3,742-line PDF text representation. The same address without fragment presented an access challenge in the initial attempt. This is an actual alternate primary reading route, including appendix sections F–I, not a new binary download. The fragment route does not cause the screenshot service to gain access to the underlying PDF: image requests for zero-based pages 15 and 16 failed, as did the earlier proceedings figure page attempts (15,16,17,22,23). Local binary download of the conference PDF also failed. The requested distribution-shift, column-error and binarization-parameter figures remain not seen in this pass. Prior storage formulas and adaptation derivation in Batch11 are not repeated. A future rendered public PDF view must actually expose the images before the visual task is closed. No assertion that a public browser cannot open them.

### 8B. LFM2 report: additional mirror search

Read in part, [author arXiv HTML](https://arxiv.org/html/2511.23404v1). Both unversioned and v1 PDF routes failed in this pass. A search for the exact title and filename found a mirror path in an independent HF repository: [pinned PDF candidate](https://huggingface.co/VoltageVagabond/spam-classifier-liquid/resolve/f2d58193cbb3249417a3715797025aa17daab994/docs/references/papers/LFM2_TechReport.pdf). This route also failed. The mirror's identity cannot be certified without the bytes; do not cite it as the authoritative paper or claim an inspected figure from its index. HTML text remains available. Actual figure pages still outstanding. The developer obligation is to inspect the original rendered figures via a functioning primary route or verified mirror, not infer numeric values from captions.

### 8C. Unresolved code and academic material

The following are **unfinished**, not certified blocked. Primary URLs and initial attempts are retained in Batch12 §5E. This list makes the unresolved work explicit without reprinting earlier evidence or attributing access failure to files that have already opened.

| Source | Remaining actual work after this addendum |
|---|---|
| S7 [2504.12285](https://arxiv.org/pdf/2504.12285), S9 [2402.11295](https://arxiv.org/pdf/2402.11295) | Remaining figures, proofs, code, training artifacts |
| S14 [1906.03830](https://arxiv.org/pdf/1906.03830), S15 [1401.3420](https://arxiv.org/pdf/1401.3420), S17 [2202.10788](https://arxiv.org/pdf/2202.10788) | Remaining visual/proof audits and actual implementation provenance |
| S22 [2506.04985](https://arxiv.org/pdf/2506.04985) | Fig2 checked here, remaining figures and code |
| S23 [2611.07233](https://arxiv.org/pdf/2611.07233), S33 [2611.20384](https://arxiv.org/pdf/2611.20384) | Reopened S23 PDF, screenshot p3 failed; S33 earlier failed screenshots, remaining figures/proofs/code |
| S34 [2610.22621v2](https://arxiv.org/html/2610.22621v2) | Recovered code and tables, full image/proof/code audit open |
| S36 [2505.11076](https://arxiv.org/pdf/2505.11076), S44 [2609.01587](https://arxiv.org/pdf/2609.01587), S52 [2606.26650](https://arxiv.org/pdf/2606.26650), S55 [2001.02786](https://arxiv.org/pdf/2001.02786), S61 [2503.16870](https://arxiv.org/pdf/2503.16870) | No fresh full completion; previous partial findings only |
| S71 [2609.09867v2](https://arxiv.org/pdf/2609.09867v2) | Versioned PDF text opens, figure page rendering still failed, exact revision figures and code open |
| S74 [2605.29756](https://arxiv.org/pdf/2605.29756), S75 [2608.06564v5](https://arxiv.org/pdf/2608.06564v5) | Previous corrections and nine S75 figure images retained, complete proofs/implementation open |
| S135 [2211.03741](https://arxiv.org/pdf/2211.03741), S136 [2510.03275](https://arxiv.org/pdf/2510.03275), S137 [2609.06161](https://arxiv.org/pdf/2609.06161), S155 [2605.00422](https://arxiv.org/pdf/2605.00422), S169 [2407.12327](https://arxiv.org/pdf/2407.12327) | Previous partial images/text only, remaining visual and code audit |
| S47 [2502.02631](https://arxiv.org/pdf/2502.02631), S24 [2408.01803](https://arxiv.org/pdf/2408.01803) | Requested figures already checked in Batch12, full source/code not closed |
| Comprehensive Evaluation [2402.16775](https://arxiv.org/pdf/2402.16775) | PDF reopened, screenshot p19 failed; remaining figures, actual code and full reconciliation open |
| S191 [2606.19558](https://arxiv.org/pdf/2606.19558), S51 [conference PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/e0e956681b04ac126679e8c7dd706b2e-Paper-Conference.pdf) | Actual appendix images and arithmetic extended here, full code/data and remaining appendices not closed |
| llama.cpp [quantizer](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/src/llama-quant.cpp), [base](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/conversion/base.py) | These accessible files still need complete line audits; do not characterize as access blocks |
| Quamba2 [repository](https://github.com/enyac-group/Quamba) | Five exact submodule hashes recovered, four exact trees opened; complete main/submodule code reading not closed |
| LFM3 [report](https://arxiv.org/pdf/2612.00514), [tokenizer.json](https://huggingface.co/LiquidAI/LFM3-1.7B/resolve/main/tokenizer.json) | Actual additional report figures and complete rendered tokenizer config recovered, remaining report figures/sections and full vocab JSON outstanding |
| Three actual Safetensors headers | Pointer identities verified, actual metadata bytes still not obtained |
| Project queue raw (`../research-queue.md`), contents API (`../research-queue.md`) | Both attempts failed; no pinned full PLAN/queue/research-document comparison certified |

The recovery did not exhaust every theoretically possible public route, and does not label the residual sources universally inaccessible. Previous PrismML PDFs, Pipette and international patent gaps were not specifically reopened in this addendum; their earlier acquisition status remains. No request for owner assistance, forms, credentials, payment or model execution. Concrete additional routes used here: versioned arXiv v1/v2 vs unversioned, exact publication-page figure images, official proceedings (NeurIPS and ICLR), alternate OpenReview attachment fragment, author-hosted NVIDIA report, a pinned HF mirror, actual GitHub gitlinks to full commit IDs, correct raw code paths, actual HF file viewer in place of failed raw URLs. The user should not have to treat every item in this table as a download task. Accessible but unfinished readings remain reviewer obligations.

## 9. Claim-level amendments and probabilities

| Project locus | Proposed amendment or status |
|---|---|
| Announced code register §6 / S34 | Public SD-SA implementation now exists, actual core file accessed. Do not mark trainer fully reproduced. Pin repository revision and resolve CPT checkpoint identity. |
| U3 / S191 | Add independent reproduction of rank results from 69 printed rows. Local rank failure is a selector-validation warning, not proof that KL cannot be useful in the strict regime. |
| U3 / S51 | Update source reference to official 44-page version; distinguish displacement from correctness direction and preserve paired item transitions. |
| LFM architecture/codec and transfer | Record actual native parser fields and multimodal converter exclusions, not inferred headers. Freeze text checkpoint scope and native templates before transfer. |
| S22 activation shaping | Clarify lower kurtosis versus greater absolute extrema in Fig2. Inference dynamic scaling is not automatically offline-exact. |
| S145 | Main report obtainable from author; missing appendix specifically unresolved, do not use drafter training data as target recipe. |
| New sources | Consider E4B 4GB report arXiv 2611.20771 and released S34 implementation. No precise duplicate check against inaccessible current queue. |
| Whole repository | All statements not covered by inspected PLAN snapshot and prior crosswalk remain not checkable; no claim of complete audit. |

| Proposition | Before | After |
|---|---:|---:|
| Frozen Qwen formula transfers to LFM2-1.2B within five points |40%|40%|
| Same for LFM3-1.7B |35%|35%|
| Strict Qwen3-1.7B achieves 90% retention |40%|40%|
| Strict Qwen3-1.7B achieves 99% retention |5%|5%|

Unchanged because this pass recovers source access, improves candidate implementation specifications, and independently checks reported numerical data, but does not establish a qualifying new strict conversion endpoint, confirmed selector or target transfer. The S34 training result is on an already ternary checkpoint with continuous exceptions; the additional small-model Bolt result is four-bit and mostly reasoning-on; the S191/S51 cohorts are different models and measurement protocols. The probabilities are subjective judgments, not confidence intervals. They are not lowered because reading or training is difficult.

## 10. What should change in the experiment design

1. Add a discrete-state direct optimizer candidate derived from S34, with exact strict binary signs and g128 FP16 scales, no inference-time side vectors. Distinguish deterministic exact quotas from stochastic expected rates. Record actual flips, scale changes, and tensor-wise update fractions. Compare against STE under a common frozen objective and initial artifact. This is a proposed candidate, not a claim of superiority.
2. Audit feedback on actual dequantized weights after scale rounding, including variable feedback factors. A proof for constant coefficients cannot justify a variable-temperature algorithm without the extra term.
3. Require held-out selector regret, pairwise ranking and failure-filter separation; report correctness gains and losses individually alongside scalar retention. Do not silently replace the ten-task scoreboard with a distance metric.
4. Use actual checkpoint-native generated-prefix calibration as a distinct, preregistered candidate against held-out text and teacher-prefix arms. Ensure the target evaluation corpus never enters the generation/calibration pool. The four-bit Bolt result is a reason to test this, not a guarantee at one bit.
5. Separate text model scope, actual header/codec, framework conversion, and inference kernel claims. A converter's supported tensor names do not prove that a checkpoint contains them, and exceptions must not disappear from accounting.
6. Treat every cited source as versioned assets, not just a URL. Preserve separate statuses for full primary text, actual figure images, complete source code, data, and independent reproduction. The current audit provides concrete new evidence but does not meet the exhaustive backlog criterion. Do not mark Batch12 closed.

Supporting files: `batch12_addendum_support/checks.py`, `checks.txt`, and `s191_table11_12_transcribed.csv`. All computations in the script ran without loading a model. The CSV is a manual numeric transcription from two actual published page images, not a downloaded original dataset. No image crops are included because the remote screenshot service exposed the images for visual inspection but did not yield locally saved source bytes in this pass. The source PDFs and source code are linked above rather than misrepresented as bundled downloads.
