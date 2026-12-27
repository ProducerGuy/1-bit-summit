# 1 Bit Summit

Research toward one goal: take a pretrained language model and convert it to 1-bit weights (a sign per weight plus one scale per small group, about 1.125 bits per weight) while keeping as much of its ability as possible, with a recipe anyone can repeat.

This is research, not a product. No trophy has been claimed yet.

## What is here

- `PLAN.md`: the research plan. It opens with a status board (open problems, challenges and unknowns), then what is established with sources, the hypotheses, the statistical protocol, the checklist and the source list.
- `docs/plans/`: the execution plans (`shared-rules.md`, `conversion-track.md`, `map-track.md`, `inventory.md`, `closure-ledger.md`); the planning checker `workflow.py` with its reviewed catalogue `catalogue.py`, its register-grounding core `register_grounding.py` and the reviewed registers it reads (`reviewed-dependencies.tsv`, `reviewed-scopes.tsv`, `reviewed-operands.tsv`, `reviewed-source-claims.tsv`); the research citation and erratum registers with their audit (`research-citation-register.json`, `research-amendments.json`, `research_citations.py`); and the checker's generated files (`contract.py`, `contract.sha256`, `crosswalk.md`, `workflow.json`, `workflow_check.txt`). These govern; see `PLAN.md`'s authority preface.
- `scripts/toy/`: small synthetic and small-network experiments. Each script states its setup and what it measures at the top.
- `scripts/real/`: experiments on real pretrained models that are fetched from public packages, not stored here: RoBERTa-base (from spaCy's `en_core_web_trf` release) and SmolLM2-135M (from the `llm-smollm2` package).
- `docs/damage-table.md`: where the released 1-bit and ternary models lose their benchmark points, from PrismML's published tables.
- `docs/repair-candidates.md`: reading record and ranked candidates for the next five points of retention.
- `docs/ruler-spec.md`: the one measurement every model is scored on, and when a step counts.
- `docs/ranked-work.md`: runs and research, each ranked by its probability of moving the ladder.
- `docs/research-queue.md`: every open piece of research, what it helps, its batch, and an account of every open checklist row. It says when research is finished.
- `docs/ideas.md`: every unproven idea, with its evidence, odds and cheapest proof.
- `docs/trials.md`: every script or run the project intends, with its justification. Nothing in it has run.
- `docs/specs/`: the written specification of each trial that has one. S1 to S4 are scripts and forward passes on public files; none trains a model.
- `docs/research/`: dated records. The two reviewers' findings for each research batch, the prompt they worked from, and the comparison of the two; the rulings rounds; the reviews of the plans and of each planning commit with their support folders; the consensus records with their replay folders; the second reviewer's repair record for Repair 19 (`second-reviewer-repair-19.md`, `repair-19-support/`, `consensus-19-replay/`); and `history-map.md`, which maps earlier commit hashes to current ones.
- `docs/reviewer-prompt.md`, `docs/directive-ledger.md`: the task given to the second reviewer and its verification status.
- `scripts/real/smol_c85.py`, `smol_c85b.py`, `smol_c84.py`: the tied embedding conversion order of `PLAN.md` section 2L.
- `scripts/real/smol_train_tied.py`: training of the matrix-binary proxy with the tied matrix in both roles; normalization gains remain outside strict format.
- `scripts/real/smol_signs.py`, `smol_signs2.py`, `smol_zero.py`, `smol_freesigns.py`: the sign-change study of section 2M.
- `scripts/real/smol_train.py`: straight-through training of a binary body in plain numpy with hand-derived gradients, checked against finite differences. It exists because the planning workspace cannot install a training library.
- `scripts/tools/`: the paired-evidence calculator used by the statistical protocol (`paired_evidence.py`) and the closed Safetensors header parser that map-track step B1 tests on synthetic fixtures (`strict_safetensors_header.py`, a file-format check, not the production gate).
- `results/smollm2/`: the printed output and training curves of most SmolLM2 runs reported in `PLAN.md` sections 2K to 2M. Not committed: the output of `smol_exp.py` (the ladder of section 2K), `smol_zero.py`, the gradient checks of `smol_train.py` and `smol_train_tied.py` and the per-pass sign-change lines of `smol_c84.py`. `c84_fitq.txt` collates several runs. No model weights.

## Results so far

- Plain rounding to 1 bit destroys a real pretrained model. Searching signs row by row against the original model's activations barely helps.
- Running the same search front to back, so each matrix is fitted on the converted model's own inputs, gives a working model with no training: 48% of the original's next-token accuracy on SmolLM2-135M with a binary body.
- Short training from that start reaches 65% at 230 thousand tokens and is still rising. Training from plain rounding reaches 33% at 77 thousand.
- On the proxy, the converted models that worked showed compensating errors between their parts: putting any one kind of original matrix back made each of three working students worse (7 of 7 kinds), and after training, putting any one original block back made it worse in 30 of 30 cases. Without training, one original block put back made the compensated model worse in only 14 of 30 cases (`PLAN.md`, section 2M).
- On the tested SmolLM2-135M decoder, the tied embedding rounded on its own caused a loss of similar size to rounding the transformer body. In the measured comparison, fitting the tied matrix for its output role on the original final states, converting the body from that binary lookup and refitting the final normalization gain recovered much of the loss. The matrix-binary proxy with the tied embedding included (normalization gains not strict binary) reaches 42% of the original's held-out next-token accuracy against 48% with the embedding left in full precision. Rounding gave 13%. At 230 thousand training tokens with the tied matrix trained in both roles, it reaches 61% against 65%. These are not strict-format trophies or ten-benchmark results.
- The signs that short training changes are few (0.06%) and all sit on weights at or near zero, and they matter. Picking signs to flip in one pass from the loss gradient made every one of 20 distinct choices worse than no change.
- In the tested small-decoder checkpoint families, top-token agreement with the original ranks next-token accuracy on held-out text closely; KL divergence does not always. These are related proxy quantities, not validation of close recipe rankings on the ten-benchmark ruler.

Details, tables and limits are in `PLAN.md` sections 2J to 2M. One seed per run so far.

## Reproducing

Most scripts take their input paths as arguments and print their own results; `scripts/real/real_acts.py` takes the folder of text it reads as an argument. Python 3 with numpy and scipy is enough for most toy scripts: `exp_multilayer.py`, `exp_varpro.py` and `exp_vertex_ml.py` also need scikit-learn, and `check_radix_package.py` needs the outside reviewer's package, which is not in this repository. The real-model scripts also need `msgpack` and `gguf`. No model weights are stored in this repository.
