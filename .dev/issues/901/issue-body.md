## Feature Summary

Have the coordinator detect agents stuck or halted on API errors within minutes and send them a retry message so they resume.

## Problem Statement

An agent halted by an API error can remain stuck until the coordinator notices and intervenes.

## User Story

As a coordinator, I want to notice an agent halted by an API error and prompt it to retry, so that it can resume its work.

## Proposed Solution

Extend coordinator liveness supervision to identify an API-error halt and send a retry message when safe. How API errors appear on a worker screen or transcript is not yet verified; establish reliable evidence before implementing detection.

## Acceptance Criteria

- [ ] A worker stuck or halted on an API error is detected within minutes.
- [ ] The coordinator sends the stuck agent a retry message, and the agent resumes work in a recoverable-error test.
- [ ] Assumption: retries are capped per incident, and exhaustion is reported rather than entering an unlimited retry loop.
- [ ] Assumption: do not type into a busy, unknown-state, or person-prompt session; respect existing restart and approval rules.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md` — liveness sweep, probe and nudge rules; issue pipeline duties.
- `src/superclaude/cli/observe/adapter.py` and `src/superclaude/cli/observe/parse.py` — read-only worker-list collection and liveness fields; inspect as evidence sources, not a presumed messaging service.
- `src/superclaude/cli/issue_pipeline/approval_record.py` — uncertain adoption is settled using worker-list; retain pipeline safety rules.

Quick pass: Codegraph index_state=fresh, checked_at=2026-11-26T18:09:23Z; degraded: graph:unlisted. MCP graph lookup and Auggie were unavailable; used Grep, Glob and Read. No live worker screen was inspected.

## Related Issues/PRs

- #793 — coordinator playbook for stalled, errored and idle workers.
- #431 — worker alive checks and quiet-worker detection.
- #392 — server-error retry and model failover in ccsession, complementary to coordinator recovery.

## Priority

Medium: planned feature; no evidence establishes a higher-priority trigger.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Establish safe, observable API-error and idle-prompt evidence using the coordinator liveness rules in `src/superclaude/core/WORKER-CONTRACT.md` and worker-list fields in `src/superclaude/cli/observe/adapter.py` and `src/superclaude/cli/observe/parse.py`; verify actual error presentation without recording secrets. Assumption: a reliable signal can be found; otherwise escalate rather than guess.
- Step 2: Extend the coordinator's supervision and recovery rules in `src/superclaude/core/WORKER-CONTRACT.md` and the implementation identified in step 1; add a capped retry message, check for resumed progress, and preserve prompt, restart and issue-pipeline safeguards. Assumption: use the existing coordinator rather than make the read-only observer send messages.

## Test plan

- Tests to add or change: Assumption: add focused coordinator supervision tests alongside the implementation located in step 1, with simulated API-error halt, safe retry delivery and resumed progress; cover cap exhaustion, busy/person-prompt/unknown states and unrelated errors.
- Regression gate: run the full suite, lint and sync checks with `make test`, `make lint` and `make verify-sync`.
- How a reviewer verifies: run the focused tests and regression gate; check that the simulated halt is detected within minutes, one safe retry reaches the agent and progress resumes, while capped or unsafe cases do not loop or type into a protected session. Assumption: controlled fixtures can represent the verified screen or transcript signal.

<!-- sc:issue:create template=issue-feature-simple -->
