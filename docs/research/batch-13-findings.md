# Batch 13, first reviewer

Items: A, code that is public and unread, and code announced and not released; B, the files the tests stand on, and sources still read in part; C, whether a cheap measure can choose between 1-bit recipes, and new work since 1 December 2026. Brief: `docs/research/batch-13-prompt.md`. Probabilities before reading: LFM2 30%, LFM3 33%, Qwen 90% 37%, Qwen 99% 3%.

## Not read in full

- **Safetensors headers of Qwen3-1.7B, LFM2-1.2B and LFM3-1.7B, LFM3's `tokenizer.json`, and the rollout dataset's files.** The workspace cannot reach the model host (its proxy refuses the host for this session), and the host's file viewer declines to display files of this size. Read instead: Qwen3-1.7B's file tree, `config.json` and `model.safetensors.index.json` through the host's file view. Route still open: allowing the model host for this session, which needs the project owner (section 8).
- **Pipette's LFM2.5-1.2B rows.** The results data is behind a bot check that only a browser passes (batch 12). Route: the owner's browser, once (section 8).
- **Figures** of the LFM2 and LFM3 reports, FPTQuant, ARB-LLM's supplement and the listed S-numbers: no route to pixels from here, unchanged.
- **SD-SA**: `config_manager.py`, the Muon optimizer, the normalization kernels and the vendored attention library were not read; `data.py` was searched (a generic token-packing loader); the sampler class, the layer's feedback code, the tuning guide, the pair runner, the training loop's SA hooks, the flip recorder and all twelve configurations were.
- **Quamba**: `qMamba2.py`, `qMambaLayer.py`, `qLinearLayer.py`, the kernels and the five pinned submodule trees were not read; the embedding quantizer, the reordering code and the model configuration path were.
- **llama.cpp**: `llama-quant.cpp` (3,891 lines) was read where it decides eligibility, fallback, tied detection, output and embedding types, the importance-matrix rule and type locking; its target-size allocator (about lines 900 to 3,130) was searched, not read line by line: it runs only on a target bits-per-weight request and never names Q1_0 or PQ1_0. `conversion/base.py` (3,606) was read for type choice, forced F32 tensors, tied output and the Hadamard metadata; `conversion/lfm3.py` was read whole for the text model, not its vision and audio branches.
- **The on-policy distillation repository**: the `verl` patch (4,209 lines) was read in its loss and configuration hunks, not its agent loop, rollout server or tests; reward functions, data builders and evaluation scripts were not read. Read: README, method documents, the two Qwen3-1.7B configurations, the launch scripts' loss settings, the EdgeRazor patch's module-copy and reload hunks, and upstream EdgeRazor at the pinned commit (`f48a299`) for tying, export, the straight-through estimator, the ternary rule, the 1.88-bit row layout and the confidence-weighted KL.
- **The Bolt E4B companion (arXiv 2611.20771)** is the same report as the author-hosted file read in batch 12's recovery; its post-training sections were not read and bear on a 4B model's post-training, not on conversion.
- **Papers** were read through the fetch tool's account of each page, in parts where long; the parts are named in section 4. The proxy-metrics paper, K2P and the survey were read to their ends.

## 1. Summary

- **Two "not released" entries were false.** The on-policy distillation code behind idea I14 (arXiv 2609.26708) has been public since 23 September 2026 (`MingZwhy/QAOPD`), with checkpoints of Qwen3-1.7B at 1.88 and 2.79 bits. With batch 12's S34 finding, two of the queue's six watched items were already out. The other four were checked again: CAT-Q's training code, BitDistill's, BinaryLLM's, the PRISM article's and QDA's are still not released; ThinkBit's code was not found. Section 2D.
- **Qwen3-1.7B's published checkpoint stores the output matrix separately.** Its configuration says the embedding is tied, but `model.safetensors.index.json` maps `lm_head.weight` to its own file (622 MB, exactly one 151,936 x 2,048 BF16 matrix). Transformers 4.x ties the head to the embedding; current transformers ties them only if the two stored matrices are equal, and otherwise keeps both and warns; llama.cpp's converter writes the stored head as a separate output tensor. llama.cpp's own files of the model carry the separate head (their sizes match the untied count), and `llama-quantize` then treats the model as untied: a Q1_0 run gives the embedding 1 bit and the separate head 6 bits. If the two matrices differ, the parent scored in one stack is not the parent in the other. Whether they differ is one byte comparison, waiting on access to the model host. Section 3A.
- **The released 1.88-bit Qwen3-1.7B trained one tied matrix.** Upstream EdgeRazor re-ties the embedding and head after quantizing modules and exports the shared matrix with the head's 4-bit values; its 4-bit rows are every eighth output row, not chosen by importance; an accidental duplicate run measured same-setting noise at plus or minus 3.3 GSM8K points. Section 2D.
- **llama.cpp's Q1_0, read in code.**
  - Block: 18 bytes, an FP16 scale equal to the group's mean absolute value, then 128 sign bits, least significant first; a weight of exactly zero becomes +scale.
  - An importance matrix has no effect on Q1_0.
  - Upstream has no fallback for a width that is not a multiple of 128; PrismML's fork falls back to pq1_0.
  - A tied embedding becomes Q6_K unless an output type is forced.
  - Short-convolution kernels are never quantized.
  - On CPU, activations are rounded to 8 bits per 32 before the dot product; on Metal, they stay in floating point.
  - Section 2C.
