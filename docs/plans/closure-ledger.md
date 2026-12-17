# Closure ledger

Planning closes only on a round in which both reviewers find no defect on the same commit, each with a full read of it, and the owner acknowledges the result (PLAN_CLOSED, `shared-rules.md`, section 2C, item 9). Every defect is fixed, whatever its severity. Each round reports six fields: previous defects resolved, previous defects remaining, regressions introduced, newly discovered defects, total outstanding defects, and full-read compliance. A defect stays listed until a later round confirms its fix.

Before a revision goes to a reviewer, the submitting reviewer reruns every earlier adversarial test (the in-suite mutations and scenarios of `workflow.py`, and each reviewer's own scripts), adds fresh attacks of his own, and does not submit a revision that fails any of them.

## 1. Defects

Status: FIXED (fixed and tested by the submitting reviewer, awaiting the other reviewer's confirmation), CONFIRMED (both reviewers agree it is fixed) or OPEN. Tests name the checks in `workflow_check.txt`.

| ID | Found in | Defect | Status | Fixed in | Test |
|---|---|---|---|---|---|
| P0-01 | 0d7387d, second reviewer | A global quiescence closed every waiting request at once, LFM3's included | FIXED | `shared-rules.md` 2C item 9 (Requests); `conversion-track.md` A4.5, A5; `workflow.py` simulate | Scenarios P0-01 (five) |
| P0-02 | 0d7387d, second reviewer | Replication ran in development and its outputs entered open inputs | FIXED | `conversion-track.md` A6 item 1; `shared-rules.md` item 9 (Information flow), strict-file inputs; replicator role | Scenarios P0-02 (four); F24 |
| P0-03 | 0d7387d, second reviewer | V_audit admitted in development; no fresh admitted panel for A4.7 | FIXED | `conversion-track.md` A1.4, A4.4, A4.7; `shared-rules.md` V row, 2E item 7 (Access); panel readers in the oracle | N10, F30, F31 |
| P0-04 | 0d7387d, second reviewer | H author and overlap steward collapsed; the broad claim could join another lineage's score | FIXED | `shared-rules.md` rule 11; `inventory.md` H row; H_CLAIM to H_CONFIRM nodes and R_SCORE | Scenario P0-04; G04 |
| P0-05 | 0d7387d, second reviewer | A release port's fields and recipients could expand silently | FIXED | Oracle PORT_SCHEMA and PORT_RECIPIENT_ROLES, checked both ways | G05, G05b, F19, fresh attack on H_SPEC |
| P0-06 | 0d7387d, second reviewer | The noninterference claim was stronger than the test | FIXED | `shared-rules.md` item 9 (Tests) and 2E item 7 (Releases and observables) | Status regression (named as regression coverage) |
| P1-01 | 0d7387d, second reviewer | The contract omitted the pass edges that award trophies | FIXED | `contract.py` holds every dependency | G-series layer 1 |
| P1-02 | 0d7387d, second reviewer | Mutation replay regenerated too little of the contract | FIXED | `derive` regenerates every snapshot table, default-deny for new non-pass edges | All mutations, layer 2 |
| P1-03 | 0d7387d, second reviewer | A technical failure could be declared valid done evidence | FIXED | VALID statuses, REASON_IDS in the oracle | G11, F18; scenario P1-03 |
| P1-04 | 0d7387d, second reviewer | Operations and campaigns could be re-declared against the rules | FIXED | OP_ORACLE minima, OP_CAMPAIGN, closed operation universe | F37 and the R and E series |
| P1-05 | 0d7387d, second reviewer | A same-family floor stood in for the artifact's own floor | FIXED | `floor_of` in the oracle; `map-track.md` B11 two floor references | G10, fresh attack on B11.lfm2 |
| P1-06 | 0d7387d, second reviewer | Claim, lineage and version types too coarse | FIXED | Enumerated family and lineage, awarded kinds per claim | G19, G21, F23 |
| P1-07 | 0d7387d, second reviewer | T6 registry precedence and audit-only scoring of request members | FIXED | `conversion-track.md` T6 comparators, A5; 2E item 7 (Outcomes) | Scenario P1-07; F25 |
| P1-08 | 0d7387d, second reviewer | Raw-text and on-policy recipes not executable end to end | FIXED | Training-data ports TDATA.*; `conversion-track.md` A3, A4.4, A4.5, A5, A6 | Scenarios P1-08 (two); fresh attacks on the ports |
| P1-09 | 0d7387d, second reviewer | Released-file gauge bypassed child parity; B4d ran without a basis | FIXED | B11.relprism and B11.relboole; B4d rests on BASIS; `map-track.md` B4, B11 | Scenarios P1-09 (two); G17 |
| P1-10 | 0d7387d, second reviewer | Completion checks combined templates, not closed universes | FIXED | `map-track.md` closed universes and contribution inventories; MAP-FIRST rests on SITES.qwen | Truth tables; fresh attack on MAP-FIRST |
| P1-11 | 0d7387d, second reviewer | T8 award order and the first-qualified record | FIXED | `conversion-track.md` 2B; FIRST_QUAL | Scenario P1-11; fresh attack on FIRST_QUAL |
| P1-12 | 0d7387d, second reviewer | Early recovery waited on proxy pilots; no production-gate node | FIXED | GATE_READY; NO_WAIT and the absence cases in the oracle | Scenarios P1-12 (two); F26 to F29 |
| P2-01 | 0d7387d, second reviewer | Day-0 reading rule and the V row | FIXED | `shared-rules.md` 2E item 8, V row | Text |
| P2-02 | 0d7387d, second reviewer | Inventory notes implied F2 releases quality; an extra table cell | FIXED | `inventory.md` LFM2 and LFM3 rows, PrismML row | Table column check |
| P2-03 | 0d7387d, second reviewer | S4 readings treated a diagnosis as identification | FIXED | `../specs/s4-damage-map.md` | Text |
| P2-04 | 0d7387d, second reviewer | I44 claimed novelty without evidence | FIXED | `../ideas.md` I44 | Text |
| P2-05 | 0d7387d, second reviewer | One status enum conflated four asset axes | FIXED | `inventory.md` section 1 and 1A, row statuses | Text |
| INV | consensus 9, both reviewers | The asset-class schema was not closed | FIXED | `inventory.md` section 1A | Text; the crosswalk is reviewed before PLAN_CLOSED |
| S-01 | this round, first reviewer | An independence or scheduling obligation naming a missing node passed vacuously | FIXED | Oracle check in `workflow.py` | The missing-node check |
| S-02 | this round, first reviewer | A loop through an input's producers raised an exception instead of a named rejection | FIXED | `producer_loop` in `workflow.py` | Fresh attacks (three) |
| S-03 | this round, first reviewer | Unknown contract tables and row fields were ignored; a missing table raised an exception | FIXED | Contract schema check in `workflow.py` | F32 to F37 |
| S-04 | this round, first reviewer | A reader of an exhausted or audit panel passed once the contract was regenerated | FIXED | PANEL_READERS in the oracle | F30, F31 |
| S-05 | this round, first reviewer | Stale node names in the text (B10model.rel, B11.rel.*, X5.rel, D12_*_LOCK, ADMIT_VFINAL, ADMIT_TGEN.{f}) | FIXED | `map-track.md`, `shared-rules.md`, `inventory.md`, `conversion-track.md` | Node-name scan of every "graph node" citation |

## 2. Rounds

| Round | Commit reviewed | Previous resolved | Previous remaining | Regressions | New | Outstanding | Full read |
|---|---|---|---|---|---|---|---|
| Consensus 10 | 0d7387d | 24 of 24 fixed, awaiting confirmation | 0 | 0 found | 5 (S-01 to S-05), all fixed | 0 known; all 29 await the second reviewer | Second reviewer: not complete on 0d7387d (his section 7). First reviewer: every changed passage read in context, whole-file automated scans; not a full read of every unchanged line |
