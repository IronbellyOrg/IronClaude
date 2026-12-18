# Codegraph grounding: TASK-WF-designPlanFixes-20261218-140128

This package is the third placement of the plan (the regeneration, the surgical repair of three blocking findings, the one Medium pass). The readiness record and the symbol lists below are carried unchanged from the archived package TASK-WF-designPlanFixes-20261218-125911; the first package TASK-WF-design-20261218-115633 holds the first readiness record.

## Run state

- index_state: fresh (codegraph_status of this checkout, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-18T12:59:00Z
- worktree_root: the checkout of branch clayphi/issue-1432-rt-starts-coder-build
- projectPath: that same checkout folder
- access: mcp
- tokens: graph:empty for the files this plan changes (shell scripts and markdown, which codegraph does not index). Grep, Glob and Read did every lookup. This never changes the package status.

## Resolved symbols

- Shell functions of `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`: `parse_flags` (line 84), `need_set` (156), `usage_error` (69), `refuse` (76), `clip` (189), `origin_repo` (173); `UPSTREAM` at line 52.
- `promote.sh`: `cmd_run` (533), `dispatch` (586), `wait_and_merge` (321); the `PROMOTED` printf at line 561, `MERGED` at 411, `already_final merge` at 422.
- Test helpers: `FakeGh` (`tests/skills/release_testing_fakes.py:184`; its `run` list executes commands before answering, lines 120-122), `ScratchRepo` (`:396`; `env()` puts `/usr/bin:/bin` on PATH, lines 430-437).
- Protocol test functions and names at the lines the plan uses: `SCRIPTS` (`tests/skills/test_release_testing_protocol.py:56`), `NOT_OUTPUT` (`:81-102`), `PLACEHOLDERS` (`:106`), `COMMAND` (`:119`), `refusal_tokens` (`:197`), `commands_of_text` (`:233`), `test_no_file_of_the_skill_types_a_branch_name` (`:623`), `command_forms` (`:791`), `placeholder_values` (`:805`), `concrete` (`:823`), the `ROLES` assertion (`:848`), `len(arms) == 10` (`:899`), the snake_case span test (`:917-920`), the refusal-token loop (`:936-937`), the line-word tests (`:991-1019`), `test_every_gh_command_names_the_origin_repo_or_is_exempt` (`:1215`), the Will Not parity test (`:1709-1716`).

## Dependents

- `parse_flags` is called with an explicit allowed-names list by `promote.sh:230,534,573`, `file-tests.sh:372,659,824`, `record.sh:445,830,878,966`; the list gates which names a subcommand takes, so three new names in the shared closed list do not become options of those subcommands.
- `docs/testing/release/a6-baseline.md:27-29` lists `common.sh:239`, `:243`, `:249`; a line added above them in `common.sh` moves those numbers.
- `text_files()` of the protocol test includes `refs/run.md`, so any test that scans the text sees `refs/run.md:31` until it is edited.
- `docs/user-guide/commands.md:827-835` and `:853`; `src/superclaude/core/HOW-WE-WORK.md:239` (bracket option list) and `:308` (prose); the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; `docs/developer-guide/release-pipeline.md:107` (stale after the change, outside the allowed set, named in the pull request body).
- Found by the second plan review: `tests/skills/test_worker_contract.py` (write-verb audit keyed on the exact stripped text of `SKILL.md` line 44, `:4827-4831`, tests at `:5221-5229`; scans every file under `src/superclaude/{skills,commands,agents}`); `tests/skills/test_release_testing_e2e_install.py:817-848` (asserts the exact installed script list).

## Pre-check

Run after the plan passed the Wave 3 gate (on the first package of this plan; re-checked by the three reviews that followed). Advisory only.

- Files named by the tasks exist: every `src/superclaude/skills/sc-release-testing-protocol/` file, the seven text files, the test files and docs named in Tasks 1 to 11 exist, except the files the plan creates (`scripts/build-template.sh`, `tests/skills/test_release_testing_build_template.py`), which are named as created.
- Symbols resolve at the lines the plan cites after two corrections made during the pre-check: `command_forms` at `:791` and `commands_of_text` at `:233` (the plan first named other lines).
- Dependents of the touched symbols that no task named at the first review: `tests/skills/test_worker_contract.py` (now in the acceptance of Tasks 3, 7, 8 and 9) and the install test (now edited in Task 3).
- Open follow-ups, not plan edits: `docs/developer-guide/release-pipeline.md:107` says three scripts take the three role values; `docs/user-guide/commands.md:837`, `:847` and `docs/testing/release/G01-routing-help.md:188` may be stale (unchecked); `common.sh` lines 2 and 3 count scripts (comments only).
