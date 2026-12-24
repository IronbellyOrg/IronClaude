# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T02:09:40Z
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1728

## Resolved symbols

- Same as the replaced plan: `index_line` fetch_candidates.py:142, `read_origin` origin_repo.py:156, `kinds_found` comment_scan.py:36, `parse` and `_cells` merge_related_issues.py:68,96.

## Dependents

- No existing symbol changes. `tests/skills/test_issue_protocol.py:3582-3590` pins the Waves 1, 1a and 1b sections of `refs/create.md` by hash.

## Pre-check

- Tasks checked: 7; existing files named are present; the two new files are absent.
- A new section before Wave 1c was tried on a throwaway copy: the issue tests failed the same 9 cases with and without it (files missing from the copy), so it adds no failure. `test_issue_research_runner.py` was left out of that run.
