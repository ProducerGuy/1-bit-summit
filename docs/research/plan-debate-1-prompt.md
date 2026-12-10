# Plan debate, round 1: brief to the second reviewer

## 1. What this is

The project is moving from research to execution. Each of two tracks will be handed to its own agent:

- **Track A, conversion.** Make Qwen3-1.7B work at strict 1 bit, then carry the frozen formula to LFM2-1.2B and LFM3-1.7B.
- **Track B, the map.** Know Qwen3-1.7B completely under the owner's ruling of 8 December 2026, then map every 1-bit model and the LFM family the same way.

The first reviewer has written the plans:

- `docs/plans/shared-rules.md`: rules both agents obey, data separation, hand-offs X0 to X5, and the owner's open decisions D1 to D5.
- `docs/plans/conversion-track.md`: Track A.
- `docs/plans/map-track.md`: Track B.

This is a formal debate on those plans.

- **Round 1, now.** You assess the plans independently.
- **Round 2.** The first reviewer answers each of your objections: accepted with the change made, or rejected with evidence.
- **Round 3.** You answer what was rejected.
- **The owner** rules on anything still open.

The owner's standard for these plans: **an agent holding only the repository must be able to execute every step without asking a question.** Any question an executing agent would have to ask is a defect in the plan.

## 2. What to read, and how

1. **Read the repository at the commit that added this brief.** Clone the `1-bit-summit` repository on GitHub and check out that commit.
2. **Put the commit's hash on the first line of your return.** In batches 14 and 15 you read a copy of `PLAN.md` served from a cache, dated 24 November. Everything after it, including the full-map ruling, you saw only through the brief. A return that does not name the commit it read will be treated as unread.
3. **Read these in full:**
   - the three plan files;
   - `PLAN.md` (sections 1, 1A, 1B, 2, 5, 6, 7, 9 and 10 at least);
   - `docs/ruler-spec.md`;
   - `docs/trials.md`;
   - `docs/ranked-work.md`;
   - `docs/research-queue.md`;
   - `docs/ideas.md`;
   - section 9 of `docs/research/rulings-1-comparison.md` and of `docs/research/rulings-2-comparison.md`;
   - `docs/research/batch-15-comparison.md`.
4. **Open any other repository file a plan cites** where you need it to judge a step. The plans cite their evidence so that this is possible.
5. **Label every source, and fix what you miss.** Mark each source "read in full" or "read in part", saying which parts. A part you did not read is a gap you name, not one you fill.

## 3. What to return

One markdown document. Scripts are welcome where a claim can be checked by arithmetic or on public files. It must contain the following.

### 3A. Every step judged

For every step in both plans (A1.1 to A6, B1 to B13, and the shared rules), give:

1. **A verdict:** sound as written; sound with a named change; defective; or missing a prerequisite.
2. **For anything not sound:**
   - the defect, in one or two sentences;
   - the evidence (a repository file and section, or a primary source with link);
   - the change you propose, written so it can be pasted into the plan.

### 3B. Questions an executing agent would have to ask

For each step, list every question an agent given only the repository would have to ask before or during it, and the answer the plan should contain. A step with no such question says "none".

### 3C. Order and dependencies

- Is the order of steps right?
- Is any dependency missing, wrong or circular?
- Can any step run earlier or in parallel without risk?
- Does any hand-off (X0 to X5) arrive too late for the step that needs it?

### 3D. Trophies and finish lines

1. **Every trophy's test.** Is it stated so that a script can decide it?
2. **Consistency.** Are the trophies consistent with `PLAN.md`, section 5, the rulings and the owner's ruling on the map?
3. **The map's finish line.** The owner has ruled it is the full six levels with the four checks. Your bounded certificate is recorded as a waypoint only. Judge whether `map-track.md`, section 3 makes each of the four checks measurable. Say where it does not and how it should.

### 3E. Risks the plans miss

- **Failure modes:** anything that would make a step's result wrong while its acceptance check still passes.
- **What the data separation misses:** any data path between the two tracks, or between training and scoring, that `shared-rules.md`, section 3 does not close.

### 3F. Probabilities

Give your odds for every trophy in both plans, before and after reading the plans. Record the "before" figures in your document before you read the plans.

## 4. Freedoms

1. **Argue against anything.** That includes the two-track split, the two boards, the order, the trophies, and the definitions in `map-track.md`, section 3. If a plan contradicts a ruling or an owner decision, say so. If a ruling itself looks wrong in the light of the plans, say so separately.
2. **Go beyond the plans' citations** wherever a source would change a step.
3. **Propose steps the plans lack.**
4. **Tell us if this brief is leading.** If the brief steers you toward an answer, or leaves out something you need, say so at the top of your return.

## 5. Limits

1. **Nothing is run against a model.** You do not train or evaluate a language model.
2. **No forms or credentials.** You do not fill forms or use credentials.
3. **Unreachable sources.** If a source cannot be reached, name every route you tried and stop there; it is not blocked until every route is named.
4. **Nothing invented.** Write "not found" where that is the truth.

## 6. Accountability

- **The first reviewer wrote these plans,** so they carry the first reviewer's blind spots. Your job is to find them.
- **Agreement is not the goal.** A return that agrees with every step will be read as unread.
- **Credit what is sound and say why,** so the first reviewer knows what not to change.
