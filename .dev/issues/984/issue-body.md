<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Scope adoption records to an issue, stage and attempt so an authorized new attempt can proceed after a settled handoff, without starting any attempt twice.

## Problem Statement

An adoption row is currently keyed by issue and stage. A started row remains in place, so a later attempt at the same issue and stage is safely refused with `already-started` and needs a person to decide what to do. The adoption and plan-approval flows share record design, so changing the key needs a coordinated change.

## User Story

As a coordinator, I want an authorized new attempt after a settled handoff, so that it can proceed without confusing it with the previous attempt or starting a worker twice.

## Proposed Solution

Use an attempt identifier alongside issue and stage for adoption. Decide how a new attempt is authorized and how existing adoption and approval records are read or migrated. An earlier person's approval must not authorize a different attempt's plan hash. Preserve safe refusal for an uncertain start.

## Acceptance Criteria

- [ ] An authorized new attempt for the same issue and stage can proceed after a settled handoff; reusing an attempt cannot start its worker twice.
- [ ] Concurrent reservation and crash or uncertain-start recovery preserve the no-double-start safety property; an unresolved earlier start is not silently bypassed.
- [ ] Existing plan approval rows remain readable for their existing issue and stage keys or are explicitly migrated; `record-create`, `record-mark` and `check-approval` remain consistent with the chosen design.
- [ ] Authorization for a new attempt cannot use a person's earlier approval for a different attempt's plan hash.
- [ ] Claim-status, stage-status and the handoff instructions reflect the chosen attempt and authorization design.

## Out of Scope

Not known yet

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/issue_pipeline/approval_record.py`: adoption keys and transitions, locked writes, and approval row lookup.
- `src/superclaude/cli/issue_pipeline/cli.py`, `claim_status.py`, `approval_line.py` and `release.py`: command surfaces, claim and stage status, plan checks and worker release; assess each for changes.
- `src/superclaude/core/WORKER-CONTRACT.md`: handoff step H6.
- `tests/issue_pipeline/test_approval_record.py`, `test_approval_concurrency.py`, `test_approval_crash.py`, `test_claim_status.py`, `test_stage_status.py` and `test_release.py`: relevant record, safety and reader coverage.

Quick static pass used `origin/integration` for changed files; `claim-status` reads live claim evidence rather than the adoption row, while `stage-status` reads adoption via `adopt_show`. Codegraph: index_state=fresh, checked_at=2026-12-01T06:29:58Z; degraded: graph:unlisted (MCP lookup tools unavailable; used Grep, Glob and Read). Auggie unavailable.

## Related Issues/PRs

- #949: worktree/full claim handoff issue whose follow-up raised this limitation.
- #968: pull request that added the handoff record; [review discussion](https://github.com/IronbellyOrg/IronClaude/pull/968#discussion_r4749766669) left this follow-up open.
- #957: plan approval by exception, touching the same approval-record design.
- #788: worker start records and uncertain outcomes.
- #770: watcher handoff to the coordinator and return of results.
- #772: watcher stage flow and transitions.

## Priority

Medium: planned feature; the existing refusal is safe and leaves the decision to a person.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:design`, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Design attempt identity, settlement and authorization, including legacy-record compatibility or explicit migration and plan-hash isolation; review `approval_record.py`, `approval_line.py`, `release.py`, `claim_status.py`, `cli.py` and H6 in `src/superclaude/core/WORKER-CONTRACT.md`.
- Step 2: Implement the agreed record, CLI, reader and handoff changes; retain locking, durable writes and fail-closed behavior for ambiguous starts. Update the affected pipeline tests and contract.
- Step 3: Run the regression gate and submit the reviewed change to the named repo and base branch.

Assumption: the design step determines the attempt identifier, settlement proof and authorization method; no particular mechanism is selected here.

## Test plan

- Tests to add or change: extend `tests/issue_pipeline/test_approval_record.py`, `test_approval_concurrency.py` and `test_approval_crash.py` for repeated and distinct attempts, concurrency, crash/uncertain recovery, legacy rows and different plan hashes; cover affected CLI, claim/stage-status and release behavior in `test_claim_status.py`, `test_stage_status.py`, `test_release.py` and approval-line tests as appropriate.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run the regression gate and inspect the new tests for an authorized second attempt, a refused duplicate or unresolved start, legacy-row handling, and rejection of approval for a different plan hash; all checks must pass.

Assumption: existing pipeline test modules are extended unless the design establishes a more suitable home.

<!-- sc:issue:create template=issue-feature-simple -->
