# Batch 11, first reviewer

Items: A, figures in the sources the plan rests on; B, what development reads, and the unread set; C, sources known and not yet read. Brief: `docs/research/batch-11-prompt.md`. Scripts: `scripts/b11_markers.py`, `scripts/b11_ticks.py`, `scripts/b11_grid.py`, `scripts/b11_series.py` (marker and tick positions read from page images), `scripts/b11_sizes.py` (sample sizes in section 3).

## Not read in full

- **Figures of most arXiv-only sources.** Pixels of a figure could be read only where the figure exists as a file on GitHub, in a PDF supplied by the owner, or in a PDF mirrored on GitHub. Routes tried: arXiv HTML and PDF through the fetch tool (text and captions only, no pixels); the authors' GitHub pages; the papers' code repositories; the shell (reaches raw GitHub files only; Hugging Face, the HF upload CDN and arXiv refuse it); image search (shows images to the owner, not to the reviewer). Sources whose figures were not looked at: S7, S9, S14, S15, S17, S22, S23, S33, S34, S36, S44, S52, S55, S61, S71, S74, S75, S135, S136, S137, S155, S169, and figures 2 to 4 of S47. For each of these the plan's statements were checked against the text and tables only (section 2C), or not at all where listed.
- **S75 in full.** Its abstract page and history were read; the current PDF was refused twice by the fetch service's shared cap on arXiv visits (not by the site). The current version's figures and tables were read only through a third-party overview.
- **S24 figure 1.** Not in the code repository's image folder; its numbers exist only in a table the text contradicts (section 2C).
- **llama.cpp `src/llama-quant.cpp`** (3,885 lines): the skip rules, the output and token-embedding type rules, the per-type fallbacks and the boost constants of the target-size allocator were read; the allocator's search loop and the file-writing code were not. `conversion/base.py` and the vision and audio parts of `conversion/lfm3.py`: not read this batch.
- **CEWT `base_linear.py`**: the live code (lines 1 to 500 and 1,627 to 1,661) read whole; lines 500 to 1,626 are commented-out code and a commented registry, sampled, not read line by line.
- **ARB-LLM supplement**: read through the fetch tool's extraction of the ICLR supplemental PDF; its figures were not looked at.
- **Pipette's quality rows.** The results and data pages are drawn by script; a fetch returns headers only. The browser extension was not connected. The data export holds performance results only, by its own documentation, and needs an email address and a licence acceptance.
- **Safetensors headers of LFM2-1.2B and LFM2-350M.** A header is read by fetching the first bytes of the file; the fetch tool cannot ask for a byte range and Hugging Face refuses the shell. The tensor list was instead reconstructed from each configuration and checked against the published parameter count and file size (section 4).
- **The Nemotron 3.5 Bolt appendix.** Not in the published PDF; its table 3 refers to it.
- **The WO publication's drawings.** Its text, claims and family were read; the drawings are not in the page text.

## 1. Summary

- **PrismML's two small-model figures disagree with their own tables by about one point for two models.** Read by pixel, the 1-bit 4B point sits at 61.5 (table 62.72) and the ternary 1.7B point at 57.4 (table 58.47) in both whitepapers. The tables recompute from their per-task columns; the ternary paper's highlights box says 57.5, matching the figure. The plan's retention table uses the tables. Section 2A.
- **ParetoQ's own size-against-accuracy figure does not show binary "significantly" behind.** At matched size on MobileLLM, binary trails ternary and 2-bit by 0.9 to 2.2 points and leads 4-bit by 1.0 to 1.6; on LLaMA it is level with 2-bit and ternary at two sizes. The plan repeats the text's claim that binary gives up significant accuracy. Section 2C.
- **The plan misreads ScaleQ-1.58's 8.97%.** It is the ternary Qwen3-4B's lead over BitNet b1.58 2B4T, not the gain from calibrating on the model's own reasoning. That gain is 45.60% against 17.43% (domain question and answer pairs) and 20.06% (traces from a larger model) on five tasks. Section 2C.
- **Other checks confirm the plan with corrected citations**: S76's 52% and 47.0 to 61.2 come from its figure 3 and table 1, not figure 1; S71's 26 to 42 times is Llama-3.2 1B and 3B, not Qwen; S21's comparison is computed from two of its tables, not stated. Liquid AI's figure readings in batch 7 and the recall-paper readings in batch 5 match their tables exactly. Section 2C and 2D.
- **A figure-only result bears on item B**: in S76, penalizing the tokens with the highest divergence from the parent, chosen by divergence alone, repairs as many errors as the hand-made word list (190 against 194 of 265). Section 2E.
- **Development measure.** The project's own evidence and the published studies agree on one point: divergence and agreement rank candidates that are clearly apart and stop ranking near the parent. KL fails where the candidate was trained on KL; agreement held in every set the project tested. Proposal: top-token agreement with the parent on the parent's own chat-formatted answers to prompts from disjoint sources, read per task family; KL logged and never the decider while KL is the training loss; validated once, on a fixed panel of checkpoints that includes three public 1-bit and ternary models of the same parent. Section 3.
- **Liquid AI's distillation paper does not support KL as a development measure as strongly as the plan says.** Its KL ranking of four recipes is four points (one-sided p of 1/24), measured on 96 prompts drawn from the benchmarks it scored, and only one of the four recipes was trained on KL. Section 3B.
- **Pipette's compact test sets are chosen to match a panel of 4-bit and wider models.** A 1-bit model lies outside the panel the subset was fitted to. Section 4.
- Probabilities after this batch: LFM2 30%, LFM3 30%, Qwen 90% 37%, 99% 3%. Section 5.

