# Codegraph grounding for TASK-WF-fixEveryFindingO-20261215-054701

## Run state

- index_state: fresh
- checked_at: 2026-12-15T05:50:11Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed"; the lookup tools search, node, callers are listed)
- switch: `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is not set; no `codegraph.js init|index` process was running
- tokens: `graph:empty` (twice). The index holds Python, YAML, JavaScript and TypeScript only, so the shell scripts `release.sh` and `record.sh` and every Markdown file are not indexed: `codegraph_search "cmd_tag"` returned nothing. `codegraph_callers _leg_notes` returned nothing because `_leg_notes` is reached through the `LEGS` list in `scripts/release_prep.py`, not by a direct call. Empty is not absence: Grep, Glob and Read did the work for those files.

## Resolved symbols

Shell script `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (Grep and Read floor, lines read in this run):

- `code_of` line 53, `emit` 67, `stop` 88, `already_final` 97, `origin_ok` 116, `roles` 137, `record` 152, `shape` 201, `state_pass` 218, `cmd_state` 226, `find_merged_pr` 294, `newest_remote_tag` 326, `notes_token_line` 335, `prep_stop` 359, `record_gate` 367, `ancestor_gate` 382, `cmd_before` 397, `cmd_open` 475, `poll_script` 542, `checks` 559, `do_merge` 581, `cmd_merge` 588, `do_tag` 637, `cmd_tag` 655, `parse_args` 712, `main` 745.
- The prep legs live inline in `cmd_before` at lines 414 to 443. The remote-tag fallback that accepts a lightweight tag is in `cmd_state` line 238 and `cmd_tag` lines 693 to 698. The list window limits are `--limit 50` at lines 266, 301 and 605, `--limit 20` at 502, `--limit 100` at 445. The walk is `git rev-list --first-parent --parents -n 200` at 675.
- `open --kind back` accepts only `wanted="TAGGED"` at line 488.

Shell script `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (owned by issue 1384): `cmd_check` line 1074; the live-head comparison that refuses a moved staging tip is lines 1117 to 1120 (`check_refuse head_moved`).

Python `scripts/release_prep.py` (codegraph `symbolsOnly`, 47 symbols): `_section` 182, `_tags` 125, `_leg_unreleased_empty` 507, `_leg_tag_absent` 542, `_leg_source_tags` 553, `_leg_notes` 569, `LEGS` 586, `cmd_check` 635. Its notes token regex is `X\.Y\.Z|YYYY-MM-DD|\[[A-Z][^\]\n]+\](?![(\[:])` (line 575).

Python test `tests/skills/test_release_protocol.py` (2837 lines, 123 tests): `Scratch` 181, `FAKE_GH` string 84, `set_prs` 413, `merged_pr` 423, `seed_tag` 406, `seed_commit` 357, `seed_merge` 377, `run_state` 1003, `run_before` 1236, `merge_ready` 1857, `run_merge` 1888, `tag_ready` 2088, `run_tag` 2097, `test_every_stop_code_has_a_seeded_case` 2435, `raw_line_violations` 2461, `result_block` 2613, `RESULT_KEYS` 2604, `skill_text` 2666, and the SKILL text tests 2689 to 2837. The real-record test is skipped unless `RELEASE_TEST_RECORD_SH` is set (harness lines 209 to 210).

Command test `tests/commands/test_release_command.py` (160 lines): static text checks of `src/superclaude/commands/release.md`.

Page test `tests/docs/test_release_procedure.py` (365 lines): `test_page_has_the_go_wrong_table` at line 235 pins six rows below the header (line 241).

## Dependents

Callers inside `release.sh` (Grep, call sites confirmed by Read in this run):

- `find_merged_pr`: called by `cmd_state` (line 277) and `cmd_tag` (line 671).
- `record_gate`: called by `cmd_before` (412), `cmd_merge` (617) and `cmd_tag` (681).
- `ancestor_gate`: called by `cmd_before` (413) and `cmd_merge` (619).
- `checks`: called by `cmd_merge` (625) and `cmd_tag` (683).
- `shape`: called by `cmd_state` (254, 283), `cmd_merge` (598, 632) and `cmd_tag` (663, 680), and by `do_tag` indirectly through the stop on a differing peel.
- `do_tag`: called by `cmd_tag` (709). `do_merge`: called by `cmd_merge` (626).

Files that name `release.sh`, `/sc:release` or the skill (Grep, excluding `.dev/`):

- `src/superclaude/commands/release.md`, `src/superclaude/skills/sc-release-protocol/SKILL.md`, `src/superclaude/skills/sc-release-protocol/scripts/release.sh`
- `tests/commands/test_release_command.py`, `tests/skills/test_release_protocol.py`, `tests/skills/test_worker_contract.py` (the never-as-worker tuple)
- `docs/developer-guide/release-procedure.md`, `docs/testing/release/G06-pr-git-closeout.md`, `docs/designs/sc-release-testing.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`

## Pre-check

Run after the gate passed, read-only, Grep, Glob and Read (the shell and Markdown files are not indexed; no new readiness check). The plan was not edited by this step.

- Files named by the tasks: all exist (`release.sh`, `SKILL.md`, `templates/result.md`, `release.md`, the two test files, `tests/docs/test_release_procedure.py`, `tests/release_prep/test_check.py`, `scripts/release_prep.py`, `src/superclaude/cli/install_retired_data.py`, `.github/rulesets/protect-master.json`, `promote.sh`, `poll-ci-checks.sh`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_worker_contract.py`).
- Symbols and lines named by the tasks resolve: every `release.sh` function and line quoted in Tasks 2 to 6 was read in this run (`cmd_before` 397, `cmd_open` 475, `checks` 559, `do_merge` 581, `cmd_merge` 588, `do_tag` 637, `cmd_tag` 655, `find_merged_pr` 294, the `--limit` windows, the `-n 200` walk); every test function and line quoted in Tasks 1 to 11 was read (harness `FAKE_GH` 84 to 142, `skipif` 831 to 833, `test_state_reads_a_lightweight_tag` 1147, the tag tests 2129 to 2392, the SKILL text tests 2689 to 2837); `promote.sh` lines 560 to 568 show `git worktree add -b` against `release.sh` `-B`; `poll-ci-checks.sh` lines 94 to 96 show the required-only read; `CLAUDE.md` lines 135 and 152 hold the release-model sentence and the four-case list.
- Design lines cited exist in `.dev/issues/1385/design.md`: 109 (PREP), 133 (the go), 183 (rehearsal), 203 (no tag wanted), 268 and 272 (cuts 19 and 23), 314 (what only the rehearsal proves).
- Dependents of the touched symbols that no task names: `docs/testing/release/G06-pr-git-closeout.md` (checks that the skill file, the command and `release.sh` exist and that a bare `/sc:release` stops with usage), `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `docs/designs/sc-release-testing.md`, `src/superclaude/core/HOW-WE-WORK.md` lines 237 and 308 (the routing row and the command line, high level) and `src/superclaude/core/WORKER-CONTRACT.md` line 24 (never-as-worker list). None of them states a flow or a token this plan changes, so no task is added; the executor re-runs `tests/skills/test_worker_contract.py` and the routing tests under Task 13.
- Open point carried to the executor: the existing tests that pin behavior the plan changes are named in the tasks (the check-name order at line 2138, `wanted="TAGGED"` at line 2771, `test_state_reads_a_lightweight_tag`, the `already_final` lines at 2235 and 2359, the six-row page test); a test not named there that fails after a change is updated in the same task and noted in the ledger line.
