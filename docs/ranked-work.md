# Ranked work: runs and research

Two lists. Runs were ranked by the judged probability that each earns a step of five points of retention, against PrismML's released 1-bit 1.7B at its historical 70.2%. These probabilities and that reference are dated forecasts, not calibrated odds of winning a current rung: today's rungs follow D6 (a threshold with both guardrails against a fresh scored anchor and predecessor), and the recovery board has separate PrismML and Boole lineages, while a legal start or coordinate transformation of the original parent belongs to the formula board. New odds need the frozen claim definition. Every row is a research priority only; the scorer, the V selector and the trophy predicates alone decide outcomes, and no row removes an arm. Research is ranked by the judged probability that each changes the ranking of runs or raises a run's odds. Checklist numbers refer to `../PLAN.md`.

## 1. Runs

This ranking orders recovery experiments. Its cells are dated forecasts and historical routing, non-operational wherever they conflict with the plans. It is not a stop rule, and the ruler's failure split chooses no training text; the execution plans govern (`plans/shared-rules.md`).

| Rank | Run | Probability of a five-point step | Why |
|---|---|---|---|
| 1 | Training of signs and scales from PrismML's released 1-bit 1.7B, straight through, with a managed learning-rate decay | 78% | Highest odds and highest cost. It runs after rank 2. Training from signs with nothing behind them is published practice (OneBit) and has a measured control for sign changes. PrismML reports a hard skill raised from 63% to 90% of the 16-bit score at 27B between two releases of one format, with no method stated (`research/bonsai-2-5-whitepaper-notes.md`) |
| 2 | Scale-only training on the same-size teacher's own answers to mathematics, code and tool-calling prompts, signs frozen, on a ladder of token budgets | 55% | The cheapest candidate that can move the two largest losses. It runs first. The released model's tied embedding and output matrix has sampled rows compatible with plain rounding; its training history is not identified |
| 3 | Rank 2 with a larger teacher's logits as the target, a labelled arm, never the primary same-size teacher | 25% | Two sources find the same-size teacher equal or better at 1.7B |
| 4 | Last block fitted to the teacher's logits (C99) | 10% | Published gains are 1 to 3 points at 3 and 4 bits on 7B models |
| 5 | Rotation inside conversion and training, a separate track by ruling | Under 10% against the 70.2% line | It applies only to a conversion of our own, whose ladder starts far lower |
| 6 | Tool-call bias | Under 5% | The published measurement recovers lost calls and loses as many correct refusals |
| 7 | Our own conversion: propagation strength, sign-search convergence (C97, C98) | Under 5% | Science scoreboard for now |

Ranks 1 and 2 together: about 78%. Batch 8 added two supports: fine-tuning compressed weights against the original with a per-step budget on changes is published and beat plain straight-through training in that setting, and the released file's small weights carry signs near a coin against the parent, so they are free to be re-chosen (`research/batch-8-findings.md`). The evidence for each is in the findings of batches 1 to 4 under `research/`. A stage of on-policy distillation after rank 1 is judged at 52% to add at least a third of a step (`ideas.md`, I14; the batch 4 judgment); it is not ranked as a step of its own. Batch 9 added one support and one caution: for one neuron with sign weights almost every solution is isolated and training finds rare connected ones, which favours starting from a trained sign pattern over a rounded parent; and straight-through training from the released file needs its latent magnitudes chosen, or nothing but scales moves at first (`research/batch-9-findings.md`, sections 2C and 4B). After the batch 9 comparison: with the scale as its own trained parameter the latent margin is a setting and the caution about latent magnitudes falls away (idea I32).

A second released 1-bit conversion of Qwen3-1.7B exists: Boole-1.7B, published at 85.9% by its maker's run, where that run gives PrismML's model 76.4% (`research/batch-4-pair-search-comparison.md`). The original Boole file is a baseline only; its admitted tied strict projection is a separate lineage with its own fixed anchor (D15, A3.anchor.boole); neither moves the PrismML recovery line. A second set of scale values stays outside the strict format.

Two runs earn no step and decide what the others are worth:

| Run | Probability | What it gives |
|---|---|---|
| Ruler acceptance, baseline and failure split (C4, C104) | 85% that it runs cleanly on Apple hardware | Our own baseline row for every counted comparison. Its failure split is descriptive and chooses no training text |
| Fingerprint script on the released weights (C76, C90) | 10% that its statistics fit plain rounding better than training at the published budget (it cannot show how the model was made) | That result would raise rank 2 to 70% and give our own formula a public target that needs no training |
| Paired damage map, forward passes only (`trials.md`, S4) | Not judged | Where the released model's loss sits, at the last decision or inside: hypotheses for arms of ranks 1 and 2, tested against matched interventions |

