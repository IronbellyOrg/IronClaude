<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Feature Summary

Add a deterministic, model-free check that detects and recovers agent sessions stuck in Claude Code's API waiting or retrying state. Cover coordinators, workers and subagents, preferably inside an existing periodic process.

## Problem Statement

Sessions can wait or retry indefinitely, blocking work. The user reports that, once the delay passes 30–45 seconds, pressing Escape once or twice and sending a resume prompt fixes it every time; this is a user observation, not a measured guarantee.

## User Story

As a coordinator, I want hung API retries detected and safely resumed without model judgment, so that agent work can continue without a person repeatedly intervening.

## Proposed Solution

Check every session every 5–10 minutes using a script or fixed rules, not an LLM reading a screen. On positive evidence of a hung API wait or retry, press Escape once or twice and send a resume prompt; cap attempts per incident and report when the cap is reached.

This cadence matches the ask net (5 minutes) but not the 25-minute watcher recorded for #757 (`.dev/issues/757/worker-brainstorm/risk-tests/DECISIONS-2.md:7-23`, owner authority for it UNVERIFIED); state which one this issue follows.

Host. Prefer an existing periodic process over a new one, but none may type into a session today (VERIFIED, see Components Affected). The only periodic process that runs today is the ask net (`ironclaude-ask-net`, an Orca automation every 5 minutes: a model-free precheck, then a Sonnet agent whose prompt says "never answer, type into, restart or close a worker"). The coordinator sweep and the observer are read-only. #757 (outside-session sweep) and #1210 (Sweep Engine, a sub-issue of #757) are proposed and unbuilt, so this issue must not wait for them.

