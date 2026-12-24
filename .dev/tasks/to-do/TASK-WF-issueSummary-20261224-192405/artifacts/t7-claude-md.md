# CLAUDE.md: the two changed sentences (issue 1689, task 7)

Section: "ABSOLUTE RULE: Never Stage or Commit `.claude/` Contents".

The pull request body must quote the owner's words "1689 - yes", chat, 2026-12-24, relayed by the
coordinator, beside these two changes.

## Sentence 1 (line 18)

Old:

> The ONLY tracked file under `.claude/` is `.claude/settings.json` (project hook + permission registrations, not auto-generated).

New:

> Tracked there: only `.claude/settings.json` (hooks, permissions) and the `.claude/cache/` paths `.gitignore` excepts.

## Sentence 2 (the "Rationale" line, line 31)

Old:

> The gitignore (`.claude/` + `!.claude/settings.json`) and the pre-commit `verify-sync` local hook enforce this together — but neither catches `git add -f` or hand-edited paste-ready commands.

New:

> `.gitignore` and the pre-commit `block-claude-generated-mirrors` hook enforce this (CI runs `make verify-sync`), but neither checks paste-ready commands.
