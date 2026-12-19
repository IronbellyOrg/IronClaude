# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-19T00:49:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
- access: mcp (codegraph_status and the lookup tools are listed); codegraph 1.6.2 matches the pin
- degraded tokens: none

## Resolved symbols

- `scripts/release_prep.py`: `_section` (line 304), `_sections` (line 318), `_notes_path` (line 459), `_docs_commit` (line 520), `_tags` (line 215), `PREP_PATHS` (line 83), `DOCS_TITLE_PREFIX` (line 90), `main` (line 1194). Read in full this run.
- `scripts/gen_retired_install_data.py`: `main` (line 225) with `--tag` repeated and `--check`; writes `src/superclaude/cli/install_retired_data.py`. Read in full this run.
- `scripts/release_prep_write.py`: not found by `codegraph_search` and not present in `scripts/` (Glob): the new file.

## Dependents

- `_sections`: callers `_leg_section_ok` (scripts/release_prep.py:804) and `_leg_entries_kept` (scripts/release_prep.py:833), both read in full. The writer adds a caller by import and changes neither function. resolution: def-line
- Tests that pin the prose this change replaces (read this run): `tests/skills/test_release_prep_protocol.py` (stage and commit order tests), `tests/skills/test_release_prep_recovery.py` (`pinned_lines`, `pin_problems`, the pathspec test), `tests/skills/test_release_prep_runs_post_release.py` (order of the Wave 2 lines, paths-are-data, rename sentence), `tests/skills/test_worker_contract.py` (five release-prep pin tuples near line 5107), `tests/docs/test_release_procedure.py` (`test_stage_and_commit_lines_equal_the_prep_skill`), `tests/release_prep/test_parity.py` (`_stage_paths` and its four tests).
- Tests that must keep passing unchanged: the item-title tie in `tests/skills/test_release_prep_recovery.py` (the skill names the items by title and the ref has one `###` entry per title), the error table and STOP sentence tests, the nine-leg ref tests, `tests/release_prep/test_check.py` and `test_docs_sync.py` (the checker), `tests/release_prep/test_script_rules.py`.
- Not in the allowed file list, left alone: `docs/developer-guide/release-pipeline.md` lines 145 and 146 name "the prep skill's stage line" and "docs commit line"; `docs/developer-guide/release-procedure.md` keeps its by-hand lines. Both are noted in the pull request.

## Pre-check

Checked 2026-12-19 with Read and Grep (index fresh, no new readiness check). All six tasks name files that exist, except `scripts/release_prep_write.py`, which Task 1 creates. Symbols the tasks use resolve in `scripts/release_prep.py`: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX`, `main`. The test names Task 6 removes were read in their files. Dependents no task names: `tests/commands/test_release_prep_command.py` and `src/superclaude/commands/release-prep.md` carry no stage or commit line (Grep found none), so no task is needed; `docs/developer-guide/release-pipeline.md` lines 145 and 146 mention the skill's stage line and are left out by the allowed-file rule. Count: 6 tasks, 0 unresolved, 1 dependent noted.
