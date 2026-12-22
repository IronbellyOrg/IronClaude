# Codegraph grounding

## Run state

- index_state: stale (130570 unresolved references from an interrupted index run; recorded by `codegraph_status` at the start of this session)
- checked_at: 2026-12-22T02:28:50Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1215
- access: none used; token `graph:stale`. Every lookup below used the Grep, Glob and Read floor.

## Resolved symbols

- `_origin_repository` is defined at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` line 1888 (Read; body 1888-1900) and in its plugin twin at the same line.
- `_gate_record` is defined at the same file line 1903 (body 1903-1944) and in the plugin twin.
- `publish_ok_record` is defined at `src/superclaude/cli/issue_pipeline/approval_record.py` line 476; the `publish-ok` command is at `src/superclaude/cli/issue_pipeline/cli.py` line 442 (`--repo` option at lines 455-460).
- Tests: `tests/skills/test_plan_gate.py` (existing repository tests at lines 604-675), `tests/skills/test_plan_gate_record_schema.py`, `tests/skills/test_worker_contract.py` (pins at lines 3443 and 7398-7409), `tests/issue_pipeline/test_publish_ok.py`, `tests/skills/test_workflow_remediation.py` (twin test at lines 2974-2978).

## Dependents

- `_origin_repository` has one caller, `_gate_record` (line 1928 in both copies); `_gate_record` has one caller, `gate` (line 1984 in both copies). Source: Grep `(^|[^A-Za-z0-9_$])(_origin_repository|_gate_record)\s*\(` over `*.py`, `*.sh`, `*.md` (4 hits, all in the two `remediate.py` copies). The impact report is `.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/impact/impact.md` (status partial, advisory).
- Callers of the `remediate.py gate` command: the launch prompt template step (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` line 54) and `/sc:pr-submit` Wave 0 (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 325). Neither changes.
- Wording that feeds the writer: `src/superclaude/core/WORKER-CONTRACT.md` line 491 and the `--repo` help at `cli.py` lines 455-460.

## Pre-check

Checked 2026-12-22T02:31:19Z with Glob, Grep and Read (index stale, so no graph rows):

- All 11 files the tasks name exist (both `remediate.py` copies, `cli.py`, `approval_record.py`, `WORKER-CONTRACT.md`, and the five test files plus `test_plan_gate_head.py`); the two `remediate.py` copies are byte-identical now.
- The helpers Task 1 names exist in `tests/skills/test_plan_gate.py`: `git` (line 41), `make_repo` (49), `write_pkg` (69), `head_of` (445), `write_record` (449), `with_record` (481).
- `_origin_repository` and `_gate_record` resolve at lines 1888 and 1903 of both copies; their only callers are `_gate_record` (line 1928) and `gate` (line 1984).
- Dependents no task names: `tests/skills/test_plan_gate_head.py` (adjacent head-binding tests; covered by the Task 2 criterion that existing gate tests pass unchanged). None else found.
- Tokens: `graph:stale`.