- **SD-SA's own tuning guide contradicts its paper on the cap.**
  - The paper's table S5 has cap 1e-4 best after 100 steps on a 370M model.
  - The repository's guide reports a 20-step pilot on the same model where 1e-4 loses to straight-through training and 1e-5 is "the only setting that has ever beaten" it.
  - The guide also records an uncapped run flipping 85% of weights on step 1, after which deterministic flips stop for good.
  - Section 2A.
- **Quamba2's embedding result rests on an untied pair and a signed-maximum scale.** Its code unties a tied embedding and head before quantizing them separately, and scales embedding rows by their signed maximum, not their absolute maximum. Its head is quantized per group of 128 with GPTQ available, its embedding per row by rounding. The plan's "4 points lost from a 4-bit embedding at 130M and 370M, nothing from a 4-bit head" compares those two procedures, not the two roles. Section 2B.
- **U3: five studies add to the answer, none at 1 bit.**
  - Across 18 models, top-1 agreement with expert traces, weighted against frequent tokens, is the strongest single proxy; mean cross-entropy on web text ranks at 0.36.
  - Among students distilled from different teachers, validation forward KL ranks generative accuracy at 0.44 and validation loss at 0.15.
  - Distillation reshapes the per-token loss so that mean and median cross-entropy disagree on which checkpoint is best.
  - Final-answer agreement with a teacher picked the best of close candidates in 23 of 24 sets, and the size of the reserved item set decided the selection noise (3.11 points lost with 20 items, 1.08 with 80).
  - At about 2.7 bits the damage showed in the 99th percentile of per-token KL, not the median.
  - Section 4.
- **New since 1 December 2026.** A survey of quantization (3 December) and BitState (1 December); neither changes the plan. Section 4D.
- **Probabilities after this batch**: LFM2 30%, LFM3 33%, Qwen 90% 37%, Qwen 99% 3%. Section 5.

## 2. Item A, code

### 2A. SD-SA, the sigma-delta sampler (S34)

Repository `aimlab-wustl/SD-SA`, commit 7053850 of 29 October 2026, read in a local clone.

| What | Where | Finding |
|---|---|---|
| Supported mode | `fusedbitnet.py`, `enable_sa` | Ternary only; any other mode raises. Binary exists only in the vision ancestor |
| Scale | Same, setup and `sa_effective_weight` | One FP32 scale per output row, trained by AdamW; the effective weight uses the scale's absolute value, so a negative scale is folded, not turned into a sign change |
| Start | `reset_sa_state_from_weight`; the pair runner's `ste_align_sa` | Per-row absmean rounding; the pair runner instead fills every row with one per-tensor absmean |
| Excluded | Pair runner, `sa_skip_lm_head`, target list | Output head and embedding stay in floating point |
| Optimizer | `train.py` hooks | Discrete weights are flagged and excluded from AdamW; the anneal step runs after the optimizer step |
| Known issue (README) | Pair runner | The sampler's start computes the absmean in FP32, the straight-through path in BF16. The difference of about 2.5e-3 in scale flips about 0.2% of codes and puts the two arms' step-0 losses 0.023 nats apart |
| Precision trap (README) | Configs | A `dtype` key makes the library build BF16 parameters with no FP32 master copy |

The tuning guide (`INSTRUCTIONS/HP_TUNING.md`), whole:

- **Uncapped run, 12 layers by 768.** Step 1 flips 85% of 84.6M ternary weights. Deterministic flips are zero from step 25 on. Loss rises above its own start and ends at 7.55, against 6.54 for straight-through training.
- **370M continued pretraining, 20 steps.** Held-out cross-entropy:
  - straight-through training 3.15994;
  - cap 1e-5 3.14591 (-0.014);
  - cap 1e-4 3.18754 (+0.028).
- **A cap is a fraction of each layer's size.** The same fraction is a different number of flips per layer shape. What transfers is the flips-per-step regime that worked, about 2,000 per step over 144 layers at 370M.
- **Loss cannot show a frozen backbone.** Deterministic flips falling to zero is the signal that the scales are training around frozen signs.
- **The guide's acceptance rule is fixed in advance.** A candidate counts only if both its mean gap and its last-100-steps gap against straight-through training are below zero.

