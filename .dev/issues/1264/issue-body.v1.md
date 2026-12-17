<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Feature Summary

Add a deterministic, model-free check that detects and recovers agent sessions stuck in Claude Code's API waiting or retrying state. Cover coordinators, workers and subagents, preferably inside an existing periodic process.

## Problem Statement

Sessions can wait or retry indefinitely, blocking work. The user reports that, once the delay passes 30–45 seconds, pressing Escape once or twice and sending a resume prompt fixes it every time; this is a user observation, not a measured guarantee.

## User Story

As a coordinator, I want hung API retries detected and safely resumed without model judgment, so that agent work can continue without a person repeatedly intervening.

## Proposed Solution

Check every session every 5–10 minutes using a script or fixed rules, not an LLM reading a screen. On positive evidence of a hung API wait or retry, press Escape once or twice and send a resume prompt; cap attempts per incident and report when the cap is reached. Prefer extending the coordinator sweep or the periodic processes proposed in #757 or #1210 rather than creating a new process.

VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md` currently permits S12 only after a terminal API error in a completed turn, all S3 idle-prompt conditions and positive proof that retry and failover have ended; it forbids input to busy sessions and says elapsed time alone does not prove failover completion. Amend that rule with a narrow, positive, deterministic evidence test for the busy/retrying case, preserving protections for healthy work, asks, declared waits and normal failover. A screen showing the retry/wait state and no output progress beyond a stated threshold is a possible signal, not sufficient proof on its own; require positive evidence that normal failover has ended, and fail closed when evidence is absent or stale. Never act on a healthy working session.

VERIFIED: `orca terminal send --help` documents raw control bytes without Enter and an interrupt-style option; Escape delivery and safe targeting in actual sessions remain UNVERIFIED. Its typed-send option `--wait-submit` observes submission without resending. The implementation must validate the key path, not assume an interrupt is Escape.

## Acceptance Criteria

- [ ] A fixed-rule detector checks all discoverable coordinator, worker and subagent sessions every 5–10 minutes; incomplete discovery is reported, not silently counted as coverage.
- [ ] A confirmed hung retry incident receives Escape once or twice and a resume prompt; the result and evidence are recorded, with a per-incident cap and a report at the cap.
- [ ] Healthy work, normal retries or failover, person/permission prompts, declared waits, stale or ambiguous evidence and uncertain delivery never trigger an unsafe poke. Evidence is refreshed immediately before acting.
- [ ] The contract explicitly defines the narrow busy-retry exception and preserves S12's separate idle-prompt rule; a contract regression test and detector tests demonstrate both cases.
- [ ] Prefer integration with an existing periodic process; preserve the read-only sweep and observer boundaries unless a separately authorized change explicitly amends them.

## Out of Scope

Restarting or replacing sessions as the recovery mechanism; changing the existing S12 terminal-error behavior beyond the necessary safety exception.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md` defines the five-minute maximum sweep frequency, S3, S11, S12, the L1–L5 ladder and protections.
- VERIFIED: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` defers to the worker contract; `src/superclaude/commands/sweep.md` describes `/sc:sweep` as read-only and coordinator-triggered, not automatically started.
- VERIFIED: `src/superclaude/cli/observe/adapter.py` is a read-only Orca edge that forbids send; `src/superclaude/cli/observe/parse.py` parses worker-list data. Neither currently provides a recovery sender.
- VERIFIED: `tests/skills/test_worker_contract.py` exists for contract tests. The exact periodic integration and cross-session discovery method are UNVERIFIED.
- Codegraph: index_state=fresh, checked_at=2026-12-10T14:18:59Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; this pass used Glob, Grep and Read.

## Related Issues/PRs

- #901 (CLOSED) — same file and constrains this work: the description says it delivered S12 for terminal errors at idle, not busy retries; contract behavior is VERIFIED above.
- #793 (CLOSED) — context only: unstick playbook, per description.
- #431 (CLOSED) — context only: quiet-worker detection, per description.
- #392 (CLOSED) — constrains this work: ccsession failover must not be interrupted during normal failover, per description.
- #757 (OPEN) — context only: proposed outside-session coordinator sweep, per description; issue details UNVERIFIED.
- #1210 (OPEN) — context only: proposed Sweep Engine, per description; issue details UNVERIFIED.

## Priority

High: other work is blocked when sessions hang, matching the blocked-work trigger; the manual workaround remains available.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/**`, `src/superclaude/cli/observe/**`, `src/superclaude/commands/sweep.md`, `tests/skills/test_worker_contract.py`, and relevant tests under `tests/observe/**` and `tests/commands/**`; keep the diff under 500 changed lines (estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Examine the existing periodic coordinator path and session discovery in `src/superclaude/skills/sc-coordinator-protocol/` and the sweep and observer components; choose an existing host that can independently cover coordinators, workers and subagents. Assumption: such a host can be extended within the allowed files; if not, stop and ask rather than silently omit sessions.
- Step 2: Amend `src/superclaude/core/WORKER-CONTRACT.md` with a narrow positive-evidence exception, incident identity, durable attempt accounting, pre-send recheck, protected-session vetoes and cap reporting. Assumption: one recovery attempt per incident, counting uncertain sends, is an initial cap; substantively resumed work followed by a distinct hang defines a new incident. Assumption: a no-progress threshold greater than 45 seconds is only a starting proposal, not proof that failover has ended; establish a reliable positive failover-completion signal or fail closed.
- Step 3: Add the fixed-rule detector and separately authorized action path to the selected existing periodic host; preserve the read-only guarantees of `src/superclaude/cli/observe/adapter.py` and `src/superclaude/commands/sweep.md`. Verify targeting and literal Escape delivery before enabling sends; check a safe prompt before sending the continuation and never retry an uncertain send automatically.
- Step 4: Add focused contract and detector tests, then run the regression gates below.

Drawback: conservative evidence may leave some genuinely hung sessions for a person to handle, especially if failover completion cannot be proved. Rollback: revert the detector, action integration and contract exception together, restoring the original no-input rule.

## Test plan

- Tests to add or change: `tests/skills/test_worker_contract.py` checks the new narrow exception and preserved S12 safeguards; add detector unit tests under `tests/observe/` covering confirmed hangs, progress, active failover, unknown evidence, protected prompts, cap persistence, uncertain sends and all session categories. The new exception and detector tests must fail without the change. Assumption: detector tests can live in this existing test area; stop and ask if the selected host needs a different path.
- Regression gate: `make test`, `make lint`, `make verify-sync`.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/skills/test_worker_contract.py tests/observe/ -v` passes, including the new positive and veto cases.
  - [ ] `make test`, `make lint`, and `make verify-sync` all pass.
  - [ ] `git diff --cached --name-only` lists only the allowed files.

<!-- sc:issue:create template=issue-feature-simple -->
