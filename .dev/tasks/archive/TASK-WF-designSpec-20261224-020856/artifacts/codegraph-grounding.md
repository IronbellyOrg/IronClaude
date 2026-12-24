# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T02:09:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1728
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1728
- access mode: MCP

## Resolved symbols

Paths under `src/superclaude/skills/sc-issue-protocol/scripts/`; located with Grep and confirmed by reading.

- `fetch_candidates.py:142` `index_line(record) -> str`
- `origin_repo.py:156` `read_origin() -> str`, raises `ClaimError` (`origin_repo.py:77`)
- `comment_scan.py:36` `kinds_found(text) -> list[str]`
- `merge_related_issues.py:68` `parse(text)`, `merge_related_issues.py:96` `_cells(row)`
- `jev_trial.py`: does not exist

## Dependents

All reused symbols are imported unchanged, so their callers are unaffected. The changed text files have test readers:

- `SKILL.md`: `tests/skills/test_issue_protocol.py:158` requires every script on disk to be named in it and every named path to exist; the same file caps it below 500 lines.
- `refs/create.md`: read by `tests/skills/test_issue_create_kinds.py`, `test_issue_create_question_scenarios.py`, `test_issue_judge_agents.py`, `test_issue_protocol.py`, `test_issue_estimate_constants.py`.

## Pre-check

- Tasks checked: 7. Existing files named by tasks are present; the two new files are absent, as expected.
- Symbols named by tasks resolve (table above). No existing symbol changes, so there is no untasked dependent.
- Other tests that read `SKILL.md` (for example `test_issue_estimate_filter.py:1037`) are covered by the full run in Task 7.
