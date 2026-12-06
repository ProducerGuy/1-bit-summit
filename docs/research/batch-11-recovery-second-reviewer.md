# 1 Bit Summit | Batch 11 source-recovery addendum

6 December 2026. Independent review. No model was trained, loaded or evaluated. This is an additive source-acquisition and research record, not a replacement for batch-11-second-reviewer.md.

## 0. Result and limitations

**Two important access breakthroughs:** The actual 24-page ARB-LLM supplement is readable at the official ICLR proceedings, independently of GitHub's binary asset. The correct path to CEWT's 1,524-line quantizer implementation includes `src/`; the previously supplied link omitted this directory. Both sources were opened and relevant equations, code and tables inspected. Neither is represented as a completed full-paper/full-repository audit. In particular, the ARB supplement's figure pages 16–18 failed visual retrieval despite readable surrounding PDF text. The public proceedings copy is not independently byte-compared to the GitHub release.

Other recoveries include original forensic result JSON and failure register, updated model organization listing, and physical file pointer hashes for the LFM2 checkpoints. These are primary-source access improvements, not a claim that all were previously unknown to the project.

**Not read in full:** S1–S5 original whitepapers, ARB supplement (selected sections and page images), Pipette quality rows, WO patent and prosecution files, raw tokenizer vocabularies and binary headers, CEWT integration, the four forensic studies' complete trees, all other unfinished papers and figures listed in the original ledger. The public code environment still lacks network resolution; ordinary web document access works for some text/PDF routes. No new source was marked fully audited without that evidence. The project owner need not retrieve anything while using this addendum. No credentials, forms or payment used.

## 1. ARB-LLM: actual supplementary document recovered

**Primary route:** https://proceedings.iclr.cc/paper_files/paper/2025/file/ea5ffdf7da91256ecd2770f9fd2dade9-Supplemental-Conference.pdf

[ICLR paper record](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ea5ffdf7da91256ecd2770f9fd2dade9-Abstract-Conference.html). Search for the title rather than the filename and follow the proceedings distribution. The PDF has 24 pages, sections A–I. Primary text inspected: first-order ARB-X and RC, selected second-order pseudocode, theorem proof passages, complexity and memory equations, experimental and limitations sections. Visually inspected typeset pages 14, 15, 19, 21, 22. Pages 16–18 (zero-based 15–17) returned inaccessible errors on repeated screenshot requests. Direct local download of the proceedings PDF also failed. Therefore no local original PDF or figure files are claimed.

### 1A. What the format really stores

The authors' own supplementary equations 132–142 (pp.14–15) distinguish code width from storage. For a matrix with n rows, m columns, group width k and c salient columns, let g=ceil(m/k). First-order affine row-wise encoding costs nm + 32ng bits because each group has both a scale and a mean. This is 1.25 bits/value for k=128 and divisible m, not 1.125. A row-column separable first-order representation (equation 136) costs nm+16(n+m) for the unblocked expression; each decoded coefficient has magnitude determined by a product of row and column factors. It cannot generally be represented by one common magnitude per 128 adjacent entries.

Their full ARB-RC expression (137–139) is

    B_RC = 2nc + 16(2ng+2c)
         + n(m-c) + 32(ng+m-c) + nm + m.

The CGB version (140–142) is

    B_CGB = 2nc + 32(2ng+2c)
          + n(m-c) + 32(ng+m-c) + nm + m.

The first nm in the simplified sign count and the separate nm in the membership bitmap must both be counted. The salient columns add nc signs. The last m is the salient-column map. For divisible m:

    B_RC/(nm) = 2 + c/m + 64/k + 32/n + 1/n
    B_CGB/(nm) = 2 + c/m + 96/k + 32/n + 32c/(nm) + 1/n.

These are the supplementary formulas, not a byte-level inspection of a deployed checkpoint. Illustrative n=m=4096, k=128, c=410: RC 2.60815 bpw and CGB 2.85894 bpw (see arithmetic check below). Even before scale overhead and salient signs, the two full planes require 2 bits/value under this encoding. No inference from a paper label such as 1.09 or 1.11 'weight bits' to strict Summit storage is valid. The supplement makes this distinction directly checkable, rather than resting on inference from its reported file size. Embedding and other precision exceptions still need separate accounting.

### 1B. What can be borrowed without borrowing the format

