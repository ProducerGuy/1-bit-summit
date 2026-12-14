# Inventory: every external model, dataset and code base

This file names everything outside the repository that the two tracks use, with its exact identifier, link, role and the steps that use it. An agent uses what is listed here and nothing else. Any proposed addition or replacement is recorded with its evidence and approved by both reviewers before use.

Checked on 11 December 2026. Hugging Face repositories were checked through the Hugging Face API; some of those answers came from cached copies dated September to December 2026. GitHub repositories were checked through the GitHub API.

## 1. How an agent uses this file

1. **The owner downloads; agents verify.** The owner fetches the files in sections 2 to 6 before work starts. The agent never downloads a model on its own. Files sit under one assets folder, passed to every script as a path variable. No machine path is written into the repository.
2. **Pin on first use.** At first use, the agent records each item's commit, file list, sizes and SHA-256 hashes in a manifest under `results/inventory/`. From then on every step reads by hash (`shared-rules.md`, section 4).
3. **Never substitute.** If an item is missing, renamed, gated, or differs from what is described here, the agent stops the steps that need it, reports what it found with the evidence, and continues independent work. A similar model is never used in its place.
4. **Question the entry, not just the file.** Every role below rests on the research cited beside it. Before relying on an entry, the agent reads that research. If the research or this file is wrong, the agent reports it with the evidence and a proposed correction. A suspicion without evidence is recorded, not acted on.

## 2. The models the project is about

| Role | Identifier | Link | Used by | Notes |
|---|---|---|---|---|
| The parent: converted first and mapped completely | `Qwen/Qwen3-1.7B` | https://huggingface.co/Qwen/Qwen3-1.7B | Every step of both tracks; hand-offs X0 and X1 | The research read it at commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. If the downloaded commit differs, the downloaded one is recorded as the parent and the difference reported. The configuration says tied embedding, but the files store `lm_head.weight` separately; A1.1 and B1 compare them byte for byte (`../../PLAN.md`, rows C150 to C161; decision D8) |
| First transfer target | `LiquidAI/LFM2-1.2B` | https://huggingface.co/LiquidAI/LFM2-1.2B | A5 (T5a), B13 | Pinned without any score until lock F2. 16 blocks: 10 convolution, 6 attention (`../../PLAN.md`, section 2) |
| Second transfer target | `LiquidAI/LFM3-1.7B` | https://huggingface.co/LiquidAI/LFM3-1.7B | A5 (T5b), B13 | Pinned without any score until lock F2. 24 blocks: 13 convolution (kernel 7), 6 global and 5 window attention |

## 3. Comparison and test models

| Role | Identifier | Link | Used by | Notes |
|---|---|---|---|---|
| The answer key: PrismML's released 1-bit Qwen3-1.7B, as the 1-bit file | `prism-ml/Bonsai-1.7B-gguf` | https://huggingface.co/prism-ml/Bonsai-1.7B-gguf | A1.2 (T1a), A1.3, A2.1 to A2.3, A3, A4.5 (T4), B4d, B11 | The stored Q1_0 file whose bytes T1a reproduces |
| The same model, unpacked for training tools | `prism-ml/Bonsai-1.7B-unpacked` | https://huggingface.co/prism-ml/Bonsai-1.7B-unpacked | A2, A3 | Its decoded weights are checked against the gguf file's before use; any difference is reported |
| PrismML's ternary 1.7B, a comparator | `prism-ml/Ternary-Bonsai-1.7B-gguf` | https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-gguf | A1.3 (row C55: item correlation between PrismML's two 1.7B models) | Never a step on the binary ladder (decision D4) |
| Boole-1.7B, a second 1-bit Qwen | `precision-numerics/Boole-1.7B` | https://huggingface.co/precision-numerics/Boole-1.7B | A1.3, A2.4, A3.4, B4d, B11 | Recorded in four states (A3). Its maker's demo repository, PrecisionNumerics/boole-demo, returned "not found" on 11 December 2026 |
| Code check before LFM transfer | `LiquidAI/LFM2-350M` | https://huggingface.co/LiquidAI/LFM2-350M | A5 item 4 | Shapes, packing, passes, cache and finite loss only; its quality is never read |
| Small decoder for pilots | `HuggingFaceTB/SmolLM2-135M` | https://huggingface.co/HuggingFaceTB/SmolLM2-135M | A4.3 | Pilots set priority and catch defects; they never remove a route from the 1.7B race |

## 3A. Fingerprint pairs for S5 (A2.4)

Other parent and child pairs, run through S2's script unchanged (`../trials.md`, S5; row C116; `../research/batch-4-pair-search-comparison.md`). Each child is compared with its own parent.