Two contradictions:

- **The cap.**
  - The paper's table S5 (100 steps, 370M) has cap 1e-4 best: held-out 3.0241 against straight-through 3.1644.
  - The guide's 20-step pilot has 1e-4 worse than straight-through.
  - The repository does not reconcile the two.
- **The configuration files.** The guide says the shipped 370M, 1.3B and 2.7B configurations pin a temperature decay of 5.0. All nine pin 0.5.

In Qwen3-1.7B's shapes, a cap of 1e-5 allows int(size x 1e-5) deterministic flips per matrix per step: 41 for a query or output projection, 20 for a key or value projection, 125 for each feed-forward matrix, 497 per layer, 13,916 over 28 layers and 3,111 for the embedding, 17,027 in all, with stochastic flips held to the same per-weight probability. The repository's `verify_sampler.py` checks only that one step on a 64 by 64 layer leaves ternary values; nothing tests the cap, ties or the feedback numerically.

- **The noise-shaping feedback waits.** In the layer code (`fusedbitnet.py`), the accumulator integrates the raw gradient alone for the first 1% of the run's steps, then subtracts the quantization error scaled by the squared temperature. The comment gives the reason: the feedback is a weight displacement while the input is a gradient, the squared temperature barely damps it at the start (about 0.83 on step 1), and residue injected then stays in the accumulator for the rest of the run. Sigma-delta, one shared accumulator and the squared-temperature scaling are all on by default. Discrete weights are excluded from AdamW and from gradient clipping.

For the project: a binary form would need one state per weight, group scales, the tied embedding included and a cap stated as flips per layer per step. A conversion run is short, so the 1% warm-up would be a few steps; it is a setting to carry over, not to assume. The FP32-against-BF16 start is a second instance of the export lesson already in C141.

### 2B. Quamba2 (S185)

Repository `enyac-group/Quamba`, commit c474646 of 18 June 2025. Its five submodules are pinned at:

- Megatron-LM 7ee599a;
- cutlass bbe579a;
- fast-hadamard-transform d1a56ee;
- lm-evaluation-harness 4600d6b;
- mamba 40218e3, declared over SSH.

- **Tied pair untied.** `configure_model` clones the head, folds the final norm's gain into it, applies a Hadamard to both, and recreates the head as a new parameter "to untie lm_head and embedding". The two are then quantized separately: the embedding with `W4O16Embedding` or `W8O16Embedding`, the head as a 4-bit or 8-bit linear layer.
- **Embedding scale.**
  - The 4-bit embedding scale per row is the row's signed maximum divided by 8, with zero point 8. The representable range is the negative of that maximum to 0.875 of it. The 8-bit version divides the signed maximum by 127.
  - On synthetic rows this clips 0.5% of values of a Gaussian row and lowers its error below a symmetric absolute-maximum rule (0.113 against 0.153 relative). It clips a heavy negative tail where one exists.
  - Its effect on the published figure is not determined.
- **Reordering.**
  - Channels are sorted within each head, and heads are clustered within each group, calibrated on 512 Pile samples.
  - The permutation is applied to the input projection's outputs, the convolution, the state parameters, the grouped norm and the output projection's inputs. It is exact and never crosses a norm group.
  - A hardcoded channel grouping is left in the code but unused.

- **Head against embedding.** The 4-bit head (`W4A16B16O16Linear.from_fp16`) is quantized per group of 128 along its input, with GPTQ group scales when GPTQ ran, after the final norm is folded in and a Hadamard applied. The 4-bit embedding is quantized per row, one FP16 scale for the whole row, by rounding with the signed-maximum scale.

For the project: the batch 10 reading, that a 4-bit embedding costs about 4 points at 130M and 370M while a 4-bit output matrix costs nothing, compares two different quantizers, per-row rounding against groups of 128 with GPTQ, on an untied pair. The gap cannot be put down to the role of the matrix.

### 2C. llama.cpp and PrismML's fork

Upstream `ggml-org/llama.cpp` at 5f44d5c (8 December 2026) and `PrismML-Eng/llama.cpp` at d22d403 (7 December 2026), read in local sparse clones.