The first-order calibration derivation uses an activation Gram matrix S=X^T X, with all calibration positions stacked into X, and row residual r=w-mu*1-alpha*b. The objective is r^T S r. This is exact for the selected layer and given inputs, not a downstream task objective. For fixed b and mu, differentiating with respect to alpha gives

    dL/dalpha = -2 b^T S(w-mu*1-alpha*b)
    alpha* = [b^T S(w-mu*1)]/[b^T S b].

The supplement also optimizes the affine mean and alternating row/column factors. Those extra degrees of freedom are outside our codec. Set mu=0 and optimize alpha for a single actual 128-entry group. With other groups fixed and activation residual t for those other groups, the exact coordinate optimum is

    t = w - q_other  (q_other is zero on the active group)
    L = (t - alpha*b_g)^T S(t - alpha*b_g)
    alpha* = (b_g^T S t)/(b_g^T S b_g).

Here b_g is the sign vector embedded in the full input dimension, zero elsewhere. If denominator >0 and scales nonnegative, project onto allowed nonnegative FP16 scales; for fixed signs the nearest representable scale to the continuous constrained optimum minimizes this quadratic. If denominator is zero (positive semidefinite S), S b_g=0, so the objective is indifferent to that scale. This gives a strictly representable candidate for calibration-based scale refinement with no runtime side vector. Alternating group updates cannot increase this fixed calibration objective when each coordinate update is solved exactly. It does not prove global convergence of sign/scale training, transfer, or benchmark retention. Dropping off-diagonal Gram blocks instead defines a different objective; the cross-group coupling matters.

Theorem 1 proof passages in section C concern local quantization-error reduction in a row with a mean and scale. Theorem 2's section D compares operation counts with a reused Gram matrix, not measured end-to-end speed. For n=4096, B=128 calibration sequences, L=2048, T=15, k=128, evaluate the displayed ratio:

    1/[128*(1/(4096*15)+1/(128*2048))] = 388.86 (approximately 389).

The authors' asymptotic proportionality does not establish an actual 389x speedup. They also identify difficulty combining calibration with row-column updates because column factors become coupled (section I, pp.21–22). A coupled system may be solvable with a different method; the supplement does not prove impossibility.

### 1C. Small-model result tables and scope

Read directly from the page images, Table 4 (p.21) and Table 5 (p.21), plus Table 8 (p.22). These are authors' reported measurements, not our runs. Selected numerical comparisons:

| Model | C4 FP perplexity | BiLLM | ARB-X | ARB-RC |
|---|---:|---:|---:|---:|
| OPT-1.3B | 16.07 | 64.14 | 47.60 | 28.19 |
| OPT-2.7B | 14.34 | 44.77 | 34.97 | 21.46 |

| Model | 7-QA mean GPTQ2 | BiLLM | ARB-X | ARB-RC |
|---|---:|---:|---:|---:|
| OPT-1.3B | 36.79 | 38.89 | 40.52 | 42.18 |
| OPT-2.7B | 39.60 | 40.44 | 42.21 | 46.14 |

The seven-QA table does not give the matching FP model averages. Do not calculate a teacher-retention value from these scores. Phi-3-mini 3.8B WikiText-2 perplexity is 5.82 FP, 21.03 BiLLM, 18.32 ARB-X, 17.32 ARB-RC (Table 8). None is strict 1.125 bpw Qwen with tied binary vocabulary. The useful result is a low-bit PTQ refinement comparison, not a Summit-level benchmark achievement. Table 10 also compares original and reproduced BiLLM values, which can differ substantially (LLaMA-1 7B, 35.04 vs 49.79 WikiText-2 PPL). The source attributes this tentatively to environment differences; it does not establish a cause experimentally. Keep reproduced and original baselines separate.

Figure descriptions in section F concern changes in mean shift, column-wise error and increasing fitted alpha over iterations. The actual plot images were not seen in this pass, so no axis readings or independent visual agreement are claimed. The figure gap is narrower now: only visual acquisition and the remaining proof/pseudocode/code audit are needed, not discovery of the supplement itself.

## 2. CEWT: correct source path and forward-map audit

Primary source: https://raw.githubusercontent.com/1733116199/cewt/main/src/models/quantization/base_linear.py . Repository root https://github.com/1733116199/cewt explicitly lists `src`. Correct GitHub viewer is https://github.com/1733116199/cewt/blob/main/src/models/quantization/base_linear.py . The earlier `models/quantization/base_linear.py` path was wrong. No reason to request a repository ZIP simply to locate this file. The raw text has 1,524 lines; main is mutable and not a pinned revision. Inspected active class sections around lines 1–105, 107–168, 169–280, 326–377, 397–464, 1490–1524 and sampled commented sections. Not every active class or integration path has been audited.

