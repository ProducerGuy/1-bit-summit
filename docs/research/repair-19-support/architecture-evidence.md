# Checker repair evidence

Base: 5a4a999. Static and synthetic only. No model was trained, loaded or evaluated.

The exact dependency register now checks every ordinary and typed edge in both directions, with the
relation and valid-completion meaning, scope and source section. A snapshot or an interface generated
from the graph is not sufficient evidence to amend this register. The checker compares candidate
graphs against the unchanged register. Source phrases for the highest-risk amendments have separate
reviewed assertions in reviewed-source-claims.tsv. A source heading is traceability, not certification
that all rows were independently transcribed from prose; the first amendment still used the old graph
as a starting point. Semantic validation requires the independent source review as well.

Scope and subject catalogue: explicit starts, family and lineage, operation contracts, artifact class
and subtype ownership and model operands (distinguishing an initializer, reference teacher, output,
comparison file, atlas/floor, admitted tool/data, candidate data and subject). Every typed emission
has exactly its registered class and subtype. The production gate is responsible for actual artifact
identity, approvals, panel isolation and bytes; the static checker does not prove those real-world
properties.

Remaining checks moved from ambiguous assertions to structured refusals. The active rejected-fixture
suite asserts the independently specified stable reason ID and original rule/node fragment for every
fixture. The CLI stops malformed graphs before running scenarios, names the static refusal stage and
does not overwrite output. The historical replay scripts remain evidence in their original forms;
the new replay explicitly requires the named static stage. Generic static stage codes are not
individual subcodes for every possible declarative graph error.

Fresh positive and negative regressions: exact map-guided start certificate and exact producer by
start kind; exact family-calibration port based on selected start; no inherited on-policy batches for
new replica; retry history only emits successful conversion handles; unstarted requests stopped by
owner cannot restart in a later schedule; whole-value history and graph/policy identity including
container type and graph description; oversized award-version strings fail as unissued rather than
raising Python's integer-conversion ValueError. Both map-labelled and native-map paths have been
tested. The actual X4 producer is B12; the readiness port selects its real typed export, rather than
manufacturing evidence from a status. The synthetic parity-training fixture is an explicit A1.7
operand.

Tests (run from the repository root, no extra dependencies):
- python3 -I -B docs/plans/workflow.py
- python3 -I -B docs/research/repair-19-support/dependency_attacks.py .
- python3 -I -B docs/research/repair-19-support/structured_refusals.py .
- python3 -I -B docs/research/repair-19-support/fixture_reason_cases.py docs/plans/workflow.py
- python3 -I -B docs/research/repair-19-support/selected_start_cases.py .
- python3 -I -B docs/research/repair-19-support/primary_history_cases.py .
- python3 -I -B docs/research/repair-19-support/warm_cache_cases.py .
- python3 -I -B docs/research/repair-19-support/history_shape_cases.py .
- python3 -I -B docs/research/repair-19-support/whole_suite_mutants_repair19.py .

Read coverage: this repair used the operative plans and rulings, examined the checker implementation
and changed branches, exact reversible table/register comparisons, the machine-readable source
anchors and independent tests. This is not a claim that one reviewer manually reread every line of
all the historical records or generated tables. Consult the integration's separate read ledger.

Late independent sweep finding and repair: deleting any of the three required REGISTER_HEADERS rows
caused a KeyError in the register reader on the tested pre-header candidate. The header contract now
names all three mandatory files and their exact ordered columns, and is checked before the candidate
registry is consumed. A malformed registry cannot direct the graph-identity file walk. The original
three omissions plus wrong column order, extra file, wrong row type, wrong key type and wrong table
type all fail by name after the cache is warmed. `register_header_cases.py` and
`register_header_cases.log` record the healthy and invalid direct cases. The eight actual CLI
witnesses in `header-cli-results.log` return SCHEMA, exit 1, and leave workflow.json unchanged.
The exact pre-header snapshot's 98 whole-process results, baseline and source hashes remain as
separate evidence; the reversible final-delta patches describe the subsequent narrow source change.
