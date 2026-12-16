# Documentation Context Card

## Release context
- Owner requirement R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`): one standing coordinator per project, `COORD-<RepoName>`, in the `Coordinator` worktree (Coder issue 516).
- Gap audit `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` (lines 103, 235, 1868-1876): Coder 531 (open) wants a restart to resume the saved coordinator instead of starting fresh; Coder PR 553 (merged 2026-11-27, fix for Coder 552) only logs a warning when two or more sessions are connected; how the script tells a coordinator from a claim tab is unresolved.
- No PRD, design or release note for coordinator-ensure exists in the Coder repo.

## Architectural docs consulted
- `/usr/local/bin/coordinator-ensure:16-20, 24` (same text on Coder main): start a missing session only after 600 s, "after a workspace restart Orca may reopen the old tab itself"; more than one connected session is logged as a warning and nothing is started. CAUTION: currency unknown.
- `docs/user-guide/ccsession.md:108`: "When Orca relaunches a tab after a workspace restart, the tab reopens the session it ran instead of asking." CAUTION: currency unknown; does not say when the relaunch happens.
- `~/.claude/WORKER-CONTRACT.md:401`: wake-up behaviour left open; `~/.claude/skills/sc-coordinator-protocol/refs/wake.md:3` is a placeholder. No document says how a coordinator arms its wake cron.
- Coder test-82 (main only) checks one launch with a fake orca and "restart: no duplicate sessions (issue 552)"; no real Orca restore is exercised.
- The local Coder checkout `/home/coder/workspaces/Coder` is older than main and lacks the script and test.

## Restrictions / decisions that constrain the fix
- `~/.claude/WORKER-CONTRACT.md:431`: "Each project (repository) has one coordinator".
- `/usr/local/bin/coordinator-ensure:125`: extras are logged, "close the extras by hand"; no automatic close.
- `~/.claude/WORKER-CONTRACT.md:326`: the coordinator never uses the terminal close command (except the post-merge finish order).
- `~/.claude/WORKER-CONTRACT.md:103`: after restart or resume the coordinator rebinds with `run-current` / `run-use`.
- Owner memory `orca-restart-only-when-all-work-done.md:11`: "We restart once all work is done. Stop asking me about that."

## Re-frame signals
- The design assumes Orca reopens old coordinator tabs within 600 s of boot; when it reopens them later (or a person reopens them), the cron launch and the reopened tabs are both live, and the script only logs it.
- Coder 531 (resume instead of fresh start) and Coder 552 (duplicate sessions, follow-up of 516) are the open issues that own this behaviour.
- Each live coordinator session carries its own session-only wake cron, so duplicates repeat the same wake messages.

<!-- provenance: carried unchanged from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/doc-context.md (prior run of the same symptom, 2026-12-15T14:11Z to 14:18Z, written by the Coordinator session). Not re-dispatched in this run; script line citations spot-checked against /usr/local/bin/coordinator-ensure on 2026-12-15T15:03Z. -->