| Question | Answer | Where |
|---|---|---|
| Byte layout | `block_q1_0`: FP16 `d`, then 16 bytes of signs, bit j of byte j/8 for weight j; bit 1 means x >= 0 | `ggml-common.h` |
| Scale | `d` = sum of absolute values / 128, summed in order (the Python packer matches the order); dequantized weight = bit ? d : -d | `ggml-quants.c`, `gguf-py/gguf/quants.py` |
| Importance matrix | Ignored by `quantize_q1_0` | `ggml-quants.c` |
| Converter | No `q1_0` output type; Q1_0 files come from `llama-quantize` or a custom writer | `convert_hf_to_gguf.py` |
| Width not a multiple of 128 | Upstream: no fallback, quantization stops with an error. Fork: falls back to PQ1_0, the same codec at 64 | `llama-quant.cpp`, both |
| Tied embedding | Treated as the output tensor; becomes Q6_K for a Q1_0 file unless `--output-tensor-type` is given | `llama-quant.cpp` |
| Never quantized | 1-D tensors, `*_norm.weight`, `ssm_conv1d`, `shortconv.conv.weight` (LFM short convolutions) | `llama-quant.cpp` |
| CPU arithmetic | Q1_0 times Q8_0: activations rounded to 8 bits per 32 | `ggml-cpu.c`, ARM `quants.c` |
| Metal arithmetic | Signs against floating-point activations | `mul_mv.metal`, `dequantize.h` |
| Fork's Q1_0 quantizer | Byte-identical to upstream | `diff` of both files |
| Tied detection | A model counts as tied only if it has no output tensor; a Qwen3-1.7B file converted from its checkpoint has one, so a Q1_0 run gives the embedding Q1_0 and the separate output Q6_K | `llama-quant.cpp`, `init_quantize_state_counters` |
| Importance matrix required | Only for IQ1, IQ2, IQ3_XXS and Q2_K in Q2_K_S files; never for Q1_0 | `tensor_requires_imatrix` |
| Converter's 16-bit type | `auto` resolves to BF16 for a BF16 checkpoint; norms, 1-D tensors and short-convolution kernels are forced to F32 | `conversion/base.py` |
| LFM3 text conversion | Media tensors dropped; partial rotary positions written as a frequency tensor with masked pairs; key-value heads set to 0 on convolution layers; convolution kernels squeezed to 2-D | `conversion/lfm3.py` |
| Stored head in a tied checkpoint | Written as `output.weight` whenever the checkpoint holds `lm_head.weight`; the tie flag does not drop it. Upstream now also carries PrismML's Hadamard metadata, which forbids a separate head under its tied schema | `conversion/base.py` |

For the project:

- **Bytes.** The format and graph contract (C139) can cite these bytes directly.
- **Two runtimes.** The ruler must name the runtime, because the same file is scored with 8-bit activations on CPU and floating-point activations on Metal.
- **Strict format.** A strict file needs the output type forced to Q1_0; a default `llama-quantize` run leaves the tied matrix at 6 bits.

### 2D. Announced code, checked for release on 8 December 2026

| Item | Released | Where looked |
|---|---|---|
| On-policy distillation (arXiv 2609.26708) | **Yes**, since 23 September 2026: `MingZwhy/QAOPD`, Apache-2.0, with QAD and recovered checkpoints of Qwen3-0.6B, 1.7B and 4B at W1.88 and W2.79 | Model listing, then the author's GitHub account |
| CAT-Q training | No. Last commit 18 August; `main.py` loads released parameters for evaluation and export only and logs ignored training-only keys | Repository tree, `main.py`, README |
| BitDistill training | No. Code search for "distill" in `microsoft/BitNet` finds only an embeddings guide | GitHub code search |
| BinaryLLM (S10) training | No. Now published at ICML 2026 (PMLR 306), with a changed author list; no code link | PMLR page, web search |
| PRISM article (S117) | No. Its address still returns not found; the account's 23 repositories hold no PRISM | GitHub API |
| QDA | No repository found; a news page asserts a release without a link | Web search |
| ThinkBit | No code link found. It is a 2-bit method, not 1-bit | Web search |

What the on-policy repository shows:

- **Format.** It is not the project's: blocks of 256, 87.5% ternary and 12.5% 4-bit, a 4-bit embedding and head, and 8-bit activations.
- **QAD stage.**
  - The teacher is the student's own BF16 copy.
  - The loss is logit KL with entropy and confidence weighting, plus hidden-state MSE (0.1) and a task loss (0.1).
  - 768 sequences of 1,024 tokens per step, learning rate 2e-5 constant.
  - 12,800 steps for Qwen3-1.7B at 1.88 bits, about 10.1B tokens.
- **Training text.** 30% of it is downstream question-answering training sets, 57.5% R1-distilled reasoning text and 12.5% Tulu.
- **Checkpoint choice.**
  - The QAD checkpoint is picked by scanning, "on the metric you care about": selection on the evaluation benchmarks.
  - The code stage reports its last checkpoint.
- **Mathematics stage.**
  - Learning rate 3e-6, 8 prompts with 4 completions each, completions cut at 1,536 tokens, 80 steps for 1.7B.
  - Qwen3's no-thinking template; rollouts through the deployed quantized forward path.
  - The distillation term is the sampled-token log ratio (`k1`), used as a reward through the policy gradient, beside the verifier's task reward.
  - Checkpoints every 10 steps, chosen on validation; the method document says the best is often early.
