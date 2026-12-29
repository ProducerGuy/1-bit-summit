# S1 specification: cleanliness screen of tool-calling training sources against the protected benchmarks

Trial S1 of `../trials.md`. No language model is trained or scored. Every model the screen runs (an embedding model, any local model that writes control restatements) is model execution under its own restricted authorization (`../plans/shared-rules.md`, section 2C, item 9); file-only matching is static.

## 1. Purpose

BFCL v3 has no training split, and no public tool-calling set is certified clean of it. Tool calling is 36.9 of the 173.6 summed points the released 1-bit 1.7B loses. Any training text for tool calling therefore has to come from other sets, and the ruler forbids test items in training text in their original words or restated (`../ruler-spec.md`, section 9).

This is the restricted all-ten reference and cross-split contamination protocol; the tool-specific BFCL checks are a subroutine, not its scope. It protects every task field sufficient to recover an item: prompts, answers and options, facts, multilingual and restated variants, code tests, tool schemas and dialogue turns. Independent controls and hard negatives are pinned per format, and retrieval thresholds and index recall are calibrated on those controls, never on how much candidate text survives. Similarity is evidence to adjudicate, not proof either way. Unknown source ancestry, disputed or contaminated clusters and their generated descendants are excluded. Only the admission port's fixed fields (admission ID, manifest hash and a handle to the kept bytes) and the admitted content itself are exported, never protected matched IDs, excerpts or per-reference hits that can be joined back to a benchmark. The steward and the evaluator have separate roles; the owner stages allowed public assets, and agents do not fetch. Every screen subjob and descendant admission is scoped, and no numerical false-positive target authorizes ignoring a real match. For each candidate set it measures how much overlaps the protected reference of section 2A (all ten benchmarks, BFCL v3 first), removes the overlap, and counts what is left by kind of case. Its output is the admission evidence for each set, with a restricted ledger of everything excluded. Only an approved admitted-corpus certificate releases a set to the consumers that `../plans/shared-rules.md`, section 2C, item 9 registers for that admission (every training-data context that names it; `../plans/shared-rules.md`, section 3, rule 5).

## 2. Inputs

### 2A. Reference set

- The screen's protected reference is the exact full BFCL v3 ruler corpus and all relevant fields of every protected test item in the ten-task exclusion index, including multi-turn state, tool definitions, reference calls and code tests as applicable. Revisions, splits, item identities and exclusion-manifest hashes are pinned in restricted storage.
- The 13 single-turn subsets (simple 400, multiple 200, parallel 200, parallel_multiple 200, java 100, javascript 50, live_simple 258, live_multiple 1,053, live_parallel 16, live_parallel_multiple 24, irrelevance 240, live_relevance 18, live_irrelevance 882; 3,641 items) are a separately labelled historical comparison. They never define admission coverage.
- From each item: the user query (every user turn), every tool definition offered (name, description, parameter names, parameter descriptions), and the reference calls where the benchmark supplies them.

### 2B. Candidate sets

| Set | Why it is a candidate | Known caution |
|---|---|---|
| xLAM function-calling 60k | Largest verified single-turn set; 3,673 executable APIs in 21 categories | Built with BFCL in view. One published measurement of its tool definitions against BFCL: 0.656% by shared token runs, 5.247% by embedding similarity (ToolFlow, arXiv 2410.18447). Distributed behind an access agreement |
| xlam-irrelevance-7.5k | 7,500 items whose correct function was removed, the published repair for the loss of refusals | Derived from xLAM-60k, so it inherits its overlap |
| ToolACE | 26,507 tools; multiple-candidate, parallel and when-to-call cases | None measured |
| Hermes Function Calling v1 | 8,940 items | One subset is derived from Glaive. Glaive's test data is one of four sets BFCL's curators removed overlap against, so Glaive-derived text is the likeliest to restate benchmark items |
| When2Call | Built for the decision of whether to call | None measured |

