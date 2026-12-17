# Codegraph grounding for TASK-WF-fixEveryFindingO-20261215-070605

This package replaces TASK-WF-fixEveryFindingO-20261215-054701 (regenerate route of Wave 4R, archived under `.dev/tasks/archive/`). The readiness check runs once per run, so the run state below is the one recorded by the first generation of this run; the worktree, the index and the files under change have not moved since.

## Run state

- index_state: fresh
- checked_at: 2026-12-15T05:50:11Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release
- access: mcp (reused from the first generation of this run; not re-run)
- tokens: `graph:empty`. The index holds Python, YAML, JavaScript and TypeScript only; the shell scripts and every Markdown file are not indexed, so Glob, Grep and Read did the work for them.

## Resolved symbols

The symbols, functions and line numbers of `release.sh`, `record.sh`, `release_prep.py` and the test files are those recorded in `.dev/tasks/archive/TASK-WF-fixEveryFindingO-20261215-054701/artifacts/codegraph-grounding.md` (Resolved symbols and Dependents). New in this generation, each read in this run through the plan review and the debate (Read and Grep of the real files):

- `release.sh`: `cmd_tag` shared case `MERGED | TAGGED) ;;` at line 667 and `checks` at 683; `find_merged_pr` reads the staging tip at lines 299 to 301 and lists 50 merged pull requests; the PREP tokens `tags_none` 418, `changelog_missing` 419, `unreleased_missing` 424, `unreleased_entries` 425, `source_tags_missing` 426, `source_tags_stale` 437, `notes_missing` 439, `notes_template_left` 441 and `tag_exists` 416; the tag message format `Release v$VERSION - $TITLE (parent issue #$parent)` at line 640 with only control characters refused in the title (658); the failed-read lines `fail before why=ls_remote_failed` at 415 and 417.
- `tests/skills/test_release_protocol.py`: `seed_tag` message `Release {name}` at lines 406 to 408; the hand-made tag test at 2221 to 2235; `test_tag_a_remote_tag_that_peels_elsewhere_stops_on_the_shape` at 2367; stub prefixes at 549 to 554; `gh pr merge` count pin at 2748.
- `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` at line 3269, the exact-line scan at 3129 to 3140 and 3194 to 3201, the table rows at 4966 to 5040.
- Skill files for the practice comparison: `sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol`, `sc-reflect-protocol` each have `SKILL.md` under `src/superclaude/skills/`.

## Dependents

Same as the archived grounding file, plus: `tests/skills/test_worker_contract.py` is a dependent of every task that edits a `gh pr`, `gh api`, `git push`, `git merge` or `git worktree add|remove` line in `SKILL.md`, `release.sh`, `release.md` or `result.md` (its rows are keyed on the exact line text); the plan now names it in Constraints and in Tasks 2, 3, 4, 8, 9, 10, 11.

## Pre-check

Run after the gate passed, read-only, Grep, Glob and Read (no new readiness check). The plan was not edited by this step.

- Files named by the tasks all exist, including the eight protocol files of Task 7, `docs/releases/v6.3.0.md` (its `title:` line is line 2), `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`.
- Test functions named by the tasks exist: `test_state_reads_a_lightweight_tag` 1147, `test_open_wrong_state` 1742, `test_tag_creates_compares_pushes_and_proves_in_that_order` 2129, `test_tag_a_remote_tag_that_peels_elsewhere_stops_on_the_shape` 2367, `test_skill_pins_the_go_sentence_and_the_decision_needed_line` 2689, `test_page_has_the_go_wrong_table` (page test) 235.
- Gate result: frontmatter keys 8, 4 phases, 14 tasks contiguous, 14 acceptance blocks, no numbered or checkbox lines, no HTML comment, no absolute path, no old package prefix, no em or en dash, every `Depends on:` names a lower task, and all 12 criteria ids of `source.md` sit on `Covers:` lines inside tasks and nowhere else.
