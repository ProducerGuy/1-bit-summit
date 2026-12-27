# Design questions for the second reviewer: consensus 18

Nothing in this file is built. Each item is a defect that the first reviewer's full read of ed8ba1e confirmed (`consensus-18.md`), or that the review of its repairs found, and whose repair needs a new checker mechanism, a new node, role, lock split or port, a new registry, or a choice between fixes that the plan text does not make. Under the owner's ruling these go to the second reviewer for discussion before anything is built. Each item gives the defect, why it happens, the evidence, the options measured with what each costs and what it closes, the first reviewer's recommendation and why, and the question asked. Every item is an OPEN entry of the closure ledger (`../plans/closure-ledger.md`), with the same number.

Every measurement in this file was made on ed8ba1e, and line numbers of `workflow.py` and the plan files are ed8ba1e's, unless a line says otherwise; this round's repairs moved some of them. Tables and nodes are named, so each place can be found in the current files.

Words used throughout:

- **M1** is a graph edit with the contract snapshot regenerated and the catalogue and oracle left alone (the suite's own mutation model).
- **M2** is M1 plus the reviewed catalogue regenerated from the edited graph: the coordinated amendment that the second reviewer's W7 and W10 cases require the suite to refuse.
- A mutant **changes meaning** when, after the edit, the consumer no longer waits for the target on any blocking route (for a deleted edge), or the target is no longer a capability (for a pass edge turned into a done edge).

The plain fixes of this round that sit next to these items are named where they touch the same files.

## Part 1. What the checker pins, and to what source

FR-306 to FR-314 and FR-317 to FR-319 share one root cause. The suite refuses a plan change only where some table that the change leaves alone disagrees with it. Those tables are of three kinds:

1. **Mirrors of the graph**: the regenerated contract, and the catalogue's per-node and per-input rows (SIGNATURES, INTERFACES, RELEASES, STARTS, OUTPUT_CLASSES).
2. **Hand-picked obligations**: REQUIREMENTS with EARLIER_RESTS, the independence, absence and no-wait lists, LOCK_NODES, COMPARISON_SUBJECTS, DIRECT_OPERANDS, OPERAND_CONTRACT, COMPOSITE_FORMS, NODE_ROLE_PIN and SCHED_FREE_ORACLE.
3. **A few class rules**: OP_RULES, the family and lineage scope checks, and the flow matrix (FLOW).

Three things follow.

1. No complete record of the dependencies exists apart from the graph. The catalogue pins edges onto inputs, run authorizations, initializer prerequisites and declassifier recipients, but no task-to-task, lock, decision or predicate edge. An edge that no hand-picked row names can be deleted or weakened.
2. Class membership is a hand list, or a per-node attribute that the same change can edit. LOCK_NODES misses members of its class; a neutral family or lineage skips every scope check; operands are checked for family only; the subtype test compares sets; map-track membership is defined twice.
3. Sources are unchecked comments, so `shared-rules.md` section 2C, item 9's "a source per entry" cannot be verified, and it is wrong in places.

**What was measured.** Every edge of the graph was dropped, and every pass edge onto a task, predicate or trophy was turned into a done edge, under M1 and M2:

| Sweep | Mutants | Accepted, M1 | Change meaning, M1 | Accepted, M2 | Change meaning, M2 |
|---|---:|---:|---:|---:|---:|
| Drop one dependency (all 2,153) | 2,153 | 894 | 194 | 1,199 | 320 |
| Pass edge turned into a done edge with a VALID_RECORD row | 994 | 452 | 239 | 480 | 260 |

On the repair commit, whose graph has 2,156 dependencies (this round added four pass edges and removed LABEL_TOOL's edge to D10), the drop sweep under M1 gives 2,156 mutants, 895 accepted and 193 that change meaning (`consensus-18-replay/drop_sweep.py`). The edge to D10 is gone, and A6.fresh.T4 and A6.replay.T4 dropping A1.2build are newly accepted without a change of meaning, since both now rest on it through A1.2layout. Every example of FR-306 below is still accepted, and the three STARTS cases are still refused under M1.

Candidate rules were written as executable checks that read only data frozen from the reviewed baseline or from the plan text, never from the graph under test. On the escapes that change meaning under M2:

| Rule | What it pins | Closes, of the 320 deletions | Closes, of the 260 weakenings | Coordinated cases closed |
|---|---|---:|---:|---|
| Edge register held where the attack does not edit it | every dependency | 320 | 260 | the 3 STARTS cases |
| Edge register held in `catalogue.py` and regenerated with it (M2) | | 0 | 0 | none |
| DONE (shared-rules item 9's reason classes) | what a done edge may target | 1 | 175 | none |
| TWIN (template siblings keep the same dependencies) | | 196 | 179 | none |
| OPERAND (inventory 1A) | operands in the consumer's evidence ancestry | 2 | 0 | 3 of 3 operand-lineage cases |
| PACK (conversion A1.2) | strict writers rest on T1b | 1 | 1 | the three T1b writers |
| FAM (shared-rules item 9) | family by ID token; a reviewed common-scope register | 0 | 0 | 6 of 6 family cases, W10 by the shared route |
| LIN (shared-rules item 9; inventory 1A) | lineage by ID token, twins and operand lineage | 0 | 0 | 3 of 3 operand cases, 2 of 2 lineage cases, 6 of 6 publisher cases after the relabel |
| SUB (inventory 1B) | each kind's subtype | 0 | 0 | 7 of 7 subtype swaps |
| MAP (shared-rules item 9) | one map-track membership | 0 | 0 | 2 of 2 |
| All eight measured class rules, TWIN included | | 200 | 232 | all but the 3 STARTS deletions |
| The six measured class rules of recommendation B (DONE, PACK, FAM, LIN, SUB, MAP) | | 2 | 175 | the cases of their rows above |

None of the eight class rules closes 120 deletions and 28 weakenings, all single plan-specific edges: B3 to B2, F0 to A1.2layout, A1.4design to A1.4, the INIT prerequisites, the D12 locks to D12 and B3, and the B5 and B7 chains. So a record of each edge is unavoidable.

**What the text pins today.** Of the 580 escapes, the consumer's step section names the target in 194 cases and its Depends-on bullet in 93. Parsing today's prose cannot be the register; naming graph IDs in the Depends-on bullets is a bounded text change.

**Lawful amendments tested.** L1, A4.startgen rests on A4.2; L2, the three Qwen writers rest on A1.2layout (made this round as a plain fix, FR-016); L3, the publisher-lineage relabel with two floor crossings; L4b, an owner role for decisions; L5, H_CONFIRM.qwen rests on F0 (made this round, FR-018). `full_check` accepts each and no class rule refuses any. Removing the development role's reach to the H author without a new role (L4) refuses the baseline, which is why L4b adds a role.

**The recommended design for Part 1.**

- **A. A templated dependency register**, DEPENDS, in `catalogue.py`, replacing STARTS, the INTERFACES reader lists and EARLIER_RESTS. Each row is (consumer template, target template, edge kind, source), where the source is a file and step heading, over the plan's own template variables ({f}, {c}, {claim}, {lineage}). Edges a class rule derives are excluded (614 of 2,153 at ed8ba1e). About 930 rows over 345 consumer templates. Checks inside `full_check`: (a) the graph's edges equal the expanded register exactly, kinds included, both ways; (b) each row's source heading exists and that section names the target in backticks; (c) every backticked graph ID in a step's Depends-on bullet is covered by a row. With (b) and (c), a coordinated graph and catalogue edit that drops a dependency the text names is refused, and an amendment made in the text is lawful because the row follows the text.
- **B. Seven class rules** in the oracle, each citing its sentence: DONE, PACK, FAM, LIN, SUB, MAP, and FLOW with an owner role.
- **Costs and risks.** The register and the Depends-on annotations are the large part: about 930 rows and the matching backticked IDs. The register must be generated once and then reviewed against the text row by row, or it inherits the graph's errors (the second reviewer's objection to generated catalogue rows). Irregular twin names (A2.3pre against A2.3pre.boole, B4d) need renames or instance maps. DONE and LIN encode readings of two sentences that both reviewers should confirm before coding: shared-rules item 9's done-edge reasons, and its publisher reading of released files.
- **Tests.** Rerun both sweeps under M1 and M2 and the coordinated cases (expect no escape); rerun the lawful amendments (expect no refusal); a register row changed without its text, and the reverse, must each fail check (b) or (c) by name.
- **Why not smaller.** The edge register alone closes 0 of 580 under M2 and no attribute case; the eight measured class rules alone, TWIN included, leave 148 escapes and the STARTS cases, and the six of recommendation B leave 403 (318 deletions and 85 weakenings); parsing the prose alone reaches 93 of 580.

**Questions for the second reviewer on Part 1.** (1) Adopt the register with text anchoring, the class rules alone, or neither? (2) Are the readings of the done-edge reasons (FR-307) and of the publisher lineage (FR-308) right? (3) Is the TWIN check wanted, given the register? (4) In what order: the register is large, the class rules small and independent of it.

### FR-306. No dependency record apart from the graph (blocking)

- **Defect.** 163 deletions that the plan text requires are accepted under M1, and 320 change meaning under M2. Examples: B3 to B2 (map-track B3), A2.1cfg.prism to B1 (conversion A2.1), B10model.lfm3 to CHILD.lfm3.role (its two twins are protected by a requirement row, it is not); INIT.conf to D6, INIT.race.arm0 to RACE_DESIGN and INIT.early to L_rec are refused only by STARTS under M1 and accepted under M2.
- **Root cause.** Point 1 above.
- **Options.** The register (A); hand-written requirement rows for the 163 (cheap, leaves the next edge open, does nothing under M2).
- **Recommendation.** A, because it is the only measured option that closes the M2 escapes, and the text anchor keeps the register honest.
- **Question.** Adopt A, and if so, at template level with the text anchor in the Depends-on bullets?

### FR-307. Done edges onto locks, freezes and certificates (blocking)

- **Defect.** 239 pass edges turned into done edges are accepted under M1, 260 under M2. Shared-rules item 9 says a done edge carries a valid scientific record and is never onto an approval, lock, admission, request, receipt or disposition. LOCK_NODES refuses where its list is complete (179 of the 391 refusals under M1), but it omits CHILD.*.locks, B13freeze, F2, EXCLUSION.pub, RULER_ITEMS.pub, T6_REG, SITES.*, A4.4spec and H_CLAIM.*. Example: CHILD.qwen.roletest with a done edge onto CHILD.qwen.locks is accepted; B13.lfm2.roletest onto B13.lfm2.rolelock is refused.
- **Options.** (1) DONE: a done edge's reason decides what its target may be. VALID_RECORD, ADMIT_OUTCOME and PARENT_RECORD target a node that runs a model operation or a record-joining predicate; SCREEN_BATCH a pre-screen batch emitter; OPTIONAL_RESULT an optional step; locks, freezes, designs, specifications and registries never. It closes 175 of the 260 weakenings alone. (2) Complete LOCK_NODES by hand: cheap, and the class stays open to the next omission.
- **Recommendation.** (1), with the register, because the reason classes are already written in shared-rules item 9 and a class rule cannot go stale the way a list does.
- **Question.** Is the DONE reading of the reason classes right, and should it replace LOCK_NODES?

### FR-308. Publisher lineage (blocking)

- **Defect.** PrismML-side tasks may wait on Boole's released-file nodes: A2.3 on A2.3pre.boole, B4d on A2.3pre.boole, A3.1 on A2.1cfg.boole, A3.score.prism on A1.2import.boole, A2.1 on A2.4fp.boole and A2.4swap on A2.3pre.boole are all accepted under M1 and M2, while their mirrors are refused. 29 Boole-branch nodes carry lineage none while their PrismML twins carry prism (`lin="prism" if rel == "prism" else "none"`), except S4.boole and B4d.boole, whose twins S4.prism and B4d carry none too, and A2.4fp.boole, which has no PrismML twin of that name; B4d, S4.prism, A2.4swap and A1.2c are unlabelled, 33 nodes in all.
- **Root cause.** Lineage is a hand-set attribute whose default is neutral, and a neutral value skips the scope check, against shared-rules item 9 ("neutral is never an escape from an identity check"; released files are instantiated per publisher).
- **Option measured.** Relabel the 33 nodes and register the floor-control crossings (B4d, RTN) and (B4d.boole, RTN). `full_check` accepts the relabelled plan, and the existing crossing check then refuses all six mutants. The LIN rule keeps the relabel from being undone.
- **Recommendation.** The relabel with LIN. Shared-rules item 9 already lists the two RTN crossings (FR-033, this round); the two B4d crossings would be added with the relabel.
- **Question.** Adopt the relabel and LIN, with the two B4d crossings?

### FR-309. Operand lineage (blocking)

- **Defect.** A3.anchor.boole bound to A1.2import.prism or to RTN, and A3.score.prism bound to A4.1cov, are accepted when the contract entry and its TASK_ASSETS row are edited together. The scope check compares family only, while inventory 1A says each operand keeps its family and lineage, and the second reviewer's 64e1945 section 3D asked for lineage and purpose checks on direct and nested operands.
- **Recommendation.** Part of LIN, because the same token rule that labels a task's lineage can hold its operands to it; inventory 1A to state that lineage is checked for subjects, initializers and released comparison files.
- **Question.** Is that the right set of operands to hold to the task's lineage, with floors and references allowed to cross?

### FR-310. Subtype swaps (blocking)

- **Defect.** h_registration_r_qwen relabelled H_ONLY, vselect_admission_2 relabelled the reserve audit panel, replica_file_qwen relabelled strict converted, strict_file_lfm2 relabelled a replica file, replica_archive_qwen relabelled a sealed per-item archive, tdata_verified_race relabelled teacher targets, and the two panel kinds swapped: each survives `full_check` and the suite's 1B test. The 1B text fixes the set of pairs, not which kind owns which pair, and the test sits outside `full_check`. (Three of the reader's original examples are refused by the 1B test because each leaves its row unused.)
- **Recommendation.** SUB: inventory 1B gains a column of the kinds that use each row, compared exactly inside `full_check`, because a set of pairs cannot say which kind owns which pair.
- **Question.** Adopt a kinds column in 1B, checked inside `full_check`?

### FR-311. Neutral scope as an escape (blocking)

- **Defect.** With family shared, A5.lfm2.conv, A5.lfm3.conv, A5.lfm2.score, A5.lfm3.score, INIT.lfm3, RELEASED_FILE.boole and A4.5train are accepted; with lineage none, A4.5train and REC_SEL.prism; with STARTS amended, the three STARTS deletions. W10 by the shared route: with A5.lfm3.conv in CLAIM_CAND.lfm2, the family error appears when the conversion is scoped lfm3 and disappears when it is shared. Shared-rules item 9 both lets a catalogue signature declare common scope and says that neutral never escapes an identity check.
- **Recommendation.** FAM: the family read from the ID token; a reviewed common-scope register written into shared-rules section 2C; constituents and operands checked even under a neutral consumer; one sentence replacing the two. A neutral value then means a reviewed exception, never a missing check.
- **Question.** Adopt FAM and a common-scope register, and which nodes belong in it?

### FR-312. Map-track membership defined twice (blocking)

- **Defect.** A pass edge onto D12_ROLE from A4.7sel, A3.confirm.prism, A4.4armRaw, A4.startsel or A3.ckptsel.prism, or onto D12_SITE from A4.7sel, is accepted under M1; on A4.4 or A4.5train it is refused only incidentally. MAP_TRACK (the pattern the every-plain-route rule uses) has no D12_; TRACK_B_PREFIX (used only for the 13 nodes of SCHED_FREE_ORACLE) has it; MAP_GUIDED is a third list. Shared-rules item 9: Track A's selection, confirmation, qualification, freeze and primary conversions must not wait, on any lawful schedule, for map work beyond the byte inventory, corpus D and the floor (B1, B2 and B3).
- **Options.** (a) One definition used by both rules (MAP_TRACK built from TRACK_B_PREFIX, or a node attribute pinned by the register): baseline unchanged, both mutant families closed. (b) Add D12_ to the pattern: closes these five, keeps two lists.
- **Recommendation.** (a), because two hand lists of one class are the cause.
- **Question.** (a) or (b)?

### FR-313. Development can reach the H author (blocking)

- **Defect.** H_AUTHOR.lfm2 reading A5.lfm2.conv is accepted; H_AUTHOR.qwen with a done edge onto A4.4 is accepted; reading A4.5train is refused only by an independence row. Shared-rules rule 11: the H author receives only H_SPEC.{f}, never R, candidate outputs or any protected item universe.
- **Root cause.** Decisions and closure (PLAN_CLOSED, D1 to D15) carry the role dev, and every H author rests on PLAN_CLOSED, so FLOW must let dev reach every role.
- **Options.** (a) An owner role for decision and closure nodes; owner reaches every role; dev no longer reaches h_author. Measured: baseline accepted, the mutant refused by name. (b) Per-family independence rows: hand-picked, and they miss done edges and other sources.
- **Recommendation.** (a), because it states the H author's boundary as a rule of the flow matrix, where option (b) misses done edges and every source not listed.
- **Question.** Adopt an owner role, and should the other receiving roles (steward, evaluator, auditor) get the same inbound restriction?

### FR-314. The packing rule (minor)

- **Defect.** OP_RULES' pack rule requires A1.2build only. The three writers that lacked T1b now rest on it (FR-016), but the next Qwen strict-file writer is unguarded.
- **Recommendation.** PACK: the pack rule requires A1.2layout for a Qwen-family writer and A1.2build for all, so the next writer is guarded by rule rather than by its author remembering the edge. Measured: lawful, and on ed8ba1e it reported exactly the three writers fixed this round.
- **Question.** Adopt PACK with the other class rules?

### FR-317. Data operands and dictionary reads (minor)

- **Defect.** Only A1.2c, A2.3pre and A2.3pre.boole name FIXTURE as admitted data. The seven other fixture forward operations (A1.1, B3.parity, A5.check350, A5.lfm2.pin, A5.lfm3.pin, ENG_PIN, PROXY_PIN) and every readD, calT, pilotV, readT and readTD operation name no data operand, against inventory 1A; no operation binds a dictionary or basis. Data operands are added entry by entry, while references and the label tool are added by rule.
- **Recommendation.** Derive the admitted-data operand from the data operation (fwdFix to FIXTURE, readD to ADMIT_D.{f}, calT to CALIB_T.{f}, and so on), as labelModel to LABEL_TOOL is derived today, and the same for operations that read a dictionary, because adding data operands entry by entry is how these were missed.
- **Question.** Adopt the derivation?

### FR-318. Recursive continuation (minor)

- **Defect.** CONTINUES cannot name A4.4armN as a later stage's predecessor, while ARM_CKPT is recursive in A4.4armN and A4.4 has four cumulative stages; the suite refuses a self-named predecessor.
- **Recommendation.** A registered form of recursive continuation, if the fourth stage is meant, because the checkpoint chain is already recursive and the continuation table should be able to say so.
- **Question.** Is a fourth stage meant to exist as a template at all, and if so, adopt the recursive form?

### FR-319. Oracle sources (minor)

- **Defect.** Shared-rules item 9 requires a source per oracle entry; most oracle tables carry none, and only REQUIREMENTS rows carry one. At ed8ba1e, 131 of the 155 EARLIER_RESTS rows named an endpoint that consensus 7 and 8, which their single label cites, do not name (rows renamed since, with no rename map). This round removed 61 of the 155 as duplicates of named rows and corrected two comments that cited a wrong source (FR-020, FR-022).
- **Recommendation.** Structured sources (file and section heading) that the suite checks exist and, for dependency rows, name the target; EARLIER_RESTS subsumed by the register. A source the suite does not check has already gone wrong once.
- **Question.** Adopt structured, checked sources?

## Part 2. Nodes, ports and locks

### FR-325. A codec failure blocks the parent's finish (blocking)

- **Defect.** Forcing A1.2layout FAIL, A1.2build FAIL or A1.2layout TECH leaves F0, A1.3parent, RULER_INTEGRITY_CORE, PARENT_ARCHIVE.qwen, B10parent, MAP-M4 and MAP-CLOSED unreached, while MAP-M2, MAP-LFM2 and B13.lfm2.gen still pass. D3, D5 and D15 also block MAP-M4 and MAP-CLOSED through F0. The Track A nodes in MAP-M4's ancestry are A1.1, A1.2build, A1.2layout, A1.3build, A1.3parent, D3, D5, D15 and F0.
- **Intent.** Consensus 1, item 3 settled that the parent's paths must not wait on conversion, because that "would have let a conversion failure block the map's finish". Its source (`revised-plan-review-second-reviewer.md`, line 232) says parent-only paths need only the pinned parent generations and a read authorization, and that if they must wait anyway, to "state that as an owner gate". No owner gate was recorded. Map-track B10 repeats the settlement: the parent's paths "do not wait for any conversion freeze, so a conversion failure cannot block the map's finish".
- **Root cause.** F0 bundles the core ruler protocol with commitments that only conversion needs (the codec certified on X0, the anchor generators, the D3, D5 and D15 margins); the parent's sealed generations come only from the F0-locked scorer; OP_RULES makes every score need F0; and no oracle rule keeps the map's finish away from Track A outcomes. For the parent archive the codec is conversion work: the parent is scored unconverted. The LFM parents already follow the intended pattern (their audit lock shares the ruler build's contract "rather than waiting for F0").
- **Options measured.**
  1. Split the lock. F0.core: the effective parent, the scorer and data identities, access rules, the baseline schedule and retries, resting on A1.1, A1.3build, RULER_ITEMS.pub and D4. F0: F0.core plus A1.2layout, D3, D5, D15 and the anchor generators. A1.3parent and RULER_INTEGRITY_CORE rest on F0.core; every candidate, anchor, comparator and rung score keeps F0; an OP_RULES exception for A1.3parent; an oracle list of what the parent's finish may rest on, sourced to map-track B10 and consensus 1. No risk to the denominator: the codec never enters the parent's forward pass.
  2. Drop only F0's edge to A1.2layout. `full_check` stays clean and the map finishes under a codec failure, but it releases 31 nodes, leaves D3, D5 and D15 on the map's finish and contradicts conversion A1.6's part a.
  3. An owner gate: amend map-track B10 so the parent's paths wait for the codec. It reverses a settled consensus and needs the owner.
- **Text that changes with the choice.** Conversion A1.3 (the parent's scoring "needs A1.1, the strict codec, lock F0") and A1.6 part a (F0 freezes the canonical strict codec); shared-rules item 9 (every counted Qwen score rests on F0; an exception for the parent scorer, like the one for the family parent scorers); the D5 and D15 Blocks lines, rewritten this round to the current graph and to be rewritten again under option 1; and conversion A4.1's Depends-on, which puts the RTN file behind F0, X1, CALIB_T and a diagnosis authorization while the graph builds RTN from A1.2layout and A1.1 only, and other steps need RTN before F0 (the A1.4 pilot, A1.2c). Which reading holds for RTN is part of this decision.
- **Recommendation.** Option 1, because it keeps the settled consensus without weakening any candidate score.
- **Question.** Adopt the split; which nodes may the parent's finish rest on; and does RTN wait for F0 or not?

### FR-324. MAP-WIRING without semantic evidence (blocking)

- **Defect.** VALID_WIRING rests on B7sem by a done edge with reason OPTIONAL_RESULT. Forcing B7sem FAIL or INCONCLUSIVE leaves VALID_WIRING, MAP-WIRING and MAP-CLOSED at PASS, against map-track's MAP-WIRING row and step B7 ("never a failed run with no graph"). B13.{f}.wiring and CHILD.{c}.wiring rest only on the role set and structure: no family or child task builds the factorized graph or measures conditioned-edge coverage, though MAP-LFM2, MAP-LFM3 and MAP-CHILD promise "the same finish as MAP-CLOSED".
- **Root cause.** One node plays two roles, an optional discovery aid and the required producer of a trophy component, and the optional done edge written for the first was reused on the trophy path; requirement row MW omits the semantic build; the family and child templates were written as predicates with no build tasks. `full_check` accepts this edge as done or as pass, so no reviewed source pins its kind (Part 1's cause).
- **Options measured.**
  1. Minimal: make the edge a pass edge, drop its policy row, add B7sem to MW, and say in shared-rules item 9 "optional for discovery, required for MAP-WIRING". `full_check` stays clean; with B7sem failed, VALID_WIRING and MAP-WIRING are unreached and MAP-M4 still passes. One node still cannot say "the instance on the validated version".
  2. Split B7sem into B7sem (the discovery aid) and B7val (a required semantic build on ROLE_SET's inventory: fwd, readD, RA_map) feeding VALID_WIRING by a pass edge; add a wiring build, a coverage task and a semantic build to each family and child template; add them to MW, MLFM.{f} and the child rows; add an oracle rule that every required trophy-component predicate reaches, through pass edges, a producer for each kind of evidence its row names. It changes truth tables and scenarios and is a catalogue amendment.
- **Recommendation.** Option 2, because the family and child finishes have no producer at all under option 1.
- **Question.** Option 1 or 2, and is the oracle rule on trophy-component evidence wanted?

### FR-321. Comparators scored without a verification chain (blocking)

- **Defect.** Conversion section 2A and step A1.3 require that, before any other artifact is scored, its stored form, runtime, graph, template, protocol and input certificate are verified, each released comparator under its own F0rel lock. T6_CMP rests on T6_REG (which rests on D3 only), the core, the evaluator, F0 and RA_eval; T6_CMP.lfm2 and .lfm3 on T6_REG, F2, FAM_INTEGRITY, FAM_LOCK, the evaluator and RECEIPT. PrismML and Boole have the full chain (import, configuration check, preflight, F0rel); the registry comparators and the ternary file have none. A1.3tern has no second operand for C55's correlation and no consumer. One registry node, T6_REG, has family shared, so the family-specific entries of the inventory are not represented.
- **Options.** (1) A per-entry template REG_FILE.{family}.{k} with import, configuration and coordinate check, preflight on admitted non-R fixtures and F0rel.reg.{k} (FAM_LOCK-based for LFM); T6_CMP.* rests on the selected entry's lock; A1.3tern gets the same chain and A1.3rel.prism's records as its second operand; the T6 requirement rows extended. (2) Declare the verification internal to T6_CMP: it weakens conversion A1.3 and is invisible to the checker.
- **Recommendation.** (1), because the verification conversion A1.3 requires is otherwise invisible to the checker, and a T6 award could rest on comparator bytes that were never verified.
- **Question.** Adopt the per-entry chain; and does A1.3tern stay (it serves C55 only; under D4 a ternary file is scored only as a labelled comparator where row C55 needs it)?

### FR-315. A3.3's matched control (blocking)

- **Defect.** A3.3early and A3.3late have only an on-policy port (profile ("onpol",)); no template starts from INIT.early or REC_CKPT2.prism with a static objective. The pass rule (conversion A3.3) needs a matched fixed-corpus control, and the Depends-on ("no static teacher target and no A1.5 job") forbids the static targets such a control would read, so the text contradicts itself unless the control is KL on fixed raw text, for which no port exists either.
- **Options.** (a) Register the control as its own early and late templates with a static profile and matching ports, named in A3.3's Depends-on. (b) Drop the control from the pass rule (a scientific ruling).
- **Recommendation.** (a), because the control is what makes A3.3's comparison readable.
- **Question.** Adopt (a); and is the control's objective raw-text KL or static teacher targets (which decides the Depends-on wording)?

### FR-316. P2 without P1 (blocking)

- **Defect.** A4.startgen depends on F0, A1.2layout, B3, CALIB_T and RA_race only, and ON_REFERENCE makes A1.1 its only operand, while conversion A4.4 makes P2 the cyclic repair of P1. Adding the edge to A4.2 is also accepted, so nothing enforces either reading. The second reviewer named this an open uncertainty at 8ba2b07 (addendum, section 3); it is still open. (The comment that cited A4.3 for start generation is corrected this round, FR-017.)
- **Options.** (a) Split P2 into its own generator resting on A4.2, with operands A1.1 and A4.2, leaving P4, P5 and the sign patterns on A4.startgen. (b) One node with a one_of composite input: more machinery.
- **Recommendation.** (a); the split P2 node joins RACE_COMPLETE by the rule FR-019 settles.
- **Question.** Adopt the split?

### FR-320. The family transfer cannot use a calibrated start (blocking)

- **Defect.** Conversion A5: every family calibration consumes that family's own admitted calibration manifest (CALIB_T.{f}), and the procedure for every setting computed from the target is frozen in F2. The race's main starts are calibrated (A4.1cov, A4.2 and A4.startgen declare calT on CALIB_T), but no transfer node declares calT_{f} or reads CALIB_T.{f}; its only reader, A5.{f}.floor, is never a prerequisite of the frozen conversion.
- **Root cause.** The transfer's operations are a fixed hand list, not derived from the frozen recipe's start procedure.
- **Recommendation.** A conditional edge on CALIB_T.{f} and the calT_{f} operation on A5.{f}.conv (or INIT.{f}), required when the frozen recipe's start is calibrated; tests with a calibrated and an uncalibrated recipe. Without it, a recipe frozen with a calibrated start cannot run on a target as the text requires.
- **Question.** Adopt the conditional port, on A5.{f}.conv or on INIT.{f}?

### FR-019. The race's start generators are not joined by RACE_COMPLETE (minor)

- **Defect.** Conversion A4.4 makes every required start a factor of the race ("every required start is compared under at least two registered mechanisms"; "Excluding an optional or technically unsupported start needs a scientific infeasibility record"). RACE_COMPLETE joins A4.2's record (P1) but not A4.startgen's (P2, P4, P5 and the sign patterns) or A4.startP6's (P6), and neither is OPTIONAL, so the design can be declared complete while those starts never ran or closed. This round classed it plain; repairing it needs a choice.
- **Evidence.** With done edges from RACE_COMPLETE onto A4.startgen and A4.startP6 (a probe on a copy): the default schedule is unchanged; with A4.startP6 BLOCKED, RACE_COMPLETE becomes unreached; and the scenario "no teacher targets: the race completes and the raw recipe is confirmed" breaks (RACE_COMPLETE and A4.5train unreached), because A4.startP6 is a training template that needs TDATA.static.teacher and, not being optional, cannot close. Three scenarios depend on the raw route completing the race. The edge onto A4.2 has reason OPTIONAL_RESULT, because A4.2 is OPTIONAL, not VALID_RECORD as the consolidated item assumed.
- **Options.** (a) Register A4.startgen and A4.startP6 as optional elements under the scientific infeasibility rule (OPTIONAL and the optional list of shared-rules item 9), join them to RACE_COMPLETE with OPTIONAL_RESULT done edges, and extend RACEe; not yet measured. (b) Join them as required elements with VALID_RECORD edges: measured, it breaks the raw-route scenarios. (c) Amend conversion A4.4 so that only P1 is a required start: a scientific change.
- **Recommendation.** (a), because conversion A4.4 already gives the rule (a start leaves the design only by a scientific infeasibility record), and it keeps the raw route complete when teacher targets are terminally absent; decided together with FR-316.
- **Question.** Are P2, P4, P5, the sign patterns and P6 required design elements that may close only by a scientific infeasibility record, and should RACE_COMPLETE join them as optional elements?

### FR-023. A4.2 screens on D but declares no D read (minor)

- **Defect.** Conversion A4.2's pass rule screens fixed checkpoints on D's development split against the floor files, but A4.2 has no readD operation and no edge to ADMIT_D, so the checker cannot see or require the D admission it reads.
- **Evidence.** Adding readD, the ADMIT_D edge and the catalogue rows on a copy gives two refusals: "oracle: A4.2 does readD under ['RA_race'], allowed ['RA_diag', 'RA_map', 'RA_pilot', 'RA_ref']", and the release check, because ADMIT_D's catalogued recipients do not include A4.2. No race-campaign task reads D today, although conversion A4.4 (arm Q) and A4.6 (G_sign) also say that D's development split screens fixed packed checkpoints.
- **Options.** (a) Allow readD under the race campaign in OP_CAMPAIGN, for screening fixed checkpoints only, with shared-rules D2 and section 2C stating it first; A4.2 gains readD, the ADMIT_D edge and a place among ADMIT_D's recipients. (b) Give A4.2's screen its own task under the diagnosis campaign (RA_diag). (c) State that A4.2 reads no D and drop the screen from its pass rule (a scientific change).
- **Recommendation.** (a), because the same screening on D is written into other race steps, and one campaign rule covers them all.
- **Question.** May race-campaign tasks read D's development split to screen fixed checkpoints, or does A4.2's screen run under another campaign?

## Part 3. Scheduling semantics

### FR-322. Independence and no-wait checked existentially (blocking)

- **Which text is right.** The graph and conversion A1.5, A3.1, A4.4 and A4.6 are right that a teacher-dependent objective needs A1.5; conversion A4.5's "nor A1.5" was wrong and is corrected this round (FR-027). The checker side remains.
- **Defect.** Shared-rules item 9 says required capabilities use the intersection over objectives, but "a scheduling independence promise is checked on each declared route it applies to". `walk` takes the intersection over component ports and skips every done edge onto an optional step, for the requirement, independence and no-wait rows alike. With a union walk exactly these rows fail: independence (A4.4arm0, A4.4pilot), (A4.4arm0, A1.5), (A4.5train, A1.5) and no-wait (A4.5train, A1.5). A lawful schedule on which A4.5train waits for a blocked A1.5 was reproduced. With A1.5 merely pending, A4.5train never runs under any selection or objective, raw included: A4.4 waits for RACE_COMPLETE, which waits by a done edge for A4.4pilot, which reads TDATA.static.teacher, which waits for A1.5, and the pilot cannot close UNAVAILABLE while its input only waits (the plan's own rule). The same skip makes the absence rows (B6, LABEL_TOOL), (B8.first, LABEL_TOOL) and (B8.site, LABEL_TOOL) false while LABEL_TOOL is pending. The no-wait row (A5.lfm3.score, A5.lfm2.score) is false while LFM2's scorer is pending, which the plan accepts (scenario P0-01), so there only the comment's "on any lawful schedule" is wrong. No scenario covers a pending, as opposed to failed, LABEL_TOOL or A1.5.
- **Root cause.** One walk serves "required on every route" and "never waits on any route"; the rows carry no route scope and no source.
- **Options.** (1) Give each independence and no-wait row an explicit route scope and a source; check it by the union over its routes; replace the unconditional optional skip by a dynamic check (run the simulator with the second node only delayed across the route's selections, and require the first to be reached); rescope the four rows, and the LABEL_TOOL absence rows, whose text must then say "never waits once the label route is closed", or the graph must change. (2) Keep the intersection, rename the rows existential and amend shared-rules item 9: cheaper, and it weakens a stated rule.
- **Recommendation.** Option 1, and a ruling on RACE_COMPLETE (below), because the stated rule is the stronger one and the failure it hides is real.
- **Questions.** (a) Option 1 or 2? (b) Should RACE_COMPLETE wait for an optional pilot whose inputs are only pending? That wait is what makes the raw route wait for A1.5, and it is a plan question as much as a checker one.

### FR-332. Reissuing the LFM primary transfer (minor, open question)

- **Observation.** `simulate(prior=simulate())` recomputes REQ.lfm2, A5.lfm2.conv, DISP.lfm2 and T5a in version 2, while shared-rules item 9 says each primary transfer request is immutable and its disposition is set once. No text settles whether a later Qwen version may reissue the family requests; D14 suggests that a later recipe gets its own transfer version, reported separately.
- **Recommendation.** A later version issues its own transfer version and never reissues the first; the simulator then follows the ruling.
- **Question.** Does a later Qwen version reissue the family transfer requests, or issue its own?

## Part 4. Rulings and scientific choices the text lacks

### FR-323. Three screening gate cases never dispositioned (minor)

- **Defect.** The second reviewer's consensus-5 review (line 164) asked for gate cases for an unpinned or incomplete reference index, a stale index after a dataset revision and a failed control sensitivity. Consensus 6's screening row neither adopted nor declined them; no test exists; the rules exist only as prose in shared-rules section 3. In the simulator, EXCLUSION_LOCK FAIL leaves 525 nodes unreached that the default schedule reaches, among them all 19 admission nodes (every node whose name contains ADMIT) and 154 of the 174 typed inputs (`consensus-18-replay/exclusion_lock_reach.py`, on the repair commit), but no named scenario asserts it, and the lock's version and the control-sensitivity outcome are not modelled as nodes.
- **Options.** (1) Add the three to shared-rules section 3's screening test list as gate acceptance tests, add a scenario "EXCLUSION_LOCK not issued: no admission or training port is reached", and record the decision. (2) Record them as deferred to S1 with the reason.
- **Recommendation.** (1), because the second reviewer asked for the cases and a named scenario makes the lock's effect a test rather than prose.
- **Question.** Adopt the three gate cases and the scenario?

### FR-326. B4p's PCA fit (minor)

- **Defect.** Map-track B4 has B4p fit a PCA basis of matched rank (and sweep widths), but B4p declares fwd, readD and teacherQ with no dictionary operation and no floor, while comparable basis work (B4.basis, B5overlay) declares dict with floor B3.
- **Options.** Move the fit to B4.basis, or declare a dictionary operation and floor B3 on B4p.
- **Recommendation.** Declare the dictionary operation and floor B3 on B4p, because a matched-rank PCA basis is fitted on D like the other basis work, and B4's text places the fit and its sweep in B4p.
- **Question.** Does a matched-rank PCA fit count as a dictionary fit, and where does it run?

### FR-327. AUDIT_ONLY_AUTH (minor)

- **Defect.** Every AUDITSCORE.{family} (sealed audits of unscored eligible files, a route to X5 and MAP-CHILD) rests on a third approval, AUDIT_ONLY_AUTH, that shared-rules section 9 does not name; the approvals it records besides the decisions are AUDIT_AUTH and AUDIT_AUTH_LFM only.
- **Recommendation.** Record it in shared-rules section 9 beside AUDIT_AUTH and AUDIT_AUTH_LFM, as an owner approval with its scope, because every approval the graph requires must be named where approvals are recorded.
- **Question.** Who grants AUDIT_ONLY_AUTH, and what is its status beside the two recorded approvals?

### FR-328. A4.3 closing UNAVAILABLE (minor)

- **Defect.** A4.3 is optional (A4.2's edge onto it is OPTIONAL_RESULT, admitting UNAVAILABLE), but A4.2's propagation strength and sign-search convergence come only from A4.3's items 7 and 8. Either P1 waits indefinitely or it runs with unstated settings.
- **Recommendation.** Defaults frozen in A4.2's specification before A4.3 runs, used only when A4.3 closes UNAVAILABLE, because an optional step must not block what follows it, and settings chosen after the fact would be unstated.
- **Question.** What are P1's default settings when A4.3 is unavailable, or does P1 wait for A4.3?

### FR-329. T5's award label (minor)

- **Defect.** T5a and T5b "pass the transfer test (section 2C)", and section 2C computes three labels (not worse, equivalent, better). Item 5 of 2C sizes runs for the equivalence label; H4 speaks of "within the margin"; rulings-2-comparison section 9 says "not worse" keeps the hypothesis standing and "equivalent" is what "the same share" needs. An adjudicator could award on either.
- **Recommendation.** Not worse, with item 4's floor, the other two labels reported beside it. H4 is falsified only on the low side, and a transfer that does better than equivalence would otherwise fail its trophy; section 2C item 5 already sizes the runs for the stricter equivalence label, so not worse is well powered.
- **Question.** Which label, with item 4's floor, awards T5a and T5b?

### FR-333. T8's seed-count alpha (minor; found by the review of the repairs)

- **Defect.** PLAN section 6B gives T8's paired standard error at the predicate's one-sided 95% bound (alpha 0.05) and 90% power (0.199), and in the next rule gives T8's seed counts "by the exact one-sided noncentral-t calculation at alpha 0.025 and 90% power" (`../../scripts/tools/paired_evidence.py`, seed_power, which uses `t.ppf(.975)`). The text does not say which alpha governs T8's seed count. The counts are also stated for "0.58 points", while "33 at 1.0" holds only for the exact allowance 0.5824.
- **Evidence** (recomputed with the repository's seed_power, 90% power):

| Allowance | Alpha | Seed SD 0.2 | 0.5 | 1.0 |
|---|---|---:|---:|---:|
| 0.5824 | 0.025 | 4 | 10 | 33 |
| 0.58 | 0.025 | 4 | 10 | 34 |
| 0.5824 | 0.05 | 3 | 8 | 27 |

  At a seed spread of 0.2 points both alphas give fewer than five seeds, while D4 item 5 rules at least five runs for a confirmed result, and `../plans/conversion-track.md` section 2C, item 5 sizes transfer runs "never fewer than five".
- **Options.** (a) Keep alpha 0.025 and say it is a stricter planning choice than the predicate's alpha, consistent with D3's 10.5 d/δ² (which uses 1.96) and T4's two-sided test; counts 4, 10 and 33. (b) Use the predicate's alpha 0.05, consistent with the 0.199 standard error in the same section; counts 3, 8 and 27. In either case, state that D4 item 5's floor of five runs applies, and write the allowance as 0.5824 or the count as 34.
- **Recommendation.** (b) with the floor of five, because the power of a test is computed at that test's own alpha and the section's standard error already uses it; the floor keeps the smallest count at five.
- **Question.** Which alpha governs T8's seed count, and does the text state D4's floor of five runs beside the counts?

### FR-334. H13's mixed ternary layers under D4 (minor; found by the review of the repairs)

- **Defect.** Hypothesis H13 assigns the bit budget per layer, below 1 bit where redundancy is high and ternary where it is low, at the same average, and is falsified against the uniform 1-bit model at equal bytes. A model with some ternary layers is neither a 1-bit model nor a ternary file. D4 does not say whether such a mixed model may be scored, and no track step registers H13.
- **Root cause.** D4 rules on ternary files, rungs and scoring; H13 is a hypothesis of PLAN that no step of the tracks registers, so neither D4 nor a step says how a mixed file is read.
- **Options.** (1) Keep H13 as an unregistered hypothesis, scored only if a later plan amendment registers it with D4's rule applied to it: nothing changes now, and the question returns with the amendment. (2) Restate H13 with binary and sub-binary layers only: the question closes, and the hypothesis loses its ternary layers. (3) Register H13 now as a track step, with a ruling on how a mixed file is scored under D4: the question closes, at the cost of a new step and a ruling D4 does not make.
- **Recommendation.** (1), because the plan text gives no step for it and D4 is silent on mixed files.
- **Question.** Under D4, may a mixed model with ternary layers be scored against the 1-bit model, and if so, as what?

## Part 5. Process

### FR-330. Corrections reach only the row a review named (minor)

- **Pattern.** A review names one operative row; the fix edits that row; the closure ledger marks it FIXED listing only that row; other operative rows that cite the same research place, and the record itself, keep the error. Nineteen recurrences were confirmed at ed8ba1e, from the flip direction and the 15% bound to the batch-15 benchmark-item specification, the research-queue gates and the replication wording. This round repaired each and reopened the ledger entries concerned (`consensus-18.md`, section 4H).
- **Options.** (1) A generated index of every operative citation of a research record; an amendment registry recording, for each accepted correction, the research place, the corrected statement and the erratum's location; and a document audit in the suite that fails when an operative citation of an amended place is not marked as reviewed, when an amended place has no erratum where the reader meets it, or when a FIXED ledger entry lists fewer places than the index holds. (2) Manual sweeps each round, which is how these recurrences survived.
- **Recommendation.** (1).
- **Question.** Adopt the index, the registry and the audit?

### FR-331. The test harness's structure (minor)

- **Defect.** This round's plain fixes make each refusal test assert a message fragment naming its rule and node, prune CONTRACT_ONLY by hand and give tests unique IDs. Stronger forms change the suite's structure: a refusal exception class with stable reason codes, asserted by every fixture and replay; the judging layer computed from what `derive()` did (judge as submitted exactly when regeneration equals the baseline or raises); and document tests that compare each decision's Blocks line and each step's Depends-on line with the graph (shared-rules section 7 makes a Depends-on line that differs from the graph a defect, but nothing compares them).
- **Recommendation.** Adopt all three with the register: reason codes make every refusal test exact, and the document tests need the graph IDs the register's text anchoring adds to the Depends-on bullets.
- **Question.** Adopt any of these now, or with the register of Part 1?

## The ternary reading: settled

The second reviewer may want to confirm this; it is not an open item. Under D4 a ternary file is scored only as a labelled comparator where row C55 needs it, never as a step on the binary ladder. PLAN's goal line, H3, H22, section 6B rule 10, C17 and its note on PrismML's ternary checkpoint now say so in those words, and no passage reads as allowing a ternary rung or a scored ternary step. D4 rules on rungs and scoring only; it does not forbid training. Two sentences (the note on PrismML's ternary checkpoint, and rule 10) state that a ternary stage built by our own recipe is admissible only as an unscored step inside a binary candidate. It scores no ternary file and adds no rung, so the first reviewer reads it as within D4. Whether A1.3tern itself stays is part of FR-321. H13's mixed ternary layers are a separate open item, FR-334 in Part 4.

## Erratum (consensus 20): status of these items

Line 3's "Every item is an OPEN entry of the closure ledger" describes ed8ba1e, when this file was written. It is not the items' current status. The second reviewer ruled on all 31 items in decisions A to E of `integration-review-5a4a999-second-reviewer.md`, section 6, and Repair 19 built those rulings as FR-019, FR-023 and FR-306 to FR-334 of `../plans/closure-ledger.md`. The status of every item is the closure ledger's, not this file's.