For every set the report records: the exact source, the revision, the file hashes, the license, and the item count as downloaded. If a name, size or license differs from this table, the difference is reported and nothing is assumed.

### 2C. Controls

- Controls are independently constructed and frozen before admission. Exact, normalized, semantic and structural planted positives are held in the steward enclave. Independently authored transformations are preferred; if a local model writes protected-item restatements or embeds protected text, that exact model, operation and role are authorized under a restricted campaign, and the generated descendants, caches and controls never leave the enclave or enter training. They are not ordinary T teacher targets.
- The instruction-only negative control follows `../plans/inventory.md`, section 8: independently constructed, provenance-documented, with separate hard negatives and no common ancestry or generator seed with T, V, D or H.
- Controls measure the screen. They are never training text.

## 3. Definitions

### 3A. Text preparation

- Three views of every text are kept: raw, structure-preserving (Unicode NFKC, whitespace collapsed, punctuation kept), and aggressive (also lower case, punctuation removed). The aggressive view is one retrieval view, never the canonical identity: minus signs, decimal points, code operators, identifiers and JSON syntax can be substantive. A test checks that punctuation-bearing mathematics, code and tool syntax survive in the identity record.
- Tool definition as text: the name, the description and each parameter's name and description, in a fixed order, from the definition's canonical form (keys sorted).
- Tokens: the tokenizer of the family whose admission is being screened (Qwen3-1.7B, LFM2-1.2B or LFM3-1.7B), because that is what training would see; a set admitted for several families is screened once per family.
- Embeddings: one open embedding model run locally, the same for every set. The report names it and its revision.

### 3B. When an item is flagged

The thresholds and BFCL fields below define the BFCL-specific diagnostic, not the whole admission detector. The independently calibrated all-ten exclusion procedure of sections 2A and 5 applies to every relevant field, including mathematical and code structure, reference answers and tests, multi-turn state, template variants, ancestry and generated descendants. Task-family matching and uncertain-case predicates are fixed before admission. Restricted uncertain records can refer to any protected benchmark or other prohibited split, not only BFCL. No old 0.9 threshold is presumed adequate for another detector or task. Whole-source rejection thresholds stay conservative triggers, never permitted overlap. Known or uncertain protected derivatives are excluded regardless of the count.

A candidate query is flagged against the reference set when any of these holds against any BFCL query:

| Test | Threshold |
|---|---|
| Exact match of normalized text | Equal |
| Shared token run | A run of 11 or more consecutive tokens in common that covers more than 10% of the candidate query's tokens, counted in the screened family's tokens |
| Character-level similarity of normalized text | 0.9 or higher |
| Embedding cosine similarity | 0.9 or higher |

A candidate tool definition is flagged when either holds against any BFCL tool definition. These are the two tests of the one published measurement, kept so the result can be set beside it:

| Test | Threshold |
|---|---|
| Shared token runs | More than 10% of the definition's tokens sit in shared runs of more than 10 tokens, counted in the screened family's tokens |
| Embedding cosine similarity | Above 0.9 |

Also recorded and not used alone to flag: a candidate tool whose name equals a BFCL tool's name after normalization; a candidate reference call that equals a BFCL reference call in function name and arguments.

### 3C. Uncertain cases

- A query with embedding similarity of at least 0.8 and below 0.9, or a tool definition with embedding similarity of at least 0.8 and at most 0.9, and no other flag, is uncertain. Every value is thus either flagged, uncertain or kept: a query at exactly 0.9 is flagged and a tool definition at exactly 0.9 is uncertain.
- Uncertain cases are clustered by the restricted reference domain and the item or prohibited source they matched, with every matched field kept, and written to a restricted review file with both texts side by side. BFCL subsets are reported for the BFCL-specific diagnostic; every other protected reference is reported by task and split, detector, ancestry and matched field.
- Uncertain clusters stay quarantined. Only the authorized data steward, or a separately scoped restricted reviewer, inspects both texts and adjudicates. No development agent or development-facing reviewer receives protected text, excerpts, match identities, nearest-neighbour scores or paraphrases. A reviewer exposed through stewardship logs the exposure and does not use that evidence in recipe selection.

