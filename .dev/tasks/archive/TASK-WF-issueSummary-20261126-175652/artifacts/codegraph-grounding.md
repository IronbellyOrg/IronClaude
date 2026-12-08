# Codegraph grounding: TASK-WF-issueSummary-20261126-175652

## Run state

- index_state: stale
- checked_at: 2026-11-26T17:57:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891
- access: none (CLI `codegraph status` answered "The last index run never finished ... the index is truncated"; MCP `codegraph_status` was not listed; the codegraph server later disconnected)
- tokens: graph:stale, graph:unlisted
- floor used: Grep, Glob and Read for every lookup below.

## Resolved symbols

Read directly from the files (line numbers read on 2026-11-26):

- `src/superclaude/cli/issue_watch/predicates.py:300` `ALLOWED_STATUSES = ("Research", "Spec", "Plan", "Debug")`; `project_check` at 303; `ProjectItem(is_archived, project_id, status_name, pipeline_name)` at 121.
- `src/superclaude/cli/issue_watch/launch.py:33` `PROMPT_PATTERN`; `:40` `STAGE_OF_STATUS`; `:48` `GOVERNED_LEVELS_ALLOWED = True` (the issue summary says False; the file says True since the 2026-11-25 reviewed commit); `:63` `PIPELINE_ARGS`; `:120` `build_claim_prompt`.
- `src/superclaude/cli/issue_watch/cycle.py`: `_examine` at 976 (`state in ("claimed", "pending")` raises `already_dispatched` at 981), `project_check` calls at 1025 and 1096, `_revalidate` at 1055, `build_claim_prompt` call at 1149, `PROMPT_PATTERN` use at 1449, `_commit_store` at 1223.
- `src/superclaude/cli/issue_watch/record.py`: `SCHEMA_VERSION = 1` (31), `ENTRY_STATES` (34), `MIGRATIONS` (247), `mark_claimed` (654), `set_considered` (738), `init_state` (753).
- `src/superclaude/cli/issue_pipeline/complete.py`: `END_STATUS` (55), `result_marker` (130), `_select` (260), `complete` (346), `MOVE_MUTATION` (123).
- `src/superclaude/cli/issue_pipeline/brief.py:19` `STAGES = ("research", "spec", "plan", "debug")`; `build` at 52.
- `src/superclaude/cli/issue_pipeline/cli.py:226` `complete` command.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:757` `STAGES`; `render_prompt` at 760; `--stage` choices at 1918.
- `src/superclaude/core/WORKER-CONTRACT.md:292` to `303` "Issue pipeline duties".

## Dependents

- `ALLOWED_STATUSES`: `cycle.py` (via `project_check`), `complete.py` (import at line 39, check at 409), `tests/issue_pipeline/test_complete.py:157,165`, `tests/issue_watch/test_predicates.py:479-491`, `test_cycle.py:2779`, `test_cli.py:993`, `test_launch.py:72`.
- `STAGE_OF_STATUS` / `build_claim_prompt`: `cycle.py:1149`; tests `test_launch.py`, `tests/commands/test_issue_command.py:131,152`.
- `PROMPT_PATTERN`: `launch.launch_argv`, `cycle.py:1449`, `first_run.py` (gate text only), tests above.
- `GOVERNED_LEVELS_ALLOWED`: `cycle.py:1032`, `first_run.py:218`, `tests/hooks/test_launch_level_observations.py`.
- `END_STATUS`: `complete.py` only, plus `test_complete.py:164` which pins its keys to `ALLOWED_STATUSES`.
- `brief.STAGES`: `brief.build`, `tests/issue_pipeline/test_brief.py`, `worker-brief.txt`.

## Pre-check

Checked 2026-11-26 after the gate passed, with `test -e` on every path the plan names and Grep on the symbols:

- Files named by Tasks 1 to 13: all exist (0 missing).
- Symbols resolved: `ALLOWED_STATUSES`, `STAGE_OF_STATUS`, `PROMPT_PATTERN`, `END_STATUS`, `result_marker`, `MOVE_MUTATION`, `_items`, `_select`, `init_state`, `set_considered`, `mark_claimed`, `render_prompt`, `STAGES` (two modules): all found.
- Fixed during the check: Task 3 named a non-existent `_new_doc`; it now names `init_state`.
- Dependents of touched symbols that no task names: none found by Grep. `src/superclaude/cli/issue_watch/first_run.py:218` reads `GOVERNED_LEVELS_ALLOWED` only and needs no change. Unverified: the exact assertion lines in `test_cycle.py`, `test_launch.py` and the other tests that pin `SCHEMA_VERSION` or the Status list; the executor re-finds them.
