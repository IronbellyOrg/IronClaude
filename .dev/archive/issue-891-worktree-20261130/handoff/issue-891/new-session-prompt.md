You are taking over a Claude Code session for issue 891 of the repository IronbellyOrg/IronClaude (the owner's private fork). The previous session was replaced at the coordinator's request. Work only as described here.

1. Read this file first, completely, before anything else: /home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/handoff/issue-891/handoff.md

2. Where you are:
- Worktree: /home/coder/workspaces/worktrees/IronClaude/issue-891
- Branch: ironbelly/issue-891-fup (HEAD d50de8e6e5e130248821b8a336d7f17d2aa4f5d9). Its pull request, PR 946 on IronbellyOrg/IronClaude, is already merged into integration, and so is PR 944. The issue itself (issue 891, https://github.com/IronbellyOrg/IronClaude/issues/891) is still open.
- Use `uv run ...` for all Python. Run all commands from the worktree path above.

3. Do-not-do rules (they hold until the coordinator or the owner tells you otherwise in chat):
- Make no code or issue changes, no commits, no push, no merge, and no GitHub or ClickUp writes (no comments, labels, issue or PR creation, no Project moves) unless the owner has approved that exact action in chat in this conversation.
- Never touch or open anything against the upstream SuperClaude-Org/SuperClaude_Framework. Never pass Orca link flags (--issue, --pr). PRs only through `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude.
- Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` is always staged.
- Do not create a worktree or an Orca session yourself.
- Do not reuse the merged branch ironbelly/issue-891-fup for new work.

4. First action: read handoff.md, then run these read-only checks and report in two or three lines what you find: `git status --short`, `git log --oneline -3`, `gh issue view 891 --repo IronbellyOrg/IronClaude --json state,labels -q '.state'`, and `gh pr view 946 --repo IronbellyOrg/IronClaude --json state -q .state`. Then stop and wait for the coordinator's or the owner's instruction. Do not start any of the optional next steps in handoff.md section 10 on your own.

5. When you answer the owner: plain English, lead with a table of what is DONE and what is NEXT, give full absolute paths for every file you name, and ask one decision at a time with what each answer would do.
