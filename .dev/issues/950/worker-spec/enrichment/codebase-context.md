# Codebase context for issue 950 (Wave 2A, quality_tier: fallback_1)

Source: direct Read/Bash/Grep scan (codegraph and Augment not used; no `/sc:analyze` call, so no `nested/analyze-<n>/`). Scanned 2026-11-30 in worktree `/home/coder/workspaces/worktrees/IronClaude/issue-950`.

## Facts verified on disk

- `src/superclaude/hooks/hooks.json` (192 lines): event keys SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, SubagentStart. No `Stop` key. `launch-level-guard.sh` is registered under UserPromptSubmit and PreToolUse (timeout 5).
- `src/superclaude/hooks/scripts/launch-level-guard.sh` (832 lines): exit 0 allows, exit 2 blocks, never exit 1. Governs only a session whose valid top-level `session_id` is bound in the store `$HOME/.claude/state/launch-level/sessions/<sid>`; every other session is ordinary. Fails closed for bound sessions. Binding is made by the claim script (`/sc:issue --claim`), not by Orca worker dispatch, so dispatched supervised workers are NOT bound.
- `src/superclaude/cli/install_hooks.py` (616 lines): additive atomic merge into `~/.claude/settings.json`, backup first, framework registrations refreshed by exact command identity. `_FRESHNESS_SCRIPTS` list (`install_hooks.py:42`; this note first said `_SCRIPTS`, corrected after the debate) must contain every `hooks/scripts/*.sh` (checked by `make verify-sync`). `hooks.json` also has `SubagentStart` (`:159`) and `SubagentStop` (`:179`), both left untouched. Comments in that list show the house style: new hooks fail open (exit 0).
- `~/.claude/WORKER-CONTRACT.md`: worker run = session whose prompt carried an Orca preamble with Task ID and Dispatch ID (text only). WC-14: turn ends only after `worker_done`, while blocked in `ask`, or on `consumer_fenced` (S6 handoff exception). WC-12: `check` returning `consumer_fenced` means stop without `worker_done`. Heartbeats are silent while blocked in `ask`. Messages carry no `--to`.
- User-level Orca Stop hook in `~/.claude/settings.json` (line 99, timeout 10): posts to the Orca agent hook port when `ORCA_AGENT_HOOK_PORT`/`ORCA_AGENT_HOOK_TOKEN` are set. Must keep running; Claude Code runs matching Stop hooks in parallel, so ours must not depend on it.

## Machine-readable signals available inside a worker session (observed in this very session)

- Env vars set by Orca: `ORCA_TERMINAL_HANDLE` (the worker's own terminal handle, `term_...`), `ORCA_AGENT_LAUNCH`, `ORCA_AGENT_LAUNCH_TOKEN`, `ORCA_PANE_KEY`, `ORCA_WORKTREE_ID`. These are present in ANY Orca agent terminal, including person-started ones, so by themselves they do not prove "dispatched worker". `CLAUDE_CODE_SESSION_ID` equals the hook payload's `session_id`.
- `orca orchestration dispatch-show --task <task_id> --from <handle> --json` returns the dispatch row: `status` (`dispatched` while live), `assignee_handle`, `consumer_generation`, `completed_at`, `capability_revoked_at`, `depth`, `last_heartbeat_at`. It needs the task ID, which is not in the environment; it takes no `--terminal` flag. `worker-show --dispatch <id>` also exists. No verb found that maps a terminal handle to its live dispatch (UNVERIFIED that none exists; `task-list --json` filtered by assignee is a candidate to test).
- `orca orchestration check --terminal <handle> --json` is how a worker learns `consumer_fenced`, but it consumes/acks mail, so a hook must not call it.
- Dispatch preamble text carries Task ID and Dispatch ID; the Claude Code hook payload includes `transcript_path`, so a hook could find the preamble and any `worker_done` send by reading the transcript (fragile, size-unbounded).
- Claude Code Stop payload: `stop_hook_active`, `last_assistant_message`, `session_id`, `transcript_path`; SubagentStop adds `agent_id`, `agent_type` (accuracy-check.md rows 16-17). Block = JSON `{"decision":"block","reason":...}` or exit 2; 8-consecutive-continuation cap.

## Tests present

`tests/cli/test_install_hooks.py` (coexistence, idempotence) and `tests/cli/test_verify_sync_hooks.py` exist and must be extended for any new script.

## Gaps this scan did not close

- Whether a single Orca call maps terminal handle to task/dispatch id (needed for a trustworthy identity without transcript parsing).
- Whether a `worker_done` is visible in Orca state after send (dispatch `status` / `completed_at` appear to be the signal; not observed after completion here).
- Live Claude Code behaviour of a Stop hook under Orca (no live test was run).