| Child | Its parent | What it is | Notes |
|---|---|---|---|
| `alllwang/bonsai-repro-1.7B-ternary`, https://huggingface.co/alllwang/bonsai-repro-1.7B-ternary | `Qwen/Qwen3-1.7B` | An independent ternary reproduction on Qwen3-1.7B, 164 million tokens, published recipe (S108) | Stored behind a rotation; brought back to its codes by its own rotation before comparison |
| `fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline`, https://huggingface.co/fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline | `TinyLlama/TinyLlama_v1.1`, https://huggingface.co/TinyLlama/TinyLlama_v1.1 | A 400-step 1-bit run, groups of 128 | A weaker pair |
| `HF1BitLLM/Llama3-8B-1.58-100B-tokens`, https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-100B-tokens | `NousResearch/Meta-Llama-3-8B-Instruct`, https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct | Ternary child at 100 billion tokens | The research names this untouched open copy of the parent |
| `HF1BitLLM/Llama3-8B-1.58-Linear-10B-tokens`, https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-Linear-10B-tokens | `NousResearch/Meta-Llama-3-8B-Instruct` | Ternary child at 10 billion tokens, linear schedule | The publisher lists two 10-billion-token children; both are run, reported apart |
| `HF1BitLLM/Llama3-8B-1.58-Sigmoid-k100-10B-tokens`, https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-Sigmoid-k100-10B-tokens | `NousResearch/Meta-Llama-3-8B-Instruct` | Ternary child at 10 billion tokens, sigmoid schedule | As above |

The three HF1BitLLM children were confirmed on Hugging Face on 14 December 2026; the other entries of this table come from the research record and are confirmed when pinned. ParetoQ's pairs sit behind an access form the owner declines, so they are not used.

## 4. Map dictionaries (Track B)

All are candidates inside the native ledger (B5), never its foundation. Each is tested on the exact parent at B4.

| Identifier | Link | What it is | Caution |
|---|---|---|---|
| `OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B` | https://huggingface.co/OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B | Transcoders and Lorsa attention dictionaries on all 28 layers, 8x and 32x, k 64, 128 and 256 (S230). About 113 GB of transcoders and 227 GB of Lorsa | Commit `ebc8c39` folds the RMSNorm weight into the encoder and moves the hook to the normalized input. The agent records which side of that commit it loaded |
| `mwhanna/qwen3-1.7b-transcoders-lowl0` | https://huggingface.co/mwhanna/qwen3-1.7b-transcoders-lowl0 | Transcoders, 163,840 features per MLP input (S235) | The checkpoint it was trained on is not stated; B4 tests compatibility with the parent |
| `adamkarvonen/qwen3-1.7b-saes` | https://huggingface.co/adamkarvonen/qwen3-1.7b-saes | Residual SAEs at three depths, 16K and 65K, L0 80 and 160 (S236) | Covers three layers only |
| `bluelightai/clt-qwen3-1.7b-base-20k` | https://huggingface.co/bluelightai/clt-qwen3-1.7b-base-20k | Cross-layer transcoder, 20,480 features per layer (S237) | Trained on the Base model, not the parent. The card says "20x"; the real ratio is 10x |
| `Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_50` | https://huggingface.co/Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_50 | Qwen-Scope residual SAEs, 32K, k 50, all 28 layers (S233) | Trained on the Base model |
| `Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100` | https://huggingface.co/Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100 | The same at k 100 | Trained on the Base model |

## 5. The ruler: the ten benchmarks

Read only by the isolated evaluator (`shared-rules.md`, section 3). No development agent opens them. Settings, item counts and limits are in `../ruler-spec.md`, which A1.3 rewrites.

| Benchmark | Dataset | Link | Scoring code to read |
|---|---|---|---|
| MATH-500 | `HuggingFaceH4/MATH-500` | https://huggingface.co/datasets/HuggingFaceH4/MATH-500 | Built in A1.3 |
| BFCL v3, full with multi-turn | `gorilla-llm/Berkeley-Function-Calling-Leaderboard` | https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard | https://github.com/ShishirPatil/gorilla (the Berkeley Function Calling Leaderboard directory) |
| MMLU-Redux | `edinburgh-dawg/mmlu-redux-2.0` | https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0 | Built in A1.3 |
| GSM8K | `openai/gsm8k` | https://huggingface.co/datasets/openai/gsm8k | Built in A1.3 |
| MBPP+ | `evalplus/mbppplus` | https://huggingface.co/datasets/evalplus/mbppplus | https://github.com/evalplus/evalplus |
| HumanEval+ | `evalplus/humanevalplus` | https://huggingface.co/datasets/evalplus/humanevalplus | https://github.com/evalplus/evalplus |
| GPQA Diamond | `Idavidrein/gpqa` (the Diamond configuration) | https://huggingface.co/datasets/Idavidrein/gpqa | https://github.com/idavidrein/gpqa. Gated with automatic approval: the owner accepts its terms once |
| IFEval | `google/IFEval` | https://huggingface.co/datasets/google/IFEval | https://github.com/google-research/google-research (the instruction-following evaluation directory) |
| MuSR | `TAUR-Lab/MuSR` | https://huggingface.co/datasets/TAUR-Lab/MuSR | https://github.com/Zayne-sprague/MuSR |
| IFBench | `allenai/IFBench_test` | https://huggingface.co/datasets/allenai/IFBench_test | https://github.com/allenai/IFBench. 300 items |

