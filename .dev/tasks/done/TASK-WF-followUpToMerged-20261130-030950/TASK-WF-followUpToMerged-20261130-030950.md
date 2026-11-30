---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-followUpToMerged-20261130-030950
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Require an authorized actor to re-arm an Implement move, and fix the same-second marker floor (follow-up to PR 944, issue 891)

Source: ./source.md
Goal: A claimed, still approved issue is re-armed by a move to Implement only when the newest Project Status change of the configured project is a non-automated move to Implement by a User on the approver allow-list (otherwise the new audit reason `implement_mover_unauthorized`), and a claim marker stamped in the same second as the re-arm confirms the launch; both rules are tested and written into the design note.

## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.

## Phase 1: Fix the same-second marker floor

## Task 1: Count a claim marker stamped in the same second as the re-arm

In `src/superclaude/cli/issue_watch/cycle.py`, `Watcher._hit` takes the optional `rearmed_at` argument and keeps a marker only when `predicates.marker_time(m) > rearmed_at`. The re-arm time is stored in whole seconds (`record.rearm`, `StoreDoc.rearmed`) and GitHub stamps comments in whole seconds, so a genuine marker created in the same second as the re-arm compares equal and is rejected. Change that comparison to `>=` and say why in the docstring: an earlier run's marker cannot share the second of a re-arm, because a `claimed` entry needs an earlier cycle to have seen that marker. Only the `rearmed_at` comparison changes; the `approved_at` strict `>` of `predicates.marker_in_window` and every other caller (`_reclaim`, the first-claim check in `_examine`) stay as they are.

In `tests/issue_watch/test_cycle.py`, in the Implement block that holds `test_an_earlier_runs_claim_marker_does_not_confirm_a_rearmed_launch__pr944` and `test_a_marker_after_the_rearm_still_confirms_the_launch__pr944`, add a test that a marker whose time equals `rearmed[9]` to the second confirms a `launched` entry (decision `claimed`), keep the one-second-before case as not confirming, keep the after case as confirming, and rename any test whose name asserts the strict form.

Acceptance criteria:
- `Watcher._hit` in `src/superclaude/cli/issue_watch/cycle.py` compares `predicates.marker_time(m) >= rearmed_at`, and its docstring states the whole-second reason.
- A marker created in the same second as the re-arm confirms a `launched` entry; a marker one second before the re-arm does not; a marker after it does; the three cases are separate tests in `tests/issue_watch/test_cycle.py`, and the existing before-the-skew case still ends `already_dispatched`.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes, and the same-second test fails when the comparison is put back to `>`.

## Phase 2: Read and judge who moved the Status

## Task 2: Add the Project Status change read to the GitHub reader

In `src/superclaude/cli/issue_watch/predicates.py` add the frozen dataclass `StatusEvent` beside `LabelEvent` with the fields `created_at: datetime`, `status: str`, `previous_status: str`, `automated: bool`, `actor_id: int` (0 when the actor has no `databaseId`), `actor_type: str | None`, `actor_login: str | None` and `project_id: str | None`.

In `src/superclaude/cli/issue_watch/github.py`, beside `APPROVAL_EVENTS_QUERY`, add the constant `STATUS_EVENTS_QUERY`: the same variables as the other issue queries (`$owner: String!`, `$name: String!`, `$number: Int!`, `$after: String`), `repository(owner: $owner, name: $name)`, `issue(number: $number)`, `timelineItems(first: 100, after: $after, itemTypes: [PROJECT_V2_ITEM_STATUS_CHANGED_EVENT])`, and for `... on ProjectV2ItemStatusChangedEvent` the fields `__typename` (the event-level one, as `APPROVAL_EVENTS_QUERY` requests it; `_status_event` reads it for its type check; M-01) `createdAt previousStatus status wasAutomated actor { __typename login ... on User { databaseId } } project { id }` plus `pageInfo { hasNextPage endCursor }`. Add `argv_status_events(n, after=None, repo=REPO)` (the `_argv_graphql` form of `argv_approval_events`), the node parser `_status_event(node)` (a non-ProjectV2ItemStatusChangedEvent node, a missing key or a wrong type raises `_Malformed`; a null actor gives `actor_id` 0; a null project gives `project_id` None), and `status_events(runner, budget, n, timeout_for, *, reserved=False, repo=REPO)`, which pages through `_graphql_read` exactly as `approval_events` does and returns a `Read` of `StatusEvent` tuples, every failure being `events_unreadable`.