## 2. Item A, figures

### 2A. PrismML's whitepapers (S1 to S5)

How read: PDFs from PrismML's demo repository on GitHub, every page rendered and inspected; figure pages at 200 dpi; tick labels and markers located by script (`b11_ticks.py`, `b11_markers.py`); 71.5 pixels per 10 points on both figures.

S1 and S2 each have one figure, the six-benchmark average against stored size. S3 has one, a diagram of the speculative drafter (no measured values; its speedups are in its table 9). S4 and S5 have none. The Bonsai 2.5 whitepaper (S154, owner's PDF) has none.

| Model | S1 figure | S2 figure | Table | Table source |
|---|---|---|---|---|
| 1-bit 1.7B | 49.41 | 49.30 | 49.60 | S1 table 6, S2 table 7 |
| 1-bit 4B | 61.47 | 61.61 | 62.72 | same |
| 1-bit 8B | 70.52 | 70.84 | 70.50 | same |
| Ternary 1.7B | | 57.41 | 58.47 | S2 table 7 |
| Ternary 4B | | 70.56 | 70.65 | S2 table 7 |
| Ternary 8B | | 75.38 | 75.48 | S2 table 7 |

- Marker centres carry about 0.3 points of reading error. Four points agree with the tables within it; two sit about 1.1 points low in both papers.
- The tables are internally consistent: the ternary 1.7B six columns in S2 table 10 (52.9, 50.8, 74.2, 51.8, 70.1, 51.0) average 58.47; the 1-bit 4B columns in S2 table 9 average 62.72. The ternary paper's highlights box says 57.5, the figure's value. Batch 8 recorded the 58.47 against 57.5 mismatch; the figure shows it was a second value set, used again for the 1-bit 4B.
- Plan effect, section 2C retention table: ternary 1.7B 87.8% by the table, 86.2% by the figure; 1-bit 4B 81.3% by the table, 79.7% and 79.9% by the two figures. The plan should keep the table values and note that PrismML's own figure and highlights carry a set about one point lower for these two models.

### 2B. Outside studies of PrismML's files (S19, S20, S65, S73)

- **S19** (`paper/main.tex`, two plots drawn from data written into the source). The recovery figure's "naive" bar, 601,600, is captioned as Qwen3-0.6B, but 2,109,839 divided by 3.507 is 601,608: it is the 1.7B model on the first passage. The head-to-head table pairs the second passage's 16-bit perplexity (2.027) with the first passage's naive perplexity (2.1 million) and labels it 6e5 times. A 1.274 bits per weight point (perplexity 2.71) appears only in the frontier plot. The plan uses none of these numbers beyond "collapse"; no change.
- **S73** (four figure files and the script that draws one, `scripts/pilot/plot_retention.py`; the run reports it reads are not in the repository). The retention figure shows the 10,000-step ladder (WikiText 31.7% and 50.5%, Shakespeare 90.6% and 82.3%). The plan's 51.9% and 63.6% come from the repository's retention report, which re-ran to 20,000 steps; the figure was not redrawn. The plan is right; the figure is the older state. The two mirror-map figures are schematic except panels A and B of the second, real histograms whose model and layer are not stated anywhere found. A fourth figure, on Qwen3.8-35B-A3B at 2.61 bits with trained corrections (perplexity 8.35 against 7.16, mean KL 0.269, HellaSwag 79 against 81.2), is not in the plan and does not bear on it.
- **S20**: its two images carry the same captions as S73's two mirror-map figures. The upload server refuses the shell, so identity rests on the captions.
- **S65**: no result figures in the repository (a banner and a video poster).

### 2C. Method sources

| Source | Plan statement | Figure check | Result |
|---|---|---|---|
| S76 | Row 322: 52% of failures; 47.0% to 61.2% on MATH-500; cited "abstract and figure 1" | Figures 1, 3, 4 viewed from the author's site repository at full resolution | Confirmed. 52% is 139 of 265 errors in figure 3 and section 4.2; 61.2% is table 1. Figure 1's numbers (29.0 to 35.2, 28.0K to 21.6K tokens) are the five-benchmark averages of table 1. Citation should read "figure 3 and table 1". The plan quotes only the best case: on 3-bit AWQ the average gain is +6.2 at 1.5B and +0.2, +0.7, +0.7, +0.7 at 7B, 14B, Llama-8B and QwQ-32B |
| S47 | Row 290: binary gives up significant accuracy; ternary, 2-bit and 3-bit comparable and ahead of 4-bit and binary | Accuracy-size figure (repository image; its CPU-speed panel identifies it as the v2 paper's figure 7) measured by script: gridlines, x-axis tick labels and marker centres per colour | Contradicted at matched size. MobileLLM, at the three 1-bit sizes 83, 137 and 199: 1-bit 50.8, 54.1, 56.4; 2-bit 51.9, 55.5, 58.1; 1.58-bit 52.0, 55.0, 58.6; 3-bit 50.4, 54.4, 57.2; 4-bit 49.5, 52.5, 55.4. LLaMA at 506: 1-bit 56.7, 2-bit 56.1, 1.58-bit 56.3, 3-bit 55.6; near 1,330: 1-bit 63.2 (marker partly hidden), 2-bit 63.1, 1.58-bit 63.4, 3-bit 62.6, 4-bit 61.5. Binary trails the best curve by at most 2.2 points and leads 4-bit throughout |
| S47 | Row 291: 90/10 split; saturation near 30B against 10B tokens | Figures 2 and 3 are not in the repository | Text and captions only. The 90/10 figure is MobileLLM-125M alone; the text extends it to "almost every bit-width". Figure 3's model sizes are not named |
| S47 | Row 292: 40% against 10 to 20% weight change | Figure 4 not in the repository | Text only; figure 4 gives no percentages. The text says "lower-bit", the plan "2 bits and below" |
| S53 | Row 295: own-trace calibration gave a ternary Qwen3-4B an absolute gain of 8.97% | PDF mirrored in the openbonsai repository, read whole; figure 1 page viewed | Wrong reading. 8.97% is the ternary 4B's lead over BitNet b1.58 2B4T on four tasks. The calibration effect, Qwen3-4B with CAT-Q and 4M tokens on five tasks: web text near zero, domain pairs 17.43%, a larger model's traces 20.06%, own traces 45.60% |
| S71 | Rows 313 and 314 | Text and tables 1, 8, 21; figure 4 caption | Confirmed, with one attribution fixed: 25.9 and 41.7 times are Llama-3.2 1B and 3B; 68 of 97 and 96 of 97 are counts on one set of 97 moves; Llama codes are 3 bits but 3.375 bits per weight with their metadata |
| S61 | Row 304 | Tables 1, 3, 4, 5 | Confirmed. 50 draws giving 12.1 distinct ids is a table 5 row. How distinct ids grow with draws (figure 5) is given only as a plot; the plan's 32-draw cache has no published count of distinct ids |
| S45 | Rule 5: 18.7% of features degrade while perplexity improves | Table 1 | Confirmed (Gemma-2-2B INT7, perplexity -5.65%, 18.74% degraded). The paper has three classes: survived above 0.9 correlation, degraded from 0.5 to 0.9, damaged below 0.5; all 18.74% are in the middle class and none is damaged. Stronger case in its table 3: with a sliding window, INT6 lowers perplexity by 3.45% while 48.7% of features fall in the middle class, again none damaged |
| S35 | Rows 244 to 246 | The paper has no figures | Confirmed from table 1: about 1,400, 14.09, 9.56 |
| S21 | H14: 2-bit 70B beats 16-bit 13B at lower memory | Tables 1 and 11 | Confirmed by computation: 69.48 against 67.81 average accuracy; 19.16 GiB against 24.24 GiB. The paper never states the comparison |
| S24 | H13: binarized models tolerate random sign flips | Figure 1 not available | Not supported as written. The only numbers, table 13, run from perplexity 27.77 at 1% flipped to 54.45 at 10% and 138.91 at 18%, with no unflipped row and no model named; the appendix flips the residual planes, the main text says non-salient weights; the text says 1 to 16% and "initially improves", the table runs to 18% and rises |
| S177 | Rows on QAD | Figures 2 and 3 of the owner's PDF at 400 dpi | Confirmed. Figure 2 at 1.2B matches table 10 task by task (AIME25 -7.00 to -0.74, IFBench -4.85 to -0.05, GPQA -2.70 to -3.82 against BF16); figure 3's bar labels match the text's ranges |
| S74 | Row 323 | Not looked at | Abstract confirmed against the ICML page |
| S75 | Row 321: stops calling tools, then loses about half its refusals; medians 0.86, 0.33, 0.00; borrowed constants wrong by 18 to 33 points | Abstract and history on arXiv; third-party overview of the current text | Out of date. The paper is at version 5 (5 October 2026). The current abstract drops the half-the-refusals claim, the medians and the 18 to 33 points. It now reports: on 400 BFCL tasks, three of five models lose more completed calls than correct tool selections at 3-bit rounding (average gap 20.2 points, lower bound 17.1); GPTQ and GGUF flip far fewer call decisions than plain rounding; over 1,082 conditions the fitted relation forecasts flip rates with a median error of 1.0 point against 1.3 for reusing the first half's rate. On refusals at 3-bit rounding, 4 of 16 models lose most of theirs and the other 12 lose at most 38%. For Qwen3-4B's call decisions the slope is 0.83, 0.13 and 0.00 at 4, 3 and 2 bits |

### 2D. Research documents resting on a figure

- **Batch 7, Liquid AI's speed figure** (Qwen3-1.7B near 48.5, LFM2-1.2B near 42, read from the plot): the caption defines the average as the unweighted mean of the report's tables 6 and 7, which gives 48.54 and 42.04 (Qwen3-4B 64.76 and LFM2-350M 29.24 also sit on their plotted points). Confirmed; the exact values replace the readings.
- **Batch 8, Boole's chart**: the bars carry printed values; the averages recompute from the per-task labels (50.57, 44.97, 51.56). Confirmed.
- **Batch 5, the recall study's figure 5**, read again from the owner's PDF at 200 dpi: panel labels 0.67, 0.14, 0.01; the MLP curve's first point at 406 million weights (six layers of 3 by 2,048 by 11,008) at 0.68 and its last at 2,434 million at 0.84. "Thirty more layers add a quarter": (0.844 - 0.677) / 0.677 = 0.25. Confirmed.

### 2E. Results that exist only in a figure

- **S76 figure 3**, errors on MATH-500, 3-bit AWQ 1.5B, by penalty: none 265; on the word list 194; on the highest-divergence tokens 190; on the lowest-divergence tokens 264; on random tokens 254. Overthinking errors 139, 58, 55, 133, 129. A token set chosen by divergence from the parent, with no hand list, does as well as the list. This is the one result in this batch where divergence picks out the damage token by token; it bears on item B.
- **S47 figure 7**: the matched-size comparison in section 2C.
- **S19**: the 1.274 bits per weight point.

### 2F. Data behind the figures

| Source | Data or code public | Figure reproducible |
|---|---|---|
| S1, S2 | No | No; values recovered by pixel |
| S19 | Values written into `paper/main.tex` | Yes |
| S73 | Plot script public; the run reports it reads are not in the repository | Prism points yes, own runs no |
| S47 | Images only | No |
| S76 | Images only (author's site repository) | No |
| S177 | Tables in the appendix | Figure 2 yes, from table 10 |
| LFM2 report | Tables 6 and 7 | Figure 4's averages yes |

## 3. Item B, what development reads

### 3A. Evidence

| Study | Setting | Models ranked | Kind | Result |
|---|---|---|---|---|
| Project, section 2K | Small real decoder, untrained conversions | 9 | Different methods | Against next-token accuracy on held-out text: agreement 1.00, KL 0.93, perplexity 0.92, hidden-state error 0.68 |
| Project, section 2M (U3) | Same, trained checkpoints | 9 and 8 | One recipe at different points | From plain rounding: agreement 0.98, KL 0.65, perplexity 0.65. Above 16% accuracy: agreement 0.97, KL 0.99 |
| Project, section 2L | One close pair | 2 | Different output matrices | KL prefers the fitted matrix (2.52 against 2.76); accuracy (14.1 against 16.2) and agreement (26.6 against 31.5) prefer the original |
| S177 | LFM2.5-350M, 4-bit | 4 | Different recipes | Teacher KL orders them as scores (Spearman 1.0 on four points); own-source KL and weight error do not |
| Displacement Is Not Direction (arXiv 2606.19558) | Qwen3.6-35B-A3B, 28 public GGUF files; Devstral-24B, 41; 1.88 to 9.84 bits; composite of HumanEval, LiveCodeBench, IFEval, BFCL v3, GSM8K, MMLU, MATH-500 | 69 | Different recipes and sources | Whole cohort: KL -0.72 and -0.86, top-1 agreement +0.70 and +0.86. Clearly damaged zone: KL -0.80 and -0.94. Near the parent, all 14 metrics within 0.25 of zero. Per-prompt KL does not predict which answers fail (ratio 1.08 to 1.22) |
| Accuracy Is Not All You Need (Dutta et al., NeurIPS 2024) | Five chat models, six schemes | 28 | Different schemes | KL against flips 0.981 on MMLU. Two misrankings against MT-Bench (Llama2-13B: most flips, best MT-Bench) |
| Perplexity Ranks Activation Quantisers (arXiv 2609.23125) | 12 models including Qwen3-1.7B-Base | 780 within-model pairs | Different methods | Perplexity picks the arm with less retrieval in 4.0% of pairs, so it ranks; where perplexity rises 1.2 to 1.5 times, retrieval has fallen to 55% |
| Compression Breaks Discipline (NeurIPS 2026) | Qwen3-1.7B and 4B, NF4 | 2 | | 4-bit Qwen3-1.7B misses required tool calls 17.3% of the time against 6.0% |
| S75 | 16 models, 8 to 2 bits | | | At 3 bits the decision to call a tool collapses toward not acting while the choice of tool holds |
| S76 | Reasoning distills, 3 and 4 bits | | | Divergence concentrates on hesitation words at positions where the parent was uncertain (rank correlation with entropy 0.92) |

### 3B. U3 against S177

- They do not conflict. Both find that divergence from the parent orders candidates that differ in kind. The project's failure case is a candidate trained on KL from a bad start: training lowered KL from 10.6 to 7.6 while accuracy fell from 3.5% to 0.6%. None of S177's four candidates is of that kind.
- S177 is weaker evidence than the plan's C142 row implies: four points; KL measured on 96 prompts sampled from the benchmarks it scored; the one recipe trained on KL (QAD) wins KL by construction; agreement not reported.
- Neither tested against a ten-benchmark suite at 1 bit. The project's U3 ranks against next-token accuracy on held-out text, not benchmarks.

### 3C. When the training loss and the selection measure coincide

- The project's 2M failure is this case. A candidate optimized on KL can lower KL by moving probability mass in ways that do not keep the parent's top choice (the KL fall in the rounding family came with accuracy falling). Agreement is not differentiable and not trained on, which is why it held.
- Guard: the deciding development number is never the training loss. While KL is the loss, KL is logged and agreement decides; a candidate whose KL improves while agreement falls is flagged, not promoted.

### 3D. Proposal

- **Measure.** Top-token agreement with Qwen3-1.7B on the response tokens of the parent's own greedy answers, teacher-forced, thinking off, reported per task family and as an unweighted mean of families. Logged beside it: KL, the two-part split of changes (parent right and student wrong, the reverse), and on-policy agreement (the student generates; the share of its tokens the parent would also have chosen) on a smaller set.
- **Text.** Chat-formatted prompts from sources disjoint from the ten benchmarks and from training text, in families mirroring them: grade-school and competition mathematics, Python functions with tests, constrained instructions, function calls with schemas (call and no-call cases), knowledge questions with options, multi-step narrative reasoning. The answers are the parent's own, generated once and frozen with their hashes.
- **How much.** For two recipes compared on the same positions, the standard error of the difference in agreement is the square root of the discordant share over the number of positions. With 10% of positions discordant and a design effect of 3 for positions within one answer, a 0.5-point difference is detected one-sided at 95% with 90% power at about 103,000 response tokens; a 1-point difference at about 26,000 (`b11_sizes.py`). The discordant share and design effect are measured on the first pair and the size set from them.
- **Validation, once, without re-reading the suite.** A panel fixed before any member is scored: the parent; the three public low-bit models of this parent (PrismML's 1-bit and ternary 1.7B, Boole-1.7B), which the ruler scores anyway as anchors and which no project selection produced; and the project's strict arms at three training lengths each. Each is scored once on the suite. The measure is accepted if its rank correlation with the suite average is at least 0.9 and it orders every pair that the suite separates by more than its own 95% interval. The panel is read once, and again only when the recipe family changes.
- **Limit.** Near the parent, published metrics stop ranking (section 3A). Development measures can choose among 1-bit candidates in the range the project expects (70% to 90% retention). They cannot choose between candidates within a point of each other near 99%; at that stage, comparisons go to task-family sets built like the unread set but separate from it.

### 3E. The unread set

- **Contents.** New items in the formats of the ten benchmarks, from sources dated after the parent's training data, written or collected for the project and never shown to any development run.
- **Size.** For a one-sided claim that loss is under 5 points with 90% power, where a quarter of items change between parent and student: 857 items per task if the true loss is zero, 2,380 if it is 2 points or if the margin is 3 points (`b11_sizes.py`). That is far more than the ruler's smallest benchmarks hold, so the unread set supports one pooled claim, or per-family claims at the 5-point margin, not per-benchmark claims at 3 points.
- **Reading.** By a script, not by a person: it returns only the aggregate and the pre-registered decision, never per-item outputs. Once per frozen formula per target. If repeated reading is needed, the Ladder (Blum and Hardt, ICML 2015) releases a new score only when it beats the best by more than a set step; Thresholdout (Dwork et al., 2015) adds noise to every answer. Both bound how many reads the set survives.
- **What it supports.** One confirmatory claim per freeze. It does not support choosing between recipes.

### 3F. View on the ruling

- Right in principle. Two changes: the deciding development number is agreement, not KL, while KL is the training loss; and the suite is read once more than the ruling allows, for the validation panel in 3D, fixed in advance.

## 4. Item C, sources known and not yet read

| Source | What was found | Route |
|---|---|---|
| Pipette | Its quantization page lists 17 formats, among them PrismML's q1_0, ptq1_0, pq2_0, q2_0 and q2_0_g64 and llama.cpp's iq1_m and iq1_s, each "included because a launch model is published at it". Quality is scored separately on one GPU system. So the quality rows the project wants likely exist, but the pages are drawn by script and were not rendered, and the export carries performance results only. The calibration package in its repository lists only 4-bit, 5-bit and 8-bit files (212 entries) for the panel its 200-item sets are fitted to, so a 1-bit model sits outside that panel | Docs pages by fetch; repository files by raw GitHub |
| ARB-LLM supplement | First-order row-and-column fitting keeps the signs of the weights and alternates closed-form row and column scales; its proof covers one row and shows the residual falls step by step, with the identity residual change = m((alpha0)^2 - (alphaT)^2 + (muT - mu0)^2): with signs re-chosen, the squared residual falls by m times the growth in the squared scale, less m times the squared shift of the mean. In that one-row setting, a lower error and a scale above the starting mean magnitude are the same event, which bears on why PrismML's stored scales sit above the parent's mean magnitude (H23). Its figure F.3 is described as all scales rising above their starting absolute means. The plain sign-and-scale case has no reported result | ICLR supplemental PDF, through the fetch tool |
| CEWT `base_linear.py` | The 1-bit grids: scale 0.798 times the root mean square (the Gaussian mean absolute value) in one quantizer, 0.847 times in another; every matrix rescaled after rounding to keep its whole Frobenius norm. Its projection replaces each latent weight by the Gaussian quantile of its rank, which keeps the order and forces exactly half the weights negative | Earlier download from GitHub |
| llama.cpp `llama-quant.cpp` | Recorded already (batch 7 and batch 10): short-convolution kernels skipped by name, tied embedding at Q6_K unless a type is forced. New: the target-size allocator weights its boosts 6 for feed-forward down, 3 for the output matrix, 2.5 for a tied embedding, and tapers them below 2.2 bits per weight | Raw GitHub |
| S75 | See section 2C: the paper is at version 5 and its headline numbers changed | arXiv abstract page and history; third-party overview |
| WO 2026/161822 A1 | Applicant California Institute of Technology; inventors Hassibi, Lale, Nauclér; filed 26 January 2026, published 30 July 2026; priority US 63/749,353 of 24 January 2025; family US 2026/0220467 A1 (application 19/460,181) and EP 26747135. The US publication has 20 claims, all on pruning; the WO publication has 207. Its independent claim 37 covers training-concurrent quantization: start from a pretrained model, run mirror-descent updates that concentrate the weights into two modes, then quantize according to that bimodality. Claim 67 makes each weight a single bit; claim 68 chooses the potential to produce the bimodality; claim 69 names the rigid cage. Its text at [0269] repeats the US text's "roughly ±0.3" | Google Patents |
| Liquid AI documentation | LFM2-1.2B, LFM2-700M and LFM2-350M are listed as deprecated, with LFM2.5-1.2B-Instruct and LFM2.5-350M as replacements; their weights stay downloadable without updates. For LFM3-1.7B: 1.73B parameters, 24 layers (13 convolution, 5 sliding-window attention, 6 global attention); reasoning on by default; with thinking off the model "may still emit reasoning or give inconsistent answers" and the page recommends leaving it on; its 4-bit Q4_0 file is a distilled checkpoint. Its chat template ends a thinking-off prompt with an empty think block | Fetch |
| Tokenizer files | LFM2-1.2B: bos 1, eos 7 (`<|im_end|>`), pad 0; 507 added tokens up to id 64,399, tool-call tokens as ids 8 to 13 and reasoning delimiters at 64,394 and 64,395; no chat template in the file. LFM3-1.7B: same bos, eos and pad; no added-token table in the file; reasoning and tool calls are plain text tags (`<think>`, `<tool_call>` with `<function=...>` and `<parameter=...>`), parsed by patterns in the file. So the two models format tool calls differently, which matters for BFCL scoring | Fetch |
| Tensor lists of LFM2-1.2B and LFM2-350M | Rebuilt from the configurations: embedding tied, feed-forward width 8,192 and 4,608 after Liquid AI's rounding, depthwise kernel of width 3 with no bias, query and key norms of 64. The counts come to 1,170,340,608 and 354,483,968 parameters, the first equal to Hugging Face's published total and the second to the 709 MB file at 16 bits. LFM2-1.2B's configuration allows 128,000 positions while its card says 32,768 | Fetch, then the parameter count recomputed from the configuration |
| Quantized versions of LFM2-1.2B | 44 listed over two pages; none below 4 bits. The one named "ternary" stores 5.28 bits per weight (base-3 packed codebook indices) | Fetch |
| Nemotron 3.5 Bolt | The appendix is not in the published PDF. New from the main text: its distillation loss is a weighted Jaccard distance at temperature 1 with no cross-entropy term; 26B tokens in stage 1 (learning rate 1e-5, cosine to 1e-7), 10M in stage 2. This reading has the text and table 2 agreeing on which layers use NVFP4, where batch 10 recorded a disagreement; to be settled at the source | arXiv PDF by fetch |
| Quamba2 code | `enyac-group/Quamba`: Quamba keeps the convolution kernel at 8 bits with one scale for the whole tensor; Quamba2 at 8 bits with separate scales for the kernel's three channel blocks | Raw GitHub |
| Precision Numerics | No public Boole 2B or 1-bit Qwen3.8-27B found. Its Hugging Face organization holds Boole-1.7B in two formats and Boole-32B-A2.5B-Preview: a pruned mixture-of-experts model (Flint, 2,491 of 12,032 routed experts removed), routed experts at 1, 2 or 4 bits averaging 1.8, other weights 4 bits, 8.96 GB, loadable only with the authors' llama.cpp fork. On its own card it scores below Unsloth's UD-IQ1_M file of the same parent on all six benchmarks shown (GSM8K 93.2 against 94.9, IFBench 75.9 against 82.6, LiveCodeBench 67.3 against 77.2) | Search; model card |

## 5. Probabilities

| Goal | Before | After | Why |
|---|---|---|---|
| LFM2-1.2B at 70% | 30% | 30% | Nothing in this batch bears on LFM2 directly |
| LFM3-1.7B at 70% | 30% | 30% | Same |
| Qwen at 90% | 36% | 37% | ParetoQ's own figure puts trained binary within about 2 points of ternary and 2-bit at matched size |
| 99% | 4% | 3% | Near the parent, every cheap measure published stops ranking; selection near 99% needs task-set reads the project has to build and protect |

## 6. Proposed edits

- PLAN 2C retention table: a note under it that PrismML's figures and highlights show 57.4 for ternary 1.7B and 61.5 for 1-bit 4B (86.2%, and 79.7% to 79.9%).
- Row 290: replace "binary gives up significant accuracy" with the matched-size readings from ParetoQ's own figure.
- Row 291: the 90/10 split is shown on one 125M model.
- Row 292: "lower-bit", and text only.
- Row 295: the calibration effect (17.43%, 20.06%, 45.60% on five tasks); 8.97% is the lead over BitNet b1.58 2B4T.
- Row 313: 26 to 42 times is Llama-3.2 1B and 3B.
- Row 322: cite figure 3 and table 1; add that the gain shrinks to under one point above 1.5B.
- H13: S24 does not support random-flip tolerance as written.
- Row 321: cite S75 version 5 and its current numbers; drop half the refusals, the medians and 18 to 33 points.
- Ruler: LFM3-1.7B's own documentation says thinking off may still produce reasoning; the ruler records what was sent and what came back, and LFM2 and LFM3 tool-call formats are scored by their own parsers.
- C142: S177's KL evidence is four recipes on benchmark-drawn prompts; agreement decides while KL is the training loss.
- Rule 5 and C140: the development measure, text, size, validation panel and unread set of section 3.
- Batch 7 findings line 111: 48.54 and 42.04, from tables 6 and 7.

## 7. Sources

- S1, S2, S3, S4, S5: PrismML whitepapers, `PrismML-Eng/Bonsai-demo` on GitHub.
- S19: `ThakiCloud/bonsai-1bit-repro`, `paper/main.tex`.
- S73: `sky-is-green/bonsai2-ternary-forensics`, `docs/figures/`, `docs/RETENTION-VS-SCALE.md`, `paper/sec/08-recipe.tex`, `scripts/pilot/plot_retention.py`.
- S20: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/discussions/44
- S47: https://arxiv.org/html/2502.02631v2 and `facebookresearch/ParetoQ`, `main_result_scaling_law.jpg`.
- S53: `esokullu/openbonsai`, `research/papers/2608.01078.pdf`.
- S76: https://arxiv.org/html/2606.00206v1 and `sanaelotfi/sanaelotfi.github.io`, `files/blog/quantized-reasoning/images/`.
- S71: https://arxiv.org/pdf/2609.09867
- S61: https://arxiv.org/html/2503.16870v2
- S45: https://arxiv.org/html/2606.03002v2
- S35: https://arxiv.org/pdf/2607.14630
- S21: https://arxiv.org/html/2407.11062v3
- S24: https://arxiv.org/html/2408.01803v2 and `pprp/STBLLM`.
- S177: the owner's PDF of the workshop paper.
- S154: the owner's PDF of the Bonsai 2.5 whitepaper.
- LFM2 report, recall study: the owner's PDFs.
- Displacement Is Not Direction: https://arxiv.org/pdf/2606.19558
- Accuracy Is Not All You Need: https://arxiv.org/pdf/2407.09141
- Perplexity Ranks Activation Quantisers but Understates What They Remove: https://arxiv.org/pdf/2609.23125
- Compression Breaks Discipline: https://neurips.cc/virtual/2026/171153
- S75 abstract: https://www.roboticscenter.ai/research/papers/which-decisions-low-bit-quantization-breaks-and-how-to-predict-them-2608
- Reusable holdout: https://arxiv.org/abs/1506.02629 ; The Ladder: https://arxiv.org/abs/1502.04585
- ARB-LLM supplement: https://proceedings.iclr.cc/paper_files/paper/2025/file/ea5ffdf7da91256ecd2770f9fd2dade9-Supplemental-Conference.pdf
- Pipette: `Liquid4All/pipette-scores`, `packages/pipette-calibration/docs/gguf-quants.md` and `representative-selection.md`.
- CEWT: `1733116199/cewt`, `src/models/quantization/base_linear.py` (1,661 lines at blob 4244eaf), `src/optimizer/project.py`.
- llama.cpp: `ggml-org/llama.cpp`, `src/llama-quant.cpp`.
- S75 history and current abstract: https://arxiv.org/abs/2608.06564 ; overview: https://www.alphaxiv.org/abs/2608.06564
- WO 2026/161822 A1: https://patents.google.com/patent/WO2026161822A1/en
- Liquid AI documentation: https://docs.liquid.ai/ , https://docs.liquid.ai/lfm/help/deprecations.md , https://docs.liquid.ai/lfm/models/lfm3-1.7b
- Pipette: https://pipette.liquid.ai/docs/quantization , https://pipette.liquid.ai/docs/data-exports , https://pipette.liquid.ai/docs/methodology/coverage-and-selection
- Tokenizer and configuration files: https://huggingface.co/LiquidAI/LFM2-1.2B/raw/main/tokenizer_config.json , https://huggingface.co/LiquidAI/LFM2-1.2B/raw/main/config.json , https://huggingface.co/LiquidAI/LFM3-1.7B/raw/main/tokenizer_config.json , https://huggingface.co/LiquidAI/LFM3-1.7B/raw/main/chat_template.jinja , https://huggingface.co/LiquidAI/LFM2-350M/raw/main/config.json
- Quantized listing: https://huggingface.co/models?other=base_model:quantized:LiquidAI/LFM2-1.2B and https://huggingface.co/ZTFlynn/LFM2-1.2B-Cascadia-ternary3
- Nemotron 3.5 Bolt: https://arxiv.org/pdf/2610.33039v1
- Quamba: `enyac-group/Quamba`, `quamba/qConvLayer.py`

**Erratum (consensus 18).**

- Line 159: LFM3-1.7B shares LFM2's token strings for bos, eos and pad, not their ids; LFM3's ids are 124894, 124900 and 124893 (`batch-10-second-reviewer.md`, line 93).
- Lines 170 and 171: the event is "within five points of the Qwen result", as briefed (`batch-11-prompt.md`, lines 96 and 97), not "at 70%"; the figures are unchanged.
