# Repair 21 evidence index
All experiments in this directory are static or synthetic. Work was done against the supplied frozen archive at 4b5c2110a6027326f8081c4342367113971dab6a, not a moving branch. The repaired snapshot is separate. The code/records are review artifacts, not permission to run a model.

## Primary document
Read ../second-reviewer-repair-21.md and ../../plans/closure-ledger.md. The report lists all submitted decisions and the nine proposed rulings. None of P1-P8 went into the operative plan without permission.

## Reproduce
Here ROOT is the root of this repaired repository, and OLD is the root of the exact supplied 4b5c211 archive extracted separately. Commands require an ordinary Python 3 environment; the historical scripts use their stated dependencies and do not acquire models. No code under scripts/real is executed here.

- `python3 -I -B "$OLD/docs/plans/workflow.py"`: original 990-check baseline; compare to original workflow_check.txt.
- `python3 -I -B "$ROOT/docs/plans/workflow.py"`: repaired baseline; compare to repaired workflow_check.txt.
- `python3 -I -B "$ROOT/docs/plans/research_citations.py" "$ROOT"`: citation and erratum validation.
- `(cd "$ROOT/docs/plans" && sha256sum -c contract.sha256)`: exact catalogue-register record.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/checker/interaction_prior.py" "$OLD"` and repeat with ROOT: prior-checkpoint bug and control. Same pattern for fresh_schedule.py, fresh_policy.py, fresh_status.py and full_policy_mutants.py. The latter prepares a temporary checkout; original runtime defects are expected, not success criteria.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/checker/prior_whole_mutant.py" "$ROOT"`: full-process mutant removing the repaired branch.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/grounding/grounding_scope_regression.py" "$OLD"` and repeat with ROOT: invented rows and exact registered positives.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/science/fr330_context_fresh.py" "$OLD"` and repeat with ROOT: stale carry or duplicate amendment counterexamples.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/science/fr330_new_bindings.py" "$ROOT"`: mandatory erratum bindings.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/science/scientific_corrections.py" "$ROOT"`: odds provenance and corrected source labels.
- `python3 -I -B "$ROOT/docs/research/repair-21-support/science/archive_followup_witness.py" "$OLD" "$ROOT"`: table and residual counterexample, historical text retention.
- `python3 -I -B "$OLD/docs/research/consensus-20-replay/recompute_figures.py" "$OLD"`: original figures recomputed; repeat ROOT to confirm correction preserved the numbers.
- Historical archive replay requires the three original archives whose complete hashes and expected names are listed in archive/archive_replay.py. These archives are not duplicated in this ZIP. The separately extracted exact 02d1fb8 snapshot is needed for the prior annotation witness. See its usage and the raw log.

The original replay README describes the two previous whole-suite wrappers, the p10 code-removal mutations, the FR319 grounding and the FR330 witness. Logs are labelled by their actual target. The archived logs from earlier rounds remain untouched; they are not new executions. Some old archive witness tools need the prior exact archive or supplied history mapping; no network is needed once those inputs are present.

## Reading coverage
coverage.tsv reconciles every path and SHA-256 in the exact source archive. Fresh semantic reading, regenerated output, carried exact source coverage, and narrower review are intentionally distinct. This does not certify a literal fresh full reread of the entire archive. Lane read manifests and the source-grounding groups support that record. The current full-commit reading standard therefore remains incomplete. No missing or unchanged hash was automatically classified as a fresh read.

## Limits
The suite proves checked declarations and simulated schedules, not the behavior of a future production gate or model. The register grounding tool does not prove English implications beyond the tested source class. The science correction register carries reviewed dispositions only at the verified identity and local context; it is not a scientific verifier. Four policy-dependent groups remain OPEN; all independent repairs are FIXED awaiting independent review.

Final frozen run: exit 0, 1000/1000, exact match to workflow_check.txt (replays/frozen_final_suite.log). Both historical replay wrappers: 191/191 expected refusals. Individual p10 replays: 16 expected refusals and two expected equivalent edits, 0 bad, in replays/p10-individual/. All unique cases were completed; redundant duplicate processes launched during parallel acceleration were stopped only after collecting every distinct validated result. The final archival witness is science/final_archive_witness.py ORIGINAL REPAIRED.
