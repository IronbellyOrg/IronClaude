# Codegraph grounding

## Run state

- index_state: stale
- note: the readiness check of this run was taken at 2026-12-24T06:36:47Z (fresh then); the branch has since been brought up to origin/integration, so graph rows are leads only. Callers below were confirmed with Grep and Read.
- token: graph:stale
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1701

## Resolved symbols

- decide, refusal_line, parse_summary_header, is_generated_artifact: src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
- check_command, capture_command, _refusal, _capture: src/superclaude/cli/evidence/cli.py
- _pieces, _cut_run, sanitize, redact: src/superclaude/cli/evidence/secrets.py
- Capture.publish, Capture._recover: src/superclaude/cli/evidence/spool.py

## Dependents

- decide, refusal_line: cli.py `_refusal`; vcs_plan.py `_bulky_lines`; tests/evidence/conftest.py; tests/vcs/test_stage_plan_bulky_evidence.py
- _pieces: secrets.py `sanitize` only; sanitize is used by spool.py `Capture.sanitize` and secrets.py `redact`
- retry.md diff command: tests/skills/test_implement_evidence.py `_retry`; tests/skills/test_task_workspace_lifecycle.py
- repair wording: SKILL.md, refs/evidence.md, refs/commit-step.md, asserted by tests/skills/test_implement_evidence.py

## Pre-check

- Task 1: files and symbols exist; the planner test sample was read and is named.
- Task 2: the four skill files and their plugin copies exist.
- Task 3: the diff command is in retry.md step 2; the pinned string is at test_task_workspace_lifecycle.py:573.
- Task 4: files and symbols exist; no unnamed dependent of the touched symbols found.
