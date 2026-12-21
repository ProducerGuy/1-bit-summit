# Inventory: every external model, dataset and code base

This file is an admission registry: everything outside the repository that the two tracks use, with its identifier, link, role, status and the steps that use it.

**Four separate axes per asset.** For each concrete external or generated asset the registry records (1) evidence of publisher identity and discovery, (2) acquisition state and the expected immutable revision, file and hash, (3) offline verification state, and (4) admission scoped by operation, context, family, lineage and split. A known published artifact may be unacquired; a quarantined verified asset may be inadmissible for training. The normative crosswalk is a closed registry of asset classes, required and alternative manifest fields, exact consuming task templates and operations, and optional branches; each invocation resolves and validates concrete asset IDs. The tables below give evidence and intended role, never wildcard permission: a row naming several steps grants nothing by itself. An unidentified required input blocks only its branch. No model, data, tokenizer, runtime, harness, embedding tool, teacher, generator, dictionary, executable dependency or substitute enters a job because it is on disk or inherits a row. Static raw-byte access has its own authorization, distinct from loading model code or training. Every public receipt follows the protected-evidence policy (`shared-rules.md`, section 3, rule 12). The class registry is closed (section 1A); a new class is a planning amendment. Recorded status is not proof of present live availability. An agent uses what is listed here and nothing else. An entry names every external input actually consumed by a step, including its tools, package-lock identity, transitive dependencies and allowed read roles; a historical citation is not execution admission. Each entry is crosswalked to its typed consumers (the graph nodes of `workflow.py`), and its manifest is validated before that instance runs. A missing optional comparison asset leaves only its branch open. No unlisted dependency, remote code or model is loaded. The owner may stage early; the bytes stay quarantined until verification and role admission. Any proposed addition or replacement is recorded with its evidence and approved by both reviewers before use. Artifact classes are kept distinct (section 1A); packaging is not provenance, and a catalogue entry implies no graph parity. A closed static schema does not pin generated data before it exists.

How each entry was checked, and when, is stated beside it. Hugging Face repositories were checked through the Hugging Face API on 11 December 2026, some answers from cached copies dated September to December 2026; GitHub repositories through the GitHub API. Intended source revisions are recorded where known; no staged asset has yet been independently verified or admitted by an agent, so every entry is at most evidenced, unverified and pending admission until its first verified use (section 1A). An intended revision is not a claim that it equals the bytes actually downloaded.

## 1. How an agent uses this file

1. **Each entry's record.** The fields of section 1A, with its four independent states (discovery, acquisition, verification, and admission per purpose and scope); an asset can be verified and quarantined at once, or admitted for structural inspection and not for training. Only an asset admitted for the exact purpose and scope enters a model job. An unknown field stays explicit and blocks only the task that consumes it.
2. **The owner acquires; agents verify.** The owner downloads into a segregated staging area under `SUMMIT_ASSETS` (`shared-rules.md`, section 2E), at whatever time he chooses: acquisition early, while access is open, is allowed and is not admission. The owner records the revision he fetched in the asset manifest; where a revision is named here, he fetches that one. The agent never downloads, verifies offline at first use, and records each item's commit, file list, sizes and SHA-256 hashes under `results/inventory/`. From then on every step reads by hash (`shared-rules.md`, section 4). Software and its dependency locks are staged the same way.
3. **Never substitute.** If an item is missing, renamed, gated, or differs from what is described here, the agent stops the steps that need it, reports what it found with the evidence, and continues independent work. A differing revision is a candidate change that needs recorded approval, never an automatic replacement. A similar model is never used in its place. No unlisted asset, remote code or credential is used. Every corpus and manifest the project generates is recorded with its ancestry (section 9).
4. **Question the entry, not just the file.** Every role below rests on the research cited beside it. Before relying on an entry, the agent reads that research. If the research or this file is wrong, the agent reports it with the evidence and a proposed correction. A suspicion without evidence is recorded, not acted on.

### 1A. The closed asset-class schema

Every invocation declares an immutable manifest of its complete inputs and outputs, including transitive executable dependencies and non-file service or hardware identities. Each input resolves to a concrete asset of exactly one registered class and typed purpose, or to a separately registered composite naming its constituent classes. The class registry below enumerates, per class, its required and alternative fields, its permitted producers, its consuming task templates, its allowed roles and families, its cardinality and whether it is required or optional, and its validation and invalidation rules. An unknown class, unknown field, unregistered consumer, wrong purpose or scope, unadmitted input, unvalidated executable dependency or unexplained substitute fails closed. The absence of a candidate for an optional class is not a failure of an independent branch. A specification may choose an implementation inside an already registered class and interface; a new class or permission is a planning amendment.

