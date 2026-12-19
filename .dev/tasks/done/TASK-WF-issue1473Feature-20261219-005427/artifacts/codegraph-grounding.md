# Codegraph grounding

## Run state

- index_state: fresh by the status counts (0 added, 0 modified, 0 removed), but `codegraph_status` also reported 238699 unresolved references from an interrupted index run, so caller and impact edges are incomplete. Token: `graph:unresolved`.
- checked_at: 2026-12-19T00:54Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1473
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1473
- access: mcp (status only was called; every lookup below used the floor: Read and Grep)

## Resolved symbols

All read in full from the working tree with Read before the plan named them.

- `scripts/release_prep.py`: `cmd_check` (line 1086), `_show` (299), `_read` (290), `LEGS` (1000), `_leg_source_tags` (884, uses `ctx["commit"]` for the generator `--ref`), `_leg_notes` (921), `_context` (253, runs `git fetch origin --tags --quiet`), `emit` (172), `main` (1194), `_COMMIT` (78), `_PYPROJECT_VERSION` (102).
- `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh`: `file_at` (109), `check_version_files` (118), `do_check` (170, calls it at line 206), `cmd_check` (229).
- `src/superclaude/skills/sc-release-protocol/scripts/release.sh`: `newest_remote_tag` (398), `notes_token_line` (413), `prep_stop` (451), `unreleased_held` (475), `source_tag_names` (484), `source_tags_problem` (500), `prep_gate` (528), call sites at 591 (`cmd_before`), 826 (`cmd_merge`), 948 (`cmd_tag`).

## Dependents

Found with Grep (word-boundary) and Read, not with graph rows.

- `file_at` of `promote.sh`: used only inside `check_version_files` (lines 120 to 152).
- `prep_gate`: three call sites listed above, and `tests/skills/test_release_protocol.py` (`call_prep_gate`, line 2939).
- Tests that pin the copies: `tests/release_prep/test_promote_line4.py` (whole file), `tests/release_prep/test_check.py` lines 296 to 323, `tests/skills/test_release_testing_promote.py` (tests listed in Task 4), `tests/skills/test_release_protocol.py` (tests listed in Task 6), `tests/skills/test_release_testing_protocol.py` line 1025 (`>= 4` refusal lines).
- Harness: `tests/skills/release_testing_fakes.py` (`ScratchRepo`, `FAKE_UV`, `FakePrepare`) and the `Scratch` class in `tests/skills/test_release_protocol.py` (its git wrapper already answers the fork URL, which `release_prep.py` `_origin()` needs).
- No copy of `release.sh` or `promote.sh` exists under `plugins/` (checked with `git ls-files plugins`).

## Pre-check

Checked with Grep and Read after the plan was written (no new readiness check).

- Files named by the 7 tasks all exist; the symbols and test functions named in Tasks 2, 4 and 6 resolve in the files read above.
- Dependents no task names: `docs/` and the two skills' prose hold no sentence naming a removed `why=` value (Grep over `sc-release-protocol`, `sc-release-testing-protocol`, `src/superclaude/commands`, `docs`); `promote.md` keeps its `version_not_ready` meaning row, which stays true.
- Task 4 and Task 6 touch tests that pin `git status --porcelain` clean and "no tag fetched" (`test_check_creates_or_moves_no_ref_and_writes_no_remote`): the stub fetches nothing and is committed in the base commit, so both still hold.
- One thing the executor must watch: the real `release_prep.py` fetches with `--tags`, so `promote.sh check` in a real checkout now creates local tag refs; the `promote.sh` header comment is updated in Task 3 and the changelog says so in Task 7.