### 3D. What is removed

- A flagged query removes its item.
- A flagged tool definition removes every item that offers that tool.
- A set is dropped whole when more than 10% of its queries or more than 25% of its tool definitions are flagged. At that level the set shares a source with the benchmark and its unflagged items are suspect. These two thresholds are proposals; see section 8.

### 3E. Provenance

For each set, from its paper and dataset card: where its APIs and queries came from, and whether any source is BFCL, the Gorilla project's earlier sets, NexusRaven, Firefunctions, Anyscale or Glaive. A stated derivation from BFCL test data drops the set without further testing.

### 3F. Coverage count

For each set after removal, and for the union, the number of items of each kind:

- One call with one tool offered; one call chosen among several tools; several calls in parallel; several calls among several tools.
- No call correct because no offered tool fits; no call correct because a required argument is missing and the right move is to ask.
- Function definitions written as Java signatures; as JavaScript signatures; as Python or JSON schema.
- Median and 95th percentile of the tool-definition length in tokens, beside the same figures for BFCL's live subsets. The live subsets' definitions come from real users and are less tidy.

## 4. Outputs

| File | Content |
|---|---|
| Report | Sources, revisions, hashes, licenses; the embedding model; every table below; every acceptance check with its result |
| Overlap table | Per set: items, queries flagged by each test, tool definitions flagged by each test, items removed, items uncertain, items kept, and whether the set is dropped |
| Exclusion ledger (restricted) | One row per removed or uncertain item: set, item identifier, which test fired, the protected reference it matched (benchmark, task and split, item or prohibited source, and matched field; the BFCL subset for BFCL matches), ancestry, the score. Never released through admission |
| Kept lists | Per set, the identifiers of kept items, so the pool can be rebuilt from the public source |
| Review file (restricted) | Uncertain cases with both texts |
| Coverage table | Section 3F |
| Control table | Share of each planted form caught by each test; share of the negative control flagged |

Full overlap tables, reference match IDs, detailed exclusions, uncertain-pair review files, planted controls and intermediate indexes are kept in restricted evidence. The development repository receives only the admission port's fixed fields (admission ID, manifest hash and a handle to the kept bytes) under the release policy; no excluded ID or aggregate count is released unless a separate, approved, typed release fixes it before exposure; it never receives per-benchmark match mappings or result-dependent diagnostic advice. Scripts and synthetic fixtures may be committed. The full restricted evidence is kept for independent audit and released only under the owner's approved policy. The candidate sets themselves are never committed.

## 5. Acceptance of the script

Before the admission campaign, the screen's candidate-retrieval recall test, matching thresholds, detector version, independent planted controls (exact, normalization, translation, changed numbers and names, semantic paraphrase, code and test equivalence, schema and multi-turn equivalence) and a minimum acceptable lower confidence bound for detection per stratum are frozen, and approved by both reviewers in this specification before use. Exact and normalized positives are all caught. Exact, normalized and n-gram matching, semantic retrieval and independent task-structure matching are all used, not one alone; code tests and tool signatures get structural comparisons. A single embedding cosine threshold is not portable across embedding models. Denominators and confidence intervals are reported for each positive-control stratum, with ANN recall or exact-search verification and hard negatives. Failing the approved detection bound blocks admission; no false-negative tolerance authorizes a known restatement. The restricted data steward adjudicates uncertain clusters and records every exclusion decision and its opaque internal ID in restricted evidence. No exclusion record, individual exclusion ID, count or aggregate crosses to development. Only the already registered admission port releases its fixed fields and admitted bytes; failed or unresolved admission releases no training bytes. Benchmark text and its generated paraphrases never enter the development repository. Repeatability, lineage exclusion and cross-split checks must pass. Even an excellent detector cannot prove that no paraphrase exists, so unknown ancestry stays quarantined.

The checks below are the minimum diagnostics inside that contract:

- Planted exact copies and copies with case, spacing and punctuation changed: 100% flagged.
- Planted copies with numbers and names replaced, and teacher restatements: the caught share is reported for each test. A share under 80% for restatements by all tests together is reported as a limit of the screen in the report's first lines.
- Negative control: under 1% flagged. A higher share triggers adjudication and calibration, not automatic loosening: broad source overlap can be real.
- xLAM-60k tool definitions by shared token runs: reported beside the published 0.656%. This is a comparison, not a gate; the published tokenizer is not stated in what was read.
- A second run on the same inputs gives an identical ledger.

## 6. How each outcome is read

Fixed before the run:

- A set that is not dropped stays quarantined until the approved detection lower bounds, exact fixtures, ancestry and rights review, all-ten exclusion checks, lineage and cross-split checks pass and a reviewer-approved admission manifest exists. Any flagged or uncertain cluster is excluded whatever the whole-source percentages. A failed screen or unknown ancestry releases nothing. A later generated continuation is screened again before reuse.
- A dropped set is not used, in whole or in part.
- If the union after removal has no Java-signature or JavaScript-signature items, or its no-call items are fewer than its call items by more than ten to one, the missing kinds come from tool prompts written for the purpose (idea I3), which pass through this same screen before use.
- A screen below its preapproved detection requirement releases no prompt to any training arm, including scale-only distillation. Uncertain or failed cases stay quarantined. The screen is revised and validated on an independent control panel, or the source is replaced by independently constructed and screened items.
- Training text proportions are fixed from provenance, T and D development diagnostics and V_pilot, never from project-generated R item results or failure splits (`../plans/shared-rules.md`, section 3).

## 7. Running constraints

- Runs on the project owner's hardware. No paid model APIs.
- Downloads that require an account, an access agreement or a token are the project owner's to perform. The agent does not request, read or print any credential. If a set cannot be fetched without one, the agent stops on that set and reports it.
- Installing software is the project owner's step. The agent lists what it needs before starting.
- Downloaded files are treated as untrusted data: read by scripts, never executed.
- The screen runs only in the data steward's restricted context (`../plans/shared-rules.md`, section 3, rule 5). Development agents write and test screen code on synthetic fixtures and never receive protected raw matching evidence. The authorized steward and independently approved restricted reviewers may inspect uncertain evidence within that scope, and retain their adjudication there. The current admission port releases exactly the admission ID, the manifest hash and the kept-bytes handle, with the admitted bytes through that handle. No aggregate, exclusion ID, protected matching information or data-dependent recommendation is an additional field; uncertain evidence is adjudicated only in the scoped restricted role, and any future additional release is a plan amendment.
- Disposable diagnostic logs prune themselves within three days; registered evidence, manifests and per-item records follow the evidence-retention policy (`../plans/shared-rules.md`, section 2A, rule 5).
- Nothing from the machine (paths, account names, hostnames) enters results, code or commit messages.
- Work is done on a local task branch. Nothing merges without the project owner's approval.

## 8. Decisions needed from the project owner

- Settled by the reviewers on the owner's delegation: the two thresholds of section 3D (10% of queries, 25% of tool definitions) are conservative whole-source rejection triggers, not safe contamination allowances. Every identified or uncertain cluster is excluded even below them, and the source-ancestry rule wins where actual test derivation is known.
- xLAM-60k needs no access agreement: the identical file is fetched without an account from the ungated copy named in `../plans/inventory.md`, section 6A, and checked against the SHA-256 recorded there. The irrelevance set is not gated.

## 9. Gaps

- Batch 1's reading found one published overlap measurement against BFCL, for tool definitions, and none for queries (`../research/batch-1-findings.md`, section 1D). The thresholds for queries are set here by analogy with the one for tool definitions.
- The 0.9 embedding threshold depends on the embedding model. The control table is what shows whether it is placed well for the model chosen.
- A restatement that changes the task's surface and keeps its solution can pass every test here. No automatic screen read so far claims to catch that.
