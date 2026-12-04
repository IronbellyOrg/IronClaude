# Codegraph grounding: TASK-WF-designSpec-20261204-055333

## Run state

- index_state: fresh
- checked_at: 2026-12-04T05:54:16Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-770
- access: mcp (lookup tools listed)
- tokens: none (an earlier init was still running at 05:13 and had ended before this check; status reported 0 added, 0 modified, 0 removed)
- note: the status of `.dev/` files is not tracked by the index (markdown and new package files are not indexed); rows about them are not used.

## Resolved symbols

| Symbol | Location | How resolved |
|---|---|---|
| `_read_prompts` | `src/superclaude/cli/issue_watch/cycle.py:1993` | file outline, then Read of 1980-2170 |
| `PROMPTS_FILE` | `src/superclaude/cli/issue_watch/cycle.py:1985` | Read |
| `prompt_allowed`, `PROMPT_PATTERN`, `NO_STAGE_PROMPT_PATTERN` | `src/superclaude/cli/issue_watch/launch.py:33-52` | Read |
| `normalize_level`, `_STAGE_LINE`, `_LEVEL_LINE`, `MAX_BYTES`, `check_next_steps`, `check_bytes` | `src/superclaude/cli/issue_pipeline/stage_steps.py:36-149` | file outline, Read of 66-85 |
| `adopt_show`, `adopt_create`, `ApprovalError`, `_read_row` | `src/superclaude/cli/issue_pipeline/approval_record.py:206-307` | file outline, Read |
| `FileStore.load`, `Entry`, `StoreDoc`, `StoreError` | `src/superclaude/cli/issue_watch/record.py:72-443` | file outline, Read |
| `load_config`, `ConfigError` | `src/superclaude/cli/issue_watch/cycle.py:208` | search, Read |
| `format_utc` | `src/superclaude/cli/issue_watch/predicates.py:53` | search |
| `claim_status_command`, `handoff_show_command`, `_config_for_repo`, `_DEFAULT_CONFIG`, `issue_pipeline_group` | `src/superclaude/cli/issue_pipeline/cli.py:65, 324, 722, 719, 877` | file outline, Read |
| contract bullets `Adopt from sources`, `Completion`, `Stage progress`, `Wake order` | `src/superclaude/core/WORKER-CONTRACT.md:420, 445, 454, 453` | Read |
| status-pipelines design wake-order bullet and completion sentence | `docs/designs/issue-watcher-status-pipelines.md:197, 91` | grep, Read |
| closeout route sentence | `docs/designs/issue-closeout-coordinator-route.md:34` | grep, Read |

## Dependents

| Touched symbol | Dependents (call sites confirmed by Read unless marked def-line) | Task naming them |
|---|---|---|
| `_read_prompts` (renamed) | `_remember_prompt` (`cycle.py:2008`), `status_report` (`cycle.py:2128`); no test references the name | Task 1 |
| `prompt_allowed` (read, not changed) | `launch_argv` (`launch.py:214`), `status_report`, `_replay` (`cycle.py:1742`), four `test_1057_*` tests in `tests/issue_watch/test_launch.py` (def-line) | Task 2 |
| `normalize_level`, `_STAGE_LINE`, `_LEVEL_LINE` (read, not changed) | `check_next_steps` (`stage_steps.py:106`, def-line), `check_bytes` (`:149`, def-line), about 18 tests in `tests/issue_pipeline/test_stage_steps.py`, `src/superclaude/cli/sweep/classify.py` imports the module | Task 3 |
| `issue_pipeline_group` (verb added) | `src/superclaude/cli/main.py`, `tests/cli/test_issue_pipeline_registered.py`, many `tests/issue_pipeline/*` CLI tests (impact depth 2, 145 symbols, all unaffected by an added command) | Task 6 |
| Wake order bullet text | `docs/designs/issue-watcher-status-pipelines.md:197` (parity test `test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note`), leftover-rule tests in `tests/skills/test_worker_contract.py` | Task 7 |
| Sweep attribution sentences | `WORKER-CONTRACT.md:445, 454`; `docs/designs/issue-watcher-status-pipelines.md:91`; `docs/designs/issue-closeout-coordinator-route.md:34` (found by this pass; source section 8 lists only the first three places) | Tasks 7 and 8 |
| New module `discover.py` | scanned by `tests/issue_watch/test_security_invariants.py` (write-sign scan of `issue_pipeline/*.py`) and `tests/issue_watch/test_membership_single_path.py` | Tasks 4 and 5 |

## Pre-check

Result: 9 tasks checked; every named file exists or is a named new file; every named symbol resolved; 3 dependents beyond the source's list were found and are named in tasks (closeout route sentence, the wake-order parity with the status-pipelines design, the two issue_watch scans over the new module); 0 unresolved.

- Files named by tasks and found: `cycle.py`, `launch.py`, `predicates.py`, `record.py`, `stage_steps.py`, `approval_record.py`, `cli.py`, `WORKER-CONTRACT.md`, `issue-watcher-status-pipelines.md`, `issue-closeout-coordinator-route.md`, `issue-watcher-live-test.md`, `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_launch.py`, `tests/issue_pipeline/test_stage_steps.py`, `tests/cli/test_issue_pipeline_registered.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_issue_handoff_agreement.py`, `tests/sweep`.
- New files named by tasks (do not exist yet, by design): `src/superclaude/cli/issue_pipeline/discover.py`, `tests/issue_pipeline/test_discover.py`, `tests/issue_pipeline/test_pending_list_cli.py`.
- Design inconsistency reconciled in the plan (Constraints): source section 4.1 lists six `report` words, section 5 step 5 adds `worktree-too-large`; the plan uses seven.
- Not verified here (executor-owned): that `refs/wake.md` needs no edit (a grep found no discovery step in it), and the live-test chain.
