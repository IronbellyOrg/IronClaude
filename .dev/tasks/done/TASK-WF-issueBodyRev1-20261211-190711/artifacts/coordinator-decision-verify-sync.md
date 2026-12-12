# Coordinator decision: the `make verify-sync` gap in Task 6 of issue 1305

Recorded 2026-12-11 by the worker, from a cross-session message of COORD-Ironclaude (the coordinator).

This is a coordinator decision. It is not an owner Ruling and is not a ledger `Ruling:` line (the coordinator said so itself). The coordinator gave it under the owner's standing order of 2026-12-03 that the coordinator decides small low-risk steps itself.

## What the coordinator decided

Accept the gap for Task 6: `make verify-sync` exits 2 in this worktree. Do not move or delete the 9 files. Record the gap as accepted, naming the files and the reason. Finish the run.

## The gap

`make verify-sync` prints these lines and exits 2 (the `make sync-dev` run just before it passed, and the Hooks section of the check is clean, so the changed script is in sync):

- MISSING in src/superclaude/agents/: business-panel-experts.md
- MISSING in src/superclaude/agents/: frontend-architect.md
- MISSING in src/superclaude/agents/: learning-guide.md
- MISSING in src/superclaude/agents/: rf-analyst.md
- MISSING in src/superclaude/agents/: rf-assembler.md
- MISSING in src/superclaude/agents/: rf-task-builder.md
- MISSING in src/superclaude/agents/: rf-task-executor.md
- MISSING in src/superclaude/agents/: rf-task-researcher.md
- MISSING in src/superclaude/agents/: rf-team-lead.md

The files sit in `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.claude/agents/`, which is gitignored (`.gitignore:127`), and are dated 2026-12-03, before this build.

## The coordinator's reasons (checked by the coordinator)

- The 9 agents were removed from `src/` on purpose (commits 04fd05b75 for issue 1188, 4eeed2688 and 068075027 for issue 572).
- `make sync-dev` copies files into `.claude/` but never deletes the copies left behind, so the 9 sit in the gitignored `.claude/agents/`.
- `make verify-sync` fails the same way in the Coordinator worktree, so the drift exists outside this change.
- None of those files is tracked.

## Effect on the plan

Task 6 acceptance check 2 ("`make verify-sync` and `make lint` exit 0") is met for `make lint` and not met for `make verify-sync`. Nothing in the changed files causes the failure.

## Update, 2026-12-11 20:13Z: the owner's words, and the gap is closed

The coordinator relayed the owner's words, typed in the coordinator's session at 20:12Z: "1. Accept the failed check for the 1305 build ... yes to both" (the owner answering the coordinator's question 1, which named the `make verify-sync` failure on the 9 leftover agent files for Task 6; the second yes was to cleaning up the 9 files).

The coordinator then moved the 9 files out of `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.claude/agents/` to `/home/coder/backups/leftover-agents-20261211/issue-950-wp/` (outside the repos). The worker did not touch them.

Rerun by the worker after the move, saved as `./artifacts/t6-make.log`: `make sync-dev` rc 0, `make verify-sync` rc 0 ("All components in sync."), `make lint` rc 0. The acceptance check "`make verify-sync` and `make lint` exit 0" is therefore met as written, and no `Ruling:` line is needed for Task 6: the ledger has no `blocked` record for it, and a Ruling covers only a task completed with an unmet check.
