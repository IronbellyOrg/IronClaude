# Codegraph grounding

## Run state

index_state: absent
checked_at: 2026-12-02T05:50:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1057
access: none
tokens: graph:unlisted, graph:absent (the codegraph server disconnected during the run; `codegraph_status` was never listed). Grep, Glob and Read did every lookup.

## Resolved symbols

Read directly in `src/superclaude/cli/issue_watch/launch.py` (PROMPT_PATTERN, STAGE_OF_STATUS, build_claim_prompt, launch_argv), `predicates.py` (ALLOWED_STATUSES, project_check, implement_source_check), `cycle.py` (_observe, _implement_gate, _revalidate, retry listing), `audit.py` (REASON_TABLE), `src/superclaude/cli/issue_pipeline/complete.py` (END_STATUS, STAGE_MOVES, advance) and `claim_status.py` (STATUS_WORDS).

## Dependents

- `ALLOWED_STATUSES`: `predicates.project_check`, `claim_status.STATUS_WORDS`, `complete.py:443`, `tests/issue_pipeline/test_complete.py:157,165` (key order of END_STATUS must equal it).
- `PROMPT_PATTERN`: `launch.launch_argv`, `cycle.py:1637`, `tests/commands/test_issue_command.py:139,160`, `tests/issue_watch/test_launch.py:81,121,1007-1010` (unchanged by the plan).
- `_implement_gate`: `cycle.py:1113`, `:1168` only.

## Pre-check

Every file named by tasks 1 to 9 exists; every named symbol resolves; no dependent of the touched symbols is missing from a task. One lead: whether `WORKER-CONTRACT.md` has a plugin mirror is not confirmed (task 6 runs `make verify-sync`).