- **Code stage.**
  - The teacher's top 64 log-probabilities are a forward-KL target on every token, backpropagated directly; the patch warns that a top-k target passed through the policy gradient loses its signal.
  - A GRPO term adds a pass-or-fail reward (every test must pass), upper clip 0.28.
  - For 1.7B, two stages of 300 steps: 3e-6, then 1e-6 on problems the first never saw. The last checkpoint is reported.
- **Noise floor, by accident.** A launch-script comment records that one math arm was launched at loss weight 0.7 but ran at 1.0, duplicating another arm; the pair measured same-setting noise at plus or minus 3.3 GSM8K points.
- **Tied matrix in training: one matrix.** Upstream EdgeRazor calls `tie_weights()` after replacing modules when the configuration ties the embedding, so QAD trains one shared parameter, fake-quantized separately by the embedding and head modules (both 4-bit). On export the embedding's replacement is skipped for tied models and the head writes its quantized values into the shared tensor, so the released tied matrix carries the head's quantization. The patch's own re-tie on vLLM reload covers inference.
- **The quantizer.**
  - Straight-through estimator: the quantized weight's gradient passes to the BF16 master unchanged.
  - Ternary rule per block of 256: scale is twice the block's mean absolute value, so a weight is nonzero only when it is at least the block's mean absolute value.
  - The 12.5% 4-bit share is positional: every eighth output row (rows 0, 8, 16 and on) is 4-bit across all its blocks, not chosen by importance.
- **The QAD loss is BitDistiller's confidence-aware KL:** a mix of reverse and forward KL weighted by the teacher's mean probability of the label tokens. The code comment names reverse KL "mode covering" and forward KL "mode seeking", the reverse of the usual reading.
- **Their warning.** A QAD checkpoint holds BF16 master weights, and scoring it as a model scores the unquantized network "no error, just a number that is too high".

## 3. Item B, files the tests stand on

### 3A. Qwen3-1.7B

From the model host's file view, commit 70d244c:

- **Configuration.**
  - `tie_word_embeddings` true;
  - hidden 2,048, 28 layers, intermediate 6,144;
  - 16 query heads and 8 key-value heads of 128;
  - vocabulary 151,936; BF16.
- **Index.**
  - 311 tensors: 28 layers of 11, plus the embedding, the final norm and `lm_head.weight`.
  - `total_size` is 4,063,479,808 bytes, which is 2,031,739,904 BF16 values and counts the 311.2M-value matrix twice.
  - `lm_head.weight` alone fills `model-00002-of-00002.safetensors` (622 MB; 151,936 x 2,048 x 2 = 622,329,856 bytes).
- **Consequence.**
  - Every matrix width in the model is a multiple of 128.
  - The stored head and the embedding may or may not be equal.
  - If they are not, the parent differs by stack. Transformers 4.x ties unconditionally, so the embedding's values serve as the head. Current transformers (`modeling_utils.py` `tie_weights`, main at `ed2cd1f`, 8 December 2026) ties only when the two stored matrices are equal; when they differ it keeps both and logs "both are present in the checkpoints with different values, so we will NOT tie them". A llama.cpp file built from this checkpoint uses the stored head.
  - That warning is a free equality test: loading the checkpoint in current transformers prints it if and only if the two matrices differ. Its maintainers called the earlier untie-always behavior intended (transformers issue 42832, December 2025); the equality check came later.
  - The on-policy repository pins transformers 4.56.1 for training and 4.57.1 for evaluation, and EdgeRazor calls `tie_weights()` itself, so its released Qwen3-1.7B students start from the embedding's values in both roles.
  - llama.cpp's own files of the model carry the separate head. `ggml-org/Qwen3-1.7B-GGUF` lists F16 at 4.07 GB and Q8_0 at 2.17 GB. With the head stored separately the arithmetic gives 4.063 GB and 2.159 GB; tied, it gives 3.441 GB and 1.828 GB.
  - Bug reports in other projects state that Qwen3-ASR-1.7B and a Qwen3-VL checkpoint store a head bit-identical to the embedding. None states it for Qwen3-1.7B. A vLLM-on-Neuron issue (vllm-neuron 102) says Qwen3-0.6B, 1.7B and 4B ship no `lm_head.weight`, but it tested only 0.6B and 4B; for 1.7B the index read here contradicts it. A third project's weights probe found one of Qwen3-1.7B and Qwen3-1.7B-Base storing the head and the other not.
  - The comparison needs the bytes (section 8).

### 3B. LFM2-1.2B, LFM3-1.7B, LFM3's tokenizer, the rollout dataset, Pipette

The files themselves are not reachable from here; routes in section 8. What is known without them:

- **Stored-matrix count, from the model host's parameter totals.** The host's API reports BF16 totals of 1,170,340,608 for LFM2-1.2B, 1,728,801,536 for LFM3-1.7B and 2,031,739,904 for Qwen3-1.7B. Recomputed from each configuration:
  - LFM2-1.2B: exactly 1,170,340,608 with the 65,536 x 2,048 embedding counted once. One stored matrix.
  - LFM3-1.7B (vocabulary 128,000, 24 layers: 13 convolution, 11 attention of which 5 sliding; intermediate 7,680; 16 query and 4 key-value heads of 128; sandwich norms): 1,728,441,088 with the embedding once, plus a sigmoid gate per attention head before the output projection (2,048 x 16 = 32,768 per attention layer, 360,448 over 11 layers) gives exactly 1,728,801,536. One stored matrix. The gate is described in mlx-swift-lm pull request 750, which ports LFM3 and matches transformers top-1 on real weights.
  - Qwen3-1.7B: exactly 2,031,739,904 with the matrix counted twice, agreeing with the index.
- **Qwen3-1.7B loads both matrices in practice.** An accelerate bug report (huggingface/accelerate issue 3870, December 2025) loads `Qwen/Qwen3-1.7B`, shows 311 tensors and the warning that both are present so they are not tied. That warning predates the equality check, so it says nothing about whether the two are equal.
- **Model totals.** They match the computed tables (batch 12).
- **LFM3's tokenizer configuration.** It was read in batch 12's recovery.
- **LFM3's `tokenizer.json`, from second sources.** 17,908,635 bytes, SHA-256 `7e226e34...c3701`, confirmed against downloaded bytes in a third project's pull request (auto-finetune 69, at model commit `40ebe0aa`), which also counts 286 tensors in the checkpoint. BPE with `ignore_merges` true: a pre-token already in the vocabulary is one token, merges skipped (mlx-swift-lm 750; swift-transformers 1.3.5 and earlier ignore the flag and split differently). The LFM3 report says the vocabulary continues the merges of LFM2's 65K tokenizer on a multilingual corpus. Special ids: BOS 124894, EOS 124900, PAD 124893. llama.cpp has no LFM3-specific pre-tokenizer entry; its converter maps recognised LFM tokenizers to the Llama-3 split rule with `ignore_merges`, so LFM3 converts only if its tokenizer hash matches one of the two LFM2.5 entries. Which one was not confirmed, and the full split regex and added-token list remain unread.
- **The rollout dataset's prompts.** They come from NVIDIA's OpenMathReasoning, OpenScienceReasoning-2 and OpenCodeReasoning. The overlap check against the ten benchmarks' items is not done.

## 4. Item C, a cheap measure for choosing recipes

### 4A. Studies read

| Study | What was measured | Result | Limits |
|---|---|---|---|
| Forecasting downstream performance with proxy metrics (arXiv 2605.18607), whole text | 18 models, 0.6B to 70B, six families; proxies from one forward pass over the last 1,000 tokens of expert reasoning traces; generative benchmarks sampled at temperature 0.6 | Leave-two-tasks-out Spearman: cross-entropy on web text 0.36; best single proxy 0.54, most often top-1 agreement weighted by one minus token frequency; three proxies 0.78; ranking model 0.81 | On post-training checkpoints of one model (OLMo-3-7B-Think), the selected proxy reaches 0.84 across five benchmarks. No quantized or distilled variants, no KL, no regret; the frequency weighting is not defined exactly |
| When mean cross-entropy fails (arXiv 2605.24667) | Top-K distillation of 34M students; LoRA fine-tuning of Qwen2.5-1.5B; generative and judge-scored quality | Mean and median cross-entropy agree on 96% of pairs for ordinary training, 51% for distilled students and 36% for KL-distilled students alone; neither summary is right every time | Small models; an LLM judge on one prompt set |
| GRACE (arXiv 2511.02833, ICLR 2026), appendix C.3.1, table 1 | One 1B student distilled from many teachers' GSM8K answers; generative accuracy averaged over 16 samples | Absolute Spearman with accuracy: validation loss 0.15 (regret 4.1%), validation forward KL 0.44 (4.6%), backward KL 0.14 (12.9%) | One student, one task; teachers vary, not quantization |
| K2P (arXiv 2609.38898), whole text | 288 candidate prompts in 24 archives, two students (Qwen, Ministral), four tasks, teacher references 94% to 99% correct; agreement = the student's final answer equals the teacher's, truncated or invalid answers counted as disagreement | Agreement and accuracy rank alike (Spearman 0.880 to 1.000); the highest-agreement candidate had the best test accuracy in 23 of 24 archives; picking on 20, 40, 60 and 80 reserved questions gave 84.81, 86.02, 86.47 and 86.84% test accuracy, losing 3.11 points at 20 and 1.08 at 80; agreement on the search set beat test agreement in 22 of 24 runs, by up to 7.11 points; one run fell from 92.10% to 61.00% when its search set grew from 80 to 120 | Candidates are prompts, not weights; agreement rewards shared mistakes; a larger reserved set does not fix a bias that changes which candidate is best |
| Quantization-sensitivity study on Qwen3.6-35B-A3B (arXiv 2610.20826) | Mean, median and 99th-percentile KL against an 8-bit reference on 331,000 code tokens | At about 2.7 bits the loss showed in the tail (99th percentile 0.437 to 0.49) while the median barely moved; a 12,000-token slice ranked candidates differently from the full set | No downstream accuracy measured |
| Survey of LLM quantization (arXiv 2612.04985, 3 December 2026), sections 3 and 6.1 | Evaluation practice | WikiText-2 perplexity as the main measure; no KL, agreement or flip measures | Adds nothing to U3 |

