# Codegraph grounding

## Run state

- index_state: fresh (`codegraph_status` before any lookup: 5548 files, changes since index 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-21T23:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1476
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1476
- access mode: MCP tools
- graph tokens: none. The stage scripts are shell files: codegraph indexes Python, so the shell scripts were read with Read and Grep (the floor), not through the graph.

## Resolved symbols

- `tests/skills/release_testing_fakes.py`: `Roles`, `random_roles`, `FakeGh` (`on`, `on_seq`, `fail`, `calls`, `bodies`; a rule may `run` commands so a fake `gh pr merge` moves a branch of the bare origin), `FakePrepare` (`reply`, `calls`, `uv_calls`), `GIT_WRAPPER`, `ScratchRepo` (`env`, `git`, `run`, `commit`, `push_branch`, `tag_origin`, `fetch`, `make_merge`, `land`, `gh_staging_exists`), `Result`.
- `scripts/release_prep.py`: `main` with subcommands `propose` and `check`; `_run` is the one place that runs git and gh (reads only).
- `src/superclaude/skills/sc-release-protocol/scripts/release.sh`: subcommands `state`, `open`, `before`, `merge`, `tag`, `wait`, `publish`, `back`, `close`; `RELEASE_WAIT_SECONDS` is the wait pause.
- `src/superclaude/skills/sc-release-testing-protocol/scripts/`: `preflight.sh`, `promote.sh` (`check`, `run`, `merge`), `file-tests.sh` (`open`, `rows`), `run-test.sh` (`plan`, `run`), `record.sh` (`result`, `build`, `post`, `check`).
- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`: the `## Resume` table (ten rows) and the prep checkout command.

## Dependents

- `release_testing_fakes.py` is imported by nine test files (`tests/skills/test_release_testing_run_test.py`, `_file_tests.py`, `_promote.py`, `_templates.py`, `_build_template.py`, `_live_session.py`, `_protocol.py`, `_record.py`, and `tests/skills/test_release_protocol.py`). The local run only imports it, so it must not change it unless a defect needs a fix, and then those nine files must still pass.
- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` is read by `tests/skills/test_release_protocol.py` and `tests/skills/test_release_testing_protocol.py` for pinned lines; the one-path Dockerfile fix is already in the worktree and a test run must still pass.

## Pre-check

Checked after the gate with Glob and Read (shell scripts are not in the graph): every file the eight tasks name exists (`tests/skills/release_testing_fakes.py`, `scripts/release_prep.py`, `.github/branch-roles.conf`, the five stage scripts, the pipeline skill, `tests/skills/test_release_protocol.py`, `tests/skills/test_release_testing_protocol.py`). `ScratchRepo`, `FakeGh` and `FakePrepare` resolve. Dependents of the fakes are listed above and no task changes the fakes. Not confirmed before the run: whether `release_prep.py propose` runs on the minimal fixture of `ScratchRepo` (Task 2 adds fixture files if it does not).
Count: 8 tasks, 0 missing files, 0 unnamed dependents found.
