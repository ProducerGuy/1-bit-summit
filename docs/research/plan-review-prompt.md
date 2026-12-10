# Plan review: brief to the second reviewer

## 1. What this is

The research is turning into execution. The work will be handed to two agents, one per track:

- **Track A, conversion.** Make Qwen3-1.7B work at strict 1 bit, then carry the frozen formula to LFM2-1.2B and LFM3-1.7B.
- **Track B, the map.** Know Qwen3-1.7B completely under the owner's ruling of 8 December 2026, then map every 1-bit model and the LFM family the same way.

The first reviewer has written one plan for each track, and a shared file:

| File | Holds |
|---|---|
| `docs/plans/shared-rules.md` | The rules both agents obey, the data each may read, the hand-offs between them (X0 to X5), and the decisions only the owner can make (D1 to D5) |
| `docs/plans/conversion-track.md` | Track A |
| `docs/plans/map-track.md` | Track B |

Review the plans and counter them. Where you would plan differently, give your plan.

The owner's standard: an agent holding only the repository must be able to carry out every step without asking a question.

## 2. What to read

1. **The commit.** Read the repository at the commit named with this brief, and put that commit's hash on the first line of your return.
2. **Read in full:**
   - the three plan files;
   - `PLAN.md`;
   - `docs/ruler-spec.md`;
   - `docs/trials.md`;
   - `docs/ranked-work.md`;
   - `docs/research-queue.md`;
   - `docs/ideas.md`;
   - section 9 of `docs/research/rulings-1-comparison.md` and of `docs/research/rulings-2-comparison.md`;
   - `docs/research/batch-15-comparison.md`.

   Open any other file a plan cites where you need it.
3. **Label your reading.** Mark each source "read in full" or "read in part", and say which parts.

## 3. What to return

One markdown document, with scripts where a claim can be checked by arithmetic or on public files. It contains:

1. **Your odds first.** Give your odds for every trophy in both plans, written before you read the plans.
2. **The plans as a whole.** Is this the best way to reach the two goals? If not, what is, and why?
3. **Every step judged.** For each step, a verdict, and for any step that is wrong, missing something or could be done better:
   - the reason;
   - the evidence (a repository file and section, or a primary source with a link);
   - the change, written so it can be pasted in.
4. **Questions an agent would have to ask.** For each step, any question an agent would need answered before or during it, and the answer the plan should contain.
5. **Order and dependencies.** Anything in the wrong order, missing a dependency, or able to run earlier.
6. **Trophies.** Whether each one can be decided by a script. For the map, whether `map-track.md`, section 3 makes the owner's four checks measurable.
7. **Risks the plans miss,** including any way data could pass between training, selection and scoring.
8. **Your odds after reading,** for every trophy.

## 4. Freedoms and limits

1. **Disagree where the evidence leads.** Challenge any part, including the two-track split, the order, the trophies and the rulings. Agree where the evidence supports the plan.
2. **Tell us about the brief.** If this brief leaves out something you need, say so at the top.
3. **No runs.** Do not train or evaluate a language model.
4. **No forms or credentials.** Do not use forms or credentials.
5. **Be honest about reach.** Name every route you tried for a source you could not reach. Write "not found" where that is the truth.