Add tests to `tests/issue_watch/test_github.py` next to the `approval_events` tests: the argv shape and the repo check (extend the argv-kind table near the `"approval_events": github.argv_approval_events(42, None, repo)` entry), a page of mixed events, paging with a cursor, a malformed node, a missing key, a wrong `wasAutomated` type, a repeated cursor and a failed call, each failing closed with `events_unreadable` and never an empty tuple. Add the new query to the three lists of `tests/issue_watch/test_security_invariants.py`: the `_QUERIES` tuple, the expected-argv builder that loops over cursors with `argv_approval_events`, and the parametrized `test_the_graphql_constants_take_the_repository_as_variables_and_only_read` names.

Acceptance criteria:
- `github.STATUS_EVENTS_QUERY`, `github.argv_status_events` and `github.status_events` exist; the query contains no mutation, no literal repository and exactly the two `String!` variables the security test counts.
- A reply with a User actor gives a `StatusEvent` with its `databaseId`; a Bot actor gives `actor_id` 0 and `actor_type` `Bot`; a null actor gives `actor_id` 0 and no type; a malformed, incomplete or failed read returns `events_unreadable` and never an empty tuple.
- `tests/issue_watch/test_github.py` and `tests/issue_watch/test_security_invariants.py` pass, including the three lists that now name the new query.

## Task 3: Decide whether the Status mover is authorized, and add the audit reason

Depends on: Task 2

In `src/superclaude/cli/issue_watch/predicates.py` add `implement_mover_check(events, project_id, approvers)` returning None when the move is authorized and `"implement_mover_unauthorized"` otherwise. Only events whose `project_id` equals the configured project count; the newest of them by `created_at` (a later position in the sequence wins a tie) decides, and the move is authorized only when that event has `status == "Implement"`, `automated` false, `actor_type == "User"` and an `actor_id` greater than 0 that is in `approvers`. No event for the project, an event for another project only, a newest event that is not a move to Implement, a Bot, a deleted actor, an automated move and a non-approver all give the reason.

In `src/superclaude/cli/issue_watch/audit.py` add `"implement_mover_unauthorized": ("skip", 0)` to `REASON_TABLE` beside `implement_coordinator_move`. In `tests/issue_watch/test_audit.py` add the name to the expected-name list and the `("skip", 0)` row to the expected-table dict (both near the existing `implement_coordinator_move` entries), and raise the pinned reason count from 64 to 65 (the pin test renamed `test_reasons_pin_64_names__ac14_fr020_nfr006` becomes the 65 form). Add the predicate matrix to `tests/issue_watch/test_predicates.py`: authorized approver, non-approver user, bot, automated move, deleted actor, no event, newest event not Implement, event for another project only, and an older approved move followed by a newer non-approver move (the newest decides).

Acceptance criteria:
- `predicates.implement_mover_check` returns None only for the authorized case and the closed reason for every other case of the matrix, which is one parametrized test in `tests/issue_watch/test_predicates.py`.
- `audit.REASON_TABLE` holds `implement_mover_unauthorized` as a skip with exit 0, `audit.py` still rejects unknown reason words, and the pinned count in `tests/issue_watch/test_audit.py` is exactly 65.
- `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_predicates.py -q` passes.

## Phase 3: Wire the actor rule into the watcher cycle

## Task 4: Serve Status change events from the fake GitHub world

Depends on: Task 2

In `tests/issue_watch/conftest.py`, extend `GhWorld`: add the spec key `status_events` to the key tuple that `_check_keys` validates (next to `advance_markers`), default it to None in `issue()`, describe it in the class docstring, register `script[tuple(github.argv_status_events(n, None, repo))] = self._served("status_events", n, lambda argv: self._status_events_reply(argv, n))` beside the `approval_events` registration, and add `_status_events_reply(argv, n)` building the GraphQL reply (`data.repository.issue.timelineItems.nodes` with `__typename` `ProjectV2ItemStatusChangedEvent`, `createdAt`, `previousStatus`, `status`, `wasAutomated`, `actor` with `__typename`, `login` and `databaseId`, `project.id`, and a `pageInfo` of `hasNextPage` false). With the spec value None the world serves one authorized event: status `Implement`, previous status `In review`, `wasAutomated` false, actor a User with `APPROVER_ID` and the world's login, the configured `project_id`, created one second before `CYCLE_NOW`. A spec list of dicts replaces it (keys `status`, `previous_status`, `actor_id`, `actor_type`, `actor_login`, `automated`, `project_id`, `created_at`), and `world.fail("status_events", ...)` injects a failure like the other served reads.

In `tests/issue_watch/test_cycle.py`, add the name `status:<n>` for `github.argv_status_events(n)` to the `_trace` helper's argv-name map (the block that names `approval:<n>`), so call-order assertions can see the new read.

