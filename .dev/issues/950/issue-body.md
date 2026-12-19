<!-- /sc:issue feature template (simple). -->

## Feature Summary

Add a Stop hook for workers that blocks ending a turn without `worker_done` or an `ask`, to "ensure ALL workers always work through their coordinator". Assess integration risks so the hook does not cause spam or break agent flows.

## Problem Statement

A worker can end a turn without reporting or asking its coordinator, leaving the coordinator to detect and recover a silent worker.

## User Story

As a coordinator, I want workers to report completion or ask me before ending their turn, so that work stays coordinated.

## Proposed Solution

Add a worker-scoped Stop hook that detects an active, positively identified dispatched top-level worker and blocks an improper turn end with a concise instruction to continue or report to its coordinator. Honor the worker contract's permitted exceptions and fail open when identity or state is uncertain. The mechanism for verifying dispatch and delivery state remains to be established; do not rely on a prompt string or shared Orca environment alone as proof.

### Risk assessment

| Risk | How it happens | Mitigation | Evidence (file:line) |
|---|---|---|---|
| Legitimate end blocked | S6 requests a handoff, `consumer_fenced` forbids `worker_done`, or a settled worker idles after reporting; an ask can also be pending. | Positively recognize each case and allow it; if state is not verifiable, fail open. Do not send completion on the worker's behalf. | `src/superclaude/core/WORKER-CONTRACT.md:64`, `:68-70`, `:115`, `:130-135` |
| Infinite block loop | A continuation causes Stop to run again. | Respect `stop_hook_active` and permit the subsequent stop; verify current Claude Code Stop semantics in a live test before enforcement. The local research describes this guard, but direct current docs were unavailable in this pass. | `.dev/brainstorms/20261113-163248-panel-collaboration/variants/variant-5-sonnet-performance.md:325`; `.dev/tasks/to-do/TASK-RESEARCH-review-panel-run2-20261114-075454/research/web-02-claude-code-hooks-headless.md:107-112` |
| Spam and heartbeat noise | Repeated block messages fill worker context; extra heartbeats or reminders add noise to coordinator mail. | Limit intervention per incident and dispatch, deduplicate messages, and do not send heartbeats from the hook; retain existing cadence and silence during asks. | `src/superclaude/core/WORKER-CONTRACT.md:64`, `:72`, `:159` |
| Wrong session blocked | Person, coordinator or subagent shares a project or Orca-related environment with a worker. | Require verified active dispatch-to-top-level-session binding and exclude subagents; unknown identity is a no-op. The preamble and brief are instructions, not a verified machine-readable identity mechanism. Confirm a safe binding source before rollout. | `src/superclaude/core/WORKER-CONTRACT.md:49-51`, `:67`, `:75-77`, `:209-220`; `src/superclaude/hooks/scripts/launch-level-guard.sh:4-7` |
| Dead or exhausted worker | A dead process cannot run the hook or report; exhausted context may not follow a prompt. | Do not depend on the hook for recovery. Preserve S6 handoff and the coordinator's bounded liveness ladder and stall-proof rules. | `src/superclaude/core/WORKER-CONTRACT.md:128-135`, `:155-166` |
| Hook failure | Crash, timeout, missing Orca CLI or unreadable state prevents a reliable decision. | Fail open and record a bounded diagnostic without secrets; test these failures explicitly. | `src/superclaude/cli/install_hooks.py:82-88`; `src/superclaude/core/WORKER-CONTRACT.md:132-136` |
| Existing hooks conflict | The launch-level guard already handles prompt submission and tool calls; an existing user-level Orca Stop hook also runs. Registrations across settings scopes may interact. | Preserve both existing hooks and their distinct policies; add a separate Stop registration through the additive installer, test merged user/project settings and do not weaken the launch guard's fail-closed behavior. | `src/superclaude/hooks/hooks.json:64-69`, `:115-123`; `src/superclaude/hooks/scripts/launch-level-guard.sh:4-7`, `:114-117`; `src/superclaude/cli/install_hooks.py:4-15`; `~/.claude/settings.json:99-105`; `.claude/settings.json` (project settings; no launch guard match in this pass) |
| Unsafe rollout | Misclassification or platform differences interrupt real work. | Start log-only, inspect bounded, redacted diagnostics and test live worker flows before enabling enforcement; provide a kill switch that immediately restores no-op behavior. | `src/superclaude/cli/install_hooks.py:14-15`; `src/superclaude/core/WORKER-CONTRACT.md:104`, `:123-136` |