Split detection from sending. Prefer a read-only detector (a script or a module of the #1210 engine once it exists) whose only output is a finding row and, at most, a `status` wake of the coordinator, never typed input. The Escape-and-resume action is a separate, separately authorized sender, or the coordinator's existing L2 typing allowance. Keep the detector and the send step in separate code so either can later move onto the #1210 engine.

Contract. VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md` currently permits the S12 API-error continuation only after a terminal API error in a completed turn, all S3 idle-prompt conditions and positive proof that retry and failover have ended; it forbids input to busy sessions and says elapsed time alone does not prove failover completion. Amend that rule with a narrow, positive, deterministic evidence test for the busy/retrying case, preserving protections for healthy work, asks, declared waits and normal failover. A screen showing the retry/wait state and no output progress beyond a stated threshold is a possible signal, not sufficient proof on its own; require positive evidence that normal failover has ended, and fail closed when evidence is absent or stale. Never act on a healthy working session.

Escape delivery. VERIFIED 2026-12-10: `orca terminal send --terminal <handle> --text $'\x1b'` with no `--enter` is accepted (`bytesWritten: 1`) and the receiving terminal program reads the byte `1b`; tested on a scratch shell terminal in this worktree, then closed. The Escape must be its own send without `--enter`: per `orca terminal send --help`, a send with `--enter` to a recognized agent is bracketed-pasted and embedded Escape bytes are made inert. The resume prompt is a second send (`--text "<prompt>" --enter --wait-submit <seconds>`), which only observes submission and never resends. The `--interrupt` flag ("when supported") was not tested. UNVERIFIED: that a Claude Code session stuck in the API retry wait reacts to this Escape; the first supervised live run must prove it (see Acceptance Criteria).

## Acceptance Criteria

- [ ] A fixed-rule detector checks all discoverable coordinator, worker and subagent sessions every 5–10 minutes; incomplete discovery is reported, not silently counted as coverage.
- [ ] A confirmed hung retry incident receives Escape once or twice and a resume prompt; the result and evidence are recorded, with a per-incident cap and a report at the cap.
- [ ] Healthy work, normal retries or failover, person/permission prompts, declared waits, stale or ambiguous evidence and uncertain delivery never trigger an unsafe poke. Evidence is refreshed immediately before acting.
- [ ] The contract explicitly defines the narrow busy-retry exception and preserves S12's separate idle-prompt rule; a contract regression test and detector tests demonstrate both cases.
- [ ] Prefer integration with an existing periodic process; preserve the read-only sweep and observer boundaries unless a separately authorized change explicitly amends them.
- [ ] The detector keeps any outside job read-only (#757 acceptance criterion 3): it writes only its own state and report files; the Escape and resume prompt are sent by a separate authorized sender; an unchanged incident causes no wake and no output on a later tick.
- [ ] One supervised live run on a real hang shows the Escape and resume prompt bring a Claude Code session back to accepting instructions; enabling the sender live needs the owner's go in chat, as for the ask net.

## Out of Scope

Restarting or replacing sessions as the recovery mechanism; changing the existing S12 terminal-error behavior beyond the necessary safety exception; building or designing the Sweep Engine (#1210) or the outside-session sweep (#757).

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md` defines the five-minute maximum sweep frequency, S3, S11, S12, the L1–L5 ladder and protections. Line 215 says the API-error continuation is for the in-session coordinator and that the read-only observer and model-free sweep "never type, detect this state themselves or acquire a send verb"; line 185 is the input veto; line 200 holds the L2 caps; line 370 (WC-16) names the ask net as the one scheduler exception. These must be amended together with S12.
- VERIFIED: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` defers to the worker contract; `src/superclaude/commands/sweep.md` describes `/sc:sweep` as read-only and coordinator-triggered, not automatically started.
- VERIFIED: `src/superclaude/cli/observe/adapter.py` is a read-only Orca edge that forbids send (lines 34-49); `src/superclaude/cli/observe/parse.py` parses worker-list data. Neither currently provides a recovery sender.
- VERIFIED: `src/superclaude/cli/sweep/` is a read-only package (only `_publish`, `_publish_latest` and `_trim_history` write, `commands.py:1-16`; the `ALLOWED_ORCA` allowlist at `probes.py:61` holds no terminal read or send).
- VERIFIED: `src/superclaude/cli/asks/net.py:17-26` defines the ask net (every 5 minutes; model-free precheck, then a Sonnet agent forbidden to type) and `src/superclaude/cli/asks/relay.py:151-155` its only write, a `status` send to the Run inbox.
- VERIFIED: no detector for API retry or API error exists under `src/superclaude/cli/` (grep for `isApiErrorMessage`, `api_retry`, `API Error`); `tests/skills/test_worker_contract.py` exists for contract tests. The exact periodic integration and cross-session discovery method are UNVERIFIED.
- Codegraph: index_state=fresh, checked_at=2026-12-10T14:18:59Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; the first pass used Glob, Grep and Read.

## Related Issues/PRs

- #901 (CLOSED) — same file and constrains this work: delivered S12 for terminal errors at an idle prompt, not busy retries; contract behavior is VERIFIED above.
- #793 (CLOSED) — context only: unstick playbook, per description.
- #431 (CLOSED) — context only: quiet-worker detection, per description.
- #392 (CLOSED) — constrains this work: ccsession failover must not be interrupted during normal failover, per description.
- #757 (OPEN, rel-7.0.0, owner-assigned) — constrains this work; VERIFIED 2026-12-10: it moves the coordinator's periodic read-only checks to a model-free outside job that wakes the coordinator only on change. Its acceptance criterion 3 keeps that outside job read-only apart from its own state and report files. The sweep's `latest.json` and ask coverage landed in PR #1211; the outside scheduler, the wake on change and the WC-16 text update are not built, and the issue stays open waiting for #1210.
- #1210 (OPEN, VERIFIED: no code, plan, PR or comments; a sub-issue of #757) — proposed Sweep Engine and the intended future host: one engine owns schedule, locks, state, read budgets and timeouts (including every terminal read) and the one Orca wake send; modules (the sweep, the ask net, a planned change watcher) own read-only gather, ingest, process and output. It does not say how a module is added, how often it runs, or whether a module may type into a session. This issue is a candidate later module and adds that case; it does not depend on #1210. Raise the typing question on #1210 before any engine work starts.
- #1211 (MERGED) — context only: #757's `latest.json` in-place write and ask coverage in the sweep JSON.

## Priority

High: other work is blocked when sessions hang, matching the blocked-work trigger; the manual workaround remains available.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/**`, `src/superclaude/cli/sweep/**` and the #1210 engine paths (detector module only), `src/superclaude/cli/asks/**` (only if the ask net is the chosen host), `src/superclaude/cli/observe/**` (read-only changes only; no send verb), `src/superclaude/commands/sweep.md`, `tests/skills/test_worker_contract.py`, and relevant tests under `tests/observe/**`, `tests/sweep/**`, `tests/asks/**` and `tests/commands/**`; keep the diff under 600 changed lines (estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Choose the host and the sender. Candidate hosts, each with its limit: (a) the ask net precheck (model-free and already every 5 minutes, but documented read-only and it covers worker terminals only); (b) a new model-free step beside the ask net, with its own allowlist and test; (c) a #1210 engine module (not available yet). The coordinator sweep and observer are not candidates for the send step. Order: if the #1210 engine has no module interface yet, stop and ask whether to wait for it or to extend the ask net; do not add a new scheduler and do not give the sweep or observer a send verb. Ask the owner before choosing (b) or (c), and ask whether the engine, not the module, should own sends. Assumption: such a host can cover coordinators, workers and subagents within the allowed files; if not, stop and ask rather than silently omit sessions.
- Step 2: Amend `src/superclaude/core/WORKER-CONTRACT.md` (S12, lines 185, 200, 215 and 370 together) with a narrow positive-evidence exception, incident identity, durable attempt accounting, pre-send recheck, protected-session vetoes and cap reporting. Assumption: one recovery attempt per incident, counting uncertain sends, is an initial cap (the user said Escape once or twice, so the cap may become two Escape sends and one resume prompt); substantively resumed work followed by a distinct hang defines a new incident. Assumption: a no-progress threshold greater than 45 seconds is only a starting proposal, not proof that failover has ended; establish a reliable positive failover-completion signal or fail closed.
- Step 3: Add the fixed-rule detector and the separately authorized send path to the chosen host; preserve the read-only guarantees of `src/superclaude/cli/observe/adapter.py` and `src/superclaude/commands/sweep.md`. Send Escape as its own `orca terminal send` without `--enter`, check a safe prompt before sending the continuation with `--wait-submit`, and never retry an uncertain send automatically.
- Step 4: Add focused contract and detector tests, run the regression gates below, then do the one supervised live run described in the Acceptance Criteria before enabling the sender.

Drawback: conservative evidence may leave some genuinely hung sessions for a person to handle, especially if failover completion cannot be proved. Rollback: revert the detector, action integration and contract exception together, restoring the original no-input rule.

## Test plan

- Tests to add or change: `tests/skills/test_worker_contract.py` checks the new narrow exception and preserved S12 safeguards; add detector unit tests under `tests/observe/` (or the chosen host's test folder) covering confirmed hangs, progress, active failover, unknown evidence, protected prompts, cap persistence, uncertain sends, quiet unchanged ticks (no wake), duplicate wake, corrupted state, all session categories, and that no read-only allowlist widens. The new exception and detector tests must fail without the change. Assumption: detector tests can live in the existing test areas; stop and ask if the selected host needs a different path.
- Regression gate: `make test`, `make lint`, `make verify-sync`.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/skills/test_worker_contract.py tests/observe/ -v` passes, including the new positive and veto cases.
  - [ ] `make test`, `make lint`, and `make verify-sync` all pass.
  - [ ] `git diff --cached --name-only` lists only the allowed files.

<!-- sc:issue:create template=issue-feature-simple -->