## 2. Research

| Rank | Research | Probability it changes the ranking or raises a run's odds | Feeds |
|---|---|---|---|
| 1 | A source of tool-calling training prompts that shares nothing with BFCL v3, which has no training split | Done, batch 1. No public set is certified clean; a screen is defined (`trials.md`, S1) | Run 2. Tool calling is 21% of the loss by PrismML's table. An outside rerun of the same model scores 67.4 on BFCL where that table has 34.9, so the share has to be re-read from our own first run (`research/batch-8-findings.md`, section 2E) |
| 2 | ScaleQ-1.58 and CAT-Q read in full, with code (C62) | Done, batch 1. It led to ThinkBit, which measures scale-only training on our teacher. Runs 1 and 2 rose | Runs 1 and 2: the text recipe, the token budget, the loss |
| 3 | The outside forensics project read in full (C100), with the reproduction study (C7) | Done, batch 1. Recipe settings taken; the judged odds of end-to-end training stood at 90%, a forecast, not an identified history | Run 1, and the fingerprint |
| 4 | A repair for knowledge loss: knowledge items in the training text, then "Linger and Lose: Knowledge Collapse in Low-Bit Language Models" (C62) | Done, batch 2. No repair of its own exists; a knowledge-only route is under 10% for a step. It gave the damage map (S4) and training settings for run 1 | Knowledge is 14% of the loss |
| 5 | The discrete-weight optimizer papers (C37) | Done, batch 2. Neither is a candidate: under 5%. The reading found on-policy distillation and the need for a budget on sign changes | Run 1 |
| 6 | BitDistill, OneBit and BinaryLLM read in full, with appendices and code (C5) | Done, batch 2. None is a better start than the released model. Run 1 rose from 60% to 63%; the larger-teacher run fell to 25% | Runs 1 and 2 |
| 7 | The rest of the decisions paper (C102) | Done, batch 4. Flips are forecast inside a model, not across models. On Qwen3-1.7B both halves of a tool call go. One block-by-block test puts the cause of lost calls mid-network, and a fixed output correction fails. Run odds unchanged | The failure split, S4 |
| 8 | ParetoQ and QuEST read in full, with code (C53) | Done, batch 4. Settings for run 1: a gated gradient, scales as computed times learned. Their budgets price a rebuild from full precision. Run odds unchanged | Run 1 |
| 9 | Mirror-descent theory (C26, C27, C42, C43) | Done, batch 6. The theory keeps a pretrained model where it starts and reduces to an ordinary step from a binary one: 8% that the mirror step is the missing piece of our own conversion, 5% that it helps from the released model. The equal-magnitude idea is published for language model weights as MagR and leaves small models near chance at 1.58 bits without training | Our own conversion. Outside tests failed for ternary only, for a reason specific to three levels. No public test exists at 1 bit |
| 10 | LFM2: published low-bit work and checkpoint facts (C9, C11, C18, C63) | Done by both reviewers, batch 7. No LFM model at 1 bit or three levels was found. An equal-size target exists (LFM3-1.7B). Blocks of this shape convert at 85% to 87% in published models. The reference format leaves the depthwise kernels unquantized. The target is the owner's choice | The LFM goal, 33% overall |
| 11 | Batch 5: recipes and repairs not read to the end, the outside forensics project in full, the facts under the first benchmark run | Done, batch 5. An outside repair of a PrismML 1.7B inside its format gained 3.3 points of retention on a slice, only where it had task text. An outside study measured the 1-bit file and read it as tied matrix untrained and end-to-end trained in the first generation; that reading is not identified by the weights. Two published runs of the starting model differ by 6.2 points. Run 1 rose from 67% to 72%; run 2 stays at 55% | Runs 1 and 2; M1 |

## 3. What the two lists say together

- Research ranks 1 to 6 are done and all fed runs 1 and 2. Whether the next five points exist is what the runs test. The table above is not the whole of the open research: the full queue, with what each part helps and its batch, is `research-queue.md`.
- No run is launched from this list. A run needs its written specification and its scoped authorization; counted scores need the valid scorer and parent integrity, and training, pilots and diagnostics on admitted non-R data do not wait for them (`trials.md`, section 3). The odds are judgments and never a reason to remove an arm. Each run's justification is in `trials.md`, and ideas not yet tied to a run are in `ideas.md`.