**Alternatives:** The coordinator-side idle sweep detects silent workers using the S3 trigger; it complements but does not replace the requested hook (`src/superclaude/core/WORKER-CONTRACT.md:117-128`).

## Acceptance Criteria

- [ ] An identified active worker attempting to end improperly is blocked with a concise coordinator-directed instruction; valid completion, pending ask, fencing and S6 handoff are permitted.
- [ ] Person sessions, coordinators, subagents, settled workers and uncertain identity or state are not blocked.
- [ ] Reentrant Stop calls and repeated incidents cannot create an infinite loop or unbounded context/heartbeat spam.
- [ ] Crash, timeout, missing CLI and unreadable state fail open; existing guards and Stop hooks continue to operate.
- [ ] Log-only rollout precedes enforcement, with a tested kill switch and coverage of the listed risk cases.

## Out of Scope

Replacing coordinator-side liveness supervision or having the hook synthesize `worker_done`.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/hooks/scripts/` and `src/superclaude/hooks/hooks.json` — hook implementation and framework registrations; no framework Stop entry is present in the inspected registration.
- `src/superclaude/cli/install_hooks.py` — script installation and additive settings merge.
- `src/superclaude/core/WORKER-CONTRACT.md` — worker lifecycle, exceptions and coordinator supervision.
- `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py` — installer and sync regression coverage; add focused hook behavior tests nearby.
- `~/.claude/settings.json` and project `.claude/settings.json` — installation and coexistence surfaces; the user settings already contain an Orca Stop hook.

Quick static pass: Codegraph index_state=fresh, checked_at=2026-11-30T19:36:56Z; degraded: graph:unlisted (MCP lookup tools unavailable; used Glob, Grep and Read). Auggie and Context7 were unavailable. No live hook test was run.

## Related Issues/PRs

- #772 — watcher stage flow.
- #770 — watcher hands claims to coordinator and receives results.
- #716 — coordinator release features.
- #339 — orchestrator managing sessions within a worktree.
- #431 — weak liveness signals for quiet workers.
- #465 — verifier report delivery failure and bounded recovery.

## Priority

Medium: planned feature, the matching Priority rule trigger.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow` to plan, `/sc:implement` to execute after plan review, then `/sc:pr-submit --monitor 3` when submission is authorized.

Steps, in order:

- Step 1: Verify current Stop-hook input and response semantics and a trustworthy dispatch/session identity and state source; design exception and fail-open handling against `src/superclaude/core/WORKER-CONTRACT.md`.
- Step 2: Add the scoped hook under `src/superclaude/hooks/scripts/`, register it in `src/superclaude/hooks/hooks.json` and install it through `src/superclaude/cli/install_hooks.py`; preserve other registrations.
- Step 3: Add tests and a log-only rollout plus kill switch; only enable enforcement after observing safe behavior. Assumption: a trustworthy binding and state source can be found; otherwise leave enforcement off and report the gap.

## Test plan

- Tests to add or change: focused hook tests covering each acceptance criterion, including repeated Stop, S6, fencing, completed/asking workers, nonworkers, missing dependencies, timeout and kill switch; extend `tests/cli/test_install_hooks.py` for additive coexistence and idempotence.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` must pass.
- How a reviewer verifies: run the focused hook and installer tests and the regression gate; perform a controlled log-only then enforce-mode live worker check, including the existing Orca Stop hook. Assumption: a disposable supervised worker and coordinator are available for the live check; otherwise record the live check as not run.

<!-- sc:issue:create template=issue-feature-simple -->
