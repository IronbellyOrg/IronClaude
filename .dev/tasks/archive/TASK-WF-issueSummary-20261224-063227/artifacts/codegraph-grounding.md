# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T06:36:47Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1701
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1701
- access: mcp
- note: the status answer reports unresolved references from an interrupted index run, so some caller edges are missing; callers below were found with Grep and read in the source

## Resolved symbols

- decide, refusal_line, parse_summary_header, is_generated_artifact: src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
- check_command, capture_command, _refusal, _capture: src/superclaude/cli/evidence/cli.py
- _pieces, _cut_run, sanitize, redact: src/superclaude/cli/evidence/secrets.py
- Capture.publish, Capture._recover: src/superclaude/cli/evidence/spool.py

## Dependents

- decide: cli.py `_refusal`; vcs_plan.py `_bulky_lines`; tests/evidence/conftest.py
- refusal_line: cli.py `_refusal`; vcs_plan.py `_bulky_lines`
- _pieces: secrets.py `sanitize`; sanitize is used by spool.py `Capture.sanitize` and secrets.py `redact`
- retry.md diff command: tests/skills/test_implement_evidence.py `_retry`

## Pre-check

- Task 1: files and symbols exist; dependents above are real and named in the task.
- Task 2: files exist; `check_command` resolves; the Check section exists in refs/evidence.md.
- Task 3: files exist; the diff command is in retry.md step 2; `publish` and `_recover` resolve.
- Task 4: files and symbols exist; no unnamed dependent of the touched symbols found.
