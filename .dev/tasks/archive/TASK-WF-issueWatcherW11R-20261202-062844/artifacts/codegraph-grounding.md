# Codegraph grounding: TASK-WF-issueWatcherW11R-20261202-062844

## Run state

- index_state: fresh
- checked_at: 2026-12-02T06:28:44Z (status: 0 added, 0 modified, 0 removed; 4737 files indexed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-819
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-819
- access: mcp (lookup tools listed)
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset; no init or index running)

## Resolved symbols

All under `src/superclaude/cli/issue_watch/`. Locations were read with Read or Grep before use; the graph rows only located them.

| Symbol | File:line (definition) | Used by the plan in |
|---|---|---|
| `Entry`, `PendingContext`, `_new_entry`, `_entry`, `validate`, `_migrate_2_to_3` (new), `MIGRATIONS`, `SCHEMA_VERSION` | `record.py:72`, `:110`, `:501`, `:187`, `:232`, `:277`, `:31` | Tasks 4, 5 |
| `mark_pending`, `mark_unknown`, `mark_launched`, `mark_claimed`, `rearm`, `restore_seen_status`, `LEASE`, `BACKOFF`, `_refuse` | `record.py:573`, `:634`, `:615`, `:689`, `:758`, `:803`, `:475`, `:472`, `:486` | Tasks 4 to 6 |
| `launch_argv`, `retry_argv`, `outcome_of`, `OrcaLauncher`, `Launcher`, `OPERATION_ID_PATHS`, `GOVERNED_LEVELS_ALLOWED`, `PROMPT_PATTERN`, `build_claim_prompt` | `launch.py:145`, `:169`, `:381`, `:407`, `:332`, `:79`, `:49`, `:33`, `:121` | Task 7 |
| `_launch`, `_revalidate`, `_examine`, `_rearm`, `_candidates`, `_steps`, `_Cand`, `_claim`, `_hit`, `status_report`, `_is_stale`, `Deadline` | `cycle.py:1261`, `:1195`, `:1091`, `:1027`, `:851`, `:746`, `:544`, `:976`, `:912`, `:1584`, `:1509`, `:427` | Tasks 3, 9 to 11 |
| `implement_mover_check`, `implement_source_check`, `ApprovalResult`, `IMPLEMENT_SOURCE_STATUSES` | `predicates.py:371`, `:340`, `:182`, `:337` | Tasks 2, 3 |
| `REASON_TABLE` | `audit.py` (rows at `:94-102` for entry reasons, `:88-92` for the `implement_*` skips) | Tasks 3, 8 |
| `status_command` | `cli.py:189` | Task 11 |

## Dependents

Rows are call edges or imports from codegraph; the call sites named in the plan were read directly.

