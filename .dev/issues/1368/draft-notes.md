# Draft notes

## New material

- Safety requirement to preserve dirty files and divergent branches and report blocked updates: delegation instructions; `/usr/local/bin/coordinator-ensure` lines 2-4.
- Existing scheduled job runs every five minutes and the installed script creates worktrees and sessions while leaving existing coordinators alone: `crontab -l`; `/usr/local/bin/coordinator-ensure` lines 2-17, 24.
- Cleanup command and script are distinct from the proposed update: `src/superclaude/commands/worktrees.md` lines 13-21; `scripts/worktree_cleanup.py` lines 7-21.
- Production branch and pull request base differ: `CLAUDE.md` lines 128-135. The requested update target is unchanged.
- Local branch and local tracking-ref counts: `git branch --show-current` and `git rev-list --count HEAD..origin/integration` and `git rev-list --count HEAD..origin/master`; remote freshness was not checked.
- Codegraph status and fallback search limitations: `codegraph status`; tool list; Grep of `src/superclaude` for `coordinator-ensure`.
- Related issues and their closed states: `related-issues.md` lines 7-8.
- Priority is Medium for a planned feature: `~/.claude/skills/sc-issue-protocol/refs/create.md` lines 90-99.
- Assumption: implementation ownership may be in the workspace template; its source and deployment need verification before implementation.
- Assumption: fewer than 200 changed lines after the owning source is identified; initially only the named IronClaude cleanup files are allowed for investigation, and the owner must approve the implementation scope.
- Assumption: the owning implementation should have tests covering clean updates, existing and new workspaces, dirty worktrees and divergence, including a test that fails before the change.
- Assumption: IronClaude changes use `uv run pytest`, `make lint`, and `make verify-sync`; another owning repo needs its own equivalent gates.
- Proposed workflow, blocked-update drawback, and revert rollback: `~/.claude/skills/sc-issue-protocol/refs/create.md` lines 78-86.

## Contradictions

None