Acceptance criteria:
- A world built with `gh_world` serves the default authorized move for any issue and a spec list for a test that sets `status_events`; an unscripted status read is still reported through `world.runner.unexpected`.
- `world.fail("status_events", "timeout", n=9)` makes the read fail like the other served reads.
- `uv run pytest tests/issue_watch -q` passes with no cycle change yet, because nothing reads the new events.

## Task 5: Require an authorized Status mover before re-arming

Depends on: Task 3, Task 4

In `src/superclaude/cli/issue_watch/cycle.py`, in `Watcher._rearm`, after the `advance_marker_newer` check and before `record.rearm`, read the issue's Status changes and judge the mover: `events = self._val(github.status_events(d.runner, self.budget, c.n, self._tf, repo=cfg.repo))`, then `why = predicates.implement_mover_check(events, cfg.project_id, self.approvers)` and `raise _Skip(why)` when it is not None. The check runs before `record.rearm`, so a refused mover leaves the `claimed` entry, the `rearmed` map and the `consumed_log` as they were and needs no undo; an unreadable read ends with the reason `events_unreadable` through `_val`. A first claim at Implement and every other Status keep their path (the check lives only in `_rearm`).

In `tests/issue_watch/test_cycle.py`, in the Implement block (helpers `_world`, `_claimed_run`, `_untouched`, `_decisions`, `_lines_of`), add: an approver's move re-arms and launches (the default world), a non-approver User's move ends `implement_mover_unauthorized` with the store untouched and no launch, a Bot move and an automated move end the same way, a newest event that is not a move to Implement ends it, no event for the project ends it, an unreadable events read ends `events_unreadable` with the store untouched, and a coordinator move (advance marker newer than the last observation) still ends `implement_coordinator_move` without reading the Status events (assert the read list). Check that every existing Implement test passes on the default authorized world, and update `tests/issue_watch/test_cli_e2e.py` or any other call-order list only where the re-arm path now makes the extra read.

Acceptance criteria:
- A claimed, approved issue moved to Implement by an approver re-arms and launches once with the closed prompt; the same move by a non-approver, a bot or an automated workflow ends `implement_mover_unauthorized`, launches nothing and leaves the store as it was.
- An unreadable Status events read ends `events_unreadable`; a coordinator move still ends `implement_coordinator_move` and makes no Status events read; a first claim at Implement and the four other Statuses make no Status events read.
- `uv run pytest tests/issue_watch tests/issue_pipeline -q` passes, with `GOVERNED_LEVELS_ALLOWED` and the approval, assignment, label and edit checks untouched.

## Phase 4: Record the rules and run the regression gate

## Task 6: Write the actor rule and the second-precision rule into the design note and run the regression gate

Depends on: Task 1, Task 5

In `docs/designs/issue-watcher-status-pipelines.md`, in section 14.2 add the actor rule: before a re-arm the watcher reads the issue's `ProjectV2ItemStatusChangedEvent` items, takes the newest event of the configured project, and re-arms only when it is a move to Implement by a User on the approver allow-list that is not automated; otherwise the closed reason `implement_mover_unauthorized` (a skip with exit 0) and an unreadable read ends `events_unreadable`. State the limits in the same section: the rule covers the re-arm path only (a first claim at Implement and the Research, Spec, Plan and Debug Statuses are not checked for their mover), and the shared login means a coordinator move is told apart by the advance marker. Update the sentence in 14.6 that lists the watcher refusal reasons so it names `implement_mover_unauthorized` as the fifth. Add the second-precision rule to 14.2 or 14.6: the re-arm time is stored in whole seconds, so a claim marker stamped in the same second as the re-arm counts (`>=`), and an earlier run's marker cannot share that second.

Then run `make sync-dev` and write the output of these checks to `./artifacts/t6-regression.log`, each command preceded by a line `$ <command>` and followed by a line `rc=<exit code>`: `uv run pytest tests/issue_watch tests/issue_pipeline tests/skills/test_worker_contract.py tests/commands/test_issue_command.py -q`, `make lint` and `make verify-sync`. Any failure is recorded with its test name and not hidden.

Acceptance criteria:
- Section 14.2 states the actor rule with the new reason and its two limits, section 14.6 lists `implement_mover_unauthorized` among the watcher refusal reasons, and the same-second rule is written once; a search of the file finds `implement_mover_unauthorized`, `ProjectV2ItemStatusChangedEvent` and the words "whole seconds".
- `./artifacts/t6-regression.log` shows the focused suites, `make lint` and `make verify-sync` passing; a failure, if any, is recorded with its test name.
- `tests/hooks/test_launch_level_observations.py` still shows `GOVERNED_LEVELS_ALLOWED` as `True`, which shows the ship gate was not touched.
