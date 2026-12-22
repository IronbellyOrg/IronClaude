# Codegraph grounding (plan TASK-WF-designSpec-20261222-030233, carried over from TASK-WF-designSpec-20261222-020710)

The first plan of this run wrote this note; the two repairs of the first review (blocking, then Medium) kept it unchanged because they touch no symbol or caller named here beyond the helper `_tab_runs` (line 2521, listed below), and the plan still points at `./artifacts/codegraph-grounding.md`.

## Run state

- index_state: fresh
- checked_at: 2026-12-22T02:08:09Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
- access: mcp (lookup tools listed)
- tokens: graph:empty for every bash symbol (`ccsession`, `ccsession-orca` and `hooks/session-name.sh` are not indexed; the index holds python, yaml, typescript, javascript, xml and liquid); the floor (Grep, Read) was used for them
- status answer: 5612 files, "Changes since index: 0 added, 0 modified, 0 removed"

## Resolved symbols

Test file `tests/unit/test_ccsession_tag.py` (codegraph rows, each range then read):

- `ORCA` line 1980, `AUTO_LABEL` line 1987 (anchored to `work`), `ORCA_FLAGS` 1988, `SESSION_ID` 1989
- `_orca_env` line 1992, `_seed_label` 2057, `_orca_tty` 2106, `_orca_no_tty` 2133
- `_tab_env` 2514, `_tab_runs` 2521, `_tab_records` 2583
- `_repo_with_worktree` 3866, `_name_key` 3878, `_NESTED` 4331 (Grep)

Bash files (Grep and Read floor, no graph rows): `src/superclaude/skills/ccsession-tag/ccsession`: `origin_id` 203, `repo_name` 243, `name_key` 253, `validate_label` 363, `name_to_file` 396, `auto_name` 841, fast-path `case` 890 (`--key` 891, `--check-name` 895, `--auto-name` 900), `orca_tab_session` 775, `orca_tab_reopen` 813, label resume 2502-2568. `src/superclaude/skills/ccsession-tag/ccsession-orca`: argument classification 58-125, `CCSESSION_NAME` 127-139, reopen 157-191, name selection 193-236, final `exec` 258-263. `src/superclaude/skills/ccsession-tag/hooks/session-name.sh:99` (the only `ps` use in the skill).

## Dependents

Caller rows give the caller's definition line (guide section 5), so they name dependents, not call sites.

- `_orca_no_tty` (gains optional `cwd` and `check`): 18 callers, shown 18 of 18, resolution def-line, for example `test_orca_without_a_terminal_never_asks` (2460), `test_orca_prompt_reaches_claude_unchanged_and_is_never_a_label` (2420), `test_orca_ccsession_name_equal_to_a_saved_label_resumes_it_loudly` (3546), `test_orca_print_mode_is_untagged_and_never_asked` (3597).
- `_orca_tty` (gains optional `cwd`): 38 callers, shown 38 of 38, resolution def-line, for example `test_orca_enter_gets_an_auto_name` (2265), `test_orca_relaunch_reopens_the_tabs_named_session` (2595), `test_orca_keys_already_typed_skip_the_question` (2497).
- `_tab_runs` (gains an optional `folder` in the Medium repair): its callers are the tab tests that seed a tab record from `_tab_env`; the default keeps them unchanged.
- Both keep their default behavior, so every existing caller must pass unchanged.
- `ccsession` fast paths and `ccsession-orca`: dependents are the tests above plus the hooks that call `ccsession --key` and `--sync-name` (`hooks/session-name.sh`); bash callers are not in the graph (graph:empty), found by Grep.

## Pre-check

Checked 2026-12-22 after the Wave 3 gate passed (read-only; the plan file was not edited by this step).

- Files named by the 8 tasks exist: `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md`, `tests/unit/test_ccsession_tag.py`, `Makefile`.
- Symbols and lines resolve: `origin_id` 203, `repo_name` 243, `name_key` 253, `validate_label` 363, `name_to_file` 396, `ensure_names_migrated` 333 (called at 903), `auto_name` 841, fast-path `case` 890 with `--key` 891, `--check-name` 895 and `--auto-name` 900; wrapper lines 42, 58-125, 157-191, 193-236, 258-263; test helpers `_orca_env` 1992, `_seed_label` 2057, `_orca_tty` 2106, `_orca_no_tty` 2133, `_tab_env` 2514, `_tab_runs` 2521, `_tab_records` 2583, `_repo_with_worktree` 3866, `_name_key` 3878, `test_help_lists_all_commands_and_profiles` 195, `test_orca_relaunch_reopens_the_tabs_named_session` 2595. Make targets `lint` (48), `sync-dev` (110), `verify-sync` (176) exist.
- Listed dependents are real: 18 callers of `_orca_no_tty` and 38 of `_orca_tty` (section Dependents), shown 18 of 18 and 38 of 38.
- Dependents of the touched files that no task names (informational, not blocking): README lines 569-590 hold a short list of the helper commands the wrapper uses (`--ask`, `--check-name`), where the two new helper commands could be named too; `docs/user-guide/ccsession.md` explains naming and hidden agent sessions and is unchanged on purpose (the issue asks for the README only); other test files that run ccsession and must keep passing: `tests/unit/test_ccsession_tiers.py` (3 mentions of the touched commands), `tests/unit/test_install_ccsession.py`, `tests/unit/test_session_keep.py`, `tests/core/test_orca_session_launch_guidance.py`.
- Result: 0 unresolved names, 2 informational unnamed dependents.