### 4B. Answer

No study yet ranks 1-bit or ternary candidates of one parent by a cheap measure against generative benchmarks.

What the evidence supports:

- **Mean cross-entropy or KL on generic text is weak** for choosing among distilled models: 0.36 across families, 0.15 to 0.44 among distilled students. Distillation reshapes the loss so that its summaries disagree.
- **Agreement is the strongest single signal measured.** Token agreement on the parent's traces leads across families (0.54 single, 0.84 within one model's post-training checkpoints), and final-answer agreement with the teacher picked the best candidate in 23 of 24 archives. The project's candidates are all distillations of one parent, which is the case where these signals are least tested.
- **Set size and the tail decide the noise.** Picking on 20 reserved questions lost 3.11 points on average, on 80 lost 1.08; a 12,000-token slice mis-ranked what 331,000 tokens ranked; at about 2.7 bits the damage sat in the 99th percentile of per-token KL, not the median.
- **The test the project needs is the selector regret already in C154.** On a development set of candidates scored fully, measure how many points each cheap measure gives up when it picks: token agreement on the parent's traces, final-answer agreement on a reserved item set, and per-token KL reported as mean, median and 99th percentile. Size the reserved set from the measured noise, and treat disagreement between the summaries as a warning.

### 4C. Not read

- **Seen only in search results:** A KL lens on quantization (arXiv 2604.13440), on layer sensitivity in hybrid state-space models.
- **The survey's second and fourth parts** add nothing: no binary or ternary results under 4B, nothing on tied embeddings or scale precision, and the fourth part is its reference list.

### 4D. New since 1 December 2026

| Item | Date | What it shows | For the plan |
|---|---|---|---|
| Survey of LLM quantization (arXiv 2612.04985) | 3 December 2026 | Taxonomy; perplexity-led evaluation | Changes nothing |
| BitState (arXiv 2612.01664) | 1 December 2026 | Finite-state model with binary parameters, trained from scratch | Changes nothing |
| PrismML llama.cpp fork head | 7 December 2026 | Q1_0 unchanged; PQ1_0 at 64 for short widths | Confirms batch 12 |
| llama.cpp upstream head | 8 December 2026 | Carries PrismML's Hadamard metadata path | Changes nothing for the strict format |

Searched: web search for 1-bit, ternary, binary language-model work and for releases by PrismML, Liquid AI and Qwen-derived low-bit builds in December 2026; GitHub code and repository search; the model host's listings through search. Dates covered: 1 to 8 December 2026.

## 5. Probabilities

| Goal | Before | After | Why |
|---|---|---|---|
| LFM2-1.2B within five points of the Qwen result | 30% | 30% | Nothing new on LFM2 |
| LFM3-1.7B within five points | 33% | 33% | Nothing new on LFM3 |
| Qwen3-1.7B at 90% | 37% | 37% | The released on-policy code and checkpoints give a measured route at 1.88 bits, not at 1.125 |
| Qwen3-1.7B at 99% | 3% | 3% | |

## 6. Proposed edits

