# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T15:01:58Z (the one readiness check of this run; this package is the regeneration of the same run, which wrote no tracked source file in between, so the check was not repeated)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- access: mcp for the first package; Grep and Read for the two symbols added in this package
- tokens: none

## Resolved symbols

This plan adds new files only, all under `.dev/eval-workspaces/exp-find-then-disprove/`, which does not exist yet (checked with `ls`). It changes no existing symbol.

| Thing the source names | Where it is | How it was confirmed |
|---|---|---|
| The four answer names of today's review (`amiss`, `false`, `harm`, `constraint`) | `src/superclaude/skills/sc-implement-protocol/refs/qa.md:335-344` | Read (line 344 holds `chk=<amiss,false,harm,constraint as y/n>`) |
| The nine-word scan `scan_text` | `src/superclaude/cli/review/safety_route.py:63-84` | Read; a probe run showed no hit for a plain sentence and one hit for a data-loss sentence |
| The secret pattern set: `redact(text) -> str` | `src/superclaude/cli/evidence/secrets.py:238` | Read; a probe run showed plain diff text comes back unchanged and a token-shaped value comes back changed |
| Other secret pattern sets, not used | `_SECRET_PATTERNS` in `src/superclaude/cli/audit/credential_scanner.py:18` (a private name) | Read |
| Default test paths | `pyproject.toml:103` (`testpaths = ["tests"]`) | Grep |
| The `private/` ignore rule | `.gitignore:171` | Grep |
| The folder is not ignored by version control | `git check-ignore` on two paths in the folder printed nothing | Bash |

## Dependents

No existing file imports from the new folder. The new code imports two existing functions, unchanged: `scan_text` (Task 7) and `redact` (Task 6). Neither is edited, so nothing that depends on them is touched.

## Pre-check

- Files named by tasks that must already exist: `.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md` (481 lines) and `design-spec.md` (167 lines) for Task 1; `src/superclaude/skills/sc-implement-protocol/refs/qa.md` for Task 3; `src/superclaude/cli/evidence/secrets.py` for Task 6; `src/superclaude/cli/review/safety_route.py` for Task 7; `pyproject.toml:103` for the Constraints. All exist.
- Files named by tasks that must not exist yet: everything under `.dev/eval-workspaces/exp-find-then-disprove/` (the directory is absent).
- Symbols touched: none existing. Dependents left unnamed by a task: none found.
- Count: 8 tasks checked, 0 unresolved names. Plan: `./TASK-WF-subIssue1873Part-20261225-155532.md`.
