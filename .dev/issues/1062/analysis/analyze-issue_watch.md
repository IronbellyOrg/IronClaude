# Analysis for #1062: watcher-made operation id on the first launch

- Command: `/sc:analyze` `--depth deep`, `--focus architecture` (followed from `~/.claude/commands/sc/analyze.md`)
- Target: `src/superclaude/cli/issue_watch/` (`launch.py`, `cycle.py`, `record.py`), the W11 live-test record `docs/designs/issue-watcher-live-test.md`, and the installed Orca CLI source named in the issue
- Code of record: `origin/integration` at `cfb2db6333b4ae05d137c466311ef6362b8e99cf` (read with `git show` and `git grep`; this checkout is older)
- Orca source read: `/opt/Orca/resources/app.asar.unpacked/out/` (files dated 2026-11-26, so unchanged since the issue was written; never run)
- Codegraph: index_state=not checked (the index belongs to an older checkout), checked_at=2026-12-11; degraded: graph:disabled. Every step used Grep, Read and `git show` on `origin/integration`.

## Summary

Nothing for #1062 is built, and the watcher still lets Orca make the operation id. W11 (issue 819) has since shipped the replay of an `unknown` launch behind a closed gate (`AUTO_RETRY_ALLOWED = False`). Its live test answered two of the issue's five unverified points and left the rest open. The issue's own pick-up condition ("W11 has shipped and its own live test U1 to U12 has passed") is only partly met: U5, U9 and U11 are still `NOT RUN`.

## Findings

### F1 (info) The first launch still sends no operation id

- `launch_argv` (`launch.py:231`) builds 12 elements with no `--retry-launch`.
- `OrcaLauncher.launch` (`launch.py:572`) uses only `launch_argv`.
- `outcome_of` (`launch.py:502`) takes the id only from the reply (`OPERATION_ID_PATHS`, `launch.py:116`; the success path `result.operationId` is verified).
- `timed_out` gives `_unknown(result, "timeout")`, and the id is kept only when it could be read from partial output (`_unknown_id`). A kill at the 120 s limit therefore has no id in the usual case. Evidence of the real effect: the full-chain live test of issue 770 recorded a first decision `launch_unknown` with no operation id (`docs/designs/issue-watcher-live-test.md`, "Full-chain live test (issue 770)", Finding 1; cause unverified there).

### F2 (info) The save before the launch has no id slot

- `_launch` (`cycle.py:1864-1945`) calls `record.mark_pending` (`cycle.py:1902`), then `self._save()` (durable before the launch call), then `d.launcher.launch(...)` (`cycle.py:1924`).
- `PendingContext` carries `launch_cwd`, `launch_login`, `launch_account_id`, `launch_prompt` and the approval fields. W11 added `launch_prompt` (the "bound prompt" the issue expected). It has no `operation_id`.
- `mark_pending` (`record.py:632`) writes `**asdict(ctx)` and sets no `operation_id`; `_new_entry` starts it at `None` (`record.py:566`).
- The store loader accepts an `operation_id` in any state (`record.py:205`, `valid_operation_id`), so a `pending` entry holding an id needs no schema change, but a new field on `PendingContext` and a change to `mark_pending` are needed. The `SCHEMA_VERSION` question is open: the field already exists, so it probably stays the same.
- `mark_unknown` (`record.py:693`) overwrites `operation_id` with the value it is given. With a watcher-made id it must keep the saved id when the outcome carries none, or the whole benefit is lost. This is the one place where a careless change loses the id.

### F3 (medium) The replay path assumes an id Orca issued