### 2A. Distinct actual behaviors

- `QuESTImproved`: default 2 bits, Hadamard blocks of 128; normalizes the last dimension by RMS, then uses a clipped straight-through quantization path. Its comments explicitly distinguish the attached RMS gradient from original QuEST's detached scale. At 1 bit, its nominal two levels have magnitude approximately sqrt(2/pi) times the input row RMS before subsequent norm correction. A 128-wide Hadamard block is not a 128-weight scale group: the RMS reduction spans the whole last dimension.
- `BBQ`: default 2 bits and logblocksize=7. It maps normalized coordinates through the Gaussian CDF, rounds into uniform-probability bins, recenters and scales using RMS. The scale is computed in the forward pass, not the original learned BBQ parameter. Its default recentering gives symmetric levels. There are tensor-grid/channel-scale variants; they do not imply strict g128 storage.
- `BBQPQN`: while `self.training` is true, uses additive uniform noise before clipping, not discrete rounding. At evaluation it takes the hard quantizer branch. Its training forward can therefore contain continuously valued coefficients. Same distinction applies to the QuEST pseudo-quantization path. This is a different training mechanism from an exact packed forward.
- `QuantizedLinear`: the final forward applies both weight and activation quantizers. Unless the quantizer is an LSQ instance, the code rescales quantized activations to match each token's original L2 norm and weights to match the original matrix Frobenius norm, with 1e-8 stabilization. This is an important extra operation, not implied by the quantizer's class name. A hard weight-only group norm correction might be folded into stored scales if representable, but the activation correction is input-dependent and a different inference graph if retained. The current `F.linear` simulation is not a bitpacking exporter.

### 2B. Independent gradient check

For a simplified weight norm-restoration operation y = ||w|| q(w)/(||q(w)||+epsilon), let a=||w||, b=||q||, g=partial L/partial y. Where norms are differentiable,

    partial L/partial w = (g^T q)/(b+epsilon) * w/a
                          + J_q^T [a*g/(b+epsilon)
                            - a*(g^T q)*q/(b*(b+epsilon)^2)].

This follows by differentiating the numerator norm and denominator norm separately. The attached RMS and norm corrections mean this is not ordinary identity-STE training, even if q uses an STE for its round operation. In the epsilon=0 ideal, the q-dependent gradient is orthogonal to q: it removes the radial component. This resembles a constrained geometry mechanism but is not proof of a groupwise shell or exact endpoint. For a scale-only study, such an automatic global norm restoration can suppress a useful overall scale degree of freedom. It must be an explicit controlled arm rather than silently included. Zero-norm derivatives require a separate implementation policy; the algebra is for positive norms.

No claim about which CEWT reported experiment enabled a given class follows from opening the class file alone. Next checks: actual optimizer and training scripts, class dispatch, calibration state, embedding/norm exceptions, actual export and FP16 scale semantics. Do not conflate commented-out experimental variants with live training code. This acquisition gap (file location) is resolved; implementation audit remains partial.

## 3. Forensic sources: recovered data and a substantive correction

### 3A. S19 ThakiCloud

