---
topic: "issue 950 @.dev/issues/950/issue-summary.md"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: design
created: 2026-11-30T20:10:00Z
---

# Seed Brief: issue-950-worker-stop-hook

## Problem Statement

Add a Claude Code `Stop` hook, shipped by the framework and installed by `superclaude install`, that stops a positively identified, active, dispatched top-level Orca worker from ending its turn without having sent `worker_done` or having a pending `ask`. The hook blocks the stop with a short instruction to continue or to report through the coordinator. It must fail open whenever identity or delivery state is uncertain, avoid loops and message spam, leave the launch-level guard and the user-level Orca Stop hook untouched, and ship log-only first with a kill switch. The issue (https://github.com/IronbellyOrg/IronClaude/issues/950) has five acceptance criteria and leaves open how to identify a worker and how to learn its delivery state.

## Known Context

- No `Stop` key in `src/superclaude/hooks/hooks.json`; one user-level Orca Stop hook exists at `~/.claude/settings.json:99` and must keep running.
- The worker contract defines a worker only as a session whose prompt carried an Orca preamble with Task ID and Dispatch ID (text). No env var or file holds that identity (`~/.claude/WORKER-CONTRACT.md`, section Terms).
- Only machine-readable binding found: the launch-level store keyed by `session_id`, written by the claim script, not by Orca dispatch. It does not cover supervised workers.
- Signals present in a worker session: Orca env (`ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_LAUNCH`, `ORCA_PANE_KEY`), set in every Orca agent terminal including person-started ones, so they are necessary, not sufficient.
- `orca orchestration dispatch-show --task <id> --from <handle> --json` returns dispatch `status`, `assignee_handle`, `completed_at`, `consumer_generation`, `capability_revoked_at`. It needs the task ID. A worker cannot run `task-list` (it gets `run_required`) and `check` consumes mail, so neither is safe for a hook.
- Claude Code Stop input: `session_id`, `transcript_path`, `stop_hook_active`, `last_assistant_message`; block with JSON `decision: block` plus `reason`, or exit 2; 8-consecutive-continuation cap; SubagentStop adds `agent_id`.
- Contract exceptions the hook must allow: S6 handoff (the coordinator interrupt asks for a handoff file, then the turn ends without `worker_done`), `consumer_fenced`, settled worker (`worker_done` already sent), pending `ask`.
- Installer: additive atomic merge; every `hooks/scripts/*.sh` must be in `_FRESHNESS_SCRIPTS` (`install_hooks.py:42`; the first draft of this brief said `_SCRIPTS`, corrected after the debate); sibling hooks fail open with exit 0.
- Citation drift in the issue: `install_hooks.py:82-88` and `:14-15` should be re-pointed.

## Constraints

- Fail open on any uncertainty (no jq, unreadable input, Orca CLI error or timeout, unknown identity).
- Never weaken the launch guard's fail-closed behaviour; do not edit its binding store.
- Do not send heartbeats or messages from the hook; stay silent during asks.
- Log-only by default first, with an env or file kill switch that works without editing settings.json.
- Bounded runtime well under the Orca Stop hook's neighbours (Stop hooks run in parallel); no network beyond a bounded local Orca CLI call.
- Installed primitives must not name `src/superclaude/...` paths; use `~/.claude/hooks/...`.
- No push, PR, comment or install by this worker.

## Success Criteria

- A worker that ends a turn with no `worker_done` and no pending `ask` is blocked once with a short, accurate reason.
- Person-started, subagent, settled, fenced, handoff and pending-ask cases are allowed.
- `stop_hook_active=true` always allows; at most one block per stop attempt chain; a persisted per-session block counter caps repeats.
- Installer registers the hook additively and idempotently beside the Orca Stop hook; tests cover coexistence.
- Rollout plan: log-only, then enforce, with a documented kill switch and a live Orca verification step.

## Open Questions

- Worker identity: which trustworthy source marks a session as a dispatched top-level worker (a file written at dispatch, a transcript-preamble parse, an Orca CLI lookup, or a new Orca env var)? Which combination is safe given no Orca-side change is assumed?
- Delivery state: how does the hook know `worker_done` was sent and accepted, or an `ask` is pending (dispatch status via Orca CLI, transcript scan for the send command, or a worker-written marker)?
- How is the S6 handoff exception detected when the coordinator interrupt is typed text (transcript check, or presence of a handoff file under the report directory)?
- Where does the log-only/enforce switch live, and who may flip it?
- Is a contract edit (WC-18 style: worker writes a marker file) in scope, or must the hook work with the contract unchanged?

## Enrichment Context

- codebase (quality_tier: fallback_1, direct scan; full text in `enrichment/codebase-context.md`): a worker session has Orca env (`ORCA_TERMINAL_HANDLE`) but a person-started Orca session has it too; `dispatch-show --task` gives dispatch status but needs the task ID the hook does not have; `task-list` is refused for a worker (`run_required`); `check` consumes mail. The transcript (`transcript_path`) holds the preamble and any `worker_done` send. Launch guard store does not cover dispatched workers.
- research-light: skipped (nothing outside the project to research; Claude Code Stop semantics already verified in `.dev/issues/950/accuracy-check.md` rows 16-17).
- research-deep: skipped (not run under --unattended).

## Coordinator evidence received 2026-11-30 (message msg_71f5d28e3d15, applied)

Scope reminder: brainstorm only, no /sc:design, no edits outside this folder, no commit/push/GitHub write, owner questions only through `orca orchestration ask`.

1. **Ask timeout is a real exception.** On 2026-11-30 a worker's `ask` timed out after about 590 s, its turn ended, and the coordinator's reply sat unread in its inbox until a nudge was typed. The exception list must cover ask timeout and resume: a turn that ends right after an ask timeout (message ID known, resume pending) must not be blocked into spam, but it also must not be left silent. A pending ask is therefore not only "a question is open now" but also "a timed-out ask whose message ID has not been resumed".
2. **Idle-prompt screen text cannot be trusted.** Claude Code's grey suggestion, its placeholder and a typed draft all read as `❯ <text>`; an empty `❯` shows both idle and busy (issue 942 captures, `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/SUMMARY.md`). A Stop hook never reads the screen; it works from the hook payload, transcript and Orca state only.
3. **Nonce marker (issue 949 design, `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-design/design-report.md`, lines 54-55, 170).** `orca_worktree.py pending --level <L>` publishes a nonce file under the launch-level store `pending/`; the brief's `[marker]` line `[sc-launch:v1:<32 hex>]` makes `launch-level-guard.sh` (UserPromptSubmit branch, lines 322-340) bind that session id into `sessions/<sid>` and consume the nonce once. Judgement inputs for the hook: (a) it IS a verified machine-readable session binding written by a hook, keyed by `session_id`, which the Stop payload also carries; (b) it exists only for governed levels (`worktree`, `full`, `full-submit`) that a coordinator starts with a nonce; level-`none` workers (this one: research, spec, plan, debug) get no marker (`brief.py:77`, the G1 brief has none); (c) a bound record means "restricted by a launch level" (blocks commit, push, implement), so reusing it for all workers would impose those limits on level-none workers; (d) the 949 design is not merged here, so nothing in this tree issues the marker for workers yet; (e) OB-H1: binding under `worker-start` is observed only at stage `plan`.
4. **No-ops.** A coordinator's own sessions and person sessions must be no-ops.
