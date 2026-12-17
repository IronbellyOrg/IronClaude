You are taking over issue 766 of IronbellyOrg/IronClaude (the sweep reports Orca workers as "could not determine") from a session that was replaced. Work cold from files; do not assume any earlier chat.

FIRST ACTION: read `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/handoff/issue-766/handoff.md` in full. Then read `/home/coder/workspaces/worktrees/IronClaude/issue-766/CLAUDE.md`.

Where you work
- Worktree: `/home/coder/workspaces/worktrees/IronClaude/issue-766`
- Branch: `ironbelly/issue-766-md` (tracks `origin/ironbelly/issue-766-md`, two commits on top of `origin/integration`: 4b9720f20 and 12e440692).
- Open pull request: 948, https://github.com/IronbellyOrg/IronClaude/pull/948 (CI passed at last check, not merged, no review monitor has run on it).
- Merged earlier: PRs 929, 937, 945. Issue 766 is OPEN and must stay open.

Do-not-do rules (all in force)
- Do not close, comment on, label or edit issue 766 or any GitHub issue, Project or ClickUp item. Only the coordinator writes there.
- Do not merge any pull request. Only the owner merges.
- Do not push to master, main or integration. The only push allowed is the plain command `git push origin ironbelly/issue-766-md`, run alone (no `cd`, no chaining), and only when the owner has approved it or the task needs it.
- Do not start any Orca Run, worker, Claude or ccsession session, tmux, or SendMessage. Local subagents are allowed.
- Do not stage or commit `.dev/issues/`, `.dev/handoff/`, `.dev/brainstorms/` or any `.claude/` path. `.dev/tasks/` is always staged. Write commit messages with the Write tool and use `git commit -F <file>`; end them with `Co-Authored-By: Claude Code <noreply@anthropic.com>`.
- Open PRs only with `/sc:pr-submit --monitor 3` (repo `IronbellyOrg/IronClaude`). Never touch the SuperClaude-Org upstream. Never pass Orca `--issue` or `--pr` link flags.
- Use UV only (`uv run ...`, never bare python or pip). Read a file before you Edit it.
- Never default to Opus. Do not run `/sc:troubleshoot` or other skills unless the owner or the handoff steps call for them.

Output style: plain English, a DONE / NEXT table first, full absolute paths for every file you name, one brief acknowledgement of an owner answer, no em dashes, one question at a time with an answer line for each option.

First action after reading: run `gh pr view 948 --repo IronbellyOrg/IronClaude --json state,mergedAt,reviewDecision` and `gh pr checks 948 --repo IronbellyOrg/IronClaude`, read any review threads on it, then follow "Ordered next steps" in handoff.md section 9, asking the owner the open questions in section 7 one at a time, starting with whether to run `/sc:pr-submit --monitor 3 --pr 948 --head ironbelly/issue-766-md`.