| Changed symbol | Dependents found | Plan consequence |
|---|---|---|
| `Launcher` (protocol, gains `retry`) | `OrcaLauncher` (`launch.py`), `_launch` (`cycle.py:1261`), `FakeLauncher` (`tests/issue_watch/conftest.py:251`, found by Grep), `tests/issue_watch/test_cli.py:677` (builds the real dependencies) | Task 7 adds `retry` to `FakeLauncher`; Task 7 and Task 10 keep `test_cli.py:677` green |
| `PendingContext` (gains `launch_prompt` with a default) | `_launch` (`cycle.py:1261`); tests `_ctx` (`tests/issue_watch/test_cycle.py:2476`), `_pend` (`tests/issue_watch/test_dispatch.py:227`), the cases at `tests/issue_watch/test_cycle.py:2030`, `CTX` (`tests/issue_watch/test_record.py:961`) | the default of `None` keeps all four valid; Task 4 adds a case that `mark_pending` writes the prompt |
| `Entry` (two new defaulted fields) | 51 symbols (codegraph_impact): `_new_entry`, `mark_claimed`, `fail`, `mark_pending`, `_entry`, `validate`, `cycle.py`, `cli.py`, `dispatch.py`, `first_run.py`, `generate.py`, `issue_pipeline/cli.py`, and the builders in `tests/issue_watch/` (`entry` and `seed_rich_store` in `test_cli.py`, `_entry` in `test_slo_helper.py`) | Task 4 keeps defaults so builders still construct; expected store JSON in tests changes |
| `SCHEMA_VERSION` 2 to 3 | tests that hard-code 2: `tests/issue_watch/test_cycle.py:5161`; `tests/issue_watch/test_record.py:132, 181, 461, 559, 1820, 1825, 2406, 2411`; `tests/issue_watch/test_record.py:484` monkeypatches it to 3 and needs a new number; `tests/issue_watch/test_cycle.py:204` and `tests/issue_watch/test_cli.py:1145` use `schema_version=2` for a config file, not the store, and are not affected | Task 5 names each of these |
| `mark_unknown` | one production caller, `_launch` (`cycle.py:1363`) | unchanged; T-15 never calls it |
| `retry_argv` | one production caller, `status_report` (`cycle.py:1639`), plus tests in `tests/issue_watch/test_launch.py` and `test_cli.py` | Task 11 keeps the printed argv; Task 10 adds `_replay` as a second caller |
| `implement_mover_check` | one production caller, `_rearm` (`cycle.py:1027`), plus `tests/issue_watch/test_predicates.py:766, 770` | Task 2 adds a sibling function and leaves this one unchanged |
| `_rearm` | one caller, `_examine` (`cycle.py:1091`) | Task 3 changes `_rearm` only |
| `status_report` | `status_command` (`cli.py:189`), tests in `tests/issue_watch/test_cycle.py` (6454-6538) and `tests/issue_watch/test_cli.py` (1006, 1034) | Task 11 updates the exact-JSON test at `tests/issue_watch/test_cli.py:893` |
| `REASON_TABLE` | `exit_for` (`cycle.py:507-509`); tests that pin the table: `tests/issue_watch/test_audit.py:85, 154` | Tasks 3 and 8 add rows and update those pins |

An empty or short caller list is never read as "no callers" here: the table above lists what was found, and the grep over `tests/` for fake launchers found one class.

## Pre-check

Run after the plan passed the gate, with the same index (fresh) and Grep, Glob and Read for the confirmations. Result: 13 tasks, every named file and symbol resolved, no task names a path that does not exist.

- Files confirmed present: all twelve test files the tasks name (`test_cycle`, `test_predicates`, `test_audit`, `test_record`, `test_launch`, `test_cli`, `test_crash_injection`, `test_shadow_acceptance`, `test_first_run`, `test_dispatch`, `test_cli_e2e`, `conftest`); `tests/issue_watch/fixtures/_assumed_shape/` (holds the `orca_launch_*.json` fixtures that Task 6 sits beside); the two documents of Tasks 12 and 13 with their section headings at the named lines (`docs/designs/issue-watcher-setup.md` lines 345, 466 and 552; NG-5 at line 76 of `docs/designs/issue-watcher.md`).
- Files confirmed absent on purpose: `docs/designs/issue-watcher-live-test.md` (Task 11 does not create it) and `tests/issue_watch/test_auto_retry_gate.py` (Task 11 creates it).
- Symbol checks: `SKEW_WARN_S` is a module constant, `cycle.py:44`, value 60 (Task 3 reads it before use). The coupling test that guards `GOVERNED_LEVELS_ALLOWED` is `tests/hooks/test_launch_level_observations.py`; the constant is also referenced in `tests/issue_watch/test_first_run.py` and `tests/issue_watch/test_cycle.py`. Task 11 finds the model by searching `tests/` for the constant.
- Dependents of touched symbols that no task names: none that need a change. `src/superclaude/cli/issue_watch/generate.py:251` writes `cycle.SCHEMA_VERSION`, which is the config schema (1), not the store schema in `record.py`; `issue_pipeline/*.py`, `dispatch.py`, `first_run.py` and `cli.py` contain no use of `Entry(`, `record.SCHEMA_VERSION`, `record.validate`, `record.migrate` or `record.mark_*` by the pattern searched (Grep). `first_run.py` is covered through its tests in Task 9.
- Not confirmed: the count of existing re-arm tests that must change in Task 3 (the plan says to find them by search; it was not counted).
- Tokens: none.