- C37 and section 6 of the queue: the on-policy distillation code is released (`MingZwhy/QAOPD`); idea I14 gains its settings, including the two OPD losses, the one-matrix tie and the positional 4-bit rows (section 2D).
- C9: the on-policy repository's precedent for a tied embedding: one shared matrix trained, exported with the head's quantization; the project's tied 1-bit embedding can follow the same rule.
- C154: add the accidental replicate's plus or minus 3.3 GSM8K points as a measured same-setting noise floor for a 1.7B quantized student, and K2P's search-set overfit (22 of 24 runs) as the reason to keep the reserved set apart from the search set.
- C112 and the queue: CAT-Q's, BitDistill's, BinaryLLM's, the PRISM article's and QDA's code rechecked on 8 December 2026, still not released; BinaryLLM's ICML version added to S10.
- C9 or a new row: Qwen3-1.7B stores `lm_head.weight` separately despite the tie; compare it with the embedding byte for byte before any parent is scored (current transformers' load warning gives the answer on the first load), name the transformers version in the ruler, and fix which matrix the ruler's parent uses (section 3A).
- C139: Q1_0's byte layout, zero handling, ignored importance matrix and fallback rules from the code (section 2C).
- C140: the ruler names its runtime and activation arithmetic (CPU 8-bit activations against Metal floating point), and a strict file forces the output type to Q1_0.
- Batch 10's Quamba2 embedding claim: qualified as an untied pair under a signed-maximum quantizer (section 2B).
- Idea I13: SD-SA's tuning guide (flips per layer per step, frozen-backbone signal, the cap contradiction with table S5).
- C154 and U3: proxy-metrics, mean-against-median, GRACE, K2P and the KL-tail study; the regret test covers token agreement, final-answer agreement on a reserved set, and KL as mean, median and 99th percentile, with the reserved set sized from its noise (section 4).
- Sources: the proxy-metrics paper, the mean-against-median paper, GRACE, K2P, the KL-tail study, the survey, `MingZwhy/QAOPD`.
- Batch 10's Quamba2 reading: the head and embedding were quantized by different methods and granularity (section 2B).
- C65 and C139: a converter for the strict format drops a stored head that equals the embedding, and refuses one that does not; stock `llama-quantize` treats Qwen3-1.7B as untied (section 2C).

## 7. Sources

- SD-SA: https://github.com/aimlab-wustl/SD-SA
- Quamba: https://github.com/enyac-group/Quamba
- llama.cpp: https://github.com/ggml-org/llama.cpp ; PrismML fork: https://github.com/PrismML-Eng/llama.cpp
- On-policy distillation code: https://github.com/MingZwhy/QAOPD ; paper: https://arxiv.org/abs/2609.26708
- CAT-Q code: https://github.com/IntelChina-AI/BitTern
- BinaryLLM, ICML 2026: https://proceedings.mlr.press/v306/tu26b.html
- Qwen3-1.7B files: https://huggingface.co/Qwen/Qwen3-1.7B/tree/main
- Forecasting downstream performance with proxy metrics: https://arxiv.org/abs/2605.18607
- When mean cross-entropy fails: https://arxiv.org/abs/2605.24667
- GRACE: https://arxiv.org/abs/2511.02833
- K2P: https://arxiv.org/abs/2609.38898
- Quantization sensitivity, Qwen3.6-35B-A3B: https://arxiv.org/abs/2610.20826
- llama.cpp's Qwen3-1.7B files: https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF
- Survey of LLM quantization: https://arxiv.org/abs/2612.04985
- BitState: https://arxiv.org/abs/2612.01664
- Upstream EdgeRazor at the commit the on-policy repository pins: https://github.com/zhangsq-nju/EdgeRazor/tree/f48a299
- transformers `tie_weights`: https://github.com/huggingface/transformers/blob/ed2cd1f/src/transformers/modeling_utils.py ; issue 42832: https://github.com/huggingface/transformers/issues/42832
- accelerate issue 3870 (Qwen3-1.7B loads 311 tensors): https://github.com/huggingface/accelerate/issues/3870
- vllm-neuron issue 102: https://github.com/vllm-project/vllm-neuron/issues/102
- Model host API parameter totals: https://huggingface.co/api/models/LiquidAI/LFM2-1.2B , https://huggingface.co/api/models/LiquidAI/LFM3-1.7B , https://huggingface.co/api/models/Qwen/Qwen3-1.7B
- LFM3 configuration: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- mlx-swift-lm pull request 750 (LFM3 port, head gate, ignore_merges): https://github.com/ml-explore/mlx-swift-lm/pull/750
- auto-finetune pull request 69 (LFM3 tokenizer digest from downloaded bytes): https://github.com/scottjoyner/auto-finetune/pull/69
- LFM3 report: https://arxiv.org/abs/2612.00514

## 8. Routes still open

- The model host allowed for this workspace: the three headers, LFM3's `tokenizer.json`, the rollout dataset's overlap check, and the byte comparison of Qwen3-1.7B's stored head with its embedding.
- Pipette's LFM2.5-1.2B rows, copied as text from a browser.

**Erratum (consensus 18).**

- Line 19: the list after "The other four" names six items, not four.
- Line 100: the 0.5% clipped and the errors of 0.113 against 0.153 have no recorded setup and do not reproduce on Gaussian rows of 1,024 to 4,096 values; only the direction holds (signed-maximum scaling lowers the error on Gaussian rows).
- See also the erratum in `batch-13-comparison.md` (consensus 18) for lines 31, 32, 76 to 78 and 279.
