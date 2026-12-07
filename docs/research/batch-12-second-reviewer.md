# 1 Bit Summit: independent review, Batch 12

7 December 2026. Search window: 15 November through 7 December 2026 inclusive. Strict target: one sign per weight, one FP16 scale per 128 logical row weights, tied vocabulary matrix, no hidden full-precision learned parameters. No language model was loaded, evaluated or trained. This is an independent research record, not an agreed change to PLAN.md.

## Not read in full

The full-reading condition is not met. This report distinguishes actually inspected original pages, figures, tables, and source files from acquisition leads. It is not an exhaustive certificate of the literature or of all code in the repository. Partial sources below are quarantined observations for follow-up, not sufficient evidence for changing the project's scientific conclusions or probabilities. A completed visual audit of selected figures does not certify the entire source. No access obstacle is treated as negative scientific evidence.

| Asset | Reading status; routes and remaining material |
|---|---|
| Current PLAN.md | Read in part: [raw main](../../PLAN.md), source registry, U3/U4, transfer and experiment rows. Served snapshot carries older status date; exact HEAD not pinned. GitHub recursive tree and queue requests failed. Cannot certify all research documents. |
| docs/research-queue.md §6 | Not read: [raw](../../docs/research-queue.md), [blob](../../docs/research-queue.md), raw refs/heads, jsDelivr, recursive GitHub tree; no readable queue. Library semantic search returned Batch11.md, not queue. |
| Ternix | Read in part: [PDF](https://arxiv.org/pdf/2611.36480), [HTML v1](https://arxiv.org/html/2611.36480v1), six actual figures and main method/results; complete released implementation not acquired. |
| BitState | Read in part: [PDF](https://arxiv.org/pdf/2612.01664), [HTML v1](https://arxiv.org/html/2612.01664v1), primary method and experimental navigation; additional detail in §1. Complete implementation audit outstanding. |
| Lightwave SCTQ | Read in part: [author report](https://lightwave.ai/research/pushing-the-frontier-of-ternary-post-training-quantization), method and numerical results, interactive plots not visually verified, training implementation not obtained. |
| Bonsai 2.5 | Read in part: [release](https://prismml.com/news/bonsai-2-5-27b), [card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF), reported tables; original whitepaper/figure data and trainer not acquired. Earlier GitHub raw/blob/CDN/archive attempts for S1-S5 remain unresolved. |
| Boole preview, Boole-1.7B and earlier Prism cards | Read in part: [preview](https://huggingface.co/precision-numerics/Boole-32B-A2.5B-Preview-GGUF), [Boole announcement](https://precisionnumerics.ai/blog/boole-1p7b), [Prism card](https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-gguf/blob/main/README.md); no full training code or weight-header audit. |
| S75 current v5 | Read in part: [PDF](https://arxiv.org/pdf/2608.06564v5), [HTML](https://arxiv.org/html/2608.06564v5); all nine figures now visually inspected, selected text/tables/appendices, no complete code/data audit. |
| S24 | Read in part: [PDF](https://arxiv.org/pdf/2408.01803), Figure 1 actual page image and Table 13 text, no full source/code reconciliation. Table page screenshot failed. |
| Comprehensive Evaluation | Read in part: [PDF](https://arxiv.org/pdf/2402.16775), selected experimental sections, Figures 6/7 and Table 3 page image. Other figures, code and independent statistical reanalysis outstanding. |
| LFM3 technical report | Read in part: [PDF](https://arxiv.org/pdf/2612.00514), [HTML](https://arxiv.org/html/2612.00514v1), text architecture, training and selected numerical findings; full requested section/appendix and figure audit outstanding. |
| LFM2 technical report S12 | Read in part: [HTML](https://arxiv.org/html/2511.23404v1), PDF plain/v1 failed; see backlog. |
| ARB S184 supplement | Read in part: [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/ea5ffdf7da91256ecd2770f9fd2dade9-Supplemental-Conference.pdf), text available; figure-page screenshot requests failed. Previous recovery addendum contains mathematical review, not visual certificate. |
| LFM tokenizer and headers | Read in part: [LFM3 API](https://huggingface.co/api/models/LiquidAI/LFM3-1.7B), model file pointer and metadata, raw tokenizer attempts and tensor metadata endpoints incomplete. HTTP range retrieval not available in local network. All actual headers unresolved. |
| Runtime and dataset leads | Read in part: individual card/issue/repository routes below, not full implementation or complete dataset contents. |
| QDA, JointQ, RFS, PLoQ, measurement artifacts | Read in part: [QDA](https://arxiv.org/pdf/2611.23388) Figure2 and selected methods/appendix, [JointQ PDF](https://arxiv.org/pdf/2611.20384)/[HTML](https://arxiv.org/html/2611.20384v1) selected tables and failed figure screenshots, [RFS](https://arxiv.org/pdf/2612.00568), [PLoQ](https://arxiv.org/pdf/2611.27092), [measurement artifacts](https://arxiv.org/pdf/2611.32848) selected passages; full figure/code/appendix coverage not obtained. See §4. |
| All named S7-S169 figure backlog, S184/S185, S191/S51, S145 | Read in part or not read, individually enumerated with direct primary routes and failures in §5E. This is part of the Not read in full register, not a separate list of completed sources. |
| Training repositories and teacher datasets | Read in part: README, file tree, licence and sample metadata via links in §§2,4E-4G. Complete code/data not read; exact dates of some discovered datasets not established. |

General acquisition barrier: the local code environment cannot resolve public hosts (tested arxiv.org and github.com; no configured HTTP proxy). Public web reader can open many HTML and PDF sources but not execute arbitrary client-side JS or download arbitrary binary artifacts. These are distinct limitations. A GitHub viewer is not a downloaded file; a PDF text layer is not a figure. No credential, payment, or personal-information form used.

## 0. Before reading: fixed probabilities and framing

As announced before this batch: LFM2 transfer within five retention points 40%; LFM3 transfer 35%; Qwen3-1.7B strict 90% retention 40%; strict 99% retention 5%. Transfer is conditional on a useful Qwen recipe being obtained; equivalence of two unusable models does not satisfy the scientific intent.

Qualification to the brief: a public measurement can replace a planned step only if format, parent, artifact, statistical estimand and evaluation settings match. Otherwise it can be an independent cross-check, a candidate baseline or an engineering control. Results from Nov 15 exactly are included in the discovery interval and can also qualify for the older-shortcut boundary; record dates rather than double-counting. Publication date, model upload date, revision date and merge date are different. Boole has two scale sets for the shared vocabulary signs; it must not be described as an exact-format competitor without resolving the tie and normalization exceptions. Ternary is not binary. No research path is excluded for time or compute.

## 1. New work and revisions

### 1A. Ternix, 26 November 2026

Read in part from the original seven-page paper and its HTML, including every figure (1-6); not an independent code or artifact audit. [Primary source](https://arxiv.org/pdf/2611.36480), [versioned HTML](https://arxiv.org/html/2611.36480v1). New relative to the retrieved source register. Add a source to the conversion and runtime discussions; do not close strict conversion milestones.

The authors train a Qwen3.5-9B derivative with three-value weights, per-group and shared per-input scaling, using a parent-distribution objective. Group size 64, 40,000 steps, effective batch 8 sequences of length 2048 (655,360,000 token slots), AdamW/STE. The text tensors include gates and vocabulary, but the physical runtime does not represent every operation as a packed ternary multiply: small gates are reconstructed to BF16. Reported 2.53 GB CPU weights vs 19.31 GB original BF16. Approximate physical weight bits 16(2.53/19.31)=2.096, not 1.125. This is a size-ratio estimate, not a count of every tensor/header. The 107-bit code for 64 ternary connections alone is 1.671875 bits; source/group scales and other metadata are extra. A shared input scaling factor is a separate degree of freedom, not an independent FP16 scale per row group. Inference applies the input factor. The paper calls the distillation online; that does not establish that prefixes are sampled from the student.

Table 1 transcription (scores in percent; own suite, not the Summit ruler):

| Model/path | GSM8K | HumanEval+ | MBPP+ | MMLU-ProX ZH | HellaSwag | MMLU | MMLU-Pro | Mean |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B BF16 |87.87|54.88|62.17|49.74|78.34|69.79|53.99|65.25|
| Ternix GPU |69.67|40.24|50.79|30.71|68.76|58.36|32.59|50.16|
| Ternix CPU |69.75|38.41|50.79|30.74|68.88|56.36|32.60|49.93|
| LFM3 BF16 |36.47|33.54|36.77|19.97|53.94|50.95|28.10|37.11|
| LFM3 Q4_K_M |32.45|32.93|34.13|19.85|52.78|50.43|27.47|35.72|
| LFM3 Q8_0 |37.91|34.15|37.30|19.85|53.96|50.82|28.05|37.43|

Own-suite retention GPU 76.87%, CPU 76.52%, LFM3 Q4 96.25%, Q8 100.86% using displayed means. Greedy, max 256, GSM8K four-shot, MBPP three-shot, MMLU five-shot, other tasks zero-shot; thinking configuration not established. CPU/GPU differences underscore need for actual runtime parity. LFM3 is relevant as a new independent nonbinary comparator, not evidence of Qwen-to-LFM transfer.

Figure audit (actual PDF images, PDF pages 2-6; figures 1-6):

| Figure | Direct visual reading and check |
|---|---|
| 1 | Training/deployment overview; data mix EN25/ZH20/code25/math15/dialogue15 and total steps. 40k*8*2048 agrees with approximately 655M token slots. |
| 2 | Shared group and source scaling diagram; same column factor shared across output rows. Not a row-group-only representation. |
| 3 | Storage diagram, example 4096 connections in 856 bytes of ternary codes; 856*8/4096=1.671875. Small gate BF16 path is shown. |
| 4 | Table lookup and scheduling schematic; no accuracy measurement on axes. |
| 5a | Arithmetic-energy bars, about 0.12 mJ vs BF16 about 4 mJ, read against marked y-axis; ratio roughly 33. This is an arithmetic estimate, not wall-plug energy. |
| 5b | Ablation labels give KL about 8.92, .356, .339. B to C is about 4.8% relative KL reduction, with +1.34 mean task points, six tasks up and GSM8K down about .5. |
| 5c | Loss plot x 0 to 40k steps; final plotted KL approximately .232, fluctuations visible. Not a performance curve or evidence of optimal stopping. |
| 6 | Decode and prefill bars with ablations: full decode 32.19/51.85 vs no lookup 8.88/20.54 tok/s; full prefill 93.92/94.82 vs no lookup 32.57/37.75. Ratios 3.63/2.52 and 2.88/2.51 on the two devices. |

Table 2, short matched training comparison, three seeds and 5000 steps, in Table 1 task order: TAID 57.04,25.61,39.24,23.64,63.65,50.21,27.73; BitDistill 22.42,15.24,30.87,11.64,51.96,30.16,12.51; Ternix 61.16,25.81,43.74,24.68,64.76,53.28,29.12. Arithmetic means 41.02,24.97,43.22 respectively. These are controlled relative results at this training stage, not the final 40k model and not a small-model binary comparison. Check the complete code and seed-level results before adopting any superiority claim.

Candidate interpretation, not proven: test whether source-factor degrees of freedom can be absorbed into exact graph gauges offline. A factor shared over a row group's columns is absorbable into that group's scale; varying factors within the group generally are not. If D is a positive diagonal on inputs and W=diag-group(c)*T*D, strict binary requires |W_ij| constant within each row group. For binary T with nonzero entries this implies D_j equal within each group unless an exact network reparameterization cancels D. Do not silently count D as free. Ternary codebook RMS normalization also degenerates for pure signs: mean b_i²=1, so no extra norm parameter is needed. Candidate only; no training authorized.

### 1B. Lightwave SCTQ, 19 November 2026

Read in part, primary article text and result values, not interactive figure images or training code. [Author report](https://lightwave.ai/research/pushing-the-frontier-of-ternary-post-training-quantization). Qwen3-30B-A3B and GLM5.3, not small dense conversion. Qwen experts comprise about 95% of parameters quantized to ternary at reported 2.125 bits per weight, attention/router/vocabulary retain BF16; estimated 10.8 GB vs 61.1 GB. Evaluation reconstructs BF16 weights, not a packed execution benchmark. Layerwise activation reconstruction followed by global distillation on teacher outputs for tool/math/chat. Reported BFCL non-live 0.7 to 88.7, parent 89.8; GPQA 0 to 45.8, parent 60.6. These are task-specific results. On their four-task held-out set, mean per-task retention remains 56% across two versions although GPQA retention rises 61 to 76 and GraphWalks falls 57 to 37; AA-LCR 38%, MRCR 73% reported. HLE 3.7 vs 3.3 is a near-floor denominator that inflates the five-task ratio; they report 67% with it included. Do not conflate a 91% development number with this held-out result or with the ratio of arithmetic mean scores used by Summit. GLM5.3 result 83.8 vs90.7 (92.39%), FP8 reference, 224GB estimated footprint about 2.4 bits; not binary or BF16-matched. New source candidate for recipe and development/confirmation separation. Does not establish a lower or upper bound on conversion at 1.7B. No claim about impossibility based on cost or training duration accepted.

### 1C. Bonsai 2.5, 24 November 2026

Read in part from [announcement](https://prismml.com/news/bonsai-2-5-27b) and [GGUF card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF), Apache-2.0 artifact card. Already present in served PLAN S154. Original PDF figures/trainer not obtained. Ternary 27B, reported 5.93 GB vs 53.8 GB, estimated 1.76 bits per weight (16*5.93/53.8=1.764). MTP separate. Tool mean 77.2 vs77.7 (99.36% of parent on those tasks); general mean 82.1 vs84.3 (97.39%). Three coding task scores:

| | Parent | Bonsai 2 | Bonsai 2.5 |
|---|---:|---:|---:|
| Coding task 1 |70.8|52.8|60.1|
| Coding task 2 |80.6|60.8|75.6|
| Coding task 3 |30.1|0.0|27.0|
| Arithmetic mean |60.50|37.87|54.23|

Mean retention 62.59% to 89.64% (27.05 retention points). AppWorld 51.2 to90.5 vs93.2; tau3 69.1 to73.9 vs72.8. BigCodeBench 57.2 to60.3 vs61.5, LiveCode 83.8 to83.0 vs87.6. Improvements are nonuniform. This is a potentially valuable behavior-specific optimization direction, but no method inferred from scores. Stock Q2_0 support and a separate proposed PTQ1_0 runtime must be distinguished. Do not count this as a strict binary result or treat 27B as evidence for a specific 1.7B threshold.

### 1D. Precision Numerics preview

Read in part from [Boole-32B-A2.5B Preview GGUF](https://huggingface.co/precision-numerics/Boole-32B-A2.5B-Preview-GGUF). Already S159. Publication/upload timing relative to Nov15 not independently established, so list as a current release check rather than guaranteed new item. Apache-2.0 card. Mixed precision pruned MoE, 2491 of 12032 experts removed, remaining expert weights 1/2/4 bit average 1.8, other weights 4 bit, router BF16. 9 GB vs Flint BF16 79.6 GB. Six displayed scores 93.2,90.6,75.9,67.3,90,76.7 vs parent 96.1,94.8,89.2,81.9,92.7,79.8. Means 82.28 and89.08, ratio 92.37%. Temperature 1, top-p .95, top-k20, context65536; explicit nonthinking status not established. Reported decode 987 tok/s vs 279.4 best other system involves different engine and configuration, not pure representation speedup. Not either announced standalone 2B or binary Qwen3.8-27B. No strict conversion credit.

### 1E. Version control and search scope

The retrieved PLAN is not pinned to a verified current HEAD and already includes some of the apparently new work. Add only absent sources after a commit comparison. Use source IDs as aliases to URL+version, not stable identity by themselves. S75 v5 is dated October 5, not a revision within this interval; see §3. S33 JointQ, November 16, appears in the retrieved register under S33 and S115. New source/revision leads with limited inspection are in the continuation below. No exhaustive claim about every publication or merge is justified.

Search ledger: fast and slow web search for 1-bit/binary/ternary LLM conversion, QAT/distillation, sub-two-bit small language models, Qwen/LFM/Bonsai/Boole releases, low-bit kernels, evaluation, Nov15-Dec7; direct arXiv November cs.CL and December cs.LG monthly listing first 50 entries each (not all entries); primary arXiv PDF/HTML and revision metadata; HF organization/individual model and dataset cards, PrismML and Precision Numerics release sites; GitHub llama.cpp/MLX issues/releases/commits and project raw PLAN. No full chronological scan of all relevant arXiv categories, HF model histories or upstream merge events. Neither an index hit nor absence from one query proves publication status. Repository-wide claim and queue audit blocked by snapshot access, not certified complete.

## 2. Public shortcuts before November 15

### 2A. Exact parent comparison versus a headline

Read in part, original [Boole announcement](https://precisionnumerics.ai/blog/boole-1p7b), October 11, 2026, and [Prism ternary card](https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-gguf/blob/main/README.md). The Boole same-harness parent average 58.83, Bonsai 44.97, Boole 50.55, ternary Bonsai 51.57 were previously reported by the project. Recheck harness and task-by-task table below. Ratios 76.44%,85.93%,87.66%, respectively. Distinguish from Prism's own earlier published 40.88/58.24=70.19%, different protocol. These are not interchangeable baseline scores. Boole's shared signs with two scale sets, normalization exceptions and extra physical storage make it a separate comparator.

Prism card also reports six-task EvalScope 1.4.2/vLLM 0.15.1 H100 comparison. Parent scores 66.8,50.1,70.3,83.1,57.3,71.8; binary 43.2,45.1,63,66.3,45.1,34.9; ternary 52.9,50.8,70.1,74.2,51.8,51.0. Means 66.567,49.60,58.467, ratios 74.51% and87.83%. Need exact task/settings and date of that table before claiming pre-Nov15 eligibility; it is not the ten-task ruler. Exact-codec validation against a full-precision expansion of a quantized tensor is different from comparison against the original parent. Do not use a codec parity result such as KL=0 or 100% agreement against the expanded artifact as a claim of retained original behavior.

### 2B. Teacher data candidate

Read in part: [LH-Tech-AI collection](https://huggingface.co/collections/LH-Tech-AI/qwen3-17b-distillation-datasets), [500-row dataset](https://huggingface.co/datasets/LH-Tech-AI/Qwen-3-1.7B-with-Reasoning-x500). Collection lists x100 and x500, displayed April 2026 update, Apache-2.0 dataset card, instruction/reasoning/output fields. Tag naming another model makes exact teacher provenance uncertain. Reasoning traces are not thinking-off outputs; no full-vocabulary teacher logits. This is a potential text-pipeline fixture, not proof of a validated distillation corpus. Verify source model revision, generation settings, duplicate overlap, licence chain and correctness before using. Teacher answer text provides prefixes/targets but cannot substitute for distribution-valued KL without stored logits or evaluating teacher. No model evaluation performed in this batch.

### 2C. Proposed shortcut acceptance test

A source can replace an experiment only if it supplies the same identifiable artifact, parent, codec, task version, prompt template, reasoning mode, decoding and scoring policy, and statistical purpose. A public single endpoint cannot replace training-seed replication or protected confirmation. Existing upstream harness can replace writing a scorer only after comparing identical fixtures and verifying native template, code execution sandbox, tool schemas, stop/EOS, output parsing, benchmark versions and grader. Existing public teacher text can replace collection of development prefixes only after provenance and train/dev/test disjointness checks. A rank study must validate within strict binary, fixed parent, across held-out recipe families, rather than pool models and widths. These are requirements derived from the question, not claims that a particular package satisfies them.

## 3. Reading backlog: audited observations

### 3A. S75 current v5: every figure visually inspected

Read in part from [versioned PDF](https://arxiv.org/pdf/2608.06564v5) and [HTML](https://arxiv.org/html/2608.06564v5), 37 pages, nine figures. Complete underlying code/data and all text not certified. The following visual observations are separate from broader conclusions. Axis readings are approximate unless printed in a label or supported by a table; no raw plot reconstruction or generated-model measurement.

| Figure | Image reading, axes/labels, cross-check |
|---|---|
| 1 | Example Qwen3-4B tool/text decision: parent call >99.99%, RTN W3 text 99.98%, conditional on selected tokens. Illustrative not frequency of complete tool failure. |
| 2 | FP margin and quantized margin axes ticks -40,0,40; three panel slopes .83,.13,.00, flip counts 10,93,88 of160 (6.25%,58.125%,55%). Slopes near zero do not imply a reliable ranking. |
| 3 | CDF x absolute forecast error in pp (0,10,20,30), y fraction 0,.5,.9,1. Overall median1.0, p90 7.8; 316 middle cases med4.3/p90 11.9. A competing half-held empirical baseline overall median1.3, middle6.0. Claimed mechanism closer in47% vs33% baseline, remainder ties. Saturated endpoints make overall median look better. |
| 4 | Held-out flip histograms .05 bin width, 887 estimable and296 unestimable conditions (25% of1183). Mid-case median .12 vs .32, 37%/51% exceed .25. Do not discard unestimable conditions. |
| 5 | Heatmaps pooled tool/safety decisions by W8/W4 and A16/A8/A4, five models, diverging color scale. Red denotes negative correlation/slope, not negative accuracy. Distinguish pooled survival measure from task performance. |
| 6 | x A8,6,5,4,3 (W8), y pooled survival c. Qwen3-4B rotated tool approx1,.94,.83,.50,.11 vs plain .98,.37,.12,.10,.04; Granite rotated1,.96,.94,.86,.20 vs plain1,.52,.14,.04,.04. Individual whether-call values .11/.21/.56 at A4 in text are not necessarily the pooled points. Read approximations at tick positions. |
| 7 | Across 14 model RTN conditions, median survival .84,.22,0 for W4,W3,W2. At W4 spread .40 to1, W3 -.03 to.71, W2 top about .05. Not 14 independent training recipes. |
| 8 | Actual page 32 (zero-index31), 64 paired conditions. Which-tool W3 all zero after choice conditioning (eight prompts repeated five times); W2 36/64 zero, 30/32 GPTQ/GGUF vs6/32 RTN/activation-aware. Repeated prompts not 40 independent items. Some W3 conditions retain up to72% whether-call. |
| 9 | Error medians for constants borrowed from other models 2.6,26.8,13.6 pp at W4,W3,W2; 11 forecast conditions per width, two models. With own calibration in71 conditions, median11.1 to3.4. Do not transfer calibration constants without validation. |

Table 3 behavior: Qwen3-4B GGUF Q8 reference BFCLv4 component scores 95.0,89.2,78.7,25.5; Q4 95.8,89.2,81.4,24.5; IQ3 88.0,85.8,72.5,15.0; IQ2 87.5,88.3,68.2,7.5. Flip rates all .022,.027,.097 and call .047,.057,.208 with common readable counts 226 and106. This is Q8 reference, not original FP and BFCLv4, not v3. Exact margin-vs-behavior validation in paper at W4 Qwen3-4B cannot be extrapolated to W3/W2. The low-bit text states W3 full-vocabulary argmax anchor on should-call 30.6% vs other 28.8%; W4 77.2%/46.3%. Conditions total1183, forecasts1082, and repeated model/task/quantizer conditions are not independent models. Text aggregate median error1.0 vs per-model clustered median1.4 are different estimands. No contradiction from these different denominators. No strict-binary ranking result verified here.

### 3B. S24 Figure 1 versus appendix table

Read in part [primary PDF](https://arxiv.org/pdf/2408.01803), visually inspected Figure 1 page 2, read Table 13 text, table page image not delivered. Figure 1 horizontal ratio axis ticks 0,.025,.05,.075,.10,.125,.15, observed points .01 through .15, vertical accuracy about .1 to .8. Orange BoolQ varies roughly .55-.80, red RTE ~.5-.7, green HellaSwag ~.35-.40, blue ARC-easy ~.2-.45. At .09 ARC falls near .2, shaded bottom near .1, previous point near .45. The legend overlaps some early markers, so do not assign exact values there. Figure 1 does not plot perplexity; a text reference to PPL cannot be verified from that figure.

Table 13 displayed ratios and PPL (primary text-layer transcription, not digitization):

| ratio | PPL | ratio | PPL |
|---:|---:|---:|---:|
|.01|27.770422|.10|54.451229|
|.02|30.168285|.11|49.835159|
|.03|34.049734|.12|71.762848|
|.04|36.191769|.13|52.129317|
|.05|33.821476|.14|52.568348|
|.06|36.452296|.15|65.945448|
|.07|38.702617|.16|62.712751|
|.08|39.169894|.17|117.990227|
|.09|44.818825|.18|138.912356|

Text description of improvement through .05-.10 does not match the PPL series if interpreted as lower perplexity with more flipping. The smallest displayed PPL is .01; .10 is 1.961 times it, .18 is 5.002 times. There are local decreases, not a monotone improvement. No zero-flip reference in this table, no general conclusion that flipping helps. Figure accuracy fluctuations and PPL deterioration can coexist. Any PLAN sentence asserting the stated trend should be restricted pending the exact typeset table and reproduction data. Do not treat the plot as a direct measure of sign mobility in the Summit codec.

### 3C. Comprehensive Evaluation, experimental reconciliation fragment

Read in part [primary PDF](https://arxiv.org/pdf/2402.16775), Figure 6/7 and Table 3 actual page image. Pearson correlations of average PPL (WikiText2/C4/PTB) with task scores for pooled Qwen-Chat model/quantizer settings:

| Task/metric | r |
|---|---:|
| MMLU |-.892|
| C-EVAL |-.930|
| FLORES two directions |-.884 / -.904|
| XSum ROUGE1/2/L |-.768 / -.493 / -.222|
| CNN/DM ROUGE1/2/L |-.890 / -.849 / -.885|
| GSM8K |-.911|
| SNLI |-.583|
| FollowBench three levels |-.864 / -.899 / -.877|
| TruthfulQA |-.789|
| BBQ ambiguous/disambiguated |-.765 / +.806|

Mean absolute correlation approximately .790 over these 18 entries, not a pooled rank correlation. Figure 7 PPL vertical axis approximately 0-12, full precision model points roughly8.6,7.0,6.3; divergent 2-bit points are not all visible within scale. Figure 6 bias and fairness across bit widths, not accuracy. Correlation pooled over width/size/method cannot validate U3 across competing strict recipes at fixed Qwen3-1.7B. Positive BBQ disambiguated correlation and weak XSum ROUGE-L are important exceptions; scoring direction and metric semantics need full audit. Raw per-model data, all plots and code still outstanding. This observation does not justify adopting PPL or rejecting other proxy measures.

### 3D. Model files and exact codec accounting

Read in part from [LFM3 API](https://huggingface.co/api/models/LiquidAI/LFM3-1.7B) and [file pointer](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/model.safetensors). Served repository SHA f382538cba9c99c6706a608e91c567c7b530b751, modified 2026-12-02 22:33:24Z. Model file SHA256 135922caef64e81e52af88ede8b7c3ddaa9d6da220a9737fb3065275dbfb4330; Xet hash 2b9d5a54a773ac33ffd53bd50baf170ebeb718cd94ea271a8ef4c89a01b582f5. File display 3.46 GB, not an exact tensor count. Model is public, non-gated. API template includes BOS `<|startoftext|>`, EOS `<|im_end|>`, PAD `<|pad|>`, default reasoning enabled, preserve reasoning false; tool argument mapping is not necessarily a serialized JSON string. Need explicit disable, not implicit default. Not read full tokenizer.json or tokenizer_config. Direct raw/resolve/viewer code requests and `?show_tensors=true` or guessed `/api/models/.../safetensors` did not yield complete headers. Local DNS prevents two-stage HTTP range request. Exact byte retrieval remains an open engineering acquisition, not evidence of missing public files. Do not reconstruct a fake header from config.

Safetensors metadata-only protocol: read bytes0-7, little-endian uint64 header length H. Then read bytes8 through7+H inclusive; require 206 Content-Range, verify revision and expected length; parse JSON, preserve raw bytes and SHA256, verify offsets contiguous and byte size equals product(shape)*dtype size. If server sends 200 full file, terminate before downloading weights. No model tensor loaded. Compare tensor keys with exact converter dispatch, aliases and tied storage. Header alone cannot prove numerical tie or scale representability. Three requested headers remain unavailable: [LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/model.safetensors), [LFM2-350M](https://huggingface.co/LiquidAI/LFM2-350M/blob/main/model.safetensors), LFM3 above. Full [tokenizer](https://huggingface.co/LiquidAI/LFM3-1.7B/resolve/main/tokenizer.json) and [config](https://huggingface.co/LiquidAI/LFM3-1.7B/resolve/main/tokenizer_config.json) remain open. Earlier Batch11 recovery found file hashes for LFM2; no new exact headers claimed.

### 3E. LFM3 report: new primary architecture, deployment, and training readings

Read in part from the [88-page technical report](https://arxiv.org/pdf/2612.00514), published November 30, including actual page 7 Figure 2, page 11 Figures 3 and 4, page 16 §5, page 45 Table 28; primary text §§3,5,6,7, Appendix B Tables32-34 and quantization section. Not complete across all text/vision/audio figures or appendices. This is a major new reference for the LFM transfer specification. Its claimed 49.37/29-score average versus Qwen3.5-9B 47.24 is not a parent-retention result or an exact Summit score. The architecture figure independently confirms the previous code-based model: 24 layers, 13 gated convolutions k7, five local GQA window256, six global GQA partial RoPE; two RMSNorms per residual branch, Q/K RMSNorm, head-wise sigmoid gate, tied output. Diagram has no numerical weight-quality measurements. It establishes why transfer cannot simply use Qwen-specific assumptions of attention-only operators, universal RoPE or independent untied vocabulary matrices.

Figure 3 (page11): horizontal context ticks 0,32K,64K,96K,128K, with phone memory extended to 256K. Q4_0 weight format, batch1, llama.cpp, GPU offload, 100 generated tokens. Approximate plotted M5 peak memory LFM3 1.8,2.3,2.8,3.7 GB at 4K,32K,64K,128K, other models roughly 8-11GB at128K. M5 decode LFM3 roughly300,230,190,140 tok/s; nearest competing curve at128K around57 tok/s. Phone LFM3 decode about54,44,32,22 tok/s at 4K,32K,64K,128K; phone memory about5.2 GB at256K. Baseline curves truncate on signal9, not zero performance. Text and table report 2.44x decode and2.16x memory advantage at128K M5; phone measured5.24GB at256K. Approximate graphical readings confirm scale and direction. No strict-binary performance claim. Note that one can have identical packed weight bytes yet different long-context memory because only six global layers retain growing cache.

Figure 4 (page11): throughput at B300 BF16 grows with concurrency ticks1,4,16,64,256,1024. Purple reaches about42k output tok/s vs grey32k, red16k, teal14k, orange10k; exact text41710,32170,16050,14160,10140. Other two panels p95 latency log axis, B200, LFM3 RIPL vs others vLLM, different systems. At 100 req/s short request LFM3 around0.1s and long request around0.7s; cannot interpret as weight-bit effects. Context memory text reports actual slopes14.1,34.1,44.2 KiB/token for LFM3,Qwen3.5-4B,MiniCPM5-2B, vs KV-only slopes approximately12,32,42. Check: difference2.1-2.2 KiB. Tokenizer 128K byte BPE extended from65K, Hindi 2.4x fewer tokens and Thai4x; fixed native-token counts do not necessarily hold text exposure constant across families. Transfer preregistration should hold raw texts fixed and specify native truncation and token exposure rather than assume equivalent token counts.

Pretraining §5: ~15T web/synthetic,3T code/math/science,3T curated agentic,500B long128K,50B long256K. Sum21.55T rounds to22T. Base already follows chat template, default thinking trace, prefill empty trace for direct answer. No change in RoPE base during extension. This is a separate control source, not a reason to substitute base for instruct parent. Appendix B Table33 gives stage-dependent scores; four-stage SFT, mixed RL, multi-teacher on-policy distillation (MOPD), agentic RL. BFCLv4 58.52,68.22,70.48,71.39; IFBench48.16,72.45,71.16,73.03; AIME25 41.33,50.89,69.67,73.67; AA-LCR35.84,52.22,54.33,52.83. Nonmonotone task changes are not seed-level estimates. Table34 GPQA response length10574,6856,7185,7466; IFBench6320,6610,7123,8538; MATH-5006981,2594,not evaluated,2982. These reflect behavior and length changes rather than a binary quantization experiment. Any long reasoning score must not stand in for disabled-reasoning ruler.

Table28 exact visual confirmation of important Batch11 finding: text model evaluated with thinking ON, temperature .6, top-p1, no top-k, no repetition penalty, context32768, AMD MI325X. Scores:

| LFM3 file | GB | GPQA D | IFBench | IFStruct | MATH500 | Mean | Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
|BF16|3.47|62.6|74.1|93.8|96.6|81.8|100%|
|Q8_0|1.85|62.9|73.1|93.9|95.6|81.4|99.51%|
|Q5_K_M|1.26|61.0|73.5|93.6|95.3|80.9|98.90%|
|Q4_K_M|1.10|60.6|71.7|90.4|94.2|79.2|96.82%|
|Q4_0 no QAD|not released|61.6|69.0|87.2|93.8|77.9|95.23%|
|QAD-Q4_0|1.05|62.0|71.5|93.2|95.0|80.4|98.29%|

Gap recovery (80.4-77.9)/(81.8-77.9)=64.10%; absolute retention gain3.06 points on this suite. Teacher KL full vocabulary on supervised tokens of SFT mixture,20B tokens AdamW peak1e-5 end1e-7 for text. This is a distinct recipe from earlier S177 LFM2.5, and a new architecture-specific control to add to transfer protocol. It cannot replace thinking-off full-precision or strict conversion measurements. Q4_0 PTQ row not released, so do not imply it is an independently downloadable file. The table confirms claim arithmetic but not transfer to binary. No inference about performance of its FP source versus QAD packed without separate evidence.

### 3F. llama.cpp and Quamba2 code acquisition

Read in part, exact abbreviated revision used in Batch10. All three full source files are publicly text-accessible, not fully read line-by-line. No compilation or tests executed. The distinction between access and reading is important.

- [src/llama-quant.cpp, 3528 lines](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/src/llama-quant.cpp). Inspection lines261-355: `tensor_allows_quantization` excludes <2D tensors, `ssm_conv1d`, `shortconv.conv.weight`, vision `conv2d_spatial.weight`, audio `a.conv1d.*`, `conv_dw`, `a.gen.wav.quant.*`. Other architecture-specific gates/routers excluded as well. Q1_0 in low precision routing is not a guarantee all weights quantized. Stock converter explicitly rejects parts required by strict codec, so using `mostly` filename is insufficient. Prior Q/K-gain exceptions remain.
- [conversion/base.py, 3228 lines](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/conversion/base.py). Lines1085-1127 `_tensor_requires_f32` chooses 1D/norm and named conv etc; lines1447-1474 force 1D or `_norm.weight` to F32 even after per-tensor override, and preserve F16 vocabulary/output for MOSTLY_TQ1_0/TQ2_0. Lines1132-1163 show exact MXFP4 byte-layout repack (not binary). This is a useful precedent for physical format parity tests; cannot assume converter type overrides enforce strict format. Audit all emitted tensor types and separate duplicated matrix payload.
- [conversion/lfm3.py, 568 lines](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/conversion/lfm3.py). Inspect lines16-32 text filtering of media prefix and `lfm.` stripping, lines216-260 vision patch tensor split t=1 or2, norm and convolution remapping and projector LayerNorm/linears, lines344-377 audio config and exact preprocessor assertions, rotary base1e6, lines463-498 audio conv squeeze and depthformer tensor mapping, lines541-568 omni config and renames. Audio/vision paths do not belong in the text-only artifact; the released multimodal pack can contain other learned weights, so do not use its total bytes to assert text-codec completeness. Code paths not examined in these windows, including portions of vocabulary/metadata, still need full audit. Same old SHA does not prove current upstream status.
- [Quamba](https://github.com/enyac-group/Quamba) and [actual `.gitmodules`](https://raw.githubusercontent.com/enyac-group/Quamba/main/.gitmodules). Full 15-line gitmodules file read. Five pinned submodule paths declared: NVIDIA/cutlass, Dao-AILab/fast-hadamard-transform, EleutherAI/lm-evaluation-harness, enyac-group/mamba (SSH URL), NVIDIA/Megatron-LM. SSH URL does not prove private; public HTTPS counterpart is a separate route. Need exact gitlink SHAs and full sources; cannot claim whole checkout audited. Architecture/training controls in PLAN CH5 remain open. Neither mixed-precision Quamba nor online Hadamard runtime satisfies strict binary by name alone.

## 4. Additional discovery and acquisition results

### 4A. BitState, December 1, 2026

Read in part from [paper](https://arxiv.org/pdf/2612.01664), [HTML](https://arxiv.org/html/2612.01664v1), Figure2 actual p4, Table1 and README of [released code](https://github.com/ovo67/BitState_Code). New source not identified in served PLAN. Architecture genuinely binary learned coefficients including tied vocabulary, but discrete recurrent state model rather than converting a pretrained transformer. The actual Figure2 shows tied lookup and readout and finite multi-level integer state, update/reset gates, not one FP16 scale per group. Greedy integer forward; softmax in training/sampling. Model sizes expressed in storage bits, not standard parameter-count matched comparison. Table1 NLL, TinyStories and WikiText-103:

| Budget Mbit / M target tokens | BitState TS | BitNet1.58 TS | BitState WT103 | BitNet1.58 WT103 |
|---|---:|---:|---:|---:|
|8/2|2.65|3.62|4.48|5.59|
|32/8|2.12|2.45|3.83|4.25|
|128/32|1.77|1.91|3.35|3.59|

Largest BitState 128 Mbit about16 MB, 32M targets, context128; no 1.7B parent or downstream ten tasks. At largest WT103 budget NLL difference .24 implies PPL ratio exp(-.24)=.7866 versus BitNet, not a benchmark retention percentage. Code repo exists with train.py/evaluate.py/prepare_data.py and bitstate folder, README has fixed input SHA256 verification, actual training target counts, seed1/data seed1234, context evaluation JSON. Fixed 128-token training and 1024 context test reported; not full context figure inspection (screenshot p5 failed). Dataset-specific vocabulary pruning uses validation split for TinyStories, so not a clean claim of completely unseen validation vocabulary. This does not prove evaluation contamination in NLL itself; record preprocessing. No license file visible at root, paper CC-BY4.0 does not automatically license code. Full implementation not yet read. Useful architecture and optimizer control, not transferable retention evidence. Paper's energy metric is arithmetic cost, not measured device power.

### 4B. QDA, November 17, 2026: directly relevant proxy ranking study

Read in part from [19-page original PDF](https://arxiv.org/pdf/2611.23388), actual Figure2 page3, §4 score equations, Appendix signal comparison. New lead for U3. Four reasoning models (Qwen3.5-9B, Qwen3.6-35B-A3B, Qwen3.8-27B, DeepSeek-R1-Distill-Llama-8B), 36 checkpoints over three precision settings, 44 same-model-and-precision pairs after excluding differences <0.05 raw points. Figure2(c) x agreement 50,75,100% marks layer error73%, KL82%, full eval100% by definition. It measures pairwise order agreement, not Spearman and not independent pairs. Approximate counts 32/44 vs36/44, difference only four pair decisions, no claim of statistical significance from these dependent counts. Figure2(a) x models, y score difference vs BF16, QDA W4A16 -2.1,-0.8,+0.3,-1.5. W3A16 Qwen3.5-9B GPTQ -46.4, AWQ -58.7, reverses W4 ranking. Figure2(b) scale-precision-aware GPTQ W4A8 improvements +5.3,-1.0,-0.8,-0.3 across models; measured kernel precision matters. Reported mean gains over strongest public baseline .9,1.4,2.2 raw points for W4A16,W4A8,W3A16; not strict codec. Article says library/evaluator/harness will release; not a verified released implementation.

Proxy method: reference teacher-generated traces, math/science/code/writing/planning, distinct test prompts, 0.49-1.13M positions. Evaluate served kernel on fixed prefixes; group tail into a single bucket after top128 teacher tokens. Exact identity from conditional KL decomposition: for head set H, tail T with P(T)=p and Q(T)=q,

`KL(P||Q) = sum_H P_i log(P_i/Q_i) + p log(p/q) + p KL(P(.|T)||Q(.|T))`.

The coarse score is a lower bound, exact iff conditional tail distributions agree (or tail mass zero). It is not a monotone ranking transformation across checkpoints. Their measured cache tail probability .015-.048% and nine full-distribution comparisons 0-.4% lower coarse score. At 1-bit the student's tail redistribution can be severe; validate per candidate, don't assume .4%. Their proxy uses reasoning-on traces of larger models, not disabled-reasoning Qwen3-1.7B. Need group-aware holdout and a behavioral loop guard. The paper's transfer skepticism is a testable alternative, not a proof that no common algorithm can transfer: same numerical settings vs frozen adaptive procedure must remain distinct.

### 4C. JointQ, November 16, 2026, S33/S115

Read in part [49-page PDF](https://arxiv.org/pdf/2611.20384), [HTML](https://arxiv.org/html/2611.20384v1), §3/4 and Tables3,8,11,12 selected text, screenshots of figures on zero-based22,44,46 failed. Already in served source register. Claimed 14/16 accuracy gains and12/16 PPL gains vs vanilla GPTQ across W3/W4 and group/channel settings. Unregularized local objective has nonincrease by warm start and coordinate refinement, yet only10/16 PPL gains, 11/16 accuracy gains with4 losses1 tie. Explicit numerical counterexamples in text: Llama2-7B W4 per-channel layer-error ratio .91, PPL6.17 to6.27, task mean .6816 to.6694; Qwen3-14B W3 per-channel ratio .66, PPL13.84 to20.20. Table12 comparing optimized GPTQ, W4G128 64 calibration seq: PPL win19/20 but accuracy win9/20, average -0.046pp CI[-.194,.102]. Cannot select purely by activation error. No figure claim upgraded to visually verified. Full proofs/code not examined.

Independent strict adaptation derivation: given row target w and activation Hessian H positive semidefinite, for fixed binary signs b_i, define B_{ig}=b_i if i belongs to group g else0. Approximate w by Bs. E=(w-Bs)^T H(w-Bs). Normal equations `(B^T H B)s=B^T H w`; if SPD, unique unconstrained solution. For nonnegative s solve NNLS, or exploit whole-group sign flips to absorb signed scale exactly without changing physical format. For one group g at fixed others, residual r=w-sum_{h!=g}B_h s_h, optimum `s_g=(B_g^T H r)/(B_g^T H B_g)` if denominator>0. Flip one sign and recompute group or all scales, accept only after quantizing scales to FP16 and evaluating actual E. Always include incumbent as candidate. Monotonicity is then a property of actual evaluated local E, not of teacher KL or benchmark score. Singular Hessian requires explicit tie-breaking or regularization; regularized objective has different monotonicity. This is derived from elementary quadratic minimization, not a claim that JointQ already ran strict binary. It fits strict row grouping and is complementary to previous recovery addendum's ARB-inspired scale refit. Candidate test only.

### 4D. Other new leads: RFS, PLoQ, measurement artifacts

Each read in part; add to follow-up register, not scientific conclusions. [Rotated Fourier Surrogate, Nov30](https://arxiv.org/pdf/2612.00568), main abstract and §5.3-5.5 tables. ResNet20 CIFAR10 W1A1 best-of-three86.14, mean85.78±.32 vs FDA-BNN85.86 best; FP32 92.10. Binary example is vision, Qwen3-8B diffusion recommendation at MXFP4/MXFP8 and NVFP4 reasoning results are different tasks/widths. Candidate surrogate gradient not direct evidence at 1.7B. [PLoQ, Nov20](https://arxiv.org/pdf/2611.27092), Tables3/5/6/9 and method text; screenshot p8 failed. Prompt-dependent activation basis retained during generation, thus separate inference-transform track if considered. Llama3.2-1B W4KV4A16 PPL10.452, ResQ12.005, PLoQ11.329 (2k); recover .676/1.553=43.53% of activation gap. MMLU28.1 to33.7, commonsense47.9 to48.2. W4 weights, no binary training proof. [Measurement Artifacts, Nov24](https://arxiv.org/pdf/2611.32848), eight <2B models, FP16/int8/NF4; §4 figure text and numerical claims. SmolLM2-135M HaluEval same items FP16 97.5% released-order vs .5% reverse vs47.6% cloze; pooled cyclic vs cloze change rank rho .13 across64 changes; significant discrepancy14/64. This concerns scoring protocol sensitivity, not strict conversion. Add evaluation guardrail candidate: evaluate permutation and parser fixtures on a separate diagnostic set; do not redefine frozen ruler retrospectively. Figures and code not fully read.

### 4E. Public Boole baseline and tools: additional primary card verification

Read in part [packed model card](https://huggingface.co/precision-numerics/Boole-1.7B), [GGUF export card](https://huggingface.co/precision-numerics/Boole-1.7B-GGUF), [announcement](https://precisionnumerics.ai/blog/boole-1p7b). Apache2.0 weights/runtime, October11 announcement. All ten named tasks; EvalScope1.4.2 and bfcl-eval2025.10.27.1. Zero-shot native templates with enable_thinking=false, greedy temp0,p1, seed42 once except GPQA temp.6,p.95, ten sampled repetitions seeds42-51. Context16384 except BFCL40960 capped by model. Token maxima in ruler order:8192,4096,2048,2048,4096,8192,8192,4096,2048,4096. Code augmented pass@1, IF tasks average strict prompt/instruction, math grader deadline10s; BFCL13 single-turn subsets, `is_fc_model=false`, `underscore_to_dot=false`. Therefore use as historical same-harness bridge; do not replace the full BFCLv3 gate. The interactive per-task data not obtained from article shell, no invented per-task numbers. Parent means verified from announcement. Packed source247.1MB vs GGUF292.1MB due to separately stored embedding and output; +45MB=18.21% overhead. Source loader pinned vLLM0.31.0/humming-kernels0.1.16, runtime repo [boole-demo](https://github.com/PrecisionNumerics/boole-demo) direct request failed; no training recipe verified. GGUF flags `--reasoning off` shown but flag alone not behavioral parity. Figure on blog weights sizes uses packed source rather than expanded GGUF; preserve both size metrics.

[llm-bench](https://github.com/haxlys/llm-bench) public candidate wrapper for Apple Silicon, local servers, lm-eval and EvalPlus/BFCL runners. Read in part repository overview; date and licence and exact task versions not yet verified, so not an established pre-Nov15 shortcut. Candidate tools EvalScope [repository](https://github.com/modelscope/evalscope), [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness), [BFCL](https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard), [EvalPlus](https://github.com/evalplus/evalplus), [MLX LM](https://github.com/ml-explore/mlx-lm). These are acquisition routes, not completed audits. Test same item-level output fixtures before substituting server backend; no reason to build a new evaluator merely because the backend changes. No paid inference API needed for localhost.

### 4F. More public training code and teacher data routes

Read in part, primary repository READMEs, file trees and licence labels (not full code audits). These are actionable acquisition leads, not assertions that these trainers meet the Summit codec.

| Project | Primary location and actual asset | Licence stated by source | What it can check, and limitation |
|---|---|---|---|
| ParetoQ S47 | [repository](https://github.com/facebookresearch/ParetoQ), `train.py`, `1_run_train.sh`, `2_run_eval.sh`, `models/`, `utils/`, three result images | BSD-3 as stated in README | Existing multi-width training scaffold; use as reference for optimizer and quantizer test fixtures. Not an exact tied binary g128 trainer. |
| OneBit S9 | [repository](https://github.com/xuyuzhuang11/OneBit), `checkpoints`, `data`, `evaluation`, `llama_factory`, `scripts`, `transformers` | MIT as stated in README for code and checkpoints; upstream dependencies separate | Existing initialization/train/package pipeline and KD implementation; extra input/output vectors and added normalization differ from strict format. |
| BitNet | [official inference repository](https://github.com/microsoft/BitNet), `preset_kernels`, `src`, `gpu`, `utils`, `run_inference_server.py` | MIT label | ARM/x86 ternary inference reference and correctness fixtures; not the full 4T-token pretraining recipe. |
| TII onebitllms | [repository](https://github.com/tiiuae/onebitllms), `src/onebitllms`, `tests`, `examples` | Licence file exists; contents not inspected | Ternary Falcon-E-1B fine-tuning interface and conversion test candidates; existing NVIDIA CUDA path, not MLX and not strict binary. Date of exact revision still to pin. |
| LLM-QAT | [repository](https://github.com/facebookresearch/LLM-QAT) | Licence file exists, full contents not newly inspected | Data-free distillation scaffold, separate quantization scheme; README points to ParetoQ as later framework. |
| ARB-LLM S184 | [repository](https://github.com/ZHITENGLI/ARB-LLM), [supplement](https://proceedings.iclr.cc/paper_files/paper/2025/file/ea5ffdf7da91256ecd2770f9fd2dade9-Supplemental-Conference.pdf) | Not newly verified | Earlier Batch11 recovery: bitmaps and scale vectors are not within strict representation; use objective/scale-refit derivations rather than its physical format. |
| CEWT | [correct implementation path](https://raw.githubusercontent.com/1733116199/cewt/main/src/models/quantization/base_linear.py) | Not newly verified | Earlier recovery of implementation, norm-restoration and pseudo-quantization paths; do not mistake these for actual strict binary forward computation. |
| PrismML | [Bonsai-demo](https://github.com/PrismML-Eng/Bonsai-demo), [model hub](https://huggingface.co/prism-ml) | See exact model cards; separate code and data rights | Deployment artifacts and format checks, no complete training recipe acquired. |
| Precision Numerics | [model hub](https://huggingface.co/precision-numerics), [boole-demo](https://github.com/PrecisionNumerics/boole-demo) | Boole card Apache-2.0; trainer unknown | Baseline and packed/tied representation audit, not a released trainer established here. |
| S19, S20, S65, S73 | [ThakiCloud](https://github.com/ThakiCloud/bonsai-1bit-repro), [discussion](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/discussions/44), [OpenBonsai](https://github.com/esokullu/openbonsai), [Sky-is-green](https://github.com/sky-is-green/bonsai2-ternary-forensics) | Exact code/data licences not freshly verified | Previously acquired forensic records, no full fresh tree audit. Do not confuse successful forensic reconstruction with independently demonstrated parent conversion. |

The plan's explicit queue §6 could not be read from the current GitHub snapshot. Consequently I cannot enumerate its entries or certify that every promised-code release has been checked. This table is an actual partial acquisition list, not a reconstructed replacement for the queue.

A particularly relevant newer dataset lead, whose initial release date I could not establish, is [YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking](https://huggingface.co/datasets/YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking). Read in part, primary card and sample rows. Teacher is Qwen3-4B-Instruct-2507, using Qwen3-1.7B tokenizer/template with thinking disabled; 76,800 trajectories, 21,596,089 prompt tokens and 264,338,320 completion tokens; 285,934,409 total. Mean completion 3,441.91 tokens; 10,974 hit 8192 (14.29%). Exact token IDs and SHA256s are supplied. Sources are NVIDIA OpenMathReasoning, OpenScienceReasoning-2 and OpenCodeReasoning. Dataset explicitly does not grant a new blanket licence over underlying prompts. API metadata and commit-history URL failed, so no pre-Nov15 date eligibility claimed. Good candidate for preflight and secondary teacher comparison after contamination/date checks; NOT exact parent logits, not same teacher and not the primary confirmation set. Full distributions cannot be recovered from sampled tokens. A public dataset of text from a different teacher cannot replace a fixed parent's forward-KL target. [LFM tool-aware dataset v4](https://huggingface.co/datasets/matbee/lfm2-tool-aware-dataset-v4) and [v2](https://huggingface.co/datasets/matbee/lfm2-tool-aware-dataset-v2) are discovery leads, not fully read. The former is explicitly an LFM2.5-Audio fine-tuning project, not a verified LFM text-parent cache. No claim that no exact LFM or Qwen teacher cache exists.

### 4G. Runtime and format discoveries

Read in part, public issue/discussion/release records, not build or merge verification. The project should maintain separate runtime eligibility and recipe eligibility columns. Exact upstream merge SHA and date matter more than a claimed patch date.

| Date or date status | Source | Observation and classification |
|---|---|---|
| Nov20 discussion | [llama.cpp discussion 32671](https://github.com/ggml-org/llama.cpp/discussions/32671) | LittleBit2 factorized Qwen3-8B patch: reported 1457 vs5028 MB, PPL22.31 vs8.78, CPU18.1 vs7.7 and GPU57.8 vs30 tok/s. PPL ratio2.541; physical size ratio.290. Not 0.55 bits across the original dense parameter count merely because latent codes have that label. Proposed patch, not verified merged upstream. |
| Nov22 issue | [LittleBit GGUF issue 1](https://github.com/GeniusDevam/littlebit-gguf/issues/1) | Integration lead; separate factorized representation. |
| Nov27 fork release | [llama-modchip releases](https://github.com/synchopate/llama-modchip/releases) | Fork experiment, not evidence of upstream merge. |
| Nov28 discussion | [llama.cpp discussion 15021](https://github.com/ggml-org/llama.cpp/discussions/15021) | GPU kernel discussion, not verified shipped support. |
| Nov17 issue | [llama.cpp issue 29058](https://github.com/ggml-org/llama.cpp/issues/29058) | PQ2_0/PTQ1_0 support lead; no validated merge or correctness evidence. |
| current listing | [MLX releases](https://github.com/ml-explore/mlx/releases), [MLX Swift LM releases](https://github.com/ml-explore/mlx-swift-lm/releases) | Metal 1-bit and Prism Hadamard Qwen support leads. Explicit Hadamard execution belongs in runtime-transform track. Pin exact revision and verify format separately. S116's earlier pin e0408d47328de4f6a1a67dae48db74c60f16c423 is an acquisition starting point, not a new verified commit. |
| October13 lead | [lowbit-atlas](https://github.com/matheus-c-feitosa/lowbit-atlas) | Kernel correctness and reference implementation lead, not audited here. |

No new runtime support was built, executed or independently benchmarked in this batch. A fork being able to read an artifact is not proof its arithmetic matches the frozen decoder; inference performance does not make the artifact format eligible. The survey of merge histories remains incomplete.

## 5. Additional backlog figure audit

Every source here is read in part; actual page images are distinguished from text layers. Approximate values are visual readings by linear interpolation between neighboring labelled axis ticks, with rounding appropriate to the plot; no fabricated pixel precision. Not a full proof/code or all-figure audit. These observations can identify targeted corrections to check against original sources, but not change the four scientific probabilities.

### 5A. S47 ParetoQ, figures 2, 3 and 4

[Primary PDF](https://arxiv.org/pdf/2502.02631), actual page images PDF pages 4 and 5 (zero-based 3 and 4). Figure2 x fraction full-precision training (0, .2, .4, .6, .8, 1); y average accuracy, ticks35,40,45. At x0 ternary around40.7, two-bit41.6, three/four-bit around43.5. At .9 ternary44.9, two-bit46.3, three-bit48.2, four-bit48.5. At 1 ternary35.4 and two-bit34.5, three-bit45.4, four-bit47.5. Approximate reads, not table transcriptions. There is no one-bit curve in Figure2. The nonmonotonic boundary means one cannot equate almost-all-FP-then-QAT with pure PTQ or conclude a universal optimal FP fraction for binary.

Figure3 model categories MobileLLM125M,350M,600M,1B,1.5B and Llama3 1B/3B; accuracy ticks around40 to65. In 1-bit panel MobileLLM1.5B FP62.7, best fine-tune around57.1, scratch around53; Llama3-3B FP65.3, binary fine-tune around59.4, scratch around54 at100B tokens. Visual ratio 59.4/65.3=90.96% of their own mean, not Summit retention or verified packed vocabulary. Ternary Llama3-3B around62.5 relative65.3. Curves near each other around30/100B tokens do not imply convergence at every model scale or every architecture. All these are reported model bodies and author's suite.

Figure4 normalized L1 deviation from original weights: approximate binary median .47 and range .23 to1.02, ternary center .46 and range .28 to.75, 2-bit .37 and .22 to.47, 3-bit .11 and .055 to.145, 4-bit .08 and .04 to.12. Text's rough 10-20% vs40% describes central trends, not bound. A normalized L1 distance is not proportion of sign flips. E.g. w=(1,1) and v=(2,2) yield normalized L1=1 with zero flips; w=(.001,1) and v=(-.001,1) yield one flip in two entries and normalized L1=.002/1.001. This independently derived counterexample rules out interpreting Fig4 as a count of sign changes. Requested three figures are inspected; all remaining paper appendices and trainer files not fully inspected.

### 5B. S7, S9, S14, S15, S17

- S7 [BitNet b1.58 2B4T](https://arxiv.org/pdf/2504.12285), actual Figure1 printed page1. x GB ticks0 to6; y mean11 tasks ticks50,52,...66. Red star ~.4GB and60.7, Qwen2.5-1.5B 2.6GB/61, Qwen2.5-3B5.5GB/65.1, SmolLM2-1.7B3.2GB/58.5. Confirms frontier relative to displayed comparators, not same-parent retention. The plotted 2B is three-valued despite '1-bit' terminology. Page4 training schedule text inspected, other figures/appendices not certified.
- S9 [OneBit](https://arxiv.org/pdf/2402.11295), Figure1 printed page2 and Figure2 printed page5 actual images. Figure1 Wikitext2 PPL LLaMA7B, x16,8,4,2,1 bits, y6,8,10,12,14,16. All methods around5.7 at16/8, around5.9-6.1 at4; OmniQuant2bit~15.3, GPTQ/LLM-QAT lines cross upper plot boundary before2bit, so exact high PPL not read from this image; OneBit1bit star~10.0. Figure2 actual architecture includes learned input and output vectors and normalization; sign matrix plus those vectors. For hypothetical square 4096 matrix two FP16 vectors add 16*8192/4096²=.0078125 bpw, regardless of how cheap their storage is. Does not have row-group-only scales or same graph. All other measured plots and code outstanding.
- S14 [Stochastic Mirror Descent](https://arxiv.org/pdf/1906.03830), actual p12 Figures5/6. Fig5 log Euclidean distance, multiple initializations; values not raw distances. MNIST init4 lowest roughly1.88, CIFAR init2 lowest roughly2.76, other bars roughly2.4-4.3. Fig6 absolute-weight x0-.05 tick.01, y0-300k ticks50k, l1 grey peak roughly .0023/290k, l10 green .0243/290k with broad magnitude distribution. Reconfirms earlier patent-drawing comparison (not fresh Caltech patent acquisition). Not a binary endpoint or LLM benchmark. Other figures and training implementation unverified.
- S15 [Democratic representations](https://arxiv.org/pdf/1401.3420), actual Figure1 p3. x128 coefficients, ticks1,16,32,...128; y -3 to3, tick1. Democratic blue saturates many coefficients around +/-1 but many remain interior; least squares red ranges roughly -1.5 to1.5; sparse green numerous zeros and extrema around -3 to2.2. Caption gives PAPR 11.1/16.2/29.9 dB respectively for a 64x128 subsampled DCT. These caption values are not recalculated from raw coefficients. Overcomplete representation has extra degrees of freedom, not a theorem that arbitrary pretrained weights admit exact sign-only reparameterization at fixed width. Rest of proofs and measured figures outstanding.
- S17 [Regularized mirror descent](https://arxiv.org/pdf/2202.10788), actual Figure1 p7. With 25% random labels, RMD lambda .7 to2.0, test about83.4 to87 around1.2 then84.5 at2.0; train about67 to82; SGD reference roughly79.5/80. Weight decay lambda .001-.004, train about70 to98, test about80 near.0012 then67 at.002 and74 at.004. Visual estimates on accuracy axis65-100. Caption says actual label differences about22.5%. Supports regularization comparison under this controlled image experiment, not exact binary LLM projection or robustness to teacher errors. Other figures/proofs/code outstanding.

### 5C. S74, an independently discovered arithmetic discrepancy

[LFQ primary PDF](https://arxiv.org/pdf/2605.29756), actual Figure1 and adjacent equations printed p4, §2 example text and §3.2. For L1-Qwen-7B-Max greedy AIME example, panel a shows FP probability for 'where' about.55, block PTQ .43, LFQ .61; 'here' around.29,.46,.25. The printed table gives block PTQ MSE .09 and KL .07 vs LFQ .18 and .01. Panel b shows 'Wait' around.38,.44,.42; 'But' .17,.11,.17, MSE .13 vs .28, KL .07 vs .03. This is a single reasoning-on example, not evidence for whole-model metric selection. Separate from the bars is a two-category worked example, where teacher is (.6,.4), student i (.4,.6), student ii (.9,.1). The paper prints MSE .08 versus .18 (correct). Its cross-entropy expression for i is `-.6 ln .4 - .4 ln .6`, about .7541. For ii it prints `-.9 ln .6 - .1 ln .4`, about .55137. That reverses reference and prediction. Correct forward CE for ii is `-.6 ln .9 - .4 ln .1` = .98425. Teacher entropy = `-.6 ln .6 - .4 ln .4` = .673012. Correct forward KLs are .08109 versus .31124: **the more MSE-distant student ii, which matches teacher top1, also has higher forward KL**. The specific worked claim that CE necessarily ranks the two students in the opposite order is false for the displayed probabilities. Reverse cross entropy is not reverse KL either, since student entropy differs. The plotted empirical example could still have its reported KL ordering; the algebraic error alone does not falsify that observation. Raw logits, loss implementation and other figures have not been audited, so request an author correction or check actual implementation before drawing a general claim. This example also independently shows top1 preservation and forward KL can disagree, particularly at confident incorrect tail allocations. Add to U3 counterexample register, not a probability revision.

### 5D. Additional two factorization figures

S137 [All for 1-Bit](https://arxiv.org/pdf/2609.06161), actual Figure1 p1. x physical size in GB log ticks1,10,100; y mean accuracy30 to80, ticks10. G4 strict claimed target-linear 1bit point ~1.2GB/49; L8 around1.4GB/46. At red dashed 2.5-bit L8 ~2.7GB/67, Q14 ~6GB/70, L70 around10-12GB/73. Approximate plot reads. Solid red 1bit series and dashed 2.5bit series not interchangeable; blue full precision models different parameter counts. Title's 1-bit budget specifically covers target linear weights, not necessarily original full model including tied embeddings. Factorization and allocation alter representation. Confirm graph and factor shapes before borrowing. No full implementation/proof audit.

S155 [BWLA](https://arxiv.org/pdf/2605.00422), actual Figure1 p1. x GB log ticks1,10; y mean QA accuracy ticks35,40,...70. Qwen3-8B BWLA A16 ~53, A6 ~50, ARB A16 ~40.5/A6~35.2; Qwen3-14B BWLA ~63.5/~60; Qwen3-32B ~69.5/~68; Llama2-70B ~71.6/~70.5. Read interpolated from axis, not matched parent. Text claims negligible activation degradation, but plot suggests a nonzero ~3-point loss at 8B, with smaller loss at largest size. Activation robustness at these larger sizes and low-rank/orthogonal representation is not strict Qwen3-1.7B conversion. No full code/appendix audit.

### 5E. Complete backlog status register (not a completion certificate)

Every source below is **read in part** where a primary page/text is named, **not read** where only location or failed request exists. A source is not labelled blocked merely because it was not finished. Direct links are exact acquisition routes. No conclusion of this review requires treating an unread item as evidence. PDF open and screenshot are separate steps; some text-accessible PDFs returned internal errors for the image service. Local raw HTTP fetches failed DNS. Where the primary PDF opens, the remaining reading is a reviewer obligation, not an owner task.

| Source | Primary URL | Actual fresh scope and remaining obligation |
|---|---|---|
| S7 | [2504.12285](https://arxiv.org/pdf/2504.12285) | Partial: 14-page PDF open, schedule p4 and Figure1 viewed; remaining plots and appendix/code. |
| S9 | [2402.11295](https://arxiv.org/pdf/2402.11295) | Partial:19-page PDF, Figs1/2, code tree; remaining figures and training code. |
| S14 | [1906.03830](https://arxiv.org/pdf/1906.03830) | Partial: Figs5/6 and earlier paper image provenance; all remaining proofs/plots/code. |
| S15 | [1401.3420](https://arxiv.org/pdf/1401.3420) | Partial:43-page PDF, Fig1; other plots/proofs. |
| S17 | [2202.10788](https://arxiv.org/pdf/2202.10788) | Partial:18-page PDF, Fig1; remaining plots/proofs and code. |
| S22 | [2506.04985](https://arxiv.org/pdf/2506.04985) | Partial:28-page primary PDF opening text only; no new figure claim. |
| S23 | [2611.07233](https://arxiv.org/pdf/2611.07233) | Partial:38-page opening text; no fresh figure verification. |
| S33 | [2611.20384](https://arxiv.org/pdf/2611.20384), [HTML](https://arxiv.org/html/2611.20384v1) | Partial: main method and tables; screenshots of Figs on p22,44,46 failed, proofs/implementation remain. |
| S34 | [2610.22621](https://arxiv.org/pdf/2610.22621) | Not read: direct PDF inaccessible in this pass. Alternate version/author site still acquisition obligation; not proven inaccessible everywhere. |
| S36 | [2505.11076](https://arxiv.org/pdf/2505.11076) | Partial:13-page TMLR primary opening text, remaining figures/code. |
| S44 | [2609.01587](https://arxiv.org/pdf/2609.01587) | Partial:11 pages opened, p4 actual page contained text not requested figure; controlled correlation .377 to~.05 reported text, earlier Batch11 selected images, no claim full fresh audit. |
| S52 | [2606.26650](https://arxiv.org/pdf/2606.26650) | Partial:19-page opening text; remaining figure audit. |
| S55 | [2001.02786](https://arxiv.org/pdf/2001.02786) | Partial:11-page opening text; remaining proof/figure/code audit. |
| S61 | [2503.16870](https://arxiv.org/pdf/2503.16870) | Partial:24-page opening text and Fig1 caption located, not visually verified in this pass; remaining logit sampling proof/code. |
| S71 | [2609.09867v2](https://arxiv.org/pdf/2609.09867v2) | Partial:39-page source, text §4.1, figure text-layer axes, screenshot p3 failed; earlier wrong-page issue not resolved. |
| S74 | [2605.29756](https://arxiv.org/pdf/2605.29756) | Partial:19-page source, Figure1 p4 actual and algebraic error verified; remaining figures/code. |
| S75 | [2608.06564v5](https://arxiv.org/pdf/2608.06564v5), [HTML](https://arxiv.org/html/2608.06564v5) | Partial:all nine figure images viewed and checked against selected text, full implementation/appendices not certified. |
| S135 | [2211.03741](https://arxiv.org/pdf/2211.03741) | Partial:18-page opening text and Figure1 description; screenshot p3 failed. |
| S136 | [2510.03275](https://arxiv.org/pdf/2510.03275) | Partial:8-page opening text and diagram descriptions; no visual verification. Text specifies upsampling, therefore physical storage and runtime must include OSR. |
| S137 | [2609.06161](https://arxiv.org/pdf/2609.06161) | Partial:32-page source and actual Fig1; rest of figures and repository. |
| S155 | [2605.00422](https://arxiv.org/pdf/2605.00422) | Partial:27-page source and actual Fig1; rest of figures/code. |
| S169 | [2407.12327](https://arxiv.org/pdf/2407.12327) | Partial:41-page opening text; Batch11 previously inspected selected figures; remaining new visual audit. |
| S47 | [2502.02631](https://arxiv.org/pdf/2502.02631) | Partial:all three requested Figures2-4 now inspected, no full appendix or repo audit. |
| S24 | [2408.01803](https://arxiv.org/pdf/2408.01803) | Partial:Figure1 actual, Table13 text; inconsistency documented in §3; table screenshot failed. |
| S184 ARB | [ICLR official supplement](https://proceedings.iclr.cc/paper_files/paper/2025/file/ea5ffdf7da91256ecd2770f9fd2dade9-Supplemental-Conference.pdf), [release PDF](https://github.com/ZHITENGLI/ARB-LLM/releases/download/v1/supplementary.pdf) | Partial: proceedings text accessible, prior Batch11 supplement analysis, actual requested figure screenshots failed; original release binary failed previously. |
| llama.cpp | [quantizer](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/src/llama-quant.cpp), [base converter](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/conversion/base.py), [LFM3 converter](https://raw.githubusercontent.com/ggml-org/llama.cpp/0e4e925/conversion/lfm3.py) | Partial: portions in §3, remaining full line audit, especially vision/audio. Exact full SHA still to pin. |
| S185 Quamba2 | [repo](https://github.com/enyac-group/Quamba), [gitmodules](https://github.com/enyac-group/Quamba/blob/main/.gitmodules) | Partial: submodule paths acquired, not complete exact pinned submodule code. |
| S12 LFM2 | [HTML](https://arxiv.org/html/2511.23404v1), [PDF](https://arxiv.org/pdf/2511.23404) | Partial: text, PDF access failed; figures not newly seen. |
| LFM3 report | [PDF](https://arxiv.org/pdf/2612.00514), [HTML](https://arxiv.org/html/2612.00514v1) | Partial: figures2-4/Table28 actual, selected sections3/5/6/7 and appendix tables, complete sections/A/B not certified. |
| S191 Displacement Is Not Direction | [PDF](https://arxiv.org/pdf/2606.19558) | Partial:12-page source text opening and prior Batch11 main figures; GitHub reference text find no verified new source tree; remaining appendices/data/code. |
| S51 Accuracy Is Not All You Need | [PDF](https://arxiv.org/pdf/2407.09141) | Partial:26-page source opening and prior Batch11 plots, source text mentions dependency repos, exact author code/data release not resolved. |
| Comprehensive Evaluation | [PDF](https://arxiv.org/pdf/2402.16775) | Partial:Table3, Figs6/7, experimental passages, see §3; full reconciliation and code outstanding. |
| S145 Bolt | [PDF](https://arxiv.org/pdf/2610.33039), [HTML](https://arxiv.org/html/2610.33039v1), [abstract/version list](https://arxiv.org/abs/2610.33039) | Partial: main paper accessed, promised appendix not found in served source. No certified separate appendix; author page and version history need continued search. |
| LFM3 tokenizer | [JSON](https://huggingface.co/LiquidAI/LFM3-1.7B/resolve/main/tokenizer.json), [config](https://huggingface.co/LiquidAI/LFM3-1.7B/resolve/main/tokenizer_config.json), [model API](https://huggingface.co/api/models/LiquidAI/LFM3-1.7B) | Partial: metadata and previously inspected template, full tokenizer vocabulary/merges not acquired; viewer/raw routes limited. |
| LFM2/LFM3 headers | [1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B/tree/main), [350M](https://huggingface.co/LiquidAI/LFM2-350M/tree/main), [LFM3](https://huggingface.co/LiquidAI/LFM3-1.7B/tree/main) | Not read actual binary headers: metadata/filenames/SHAs only. Range requests need a network-capable source route, not whole-model load. No tensor list invented from architecture. |

### 5F. Claim-level crosswalk for the current accessible PLAN snapshot

The complete current research-document tree was not obtainable. This is a crosswalk of identifiable claims in the retrieved [PLAN.md](../../PLAN.md), prior Batch11 audit and named source register, not a claim to have checked every line in every research file. “Confirmed” below means a specific numerical or structural observation was checked against a source page, not that all arguments in that source are endorsed. Corrections derived from incomplete sources are proposed errata to verify, not adopted project decisions.

| PLAN location / source | Disposition | Exact issue and resolution |
|---|---|---|
| U3, cheap selector | Not closed | QDA same-setting pairs and JointQ counterexamples are new observations. Neither validates ranking across held-out strict-binary recipe families on Qwen3-1.7B. The existing U3 small-decoder next-token result is not the ten-task outcome. |
| U4, Bonsai and Boole | Scope correction | Boole card verifies BFCL single-turn subset and GGUF duplicated vocabulary; compare packed and expanded files separately. Parent means belong to the named harness only. Earlier S1-S5 originals still absent. |
| U5, S71 contextual moves | Not checkable visually in this batch | Text-layer state count and RMSE do not establish Figure1 page-image verification. Exact revision and lattice details must be preserved. |
| P3, training-free or low-bit PTQ | Not closed | Ternix training, Lightwave expert adaptation, AF1 factorization, BWLA low-rank/rotation and JointQ local objectives cannot be labelled exact-format successes merely from headline bits. |
| CH5, hybrid architecture exceptions | Structural cross-check | LFM3 Figure2 verifies convolution, local/global GQA, gates and tied graph; stock llama.cpp paths leave named convolution and norm tensors high precision. Exact tensor lists and physical strict codec remain open. |
| S7 native BitNet | Confirmed scope | Fig1 is from-scratch ternary, same-footprint trade-off, 11-task average; not same-parent binary retention. |
| S9 OneBit | Confirmed scope | Fig1 PPL and Fig2 two learned vectors plus normalization. Cannot replace strict g128 trial. |
| S14, S15, S17 geometry | Confirmed limited scope | Fig6 broad unsigned magnitude distribution; democratic overcomplete example and image label-noise regularization are not a strict binary pretrained transformer result. |
| S24 | Correction candidate | Figure1/Table13 numerical trend does not support blanket text claim. Cite the row values and version, not narrative. |
| S33 / S115 JointQ | Confirmed register duplicate; limited table check | Local error reduction not a guarantee of accuracy. Preserve distinct version and exact setup; missing plots/proofs mean not full reading. |
| S47 | Figure-specific check | Fig2 excludes binary; Fig3 approximate ratios are author's metrics; Fig4 normalized L1 is not fraction of flipped weights. |
| S74 | Correction candidate, independently recomputed | Forward CE example reverses probability roles. Correct KL ranking .08109 vs .31124. Figure1's separate empirical example remains unrefuted by this arithmetic. |
| S75 | Nine figures visually checked | Condition count, anchor, calibration width and repeated-prompt dependence all restrict interpretation. No strict-binary recipe selection validation. |
| S137/S155 | Figure-specific check | Body-only or factorized budgets and larger-model activation quantization; not complete strict-codec eligibility. |
| LFM3 new report | Confirmed numerical table | Table28 four-task QAD retention98.29% and gap recovery64.10%, thinking ON. Not ten-task strict retention. Architecture and native tokenizer differences reinforce transfer specification. |
| S12, S22/23/34/36/44/52/55/61/135/136/169, S184, S185, S191, S51, S145 | Not completely checkable | See exact source links and reading scope in §5E. Do not declare all dependent PLAN claims confirmed. |
| T8/transfer/99% goals | Unchanged | No same-parent strict binary training/evaluation was performed, no protected confirmation or qualifying external result established. |
| All other repository research statements | Not checkable | Unpinned PLAN and unavailable complete tree; preserve this explicit gap rather than infer consistency from selected source pages. |

### 5G. Acquisition closure and remaining work

No owner intervention is required by this document. There is a distinction between publicly readable but unfinished sources and assets that have not been acquired. For the former, the next action is read the primary pages and pinned code; do not hand them to the owner. For the latter, use a public browser capable of the original HTTP and JavaScript routes, or author-hosted conference mirrors. In particular, complete file retrieval is unresolved for all three Safetensors headers, the complete LFM3 tokenizer pair, exact queue snapshot and the ARB image pages despite the recovered proceedings PDF text. The public source links in §§1-5 are reusable. The PrismML PDF, Pipette rows and international patent outstanding from Batch11 were not fully reopened as explicit Batch12 tasks; their earlier unresolved status is not erased. No evidence of a universal denial of public access, and no request to bypass access controls. The exact lowest-effort acquisition path cannot be established without a functioning raw network route. A new read of the full source, rather than a second summary of this report, is what closes the full-reading condition.

## 6. Probability ledger

Fixed before reading, as announced in this conversation. Conditional on a useful Qwen formula obtained for the transfer propositions. The probability of the useful formula itself is not multiplied into these transfer estimates. No cost/budget argument is used.

| Proposition | Before | After | Reason |
|---|---:|---:|---|
| Frozen Qwen formula lands LFM2-1.2B within five retention points | 40% | 40% | No new complete strict-transfer evidence. Hybrid controls and architecture constraints remain relevant; evidence from larger/mixed quantizers cannot establish outcome. |
| Same on LFM3-1.7B | 35% | 35% | The new technical report provides implementation and deployment leads, but the measured QAD result is four-bit and thinking-on. No qualifying new strict transfer measurement. |
| Some training reaches 90% strict Qwen3-1.7B retention | 40% | 40% | New recipes and optimization checks are candidates, not established ten-task strict outcomes, and the incomplete source reading precludes evidence-based revision. |
| Some training reaches 99% strict Qwen3-1.7B retention | 5% | 5% | No new qualifying evidence near that ceiling, and no proof of impossibility. |

These are subjective research judgments, not confidence intervals or numerical estimates derived from a meta-analysis. Unchanged does not imply the partial literature is irrelevant. It preserves the distinction between acquisition, verified evidence and inference. A fully read and audited source with a valid strict endpoint, or a confirmed first-family recipe plus independent target transfer, would justify reassessment.

## 7. What I would do differently

Recommendations are proposed protocol changes, not claims of empirical success from incomplete papers.

1. Make source version, figure page number, exact artifact hash and the physical-format manifest first-class fields in the research register. Keep the observed page image and the independent arithmetic check separately. A correction to a paper's math must not be applied silently to a quotation of the source.
2. Split the baseline into reference packed artifact, graph-equivalent dequantized artifact, native runtime path and actual original FP parent. Verify eligibility before comparisons. Keep the Boole bridge but do not award strict-format credit, and keep full BFCLv3 separate from single-turn subsets. Avoid building a second evaluation stack until the existing harnesses have failed a frozen item-level parity fixture.
3. Validate the development selector on a preregistered calibration set of distinct recipe families, exact parent, exact codec and both fixed-prefix and free-running behavior. Compute pairwise order accuracy, Kendall/Spearman, selection regret in raw points and retention points; split by family and training seed, not independent checkpoints from the same run. A metric can be correct on average yet pick the wrong best recipe. Preserve failures/ties and the separate unread confirmation set. Keep forward-KL as candidate, not ordained winner. The independent two-token counterexample and tail-KL decomposition in this report show mathematically why small logit error or correct argmax alone cannot guarantee ordering.
4. Add the strict-codec Hessian scale refit and FP16-rounded coordinate-descent acceptance test as a separate candidate with frozen sign/scale initialization. Compare against RTN, STE/QAD and mirror geometry, not a differently sized or differently encoded model. No runtime factor or hidden learned vector is allowed in the strict arm. This needs future experiments; monotonic local objective improvement is not proof of downstream improvement.
5. Prefer provenance-labelled answer caches and exact tokenizer IDs with independent contamination checks over re-creating public text blindly. A public teacher trajectory is a text shortcut, not a replacement for parent distribution or independent test data. Build metadata-only retrieval and revision verification into the acquisition path; do not download tensor payload merely to read header metadata.
6. Keep a release ledger with exact publication dates, revisions and upstream merge SHAs. Do not automatically add a duplicate source ID when a new revision appears. Separate announcements, open code, source completeness, trained artifacts, merge status, and reproducibility. Maintain the outstanding full-reading register until it really closes.

End of independent Batch12 report. No language model was loaded, evaluated or trained. No completed run is claimed for any of these candidate procedures.