**Read in part:** [repository](https://github.com/ThakiCloud/bonsai-1bit-repro), [primary results JSON](https://raw.githubusercontent.com/ThakiCloud/bonsai-1bit-repro/main/results.json), [report](https://raw.githubusercontent.com/ThakiCloud/bonsai-1bit-repro/main/REPORT.md). The JSON is 85 lines, with multiple distinct experiments; the source tree and scripts were not fully inspected. The report's structural sample covers 2,000 groups of the unpacked Bonsai artifact, not every stored tensor. This supports the claimed group structure in the sample, not strict-all eligibility.

The raw JSON contains two sets of PPL numbers that must not be mixed. Experiment B gives teacher 3.507, Bonsai 3.492 and naive rounding 2,109,839.31. The frontier experiment separately gives teacher 2.027, Bonsai 1.971, input rotation/error compensation 4.213, both input/output rotation 9.524, with 1% salient FP exception 2.71 and 3% exception 2.24. Their stated ratios are consistent with each respective denominator (4.213/2.027 = 2.0784). The headline claim of near-losslessness is a short-passage PPL result, not ten-task benchmark retention. The README warns explicitly about this distinction. Rotation and salient exceptions are also separate project tracks, even if the nominal code width is the same. The later forensic result below is a direct reason not to use the 2.1x figure as held-out evidence.

### 3B. S20 and S73: follow the correction chain, not the discussion headline

**Read in part:** [Discussion 44](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/discussions/44), [forensic repository](https://github.com/sky-is-green/bonsai2-ternary-forensics), [white paper](https://raw.githubusercontent.com/sky-is-green/bonsai2-ternary-forensics/main/docs/WHITEPAPER.md), [append-only failure register](https://raw.githubusercontent.com/sky-is-green/bonsai2-ternary-forensics/main/docs/FAILURES.md), especially F11 at lines 293–347 (zero-based web text indexing). The raw register and the white paper are authoritative for the authors' corrections, but their underlying run artifacts and code have not been fully checked. The white paper carries a September 24 evidence-boundary notice that not all historical artifacts are publicly available and that packed parity and a completed 27B QAT run are unestablished. No claim of independent experimental reproduction is made here.

| Reported result | Status according to latest inspected failure register |
|---|---|
| 1.103x teacher PPL, termed 90.6% retention | Retracted: eval windows were in training pool, sampled about 17 times each |
| 1.219x, termed 82.0% retention | Also retracted: the exclusion assumed 512-token windows but evaluation used 2048 |
| 2.0855x mean teacher PPL ratio | Author reports clean multi-region experiment, 8 regions x 8 windows, 32k held-out tokens, 5,000 steps |
| Later holdout-v2 report | Register's Sept 24 revision says complete locally but validation-selected, not an untouched final test; underlying report not acquired here |

Second leak is especially instructive. With start expressed as a window index of 32 and 4 windows selected, exclusion with length 512 removes `[16384,18432)`. Evaluation at length 2048 reads `[65536,73728)`. Both nominally use the same window indices, yet the actual token intervals are disjoint. This is a silent validation bug, not a statistical issue. The corrected eight-region mean ratio is 2.0855, with min 1.546, max 2.711, SD 0.34 across regions as reported. Reciprocal mean ratio = 47.95%. This is **not** our benchmark retention, nor necessarily the mean reciprocal across regions. Mean of ratios also differs from an exponentiated pooled log-loss difference. The evidence does not rule out STE+KD, and it does not establish a binary capability ceiling.

The same primary sources report 402 payload replacements in a 27B ternary file, with unchanged metadata and PPL rising from 18.5851 to 23,606 (ratio 1270.16). Roughly 92% trit agreement therefore does not suffice for model fidelity in that intervention. This does not establish that the remaining 8% alone, independently of scales and interactions, causes all damage; it is a payload-replacement comparison. Nor does it identify the secret optimizer. The historical discussion reports one tested RMD-inside-ternary-loop arm worse than STE+KD; that is evidence against the particular implementation, not against all mirror-descent methods. The white paper's evidence-boundary notice limits any stronger reading.

**Recommendation for our unread set:** partition by document before tokenization, then generate interval manifests from the actual tokenizer and sequence length in one function; use the same explicit intervals for exclusion and evaluation. Record each consumed training window's document ID and token range. Fail if training intervals intersect any dev/validation/test interval on the same document, including when stride, sequence length, packing or tokenizer changes. Also check duplicate and near-duplicate documents across splits; interval disjointness within one file is insufficient. Keep source hashes and an evaluation-manifest hash in every run. Validate with synthetic tests that deliberately recreate both F11 leaks. This strengthens Batch 11's methodology without changing the ten-task ruler.

### 3C. S65 OpenBonsai

**Read in part:** [primary repository README](https://github.com/esokullu/openbonsai), results and contamination caveat. Current release uses a ternary rotated format on Qwen3.5-9B; its reported thinking-off GSM8K/HumanEval results 65/100 and 34/50 compare with vendor Ternary Bonsai 77/100 and 45/50, not with a full-precision teacher in those cells. Author discloses selecting the HumanEval setting from four runs on the same 50 problems and training prompts restating at least six items. Thus it is useful development evidence, not an independent confirmatory result. The source also describes an 8B dense-adapter result, but tests on tiny random models for other families are not real-model transfer evidence. Read the underlying train prompts, evaluation code and all selection attempts before making a broader assertion. No new conclusion about strict binary conversion follows.

## 4. PrismML primary reports: alternative paths actually attempted

**Not read:** all five original whitepapers in this pass. I attempted routes not present in the earlier ledger as well as the original download route. The official ICLR strategy that worked for ARB did not locate an independent publication of these vendor whitepapers.

| Route | Result |
|---|---|
| [GitHub contents API for S1](https://api.github.com/repos/PrismML-Eng/Bonsai-demo/contents/1-bit-bonsai-8b-whitepaper.pdf) | Inaccessible; no base64/blob obtained |
| [Repository ZIP](https://github.com/PrismML-Eng/Bonsai-demo/archive/refs/heads/main.zip) and [codeload](https://codeload.github.com/PrismML-Eng/Bonsai-demo/zip/refs/heads/main) | Both inaccessible to web reader; no ZIP |
| [Raw pinned S4 candidate](https://raw.githubusercontent.com/PrismML-Eng/Bonsai-demo/c398c6e/bonsai-2-27b-whitepaper.pdf), [pinned CDN](https://cdn.jsdelivr.net/gh/PrismML-Eng/Bonsai-demo@c398c6e/bonsai-2-27b-whitepaper.pdf) | Both inaccessible; commit candidate discovered in public technical write-up, not independently authenticated |
| [Media host S1](https://media.githubusercontent.com/media/PrismML-Eng/Bonsai-demo/main/1-bit-bonsai-8b-whitepaper.pdf), [raw flag](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/1-bit-bonsai-8b-whitepaper.pdf?raw=true) | Both inaccessible |
| [Official release post](https://prismml.com/news/bonsai-8b) and exact-filename search excluding GitHub | Publisher links back to same GitHub file; no alternative complete PDF located |
| [Official HF demo space tree](https://huggingface.co/spaces/prism-ml/Bonsai-demo/tree/main) | Tree accessible; dashboard and serving files, no five whitepaper PDFs in root |
| [GitHub public forks](https://github.com/PrismML-Eng/Bonsai-demo/forks) | Listing accessible. Tried https://raw.githubusercontent.com/mmizutani/Bonsai-demo/main/1-bit-bonsai-8b-whitepaper.pdf and same fork's bonsai-27b-whitepaper.pdf; also https://raw.githubusercontent.com/noahvandal/Bonsai-demo/main/1-bit-bonsai-8b-whitepaper.pdf . All inaccessible. Not every fork inspected. |
| Library semantic lookup of exact five names | Retrieved earlier project reports/plan entries, not actual PDFs; no substitution |

New publisher documentation route: https://docs.prismml.com/get-started/introduction (index at https://docs.prismml.com/llms.txt). This is a separate primary text source but NOT a mirror of the old papers. It distinguishes earlier binary families from the new ternary lineup; documents separate text payload and vision projector; lists the 27B 2.5 model at 5.93 GB PTQ1_0, and 2B Bonsai 2 text payload at 0.43 GB. The documentation's headline language about all language-model weights must still be checked against the exact tensor inventory, especially gains and small tensors. Do not carry the new model's claims into the old whitepaper audit. None of S1–S5's plot gaps is closed by this documentation.

Original direct download pages remain:

- https://github.com/PrismML-Eng/Bonsai-demo/blob/main/1-bit-bonsai-8b-whitepaper.pdf
- https://github.com/PrismML-Eng/Bonsai-demo/blob/main/ternary-bonsai-8b-whitepaper.pdf
- https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-27b-whitepaper.pdf
- https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-small-whitepaper.pdf

## 5. Pipette: architecture identified, data not acquired

**Read in part:** [scores repository](https://github.com/Liquid4All/pipette-scores), [management repository](https://github.com/Liquid4All/pipette-mgmt), [clients](https://github.com/Liquid4All/pipette-clients), [result selection methodology](https://pipette.liquid.ai/docs/methodology/result-selection), [IFStruct methodology](https://pipette.liquid.ai/docs/evaluations/ifstruct-latest). The public source repositories serve different purposes. The scoring service serves prompts and evaluates completions; management stores submissions and a Parquet warehouse; clients execute benchmarks. A public source tree is not evidence of a public warehouse data dump. The management console has organizational permissions; no attempt to access private results or authenticated endpoints is allowed. We should not try to recreate the scoring system as a way of acquiring already-published rows, since the task prohibits running models.

New targeted search for public dashboard frontend/API, indexed Bonsai GPQA rows on pipette.liquid.ai, and partner data on Artificial Analysis produced no usable matched quality rows. The available rendered page lacks the actual table payload. `pipette-scores` also contains a calibration package and public dataset-building instructions, but these are not the live production result table. No public anonymous read endpoint for the quality table was verified. Prior Batch 11 export form restriction still stands. **Recovered zero verified Pipette quality rows, not evidence that there are zero rows.**

Best next acquisition route is a normal public browser with network capture of the dashboard's actual anonymous Fetch/XHR requests; export only publicly visible data, including pagination, active filtering, reference IDs and thinking mode. No guessing API paths or sending an email. The current session does not offer such a browser tool. A separate browser-capable agent can use the browser's developer tools; this is an explicit unresolved capability issue, not an assertion that an account is necessary.

## 6. Patent and Liquid model files

### 6A. WO/prosecution

**Not read.** Reopened [Google Patents](https://patents.google.com/patent/WO2026161822A1/en), [WIPO](https://patentscope.wipo.int/search/en/WO2026161822), [Espacenet](https://worldwide.espacenet.com/patent/search?q=pn%3DWO2026161822A1). All inaccessible. New searches by `WO2026161822` and `PCT/US2026/012584` yielded no retrievable original. Prior attempts against the official USPTO PDF, ODP wrapper, EPO OPS and original-publication server remain unresolved. The uploaded Justia printout is still not an official US PDF or the international publication. The WO differences and provisional contents cannot be inferred. Owner previously reported US corrections; no new evidence here verifies them independently. No new form was submitted.

### 6B. LFM2 files: verified public object identities, not headers

**Read in part:** the model hub's actual weight-file pointer metadata. This is a useful substitute for identifying the exact remote object, NOT for the tensor header. The listed SHA-256 is supplied by the hub, not a locally computed file digest.

| File | Hub listed size | SHA-256 |
|---|---:|---|
| [LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/model.safetensors) | 2.34 GB | `60fef6ef4481c533ce7427793bed50200b55b3c68d0d00c52bc56f207a9acecd` |
| [LFM2-350M](https://huggingface.co/LiquidAI/LFM2-350M/blob/main/model.safetensors) | 709 MB | `387638dc889ff1a1395c3c2ab9605211e4c7e16f2d375361dd4e423b909a254e` |

Xet hashes: 1.2B `7d7102d6e0419ee3af8141cf5a19aadd5192e6c7b1b54c74074c62ff6cdde166`; 350M `0139b19e5c92c0ee05d99bc1949d882f8e77cd6dc62c375f8c82b2e3c2803af1`. Public file viewer explicitly says objects too large to render. Alternate model API expanded safetensors metadata requests failed for both model IDs; api.huggingface.co also failed. Container DNS failure prevents real HTTP Range calls from this session. This is not evidence that the server rejects range requests in a normal environment. No checkpoint weights were downloaded or loaded. The prior shape-derived inventory remains conditional until the exact raw headers are recovered. Use the already supplied header-only utility at a pinned revision. Do not equate an Xet pointer hash with the raw tensor header hash.

### 6C. Tokenizers

**Not read in full.** Both original [LFM2 tokenizer viewer](https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/tokenizer.json) and [LFM3 viewer](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/tokenizer.json) open wrappers, not complete raw vocab/merges. Alternate `resolve/main/tokenizer.json?download=true`, raw tokenizer_config, and blob tokenizer_config with `?code=true` failed for both. No new claim about actual vocabulary entries or special-token map. Obtain the pinned original JSON files, parse `model.vocab`, `added_tokens`, merges, decoder/normalizer and tokenizer_config together, verify ID uniqueness, vocabulary holes and special IDs against config and actual embedding row count. The data already published in prior batch from config cannot stand in for raw tokenizer reading.

## 7. Other outstanding research: targeted reinspection, not false closure

**S35, Noda:** reopened [10-page primary PDF](https://arxiv.org/pdf/2607.14630), visually verified pp.6,8–10 (tables, conclusion/reproducibility, Appendices A–C). The previously full-paper Batch 10 audit remains relevant; the requested new figure gap for this source should not be treated like a missing plotted chart if the same ten-page version contains tables but no plots. The primary paper explicitly defers full embedding/head binarization and says notebooks are obtainable from the author; no public code was obtained here. The table confirms statistics-only condition PPL ratio 262 while its feature-statistics discrepancy is 0.29; error-compensation-only ratio 9.56 with discrepancy 1.41. This is direct evidence of an objective-specific proxy failure, not downstream ranking validation. The best reported PPL is 9.56*11.951 = 114.25, not PPL 9.56. Appendix C's positive CKA bias under finite sample dimensions is relevant to selection metric design. The PDF is accessible; this is not a request for the owner to download it. No fresh full code audit.

**Nemotron 3.5 Bolt:** reopened [19-page primary PDF](https://arxiv.org/pdf/2610.33039). Visually inspected pp.17 and19; p18 screenshot failed. The retrieved version terminates with conclusion/contributors and references, not an appended training-split section. Table 3 refers to appendix split details, but I have not located them in this version. This is a specific potential missing supplement/version problem rather than evidence that its appendix has been read. Need verify with alternate versions or author repository. Selected text of §6–8 and Tables 3–8 read; drafter AL is not target-model task score. Table 7 compares the 74B BF16 and 24GB artifacts (not just the much larger original parent). GPQA Diamond 88.83 vs 86.43 and IFBench instruction-loose 68.71 vs 66.17 imply 97.30% and 96.30% raw score retention on those two tasks, respectively; mixed model precision, reasoning and 74B parameter scale make this non-comparable to the strict 1.7B project. No extrapolation to binary capacity.

**LFM3 report:** [88-page PDF](https://arxiv.org/pdf/2612.00514) reopened. Its published 30 November date and 22T-token backbone statement reconfirmed. The full remaining visual audit and appendices have not been inspected in this recovery pass; it remains an available reading obligation.

**All other outstanding sources:** no completion credit. Quamba2 complete implementation/submodules, llama.cpp full quantizer/base/LFM3 converters, LFM2 report, Displacement Is Not Direction, Accuracy Is Not All You Need, Comprehensive Evaluation, and the remaining figure sources S9, S47, S53, S71, S74, S76, S33, S61, S22, S55, S34, S135, S24, S52, S36, S137, S136, S155, S21, S23, S44, S45, S75, S7, S169, S14, S15, S17 retain their original Batch 11 labels. I did not revisit all of them in this access-recovery pass. The user's previous list has the primary arXiv IDs. Their noncompletion is distinct from PDF download failures. No claim that this addendum completes the entire reading assignment.

## 8. Precision Numerics: updated discovery check

**Read in part:** [official organization](https://huggingface.co/precision-numerics) current listing. Three public model repositories listed: Boole-1.7B, Boole-1.7B-GGUF, and Boole-32B-A2.5B-Preview-GGUF. The UI calls the 1.7B GGUF entry '2B' by rounded parameter class; that alone is not evidence of a newly announced standalone 2B model. The large preview is listed as a 32B-total/2.5B-active 1.8-bit collection, not a 27B dense 1-bit Qwen model. No distinct announced model located in this listing. This only establishes what is indexed in the official organization snapshot, not a global nonexistence claim. Check future public announcements independently of that listing. No new model-method audit.

## 9. What remains, and what to change

The ARB supplementary discovery gap is closed: use the official conference PDF for proof/figure audit rather than repeatedly retrying the GitHub asset. CEWT file discovery gap is closed: use the corrected source path. The F11 two-stage correction should be incorporated into the project's dev/test isolation requirements and cited whenever the earlier ratios appear. The five PrismML papers, WO publication, public Pipette row payload and original tokenizer/weight-header bytes remain acquisition gaps. Exact addresses and observed failures are in sections 4–6. Full reading of accessible files remains separate work, not something another party must download on our behalf.

A new technical hypothesis from ARB is exact groupwise activation-weighted scale coordinate refinement (section 1B), retaining Summit storage. A new control from CEWT is explicit separation of norm-preserving gradient geometry from scale-only learning (section 2B). Both are mathematical proposals, not validated model results. The corrected forensic measurements strengthen the need for testing disjoint token intervals and multiple held-out regions rather than changing the scientific target. No new strict-format task outcomes or transfer observations exist in this addendum. Leave Batch 11's recorded probabilities unchanged (40%, 35%, 40%, 5%).

## 10. Reproducibility and scope

All links point to actual public sources or explicitly named failed candidate routes. No source byte download is represented as successful when only browser text or an image was returned. The accompanying arithmetic verification script uses only scalar operations; no model is imported. The source-access ledger distinguishes fresh checks from carried-forward issues. This recovery pass is partial, with the most concrete breakthroughs at ARB, CEWT and the forensic correction chain.