PrismML's published settings for its own numbers are in https://github.com/PrismML-Eng/Bonsai-demo (table 9 of its whitepaper), cited by `../ruler-spec.md`.

## 6. Data for training, screens and diagnostics

Every source here passes the screen of `shared-rules.md`, section 3, rule 5, before any use, and its license and revision are recorded.

### 6A. Tool-calling candidates (screen S1, `../specs/s1-tool-data-screen.md`)

| Identifier | Link | Caution from S1 |
|---|---|---|
| `Salesforce/xlam-function-calling-60k` | https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k | Built with BFCL in view. Gated with automatic approval: the owner accepts its terms once |
| `MadeAgents/xlam-irrelevance-7.5k` | https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k | Derived from xLAM, inherits its overlap |
| `Team-ACE/ToolACE` | https://huggingface.co/datasets/Team-ACE/ToolACE | None measured |
| `NousResearch/hermes-function-calling-v1` | https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1 | One subset derives from Glaive, the likeliest to restate benchmark items |
| `nvidia/When2Call` | https://huggingface.co/datasets/nvidia/When2Call | None measured |

### 6B. Prompt candidates for the training text (A1.5)

| Family | Identifier | Link |
|---|---|---|
| Mathematics | `nvidia/OpenMathReasoning` | https://huggingface.co/datasets/nvidia/OpenMathReasoning |
| Code | `nvidia/OpenCodeReasoning` | https://huggingface.co/datasets/nvidia/OpenCodeReasoning |
| Science | `nvidia/OpenScienceReasoning-2` | https://huggingface.co/datasets/nvidia/OpenScienceReasoning-2 |
| Generic text | `HuggingFaceFW/fineweb-edu` | https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu. Several terabytes in full; a fixed sample is drawn and recorded |

Only the prompts are used. The parent writes the answers with thinking off (A1.5, item 3).

### 6C. Diagnostic items (S4, `../specs/s4-damage-map.md`)

| Identifier | Link | Use |
|---|---|---|
| `cais/mmlu` | https://huggingface.co/datasets/cais/mmlu | The validation and development splits only. MMLU-Redux comes from the test split, which is never used |
| `Idavidrein/gpqa` | https://huggingface.co/datasets/Idavidrein/gpqa | Items not in GPQA Diamond only, reported apart |
| `akariasai/PopQA` | https://huggingface.co/datasets/akariasai/PopQA | 400 facts over 16 relations |

### 6D. Quarantined

| Identifier | Link | Rule |
|---|---|---|
| `YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking` | https://huggingface.co/datasets/YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking | 76,800 rollouts from a larger teacher (S205, row C158). Unused unless it passes the overlap screen and its license chain and 14.3% truncated completions are resolved |

## 7. Code

| Role | Repository | Used by |
|---|---|---|
| The named unmodified upstream runtime for T1c | https://github.com/ggml-org/llama.cpp | A1.2 (T1c), A1.3 |
| PrismML's fork with its 1-bit kernels, a reference only and never "upstream" | https://github.com/PrismML-Eng/llama.cpp (default branch `prism`) | A1.2, A2.1 |
| Apple silicon runtime and its LLM package | https://github.com/ml-explore/mlx, https://github.com/ml-explore/mlx-lm | A1.3, A2.1; the runtime is named and pinned in F0 |
| Reference implementations of Qwen3 and LFM2/LFM3, and the loader's tie behaviour | https://github.com/huggingface/transformers | A1.1, B3, B13 (`shared-rules.md`, section 4, on how loader versions tie the head) |
| Loads the Hanna transcoders and builds attribution graphs | https://github.com/decoderesearch/circuit-tracer (moved from safety-research/circuit-tracer) | B4, B5, B10 |
| The Llama Scope 2 framework | https://github.com/OpenMOSS/Llamascopium (renamed from Language-Model-SAEs; default branch `dev`) | B4, B5 |
| Parameter decomposition code (S240) | https://github.com/goodfire-ai/param-decomp | B5 |
| The OneBit start (arm C) | https://github.com/xuyuzhuang11/OneBit | A4.4 |

## 8. Not chosen yet

Each is chosen inside its step's specification, recorded here with its identifier and revision, and approved by both reviewers with the campaign. Until then the step that needs it does not run.

| Item | Step | Rule |
|---|---|---|
| The local model that proposes labels for map parts | B6 | Runs locally, pinned with its prompt and seed. Its labels are hypotheses, never validation |
| The embedding model of the cleanliness screen | S1 (A1.5) | One open model run locally, the same for every set, named with its revision in the report |
| The negative control of S1: an instruction set with no function calling | S1 | Named and screened like any source |
| Prompt sources for instructions and knowledge | A1.5 | The research names none. The agent proposes candidates with their screen results before use |
| A judge model | None | None is used. Answers are extracted by rule (decision D4) |
