# Codegraph grounding: TASK-WF-designSpec-20261222-073653

## Run state

- index_state: fresh
- checked_at: 2026-12-22T07:37:24Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-821
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-821
- access: mcp (lookup tools listed; `codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed")
- degraded tokens: none
- Switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset. No build was running (`pgrep` printed nothing).

## Resolved symbols

Graph rows locate code; each was confirmed by a Read in this run or in the design run that produced `source.md`.

| Symbol | Location | Note |
|---|---|---|
| `FileStore.save` | `src/superclaude/cli/issue_watch/record.py:448` | Serializes at 452-454, then `write_prepared_bytes`, `os.chmod`, `_fsync_dir` (454-456). |
| `Store.save` (Protocol) | `record.py:403` | Unchanged. |
| `_to_raw` | `record.py:370` | Used by `save` and `init_state`; unchanged. |
| `backoff_elapsed` | `record.py:628` | Raises `TransitionError` for any state but `failed` (633-634). |
| `prune_consumed_log`, `day_cap_count` | `record.py:899`, `905` | Unchanged; `trim_store` must keep `day_cap_count` equal. |
| `Entry`, `StoreDoc` | `record.py:74`, `99` | `entries: Mapping[int, Entry]`. |
| `_commit_store` | `src/superclaude/cli/issue_watch/cycle.py:2150` | One caller, `_commit` (`cycle.py:2138`). |
| `_warn` | `cycle.py:1052` | Calls `audit.warning_line` with keyword fields. |
| `warning_line` | `src/superclaude/cli/issue_watch/audit.py:641` | Fixed keyword parameters. |
| `REASON_TABLE`, `_KEYS`, `_TYPES`, `_RULES` | `audit.py:121`, `395`, `412`, `497` | The closed registry. |
| `serialize_store`, `trim_store`, `trim_eligible`, `STORE_SIZE_LIMIT` | none | Searched with `codegraph_search`: no existing symbol, so the new names do not collide. |

## Dependents

| Changed symbol | Dependents (from the graph, then read) | What must keep working |
|---|---|---|
| `FileStore.save` | `init_state` (`record.py:1019`), `_save` in `cli.py:401` (the `reset` path), `Store.save` callers `_save` (`cycle.py:1045`, the write-ahead `pending` save) and `_commit_store` (`cycle.py:2150`); tests `test_record.py:561`, `test_first_run.py:339`, `test_record.py:1867` | Write order, file mode 0600 and the on-disk bytes are unchanged, so every one of them keeps passing without edits. |
| `_commit_store` | one caller, `_commit` (`cycle.py:2138`) | Dry run still goes to `_commit_shadow`; `set_considered`, `set_last_completed`, `prune_consumed_log` still run before the trim. |
| `warning_line` | 27 callers: tests under `tests/issue_watch/`, `_write_reset` (`cli.py:432`) | New keyword parameters default to `None`, so no caller changes. |
| `_warn` | `_discover` (`cycle.py:1319`), `_steps` (`1208`), `_load_source_approvers` (`1179`), `_login_step` (`1277`) | Unchanged signature (`**fields`). |
| `REASON_TABLE` | `tests/issue_watch/test_audit.py` (`EXPECTED_NAMES`, `EXPECTED_TABLE`, counts 79), `cycle.exit_for` (`cycle.py:887`) | The pins move from 79 to 80 reasons; `exit_for("store_size_limit")` is 0. |
| `backoff_elapsed` | `_examine` (`cycle.py:1605-1646`), tests `test_record.py:1063-1449` | The new call is a second caller; `_examine` is not edited. |
| `prune_consumed_log` | `reset_entry`, `rearm` (`record.py`), `_reset_locked` (`cli.py:409`), `_rearm` and `_commit_store` (`cycle.py`) | Unchanged. |
| Coordinator readers of `dispatch.json` | `discover.py:216-219`, `396-403`; `dispatch.py:231-238` | They read `claimed`, `pending`, `launched`, `unknown`; none is removable. |

## Pre-check

Run after the gate, read-only, no new readiness check. Result: 8 tasks checked, 0 problems, 0 dependents left unnamed.

- Files the tasks name exist: `record.py`, `cycle.py`, `audit.py`, `cli.py` (all under `src/superclaude/cli/issue_watch/`), `tests/issue_watch/test_record.py`, `test_cycle.py`, `test_audit.py`, `conftest.py`, `test_cli.py`, `test_first_run.py`, `test_audit_reader.py`, `tests/issue_pipeline/test_discover.py`, `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`.
- Symbols resolve: `FileStore.save` (448), `backoff_elapsed` (628), `_commit_store` (2150), `_warn` (1052), `warning_line` (641), `REASON_TABLE` (121), the test helpers `entry_raw` (88), `failed_entry_raw` (114), `store_raw` (133), `doc_of` (1017), `_run` (1882), `_seed_doc` (3108), `_claimed_run` (6335), `gate_open` (8417), `_warnings_of` (9585).
- New names `serialize_store`, `trim_store`, `trim_eligible`, `STORE_SIZE_LIMIT`: no existing symbol, so no collision.
- Dependents of the touched symbols that no task names: none found. Checked in particular the other places that read the reason table: `tests/skills/iteration_plan/test_names_match_watcher.py` reads only the skip rows, so a warning row does not affect it; `tests/issue_watch/test_cycle.py:2919`, `7248` and `8133` iterate named reasons, the set of exit codes and the skip rows, none of which a warning row with exit 0 changes; `tests/issue_watch/test_no_text.py:136` and `test_dispatch.py:701` test membership only.
- Task 4 carries the opt-out `Start state: none, launch path unchanged` because it changes what the watcher writes, not its launch path (`cycle.py:1605-1692` is not edited).
- Tokens: none (`graph:*`). The pre-check never edited the plan and never changed its status.
