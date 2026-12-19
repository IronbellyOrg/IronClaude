# Codegraph grounding: TASK-WF-design-20261218-115633

## Run state

- index_state: fresh (codegraph_status, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-18T11:56:00Z (status call made at the start of Wave 1, after the package leaf was created)
- worktree_root: the checkout of branch clayphi/issue-1432-rt-starts-coder-build
- projectPath: that same checkout folder
- access: mcp (lookup tools listed)
- tokens: graph:empty for the files this plan changes. The changed files are shell scripts and markdown (`scripts/common.sh`, `scripts/build-template.sh`, `SKILL.md`, refs, docs) which codegraph does not index (the index holds python, yaml, javascript, typescript, liquid, xml). The floor (Glob, Grep, Read) did all lookups below. This never changes the package status.

## Resolved symbols

- `parse_flags`, `need_set`, `usage_error`, `refuse`, `clip`, `origin_repo` (shell functions): `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84`, `:156`, `:69`, `:76`, `:189`, `:173` (Read at plan time).
- `cmd_run`, `dispatch`, `wait_and_merge`, `wait_merged`: `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:533`, `:586`, `:321`, `:416`; the `PROMOTED` printf at `:561`, `MERGED` at `:411`, `already_final merge` at `:422`.
- Test helpers: `FakeGh` (`tests/skills/release_testing_fakes.py:184`), `ScratchRepo` (`:396`), `GIT_WRAPPER` (`:149`).
- Test functions named by the design (all in `tests/skills/test_release_testing_protocol.py`): `commands_of_text` (`:233`), `dispatcher_arms` (`:223`), `refusal_tokens` (`:197`), `test_no_file_of_the_skill_types_a_branch_name` (`:623`, per the design; re-read before editing), `test_every_gh_command_names_the_origin_repo_or_is_exempt` (`:1215`).

## Dependents

- `parse_flags` is called with an explicit allowed-names list by every subcommand: `promote.sh:230`, `:534`, `:573`; `file-tests.sh:372`, `:659`, `:824`; `record.sh:445`, `:830`, `:878`, `:966`. The list gates which flag names a subcommand accepts, so adding three names to the shared closed list does not make them options of those subcommands. `need_set` is called at the lines after each of them (and `file-tests.sh:698`).
- `docs/testing/release/a6-baseline.md:27-29` lists `common.sh:239`, `:243`, `:249`; any line added to `common.sh` above them moves those numbers.
- `docs/user-guide/commands.md:827` (usage line), `:853` (the "will not" sentence); `src/superclaude/core/HOW-WE-WORK.md:239` and `:308` (long lines that list the command's options); the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and the level-table copy in `src/superclaude/core/CLAUDE.md`.
- `tests/commands/test_release_testing_command.py:15`, `:68`, `:91`, `:95`, `:104-109`, `:165`, `:173`; `tests/skills/test_release_testing_e2e_install.py:817-848`.

## Pre-check

Run at Wave 4 on the gated plan, floor only (Glob, Grep, Read; the files are shell and markdown that codegraph does not index, graph:empty).

- Files the plan names that exist: `common.sh`, `promote.sh`, `file-tests.sh`, `record.sh`, `SKILL.md`, `refs/run.md`, `refs/promote.md`, `refs/helpers.md`, `src/superclaude/commands/release-testing.md`, the three test files, `docs/testing/release/{G01-routing-help,README,a6-baseline}.md`, `docs/user-guide/commands.md`, `src/superclaude/core/HOW-WE-WORK.md`, its plugin copy, `src/superclaude/cli/install_skill.py`, `probe-merge.sh` (line 51 holds `command -v timeout`). The one new file is `scripts/build-template.sh` and the one new test file is `tests/skills/test_release_testing_build_template.py`.
- Symbols that resolve: `parse_flags`, `need_set` (common.sh), `unscoped_gh_lines` (`tests/skills/test_release_testing_baselines.py:207`), `command_forms` (protocol test `:791`), `placeholder_values` (`:805`), `concrete` (`:823`), `test_no_file_of_the_skill_types_a_branch_name` (`:623`), `test_every_gh_command_names_the_origin_repo_or_is_exempt` (`:1215`), `PLACEHOLDERS` (`:106`), `COMMAND` (`:119`), `SCRIPTS` (`:56`). One correction made at this step: the design cites `command_forms` at `:797` and `commands_of_text` at `:248`; the plan uses `:791` and `:233`.
- Dependents of the touched symbols that no task names: none found beyond those listed under Dependents; `tests/skills/test_release_testing_templates.py`, `test_release_testing_coverage.py` and `test_release_testing_step_files.py` read the skill folder and are run by Task 9's `tests/skills/test_release_testing_*.py` command, so a break there shows at that run.
