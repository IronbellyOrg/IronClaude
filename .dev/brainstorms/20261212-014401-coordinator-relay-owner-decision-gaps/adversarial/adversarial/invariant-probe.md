# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

The fault-finder was an independent agent (not an advocate) that probed the Round 2 consensus in all 6 categories. The Evidence column is shortened from its report; each finding also carries the wording the fault-finder proposed, kept in the section below the table.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | The resume Task can append first and then check conditions (2) to (4), and "on any failure it runs no command" keeps things safe. | UNADDRESSED | HIGH | `ledger.md:158` (row R: an eligible Ruling with no `complete` after it is used with no review); `qa.md:256` (never rewrite history); `WORKER-CONTRACT.md:343` |
| INV-002 | state_variables | Condition (6) (HEAD and graded tree), checked by the coordinator before dispatch, still holds when the Task appends. | UNADDRESSED | HIGH | `WORKER-CONTRACT.md:360`; `ledger.md:158`; `retry.md:506` (a Ruling "accepts the tree as it stands") |
| INV-003 | guard_conditions | Adding a "Ruling relayed" state to the sub-bullet is enough to lift the freeze. | UNADDRESSED in the consensus summary (addressed in the Round 2 text of the third advocate, dropped from the summary) | HIGH | `WORKER-CONTRACT.md:349` ("and the ledger shows the matching state"), `:344-345` |
| INV-004 | guard_conditions | A Task that settles with `relay record refused:` has a defined meaning for the coordinator. | UNADDRESSED | MEDIUM | `WORKER-CONTRACT.md:68`, `:336-337` (only `guard refused:` is mapped; up to 2 brief fixes) |
| INV-005 | count_divergence | A brief that carries a relay can be re-run as it stands. | UNADDRESSED | MEDIUM | `WORKER-CONTRACT.md:348` (`E-RESUME-NEEDED` re-run), `ledger.md:82` (a `complete` line uses up the acceptance) |
| INV-006 | sufficiency_challenge | The resume Task's agent may write a Ruling line before it runs `/sc:implement`. | UNADDRESSED | MEDIUM | `ledger.md:62`, `:68`, `:149`; `qa.md:256` ("the executor MUST automatically append") |
| INV-007 | interaction_effects | The resume Task can fill `<why>` and `<cost-if-wrong>` from what it was given. | UNADDRESSED | HIGH | `qa.md:254`, `:256` (explain reason and cost before asking; use "the reason and cost already explained") |
| INV-008 | interaction_effects | The relayed Ruling path leaves the typed `--commit-tasks` flag and its authorization alone. | UNADDRESSED | MEDIUM | `qa.md:254` ("the Ruling itself still authorizes no commit"), `retry.md:506` |
| INV-009 | interaction_effects | The rule "a relay counts only in the Task brief" can sit at the end of the Scope bullet at `:61`. | UNADDRESSED | HIGH | `WORKER-CONTRACT.md:61`, `:67` (WC-17 accepts the relay in the reply to the worker's own ask); `test_confirmation_channels.py:118-121` |
| INV-010 | interaction_effects | "The coordinator never edits the ledger" does not clash with the Publish-order duty. | UNADDRESSED | MEDIUM | `WORKER-CONTRACT.md:469` |
| INV-011 | interaction_effects | Relay provenance can be applied to grant rows "in their existing formats". | UNADDRESSED | LOW | `WORKER-CONTRACT.md:471` |
| INV-012 | state_variables | Checking the route (a Task brief of the bound Run) is enough to reject a former or second coordinator. | UNADDRESSED | MEDIUM | `WORKER-CONTRACT.md:377` |
| INV-013 | guard_conditions | "First reads the ledger" happens after the brief guard has passed. | ADDRESSED | LOW | `WORKER-CONTRACT.md:16`, `:269`; the third advocate's Round 2 wording |
| INV-014 | collection_boundaries | Every case has exactly one halted task, and the relay names it. | UNADDRESSED (condition (2) catches it, but only after the append, see INV-001) | MEDIUM | `WORKER-CONTRACT.md:353`, `:356`; `qa.md:226` |
| INV-015 | sufficiency_challenge | Every halted `/sc:implement` run has a resume Task brief that can carry the relay. | UNADDRESSED | HIGH | `WORKER-CONTRACT.md:23`, `:288`, `:468` |
| INV-016 | guard_conditions | The new ownership or limit text passes the `RELAY` test. | UNADDRESSED (the first advocate checked its own sentence only) | LOW | `test_confirmation_channels.py:56`, `:240-248` |
| INV-017 | interaction_effects | Reuse of an earlier Ruling settles a relay that arrives alongside a dashboard answer or a person's own Ruling. | UNADDRESSED (conflicting evidence was in the third advocate's text, dropped from the summary) | LOW | `ledger.md:82`; `WORKER-CONTRACT.md:63` |