- `retry_due` (`record.py:716`) returns `retry_no_id` for a missing id and `retry_id_unusable` unless the id matches `_ORCA_ID = ^\d{13}-[0-9a-f]{32}$` (`record.py:524`). A watcher-made id in that same format passes unchanged, so the replay side needs no change for the format.
- `RETRY_MAX_AGE` is 24 h from `pending_at` (`record.py:522`). Orca's own limits are `AGENT_SESSION_MAX_NEW_OPERATION_AGE_MS` 24 h and `AGENT_SESSION_OPERATION_FUTURE_SKEW_MS` 5 min (`shared/agent-session-host-authority.js:32-35`): the timestamp inside the id is checked by the host. A watcher-made id must carry the current time in milliseconds taken from a clock close to the host's, and a replay must stay inside the window counted from that timestamp, not from `pending_at`. The issue does not mention these limits.
- The replay gate stays closed (`AUTO_RETRY_ALLOWED = False`, `launch.py:124`; coupling test `tests/issue_watch/test_auto_retry_gate.py`). The gate needs recorded PASS lines for U1, U2 and U9. U9 is `NOT RUN`.

### F4 (medium) Orca contract points the issue lists as unverified

| Point from the issue | State on integration and in the installed Orca source |
|---|---|
| Orca admits an id the client made as a new operation | Observed once: live test U4 (2026-12-02) "ADMITTED-AS-NEW sessions 2 -> 3" for a well-formed id Orca had never seen. A hand replay, not a watcher first launch, and it says nothing about whether this is a supported contract. |
| Host refuses a replay with different parameters | Verified: U12, `agent_session_operation_conflict`, sessions 2 -> 2. |
| First-send refusals are classed `unknown` once marked as a replay | Source only: `shared/agent-launch-replay-refusal.js` returns `unknown` when `replayed` is true for unsupported and reservation-taken refusals. `cli/agent-launch-request.js:102` passes `replayed: launch.operationId !== undefined`. Not run live. |
| A host without replay support refuses locally before any call | Source only: `cli/agent-launch-request.js:80-83` throws `agent_session_operation_unknown` ("This host cannot replay the earlier launch"). Not run live. |
| A kill at 120 s followed by a replay of the same id gives one session | Not run. This is the central check in the issue's "Done when" (2). |

Consequence worth planning for: `OP_UNKNOWN_TEXT` (`launch.py`, `agent_session_operation_unknown`) already maps to an `unknown` outcome (`outcome_of`). With a watcher-made id on a host without replay support, every first launch would end `unknown`. The id would then be known and replay could still be wrong. The first-launch change needs a capability check or a safe fallback to today's argv.

### F5 (info) Sub-systems touched

1. `launch.py`: new `first_launch_argv` or a parameter on `launch_argv`; an id maker; the `OrcaLauncher.launch` signature and the `Launcher` protocol (`launch.py:442-445`) both change, and so do the fakes in `tests/issue_watch/`.
2. `record.py`: `PendingContext`, `mark_pending`, `mark_unknown`, `retry_due`, with the store schema docs in `docs/designs/issue-watcher-setup.md`.
3. `cycle.py`: `_launch` (ordering of save and call, the `budget_exhausted` undo at the 120 s cut-off, which must also drop the saved id), `_remember_prompt`, the dry run (no id made), and the operator `status` print at `cycle.py:2417-2445`.
4. Orca (outside the repository): a controlled live test on a separately approved disposable issue, and an owner decision in chat.

## Risks

- A wrong order of save and call. The id must be durable before Orca is called (`self._save()` at `cycle.py:1920` is already before the call, which is the right place).
- A watcher-made id sent on a first launch changes the failure classes for every launch, not only for timeouts (F4, row 3). That is why the issue says to hold it until W11 is proven.
- Orca could change the id contract in a later release. The installed files date from 2026-11-26; the live test must be re-run after an Orca update.
- Real cost of the live test: one or more real Orca sessions on a disposable issue, which needs a separate approval (the issue says so).

## Recommendations

1. Treat the live test as the first work item and the code as the second; the owner's build-or-drop decision comes between them (matches "Done when").
2. Before any design, wait for or schedule U9 (needs the Orca restart that the owner has said waits for the end of all work), because the issue's own pick-up note ties this issue to the W11 live test.
3. In the design, make `mark_unknown` keep a saved id when the outcome has none, make the id maker take its time from a stated clock, and add a capability fallback for hosts without replay.
4. Re-point the design references: the paths in the issue to `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/...` no longer exist (the `issue-819` worktree is gone); the shipped W11 text is in `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md` and `docs/designs/issue-watcher-live-test.md` on integration.
