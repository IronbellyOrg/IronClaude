# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed; the answer also reported a pending resolution of 151403 references from an interrupted run, so caller edges are leads only)
- checked_at: 2026-12-19T15:20:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1471
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1471
- access: mcp
- degraded: graph:empty (the index holds python, yaml, javascript and typescript only; every file this plan changes is bash or markdown, so lookups used Grep and Read)

## Resolved symbols

All bash functions below were found by Grep and read in full on this branch.

- `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh`: `check_prep` (lines 122 to 136, inline checkout of X, the helper 1483 added), `wait_and_merge` (297 to 388), the `checks_not_green` refusals at 330 and 346, `WAITING needs_approval` at 373 to 375.
- `.../scripts/file-tests.sh`: `read_assignee_block` (191), `render_assignee_block` (219), `resolve_team` (242), `validate_team` (262), `PROPOSE_JQ` (290), `collaborator_logins` (334), `print_collaborators` (345), `cmd_propose` (354), `parent_login` (444), `settings_pass` (460), `check_assignees` (568), `create_parent` (620; fills `{{ASSIGNEES}}`), `cmd_open` (641), `cmd_rows` (805), `dispatch` (907).
- `.../scripts/common.sh`: `parse_flags` (the `team` and `assignees` cases), `TEAM_ARG`, `ASSIGNEES_ARG`, `TABLE`, `MISSING_ROWS`, `lookup_login` (380), `append_row` (396; the `login` field), `origin_repo` (202), `find_candidates` (263, finds the parent by title, marker and author).
- `.../scripts/record.sh`: the `QUESTION follow_up` line of `PRINT_JQ` (584), `check_follow_up` (865), `cmd_post` (876), the `{{FOLLOW_UP}}` fill (778).
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`: prints MERGED 0, OPEN 1, UNKNOWN 2, NONE 3, CLOSED 4; read as is.
- `scripts/release_prep.py`: `propose [X.Y.Z] [--pr N]` and `check X.Y.Z --pr N` (prints `PREP_PR_MERGED pr=<n>` then `PREP_MERGED commit=<40hex>`); reads `.github/branch-roles.conf` from its working folder.

## Dependents

- `common.sh` is sourced by `file-tests.sh`, `promote.sh`, `record.sh` and `build-template.sh`; `record.sh` uses `expand_rows` and so `append_row`, which uses `lookup_login`, `TABLE` and `MISSING_ROWS`. No other script uses them (Grep).
- `file-tests.sh propose` has no caller in a script; `SKILL.md` Wave 1 steps (a) to (c), `refs/promote.md` and the tests call it.
- `{{ASSIGNEES}}` is filled only by `create_parent` in `file-tests.sh`; `templates/assignees.md` is named only by `SKILL.md`.
- `checks_not_green` is named in `promote.sh`, `refs/promote.md`, `SKILL.md` and `tests/skills/test_release_testing_promote.py`.
- Test files that name the removed behaviour (Grep counts): `tests/skills/test_release_testing_file_tests.py` 169, `test_release_testing_protocol.py` 35, `test_release_testing_record.py` 31, `tests/commands/test_release_testing_command.py` 15, `test_release_testing_step_files.py` 10, `test_release_testing_templates.py` 5, `test_release_testing_promote.py` 4, `test_release_testing_build_template.py` 2, `release_testing_fakes.py` 1.
- Routing rows: `src/superclaude/core/HOW-WE-WORK.md` lines 239 and 308, byte copy at `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; pinned by `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py`.
- Docs that name `--team` or the assignee question: `docs/user-guide/commands.md` (819 to 856), `docs/user-guide/flags.md` (286), `docs/testing/release/G01-routing-help.md` (186, 188; a release test step that would FAIL a correct usage block once `--team` is gone) and `docs/testing/release/rehearsal.md` (168). `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` are history and are left as they are.

## Pre-check

Checked 2026-12-19 with `test -e`, Grep and Read (no new readiness check). All 11 tasks: every file they name exists, except the two the plan creates or deletes on purpose (`scripts/preflight.sh` is new, `templates/assignees.md` exists and is deleted by Task 3). Every symbol they name resolves in the script it is named in (`cmd_propose`, `read_assignee_block`, `check_assignees`, `settings_pass` in `file-tests.sh`; `lookup_login` in `common.sh`; `prep_at` is new). `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy are byte identical today. `tests/skills/test_release_testing_promote.py` expects `checks_not_green` at lines 699, 709 and 740 (Task 5 fixes the timeout ones). `refs/run.md` and `refs/record.md` hold no word `assignee`. Dependents no task names: `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history, left as they are on purpose).