## Wording proposed by the fault-finder, per finding

- INV-001: "The Task builds every line it would write and checks conditions (2) to (6) against the ledger plus those candidate lines; it appends only when all pass, and appends nothing on any failure."
- INV-002: add "the Task re-checks conditions (5) and (6) itself immediately before appending" to the "Ruling relayed" sentence.
- INV-003: adopt the third advocate's replacement for the `:349` introduction: "Except for "Ruling relayed" below, the ledger must show the matching state."
- INV-004: "A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed."
- INV-005: "When every halted task named in the relay is already `complete`, the recording step is skipped and the Command line runs; an `E-RESUME-NEEDED` re-run uses a brief without the relay."
- INV-006: add to `ledger.md:68` and `qa.md:256`: "or, for a relay, the recording step of the designated resume Task (`WORKER-CONTRACT.md`, After an `/sc:implement` stop), before the executor starts."
- INV-007: "The resume brief quotes, word for word, the explanation the person confirmed (task id, finding, acceptance, reason, cost-if-wrong including the commit-boundary sentence when it applies), and the Task copies those fields."
- INV-008: "The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it."
- INV-009: "For a Ruling, a relay counts only in a Task brief of the bound Run; a WC-17 plan approval keeps its reply route."
- INV-010: limit the rule to "never edits the frozen plan's implement ledger", and state that the `:469` record is unchanged.
- INV-011: "Relay provenance applies only when an agent other than the coordinator records the row."
- INV-012: "A coordinator creates a relay Task only when `run-current` shows it bound and the person's words reached its own chat; the worker's route check cannot tell two coordinators on one Run apart."
- INV-013: keep "After the brief guard passes" in the final text.
- INV-014: "A relay must name every halted task named in the contract; a stop with no halted task is lifted only as `:353` says."
- INV-015: either scope the claim to "a worker resumed by a Task with a `Command: /sc:implement` line", or add a relay route for the issue-pipeline continuation at `:468`. The gate trace the fault-finder gave: G1 clause (c) wording passes; G2 coordinator checks (1), (5), (6), (7) pass but are stale by the time the Task writes (INV-002); G3 the freeze lifts only if the parent sentence is amended (INV-003); G4 the two-copy check gives no flag, passes; G5 the brief guard passes; G6 who may write the line is not shown to pass (INV-006); G7 the self-check is unsafe in its current order (INV-001); G8 resume row R passes if the Ruling is eligible under `retry.md:504` clause (a); G9 the `E-NO-RULING` row passes; G10 settling the Task has an undefined failure body (INV-004); G11 governed or person-in-the-loop sessions fail.
- INV-016: each new line either avoids the phrase "coordinator's relay" or includes "never".
- INV-017: keep "conflicting evidence means no append and no Command line".

## Summary

- **Total findings**: 17
- **ADDRESSED**: 1 (INV-013)
- **UNADDRESSED**: 16
  - HIGH: 6 (INV-001, INV-002, INV-003, INV-007, INV-009, INV-015)
  - MEDIUM: 7 (INV-004, INV-005, INV-006, INV-008, INV-010, INV-012, INV-014)
  - LOW: 3 (INV-011, INV-016, INV-017)

Gate result: 6 HIGH-severity UNADDRESSED findings, so convergence is BLOCKED_BY_INVARIANTS under the protocol, whatever the diff-point agreement score. INV-003, INV-001, INV-002 and INV-007 have concrete wording that the refactor plan can adopt; INV-009 and INV-015 need a decision the debate did not make (see the refactor plan).

Not checked by the fault-finder: how Orca starts a resumed worker session (whether anything touches HEAD at launch), and `refs/commit-step.md` for the commit-flag rules.