**Fields every asset carries.** An immutable asset-instance ID; class and schema version; producer and creation or upstream identity; provenance and ancestry; immutable content identity (hashes of its files, or a versioned manifest of its constituents' exact hashes); byte sizes and encodings; the license or rights decision; family, architecture, lineage and split; each of these as the class schema below requires (applicability is decided by the class, never by an implementer); operating scope; trust and quarantine state; the approved read or execute operation and allowed roles; producing and consuming instance IDs; approval and verification evidence; and invalidation dependencies. An external asset carries its repository revision or release identity plus its verified local hashes; a generated asset carries its producing invocation, input hashes, configuration and random-state identity. An expected hash not yet available is UNKNOWN, never verified, and a generated output receives its hash after it exists. Absence is explicit per class, never an unrestricted wildcard. Protected content and guessable hashes are stored privately, and cross-boundary handles and manifests obey the protected-evidence field contract (`shared-rules.md`, section 3, rule 12) and the release ports (section 2C, item 9).

**Independent states.** Discovery and identity (unverified, evidenced, disputed); acquisition (not staged, staged, unavailable); verification (not verified, verified against declared evidence, failed); and admission per purpose and scope (pending, admitted, denied, revoked). Quarantine is a custody condition, not an admission result. Verification does not grant use. Revocation invalidates dependent unexecuted authorizations and needs explicit adjudication of evidence already produced.

The minimum closed classes and their additional fields follow; the checker names each class by the leading words of its row and refuses any artifact kind not registered to one of them (`catalogue.py`, OUTPUT_CLASSES). The crosswalk (`crosswalk.md`) expands them to every typed port of the execution graph, non-model tasks included: one row per port with its class and subtype, permitted producers, exact readers with their operations and whether each needs the port always or only under its registered objective, the roles on each side, scope and requiredness. It is the canonical rendering of the reviewed catalogue, which the checker verifies against the graph exactly and both ways, and the checker compares the file with that rendering byte for byte, so a changed class, requiredness, scope, operation or row, a duplicate row or a missing section fails. Its second section lists, per model-executing task, the requirements outside the graph's ports: the artifact it executes on or starts from (every training task its verified initializer; otherwise the exact file, checkpoint, cohort or batch it reads), its family and lineage, operations, campaign, floor, whether it keeps temporary training state, and its evidence retention class, beside the executable stack and its transitive dependencies, the model configuration and tokenizer, device and principal identity that every model task needs; checkpoint versions and replica outputs are typed ports. These extend the fields of the classes below; they do not replace them. Unacquired concrete assets stay unpinned until verified, and the gate checks the actual instance identities. A missing, extra or wrongly classified port is a planning defect, never deferred to a specification. Some classes hold several files under one typed manifest; that does not make them interchangeable.

| Class (distinct subtypes) | Additional required fields | Who produces and consumes it; required or optional |
|---|---|---|
| Model weights: parent checkpoint, effective parent, released comparator, strict converted, strict recovered, ternary diagnostic, other diagnostic | Architecture graph, exact shards, format, tensors and aliases, physical and logical counts, lineage anchor, runtime exceptions, effective parent hash, packer version; for a strict artifact, the verified sign and scale contract | Section 2 rows; B1, A1.1, A1.2import, A2.4adm, and every native parent and packed-file consumer. Each named subject is required for its own job; a comparator is optional only where the plan says so |
| Model configuration, tokenizer, vocabulary and special tokens, chat template, generation configuration | Exact files, native graph semantics, template mode, hashes and parser, compatible parent | B1, A1.1, A5 pins, and every tokenizing, generating, scoring and audit operation for that subject |
| Runtime source, codec, executable build, numerical and reference libraries, toolchain, dependency lock, kernel and device configuration | Full source pin, patches, compiler flags and dependency graph, ABI, data type and kernel, operating system and hardware identity, reproducibility test | B3, A1.2build, A1.3build and every numerical, raw-code and model job; the exact stack is required, a compatible alternative only under scoped approval |
| Evaluator, harness, scorer, BFCL executor, parser and safe execution environment | Dataset and scoring protocol, adapter, execution tools, isolation-policy test, timeouts and error policy, no external credentials in the repository | Steward and evaluator installation and build; all R and H scoring; official and diagnostic runs kept apart |
| Protected R item universe and exclusion index | Eligibility, split, extraction and representation, ordering, benchmark versions and pass rules, private full membership, protected detector and index | RULER_ITEMS, EXCLUSION_LOCK; admission screens and scoring through restricted identities only |
| Source corpus and admitted raw text | Source-level provenance and rights, documents and token intervals, source IDs, deduplication and exclusion protocol, admitted membership | SCREEN.static and SCREEN, RAW_ASM and the training-data ports; independent of generated-target admission |
| Prompt pool and admitted prompt batches | Source, author or generator, rights, template, purpose, exact prompts and split | A1.5gen, A5 prompts, and D, V, H or engineering generation where specifically allowed |
| Teacher response cache, teacher probability or logit cache, independently verified answer target, on-policy student rollout | Effective teacher and student identities as applicable, exact prefixes and positions, sampling and seeds, tokenizer and template, verified answers and the checker's proof, descendant screen and batch admission | A1.5gen and A1.5desc, A3.3, the race, confirmation, transfer and replication ports per admitted objective; never a generic certificate |
| Data-generation recipe and template; verifier or oracle; model-assisted screen | Source pin, algorithm and seed, callable interface, dependencies and evaluation data; oracle evidence of correctness and independence; detector version and sensitivity | Own generators, the verified-answer arm, SCREEN and B2.screen, D and H support; an optional tool only with a lawful validated alternative |
| Detector controls: planted positives and negatives, restatement and near-copy challenges, duplicate index | Expected labels, membership provenance, detector test and power, independently checked thresholds | Data stewardship (S1), never training unless as a distinct, independently screened split |
| Calibration T, engineering fixtures, proxy small-model data, reserve pilot, selection and audit panels | Distinct admitted manifests, split and panel purpose, format strata, exact reference version, sample universe and draw rule, query budget; for the audit panel, private allocation and single use | A1.4 and the A4 calibrations, A4.3 and A5.check350, the reserve contexts separately; no generic V or T substitutes |
| D splits: discovery, label validation, effect weights, causal validation, development, site, role and path coverage, widening | Explicit split per site, family and subject, corpus strata and sampling law, detection sensitivity and disjointness, held-out manifest | B2 to B13, and D's development split for A1.4; never training text |
| H: privately authored items, overlap screen, admitted panel, claim-specific registration | Private authorship context, reference lock, disjointness, exact claim, cohort and protocol, single-read ledger, restricted result output | H author, steward, H evaluator and adjudicator, each separate; only a broad claim, never selection |
| Dictionary, feature or transcoder asset; optional label model; coordinate adapter | Dictionary source, training split and model hash, exact hook and widths, basis or hypothesis identity, coordinate and coverage proof, label provenance | B4 to B8, B11 and B13, family and child paths; the native route is distinct when absent |
| Native rebuild, site and role universe, wiring and atlas, intervention and coverage certificate, floor and parity result | Exact artifact, graph and hook, implementation and numerical policy, baseline panel and uncertainty, semantic status and expected obligation IDs | B1, B3, B5, B8, B9, B11, B13 and the map predicates; X4 only as its declared development-safe projection |
| Packed file or checkpoint with restart artifacts | Raw weight and scale hash, optimizer and sampler state, random state, training counters, provenance, failure and continuation policy | A3 to A6 and the stage and selection certificates; never across lineages by a suffix alone |
| Experiment and recipe registry, cut and design obligations, selected recipe version, confirmation cohort | Immutable candidates and arms, data, configuration, code and seed manifest, selection and cut policy, independent seed streams, estimator and multiplicity | F1, A3, A4, A6 and the frozen family transfer; private award evidence is not visible to development |
| Score artifacts, comparator registry, anchor and predecessor, request and disposition certificate | Exact file or cohort and denominator, runner protocol, private per-item evidence, uncertainty and margins, version and lineage, scoped attempt state, the permitted terminal control | Evaluator and adjudicator, all trophy, rung and transfer predicates; a receipt is a projection, never a scientific result |
| Path replay and trace, residual-removal evidence, predicted interventions | Exact archived output tokens, termination and prefix states, artifact, role and subject, protocol and coverage universe, isolated scope | B10 and the family and child paths; nothing flows to development dictionaries or effect weights |
| Replication replay and independent cohort input | Exact awarded claim, approved checkpoint or recipe and protocol, isolated context, seed independence, replay or fresh designation | A6 and T7a and T7b; no open development access |
| Campaign authorization, approved specification, production-gate readiness, signer and principal, launch record | Plan and contract version, exact permitted operations and read and write scope, resources and seed policy, attempt and retry counter, stop authority, approval identities | Every applicable invocation; static checking authorizes no model execution |
| Manifest, opaque release receipt, operational log and evidence-retention record | Schema and release port, recipients and approved fields, fixed slot and exposure policy; retention class and exact evidence references | All output ports; restricted evidence immutable under the retention policy, disposable logs separate |

A model subject is an exact verified model or checkpoint manifest, a registered composite that resolves to its exact weight, configuration and tokenizer constituents (`catalogue.py`, COMPOSITES: a ruler freeze, a family lock, a child's structure, a scored archive, a claim's cohort, the locked compared set or the comparator registry), or an exact inventory identity for a job that runs before its pin (the external parents, the proxy and engineering models, the screen's embedding model, the registered comparators). A data fixture, an admission receipt, a graph lock or an arbitrary ancestor is not a model subject. Every training task names exactly its own directly required initializer, and an initializer binds an admitted start artifact of its declared class and model identity, the distinct proxy and engineering models included. Optional auxiliaries are required whenever the selected operation invokes them, with their exact identity and scope: the admitted labelling model for every model-assisted label invocation, the embedding model for every screen. A missing subject or an unverified substitute is an admission failure, not a permitted assumption. A composite states how each constituent group binds: every member, exactly one member of an explicitly typed alternative set, the members one selector version actually compared, or the exact admitted entries a registry selects. A conjunctive parent and child comparison binds both. A claim's cohort (CLAIM_CAND.qwen) binds the effective parent and exactly one independently registered candidate cohort in that claim's lineage, never all alternative formula and recovery producers. The locked compared set (SELECTED_SET) binds the plain selector version's actually compared candidates, each with its exact model and checkpoint certificate and the design's dispositions; an unrun optional candidate is not a constituent, and map-guided candidates are compared under their own selector and audit registration. A registry is not a model: a T6 comparison binds the exact family-specific admitted entries the T6 registry selects. A task that compares or intervenes on several models names every required counterpart, never one valid ancestor (the pilot pair with the parent; each S4 diagnosis and first damage view with the parent, its released file and RTN; each forward ladder with the parent and its own floor). An inventory identity is valid only for its registered family and purpose (`workflow.py`, ASSET_MODELS): a family's parent pin names only that family's parent, and a screen names only the screen's embedding model as its embedding identity. A child's archive identity is the exact child and generation; the parent's own archive or paths, consumed separately, carry the comparison parent, so a child scoring job never produces a parent path and a later parent path never delays a child archive. Each registered composite has an exact required model-identity group structure and scope established by its corresponding task or claim contract (`workflow.py`, COMPOSITE_FORMS, one reviewed entry for every composite). Every constituent's identity, membership mode, cardinality and family or purpose is validated against that independent requirement, including inventory identities nested inside a group. For every child structure the composite binds both its effective parent and its exact child file; for H screening, the candidate panel and the admitted embedding model; for H confirmation, the exact registered candidate and reference cohort. Every needed non-model auxiliary is bound too. A model subject with a missing or incorrect required counterpart is not admissible. No required membership is inferred from the composite row under examination, and a task's own direct subjects are checked separately from any composite of the same name (`workflow.py`, COMPARISON_SUBJECTS). The registered alternate, selected-set and registry modes permit only their explicitly stated membership rule and scoped resolved instances. The gate resolves the declared required constituents, never the union of all possible producers, and checks exact identity, lineage and purpose before execution.

The final admission validator enumerates every declared input port of every invocation, not only model operations, and a task with no inputs still declares its executable stack and authority. Its acceptance tests include positive cases (native-only mapping, an unavailable optional comparator, an independent raw-text source, a per-family transfer, a generated descendant with a new immutable hash) and negative cases (an unknown class, a missing executable dependency, an alternate model silently substituted, a same-family wrong artifact, an invalidated approval, a wrong operation or split, protected reference leakage, a stale cache, an unapproved raw weight load, an optional input hiding a required field, an unverified upstream hash used by inference, an identity of a wrong but valid class, a wrong model of the same family, and a choice between two distinct eligible floor or initializer manifests). The tests record which of them check the schema's completeness independently, rather than validating example manifests against themselves.

### 1B. The closed subtype vocabulary

Every artifact kind a task may emit or a typed port may carry is registered to exactly one class of section 1A and one subtype below (`catalogue.py`, OUTPUT_CLASSES). The checker compares the registered pairs with this table both ways, so an unknown subtype, a subtype moved to another class, or a vocabulary row nothing uses fails. A new subtype is a reviewed amendment of this table and of the catalogue together, checked against its producer and every consumer's purpose; it is never inferred from a graph change. A class's required fields (section 1A) apply to each of its subtypes.

| Class | Subtype |
|---|---|
| Calibration T | LFM2-350M engineering set |
| Calibration T | admitted calibration text, per family |
| Calibration T | admitted proxy corpus |
| Calibration T | admitted synthetic and public fixtures |
| Calibration T | reserve audit panel |
| Calibration T | reserve pilot V_pilot |
| Calibration T | selection panel |
| D splits | admitted D panel, per family |
| Dictionary, feature or transcoder asset | optional admitted local labelling model |
| Dictionary, feature or transcoder asset | per-site basis certificate |
| Experiment and recipe registry | frozen confirmation cohort |
| Experiment and recipe registry | locked compared set, to the reserve auditor |
| Experiment and recipe registry | selected recipe version |
| Experiment and recipe registry | selected recovery recipe |
| Experiment and recipe registry | selected stage-1 checkpoint certificate |
| Experiment and recipe registry | selected stage-2 checkpoint certificate |
| Experiment and recipe registry | selected start certificate |
| Experiment and recipe registry | stage certificate |
| H | H claim registration of kind H_ONLY, with its no-R certificate |
| H | H claim registration of kind H_R |
| H | independently authored candidate H panel, before its overlap screen |
| Model weights | legal fixed comparator file |
| Model weights | legal start candidate |
| Model weights | exact parent checkpoint manifest: byte and tensor inventory |
| Model weights | pinned effective parent with its configuration and tokenizer |
| Model weights | pinned engineering model (LFM2-350M) |
| Model weights | pinned proxy model (SmolLM2-135M) |
| Model weights | released comparator; format status recorded by import and codec evidence |
| Model weights | replica's packed file, restricted |
| Model weights | strict converted or recovered file |
| Model weights | ternary diagnostic comparator |
| Native rebuild | child role hypothesis |
| Native rebuild | child role-test result |
| Native rebuild | partial parent atlas |
| Native rebuild | role hypothesis |
| Native rebuild | role-test result |
| Packed file or checkpoint | a context's student checkpoint, by version (version 0 is a verified initializer) |
| Packed file or checkpoint | arm checkpoint |
| Packed file or checkpoint | map-guided candidate |
| Packed file or checkpoint | recovery candidate |
| Packed file or checkpoint | recovery stage-1 checkpoint |
| Packed file or checkpoint | recovery stage-2 checkpoint |
| Packed file or checkpoint | verified initializer certificate, checkpoint version 0 |
| Path replay and trace | parent per-item paths |
| Path replay and trace | sealed parent generations |
| Prompt pool and admitted prompt batches | admitted prompts, per family |
| Replication replay and independent cohort input | award package to the replicator only |
| Score artifacts | R score record keyed by claim, cohort and lineage |
| Score artifacts | first-qualified record, adjudicator-private |
| Score artifacts | registered anchor |
| Score artifacts | registered comparator score record |
| Score artifacts | released file's sealed archive |
| Score artifacts | replica's sealed score archive, restricted |
| Score artifacts | sealed per-item archive |
| Score artifacts | sealed predecessor |
| Source corpus and admitted raw text | admitted raw text of one training context |
| Source corpus and admitted raw text | admitted raw text, per family |
| Teacher response cache | admitted generated batch and cache |
| Teacher response cache | admitted independently verified answers of one training context |
| Teacher response cache | admitted teacher targets of one training context |
| Teacher response cache | own generators' answers with the oracle's proof, before the screen |
| Teacher response cache | screened on-policy batches of one training context |
| Teacher response cache | teacher-generated batch before its screen |
| Teacher response cache | unscreened on-policy batch, never read before its screen |

## 2. The models the project is about

| Role | Identifier | Link | Used by | Notes |
|---|---|---|---|---|
| The parent: converted first and mapped completely | `Qwen/Qwen3-1.7B` | https://huggingface.co/Qwen/Qwen3-1.7B | B1 (raw shards, index, config and both head tensors), B3.parity, A1.1; every later consumer refers to the effective-parent hash, never to this row | The research read it at commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, the intended revision. A candidate revision is not staged-byte verification. Admitting the parent grants no access to R or to generated targets |
| First transfer target | `LiquidAI/LFM2-1.2B` | https://huggingface.co/LiquidAI/LFM2-1.2B | A5 (T5a), B13 | F2 authorizes the frozen transfer, not visibility of target quality. The separately authorized parent-path audit is the only pre-F2 target scoring exception (decision D14). Score evidence stays in the evaluator and adjudicator; Track A receives only the prescribed opaque receipt and the authorized transfer recipe interface. A later separately authorized disclosure is logged as exposure and cannot preserve an untouched confirmatory lineage by assertion. 16 blocks: 10 convolution, 6 attention (`../../PLAN.md`, section 2) |
| Second transfer target | `LiquidAI/LFM3-1.7B` | https://huggingface.co/LiquidAI/LFM3-1.7B | A5 (T5b), B13 | F2 authorizes the frozen transfer, not visibility of target quality. The separately authorized parent-path audit is the only pre-F2 target scoring exception (decision D14). Score evidence stays in the evaluator and adjudicator; Track A receives only the prescribed opaque receipt and the authorized transfer recipe interface. A later separately authorized disclosure is logged as exposure and cannot preserve an untouched confirmatory lineage by assertion. 24 blocks: 13 convolution (kernel 7), 6 global and 5 window attention |

## 3. Comparison and test models

| Role | Identifier | Link | Used by | Notes |
|---|---|---|---|---|
| The answer key: PrismML's released 1-bit Qwen3-1.7B, as the 1-bit file | `prism-ml/Bonsai-1.7B-gguf` | https://huggingface.co/prism-ml/Bonsai-1.7B-gguf | A1.2import.prism (T1a), A2.1cfg.prism, A2.1, A2.3pre, A2.3, A2.4swap, A1.3rel.prism, A3.1 and A3.3early, T4's comparator evidence, B4d, B11.relprism | No cross-package substitution; its exact file ID, type exceptions and source revision are still to be recorded; the stored Q1_0 file whose bytes T1a reproduces. The exact file name and expected hash are recorded on staging. Its format exceptions are measured, never assumed strict |
| The same model, unpacked for training tools | `prism-ml/Bonsai-1.7B-unpacked` | https://huggingface.co/prism-ml/Bonsai-1.7B-unpacked | A2.1 (a package of its own), A3 train-start only once its decoded equivalence with the gguf file is certified; it never borrows that file's score | Its own package admission and an exact decoded comparison with the gguf file's weights before any training use; any difference is reported. It never substitutes for the gguf file's hash, and its absence blocks no parent-only work |
| The same model, MLX packaging | `prism-ml/Bonsai-1.7B-mlx-1bit` | https://huggingface.co/prism-ml/Bonsai-1.7B-mlx-1bit | A2.1 (S2 decodes every packaging PrismML publishes, through a separately registered MLX array decoder; an algebraically equal affine form is not the same physical format, so finite FP16 and BF16 checks apply) | Its card says it stores twice the scale and a bias of minus the scale per group of 128 (stored copy of the card dated 22 October 2026, read 14 December 2026). Treated as reported semantics until the real file is independently decoded: 2s·bit - s equals s(2·bit - 1) algebraically, but FP16 representation, rounding and packing are tested, and a second stored scale or bias is never counted as free |
| PrismML's ternary 1.7B, a comparator | `prism-ml/Ternary-Bonsai-1.7B-gguf` | https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-gguf | A1.2import.tern, A1.3tern (row C55: item correlation between PrismML's two 1.7B models) | Never a step on the binary ladder (decision D4), never required for a strict floor or an unrelated score, and never treated as a binary result |
| Boole-1.7B, a second 1-bit Qwen | `precision-numerics/Boole-1.7B` | https://huggingface.co/precision-numerics/Boole-1.7B | A1.2import.boole, A2.1cfg.boole, A2.4fp.boole, A1.3rel.boole (its original-file baseline only), A2.4 (projection, its own anchor A3.anchor.boole), A3.4, B4d.boole, B11.relboole | Recorded in four states (A3). Stored copies of its card (October 2026) list `Boole-1.7B.safetensors` (packed, for vLLM with Humming) and `Boole-1.7B-Q1_0.gguf`, which stores the embedding and output matrices separately. The two packagings are not interchangeable and are recorded separately |
| Boole-1.7B, GGUF export, a reference for parity | `precision-numerics/Boole-1.7B-GGUF` | https://huggingface.co/precision-numerics/Boole-1.7B-GGUF | A1.2import.boole per package, for parity between Boole's packagings | A stored copy of its card (19 October 2026) lists `Boole-1.7B-Q1_0.gguf`, 292.1 MB. Compared with the GGUF inside `precision-numerics/Boole-1.7B` by SHA-256; only identical files are deduplicated. The packed and GGUF variants may tie differently and never substitute for each other in scoring or re-tying |
| Code check before LFM transfer | `LiquidAI/LFM2-350M` | https://huggingface.co/LiquidAI/LFM2-350M | Pinned by ENG_PIN (revision, hash, configuration, tokenizer, fixture parity; never a confirmatory parent); A5.check350 starts from it after F2, with its own admitted engineering fixtures (ADMIT_ENG) | Format, shapes, packing, passes, operators, cache and finite loss only, under its own authorization; its quality is never read; static shape fixtures may precede F2 |
| Small decoder for pilots | `HuggingFaceTB/SmolLM2-135M` | https://huggingface.co/HuggingFaceTB/SmolLM2-135M | Pinned by PROXY_PIN (revision, hash, configuration, tokenizer, fixture parity); A4.3 starts from it, with the pilot corpus admitted separately (PROXY_ADMIT) | Pilots set priority and catch defects; they never remove a route from the 1.7B race. The base model is a new proxy, distinct from the earlier evidence; width 576 is not a multiple of 128, so any tail geometry is labelled and no strict Qwen parity is claimed |
| The earlier proxy, kept separate | `SmolLM2-135M-Instruct.Q4_1.gguf` inside the `llm-smollm2` 0.1.2 package | https://pypi.org/project/llm-smollm2/ (PLAN source S59) | A4.3, only if the pilot reuses that evidence | The decoder of `../../PLAN.md`, sections 2K to 2M and row C81: an instruction model read from a 4-bit file, so its teacher is already quantized |
| Optional LFM2.5 control, original | `LiquidAI/LFM2.5-1.2B-Instruct` | https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct | Ideas I27 and I39, after the primary freeze, a separately reported diagnostic arm with its own authorization, data and score joins, registered before it runs | Evidenced; not verified, admission pending. Researched in batches 7 and 10 (`../research/batch-7-findings.md`, the published-results table and section 2; `../research/batch-10-findings.md`, sources read). No staged bytes verified. Never part of the primary transfer |
| Optional LFM2.5 control, the quantization-aware distilled release (QAD) | `LiquidAI/LFM2.5-1.2B-Instruct-GGUF`, file `qad/model.safetensors` (FP32 after QAD, before packing) and `qad/provenance.json` | https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/tree/main/qad | Ideas I27 and I39, same arm | Evidenced; not verified, admission pending. The publisher's path and expected hashes were identified in batch 7 from full reads of the `qad` README and provenance file (`../research/batch-7-second-reviewer.md`, section on the full-precision QAD source): FP32 source SHA-256 `992954801538bcb9462f129df78b5ff961ee598148977bb8fbf401d1e35e13ec`; QAD GGUF revision `6767265158422fb8a19c62ceb45f16f05363615b`, GGUF SHA-256 `bb741ebb106d543e9de114b843a3d3d73d51c74b5801e69da2abde821a0cb3e1`; llama.cpp revision `74ade52741203e5c8f81eaf06a96cb1cfe15f2a3`. These are recorded publisher assertions, not a new byte retrieval; the FP32 file's own immutable revision is pinned at staging and not assumed equal to the GGUF revision. No BF16 cast. Original, QAD source, quantized and matched-rounding controls are separate |
| Optional LFM3 control, the pre-trained checkpoint | `LiquidAI/LFM3-1.7B-Base` | https://huggingface.co/LiquidAI/LFM3-1.7B-Base | Idea I40, after the primary freeze, a separately admitted control | Evidenced; not verified, admission pending. Its official card is recorded as read whole in batch 10 by the first reviewer and in part by the second (`../research/batch-10-findings.md`, sources read and section 1); no staged headers or bytes verified. Never a substitute parent in the first transfer |
| LFM T6 comparators | None registered; discovery leads only | `LiquidAI/LFM2-1.2B-GGUF` (official, Q4_0 and higher; `../research/batch-7-second-reviewer.md`, the original GGUF listings); `ngquocvinh/LFM3-1.7B-GGUF` (community, importance-matrix rounding with a fidelity table; `../research/batch-10-findings.md`, section on community quantizations) | T6_REG, T6_CMP.lfm2, T6_CMP.lfm3 | Leads are not selected references and claim no tensor parity or strict-format quality. A family registry states the eligible comparator class, width and the exact enumerated population before any challenger score, without leaking target quality into the primary recipe; a single available build is never called the best public model. With no eligible comparator, that family's T6 stays open |

## 3A. Fingerprint pairs for S5 (A2.4)

S5 diagnoses what successful and unsuccessful low-bit training does to weights. It is not proof of how PrismML trained, and it is not a prerequisite for learning from the two same-parent Qwen files. The order is the one the research set (`../research/batch-4-pair-search-comparison.md`; `../trials.md`, S5; row C116):

1. **Required core:** PrismML's file and Boole-1.7B against Qwen3-1.7B (section 3), with exact coordinate and effective-parent checks.
2. **First additional diagnostic:** the independent ternary reproduction, once its transform and source identity are verified.
3. **Optional contrast pairs:** TinyLlama and the three HF1BitLLM children, kept in the ledger and run under individually approved identity and decoding adapters. The three HF1BitLLM files are one related family, not three independent replications.

Each adapter records parent and child revisions, tensor matching, transformations, group width, zero and asymmetric states, storage and scale definition, and refuses an unsupported geometry. Common measurement definitions apply only on a common valid domain; PrismML's historical numerical targets are never imposed on another pair. The required core never waits for an optional pair. If a parent's exact hashes cannot be proven, the pair is labelled approximate lineage, not a verified pair, and no mirror is used to get around a license or access term.

| Child | Its parent | What it is | Notes |
|---|---|---|---|
| `alllwang/bonsai-repro-1.7B-ternary`, https://huggingface.co/alllwang/bonsai-repro-1.7B-ternary | `Qwen/Qwen3-1.7B` | An independent ternary reproduction on Qwen3-1.7B, 164 million tokens, published recipe (S108). Tier 2 | Its card declares a 1,024-wide signed Hadamard basis, 42 zero and 86 signed entries per group of 128, stored in BF16 folded back. Parent and child are brought to identical coordinates, the numerical effect of BF16 storage is audited, and the zero state is reported separately. Not strict binary |
| `fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline`, https://huggingface.co/fredericowieser/TinyLlama_v1.1_mix_wikitext_alpaca_1bit_BitDistiller_baseline | `TinyLlama/TinyLlama_v1.1`, https://huggingface.co/TinyLlama/TinyLlama_v1.1 | A 1-bit BitDistiller run (asymmetric clipping, CAKLD), stored in BF16. Tier 3, optional control | The 400 steps and groups of 128 come from the research record and are confirmed from its configuration at pinning; its self-reported quality is not a matched parent score |
| `HF1BitLLM/Llama3-8B-1.58-100B-tokens`, https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-100B-tokens | `NousResearch/Meta-Llama-3-8B-Instruct`, https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct | Ternary child at 100 billion tokens, continued from the best short linear run, not trained independently from the parent. Tier 3, optional family control | NousResearch's copy is a candidate for the exact trained parent, not proven byte-identical; the publisher's method also quantizes activations, so a 1.58-labelled file is not proof of exact ternary weight geometry. Never used as evidence of Qwen retention |
| `HF1BitLLM/Llama3-8B-1.58-Linear-10B-tokens`, https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-Linear-10B-tokens | `NousResearch/Meta-Llama-3-8B-Instruct` | Ternary child at 10 billion tokens, linear schedule. Tier 3, optional | Compared with the common parent only after a tensor, format and provenance check |
| `HF1BitLLM/Llama3-8B-1.58-Sigmoid-k100-10B-tokens`, https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-Sigmoid-k100-10B-tokens | `NousResearch/Meta-Llama-3-8B-Instruct` | Ternary child at 10 billion tokens, sigmoid schedule. Tier 3, optional | As above |

The three HF1BitLLM children were found by web search on 14 December 2026; the second reviewer read their cards, the TinyLlama card and the ternary reproduction's card on 13 December 2026. None has been opened or pinned by an agent. ParetoQ's pairs sit behind an access form the owner declines, so they are not used.

## 4. Map dictionaries (Track B)

All are candidates inside the native ledger (B5), never its foundation. Each is tested on the exact parent at B4.

| Identifier | Link | What it is | Caution |
|---|---|---|---|
| `OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B` | https://huggingface.co/OpenMOSS-Team/Llama-Scope-2-Qwen3-1.7B | Transcoders and Lorsa attention dictionaries on all 28 layers, 8x and 32x, k 64, 128 and 256 (S230). About 113 GB of transcoders and 227 GB of Lorsa | Read at revision `ebc8c39de0c429e5f975df1b823fca066a1af338` (`../research/batch-15-second-reviewer.md`); a card pin does not establish which dictionary checkpoint was trained or staged, so code and artifact revisions are recorded separately, with hook side, site, layer and dictionary version, and no shape-only compatibility. Commit `ebc8c39` folds the RMSNorm weight into the encoder and moves the hook to the normalized input. The agent records which side of that commit it loaded |
| `mwhanna/qwen3-1.7b-transcoders-lowl0` | https://huggingface.co/mwhanna/qwen3-1.7b-transcoders-lowl0 | Transcoders, 163,840 features per MLP input (S235) | The checkpoint it was trained on is not stated; B4 tests compatibility with the parent |
| `adamkarvonen/qwen3-1.7b-saes` | https://huggingface.co/adamkarvonen/qwen3-1.7b-saes | Residual SAEs at three depths, 16K and 65K, L0 80 and 160 (S236) | Covers three layers only |
| `bluelightai/clt-qwen3-1.7b-base-20k` | https://huggingface.co/bluelightai/clt-qwen3-1.7b-base-20k | Cross-layer transcoder, 20,480 features per layer (S237) | Trained on the Base model, not the parent; base-to-instruct compatibility is measured empirically with its own cross-layer hook registry. Read at revision `e94365594c94aa23f6d5e58c81a5485dfcb0a6d1` (`../research/batch-15-second-reviewer.md`). The card says "20x"; 20,480 over the residual width of 2,048 is 10x, and any comparison of expansions states its denominator first |
| `Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_50` | https://huggingface.co/Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_50 | Qwen-Scope residual SAEs, 32K, k 50, all 28 layers (S233) | Trained on the Base model |
| `Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100` | https://huggingface.co/Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100 | The same at k 100 | Trained on the Base model |

## 5. The ruler: the ten benchmarks

Read in scoped roles only, each behind its own tested boundary: the restricted steward for screening (STEWARD_READY first), the isolated evaluator for scoring, and the authorized benchmark-path audit context for its approved inputs (`shared-rules.md`, section 3, rule 5; D13 and D14). The scorer and the exclusion lock consume the same protected item universe (RULER_ITEMS). No development agent opens them. If any of the ten is unavailable, the ten-task result is blocked, never replaced by nine. Settings, item counts and limits are in `../ruler-spec.md`, which A1.3 rewrites.

| Benchmark | Dataset | Link | Scoring code to read |
|---|---|---|---|
| MATH-500 | `HuggingFaceH4/MATH-500` | https://huggingface.co/datasets/HuggingFaceH4/MATH-500 | Built in A1.3 |
| BFCL v3, full with multi-turn | `gorilla-llm/Berkeley-Function-Calling-Leaderboard` | https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard | https://github.com/ShishirPatil/gorilla (the Berkeley Function Calling Leaderboard directory) |
| MMLU-Redux | `edinburgh-dawg/mmlu-redux-2.0` | https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0 | Built in A1.3 |
| GSM8K | `openai/gsm8k` | https://huggingface.co/datasets/openai/gsm8k | Built in A1.3 |
| MBPP+ | `evalplus/mbppplus` | https://huggingface.co/datasets/evalplus/mbppplus | https://github.com/evalplus/evalplus |
| HumanEval+ | `evalplus/humanevalplus` | https://huggingface.co/datasets/evalplus/humanevalplus | https://github.com/evalplus/evalplus |
| GPQA Diamond | `Idavidrein/gpqa` (the Diamond configuration) | https://huggingface.co/datasets/Idavidrein/gpqa | https://github.com/idavidrein/gpqa. Gated with automatic approval: the owner accepts its terms once. If he does not, it is not acquired by any route that evades the terms, the ruler score is blocked, and so is the all-ten exclusion screen that D needs: no real D model use proceeds under an incomplete exclusion unless separately approved as a narrowed research claim with an explicitly different scope, never a route into strict training. Static synthetic probes still run. If the steward lawfully holds the complete protected Diamond reference and only the optional non-Diamond diagnostic items are missing, S4 runs without that stratum |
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

### 6B. Prompt candidates for the training text (A1.5): all quarantined, admission pending

None of these is authorized training text. An owner download into quarantine is not permission to train. Publisher decontamination is not our ten-benchmark screen, and "only prompts" does not avoid a contaminated prompt: a parent answering a restated test question makes another contaminated descendant. Each record keeps its dataset attribution and upstream terms. Independently authored generators (A1.5, item 8) supply missing domains and an alternative to any rejected source, under the same screen.

| Family | Identifier | Link | Status and admission rule |
|---|---|---|---|
| Mathematics | `nvidia/OpenMathReasoning` | https://huggingface.co/datasets/nvidia/OpenMathReasoning | Evidenced and quarantined; not verified, admission pending (CC BY 4.0). Only unique `problem` records with AoPS or MATH ancestry and upstream rights checked; unknown ancestry, every contaminated cluster, any MATH overlap, and all supplied generated solutions and selection prompts are excluded |
| Code | `nvidia/OpenCodeReasoning` | https://huggingface.co/datasets/nvidia/OpenCodeReasoning | Evidenced and quarantined; not verified, admission pending (CC BY 4.0). Only reconstructed unique `input` problems with pinned upstream dataset, split, index and license; TACO and APPS become explicit dependencies for split_1, or split_1 is excluded until reconstructed. Every upstream test-derived or benchmark-overlapping task family is excluded. No R1 output or solution is imported |
| Science | `nvidia/OpenScienceReasoning-2` | https://huggingface.co/datasets/nvidia/OpenScienceReasoning-2 | Not admitted. Its stated purpose includes improving GPQA-Diamond, one of our ten: a risk indicator, not proof of overlap. No admission until the ancestry of original and generated questions, seed sources and GPQA and MMLU risk are resolved; untraceable clusters stay excluded. Do not download it as training text |
| Generic text | `HuggingFaceFW/fineweb-edu` | https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu | Evidenced and quarantined; not verified, admission pending (ODC-By v1.0). The chosen sample or dump and its source document IDs are pinned; documents are screened before chunking and used only as generic text, never presumed questions. Raw generic text is admitted to T as raw text (ADMIT_TRAW, from SCREEN or SCREEN.static), never as a generated-target admission (ADMIT_TGEN comes only from the descendant screen of a generated batch) |

The parent writes every answer with thinking off (A1.5, item 3).

### 6C. Diagnostic items (S4, `../specs/s4-damage-map.md`)

| Identifier | Link | Use |
|---|---|---|
| `cais/mmlu` | https://huggingface.co/datasets/cais/mmlu | The validation and development splits only. MMLU-Redux comes from the test split, which is never used |
| `Idavidrein/gpqa` | https://huggingface.co/datasets/Idavidrein/gpqa | Items not in GPQA Diamond only, reported apart |
| `akariasai/PopQA` | https://huggingface.co/datasets/akariasai/PopQA | 400 facts over 16 relations |
| Our own tool, schema and argument panel | Generated by a project script (section 9) | Section 3H's call, abstain and argument decisions: generator source, seeds and coverage fixed before any output is read, admitted as D; no BFCL test prompt or descendant |

### 6D. Quarantined

| Identifier | Link | Rule |
|---|---|---|
| `YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking` | https://huggingface.co/datasets/YangyiH/qwen3-4b-teacher-rollouts-76k-nonthinking | 76,800 rollouts from a larger teacher (S205, row C158). Unused unless it passes the overlap screen and its license chain and 14.3% truncated completions are resolved |

## 7. Code

| Role | Repository | Used by |
|---|---|---|
| The named unmodified upstream runtime for T1c | https://github.com/ggml-org/llama.cpp | A1.2 (T1c), A1.3. Pinned to an exact commit and build flags, never a moving branch. Its quantizer excludes 1-D tensors and named norms from quantization, so the quantizer is no proof of strict support for every learned weight; T1c itself decides |
| PrismML's fork with its 1-bit kernels, a reference only and never "upstream" | https://github.com/PrismML-Eng/llama.cpp (default branch `prism`) | A1.2, A2.1 |
| Apple silicon runtime and its LLM package | https://github.com/ml-explore/mlx, https://github.com/ml-explore/mlx-lm | A1.3, A2.1; the runtime is named and pinned in F0 |
| Reference implementations of Qwen3 and LFM2/LFM3, and the loader's tie behaviour | https://github.com/huggingface/transformers | A1.1, B3, B13 (`shared-rules.md`, section 4, on how loader versions tie the head) |
| Loads the Hanna transcoders and builds attribution graphs | https://github.com/decoderesearch/circuit-tracer (moved from safety-research/circuit-tracer) | B4, B5, B10. The commit corresponding to the research and its API compatibility are recorded on acquisition |
| The Llama Scope 2 framework | https://github.com/OpenMOSS/Llamascopium (renamed from Language-Model-SAEs; default branch `dev`) | B4, B5. As above |
| Boole's demo and loader | https://github.com/PrecisionNumerics/boole-demo | A1.3, A2.4. Both Boole model cards link to it (stored copies, October 2026). The GitHub API returned "not found" on 11 and 14 December 2026; the second reviewer found an indexed copy of its README and tree on 13 December 2026. Its current status and exact commit are checked on acquisition, and its loader and test code are pinned before use |
| Parameter decomposition code (S240) | https://github.com/goodfire-ai/param-decomp | B5 |
| The OneBit start (arm C) | https://github.com/xuyuzhuang11/OneBit | A4.4 |

## 8. Not chosen yet

Each is chosen inside its step's specification, recorded here with its identifier and revision, and approved by both reviewers with the campaign. Until then the step that needs it does not run.

| Item | Step | Rule |
|---|---|---|
| The local model that proposes labels for map parts, optional | B6model, B13.{family}.discmodel, CHILD.{child}.discmodel | An optional second route, admitted as LABEL_TOOL; runs locally, pinned with its prompt and seed. Its labels are hypotheses, never validation; its absence blocks no discovery |
| The native labelling route | B6native, B13.{family}.disc, CHILD.{child}.disc | The native rule-based route always runs, beside the optional local model, validated independently (deterministic or human checks), never by the labelling model itself; roles may stay unresolved |
| The embedding model of the cleanliness screen | S1 (A1.5) | A pinned local embedding baseline with a calibrated retrieval and index configuration, its recall tested on each task family, with exact and structural fallbacks. Chosen on planted controls and hard negatives, never on how much candidate text survives. Choosing it is the agent's task inside S1's specification, approved by both reviewers |
| The negative control of S1: an instruction set with no function calling | S1 | Independently constructed and provenance-documented, instruction-only, no tool calls, with separate known hard negatives, all screened, sharing no generator seed with T, V or D, frozen before running. A public set can supplement it but is not presumed clean. Real flags are never rejected to meet the 1% figure |
| Prompt sources for instructions and knowledge | A1.5 | Concrete independently authored generators and provenance sources are named in the first A1.5 specification; no generic approval of unknown data |
| A judge model | None | None is used. Answers are extracted by rule (decision D4). Restricted human or steward review of ambiguous contamination or labels is not a hidden model judge |
| The loop and cut-off check of A1.4 | A1.4 | The released QDA selector's check; an earlier brief names https://github.com/humanfia/qda, unverified here. Its exact version and file are recorded before use, or the check is reimplemented from its paper |
| Fingerprint reference code | S2, S5 | Any public fingerprint implementation used as a reference (sources S19 and S73, row C76) is recorded with its exact verified code path before use; a citation is not admission |
| Upstream datasets of admitted prompt sources | A1.5 | TACO and APPS for OpenCodeReasoning's split_1, and every other upstream named in section 6B, become explicit entries before any descendant is admitted, or the descendants are excluded |

## 9. Assets the project generates

Every generated corpus is an asset with the same record as section 1: ancestry, generator or source, seeds, split, manifest hash and steward. None is used before its manifest exists.

| Asset | Made in | Rule |
|---|---|---|
| V, the reserve (V_pilot, V_select, V_audit) | A1.4 | Written independently of the ten benchmarks, in their formats; screened; each panel hashed. V_pilot is admitted first; V_select and V_audit are drawn after the pilot fixes the sample design and admitted then |
| H, the hold-out panels | A private H author and a separate overlap steward (`shared-rules.md`, section 3, rule 11; graph nodes H_CLAIM.{f}, H_SPEC.{f}, H_AUTHOR.{f}, H_SCREEN.{f}, H_ADMIT.{f} and H_CONFIRM.{f}) | Authored once per claim and target family from the released claim specification only; screened against R, T, V and D by the steward; admitted to the H evaluator alone |
| D, the map corpus and its splits | B2 | Documented sources with licenses; screened; split by document before chunking |
| T, training text and teacher targets | A1.5 | Admitted sources and independently authored generators only; every template family and its variants recorded together |
| Verified answers | Our own generators (VA_GEN), screened and admitted by the steward (VA_DESC, VA_DESC.{f}) | Exact mathematics, executable code tests and schema checks with the oracle's proof; no teacher generation; their own component port per training context |
| The S4 tool, schema and argument panel | S4's script (`../specs/s4-damage-map.md`, section 2B) | Generator source, seeds and coverage fixed before any output is read; admitted as D; no BFCL test prompt or descendant |
| Screen outputs (exclusions, opaque IDs) | S1 and the data steward | Restricted review file; never exports benchmark text or its paraphrases |
