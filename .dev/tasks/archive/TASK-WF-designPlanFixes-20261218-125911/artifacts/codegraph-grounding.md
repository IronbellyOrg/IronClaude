# Codegraph grounding: TASK-WF-designPlanFixes-20261218-125911

## Run state

- index_state: fresh (codegraph_status of this checkout, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-18T12:59:00Z (second generation of the plan, the regeneration of review 1; the first package TASK-WF-design-20261218-115633 holds the first readiness record)
- worktree_root: the checkout of branch clayphi/issue-1432-rt-starts-coder-build
- projectPath: that same checkout folder
- access: mcp
- tokens: graph:empty for the files this plan changes (shell scripts and markdown, which codegraph does not index). Grep, Glob and Read did every lookup. This never changes the package status.

## Resolved symbols

- Shell functions of `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`: `parse_flags` (line 84), `need_set` (156), `usage_error` (69), `refuse` (76), `clip` (189), `origin_repo` (173); `UPSTREAM` at line 52.
- `promote.sh`: `cmd_run` (533), `dispatch` (586), `wait_and_merge` (321); the `PROMOTED` printf at line 561, `MERGED` at 411, `already_final merge` at 422.
- Test helpers: `FakeGh` (`tests/skills/release_testing_fakes.py:184`; its `run` list executes commands before answering, lines 120-122), `ScratchRepo` (`:396`; `env()` puts `/usr/bin:/bin` on PATH, lines 430-437).
- Protocol test functions and names at the lines the plan uses: `SCRIPTS` (`tests/skills/test_release_testing_protocol.py:56`), `NOT_OUTPUT` (`:81-93`), `PLACEHOLDERS` (`:106`), `COMMAND` (`:119`), `refusal_tokens` (`:197`), `commands_of_text` (`:233`), `test_no_file_of_the_skill_types_a_branch_name` (`:623`), `command_forms` (`:791`), `placeholder_values` (`:805`), `concrete` (`:823`), the `ROLES` assertion (`:848`), `len(arms) == 10` (`:899`), the snake_case span test (`:917-920`), the refusal-token loop (`:936-937`), the line-word tests (`:991-1019`), `test_every_gh_command_names_the_origin_repo_or_is_exempt` (`:1215`), the Will Not parity test (`:1709-1716`).

## Dependents

- `parse_flags` is called with an explicit allowed-names list by `promote.sh:230,534,573`, `file-tests.sh:372,659,824`, `record.sh:445,830,878,966`; the list gates which names a subcommand takes, so three new names in the shared closed list do not become options of those subcommands.
- `docs/testing/release/a6-baseline.md:27-29` lists `common.sh:239`, `:243`, `:249`; a line added above them in `common.sh` moves those numbers.
- `text_files()` of the protocol test includes `refs/run.md`, so any test that scans the text sees `refs/run.md:31` until it is edited.
- `docs/user-guide/commands.md:827-835` and `:853`; `src/superclaude/core/HOW-WE-WORK.md:239` (bracket option list) and `:308` (prose); the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; `docs/developer-guide/release-pipeline.md:107` (stale after the change, outside the allowed set, named in the pull request body).

## Pre-check

(filled in Wave 4 after the plan is gated)
