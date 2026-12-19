# Codegraph grounding (TASK-WF-design-20261217-042930)

## Run state

- index_state: error (the status answer carried "Changes since index: unknown (measurement timed out or failed)", which the readiness guide classifies as the catch-all `error`)
- token: graph:parse_failed
- checked_at: 2026-12-17T04:29:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
- access: mcp (codegraph_status listed; lookup tools were not called because the index is not fresh)
- floor used for every lookup below: Grep, Glob and Read of the live files at origin/integration acc38359b

## Resolved symbols

Read in full this run (live files, not graph rows):

- scripts/release_prep.py: `_dirty` (434), `_committed` (449), `_tree_step` (464), `cmd_propose` (566), `_leg_entries_kept` (704), `_leg_scope` (805), `LEGS` (824), `cmd_check` (886), `main` (973), `_allowed` (113), `GIT_READS` (41), `TITLE_PREFIX` (68), `PREP_PATHS` (69).
- src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py: `tag_state` (121), `_default_branch` (169), `cmd_lineage` (196), `_classify` (327), `cmd_baseline` (375), `cmd_stub` (545), `cmd_finish` (595), `COMMANDS` (649), `entry` (658).
- Skill and command files named in section 5 of ./source.md: sc-post-release-protocol/SKILL.md, refs/additive-diff.md, refs/workstream-playbook.md, templates/post-release-manifest.json, templates/post-release-report.md; sc-release-prep-protocol/SKILL.md and refs/prep-items.md; sc-release-testing-protocol/SKILL.md, refs/fix.md, refs/run.md; sc-release-protocol/SKILL.md and templates/result.md; commands post-release.md, release-prep.md, release.md, release-testing.md; docs/developer-guide/release-procedure.md.

## Dependents

Callers confirmed by reading the call site (Grep with word boundary, then Read):

- `_dirty`: one caller, `_tree_step` at scripts/release_prep.py:503.
- `_committed`: one caller, `_tree_step` at :538.
- `_tree_step`: one caller, `cmd_propose` at :608.
- `_leg_scope`: no direct caller; it is a member of `LEGS` (:824-834) and runs from `cmd_check`.
- resolve.py `COMMANDS` dispatch: `entry` (:658-661) is the only reader.

Tests that pin the touched code or text (named in ./source.md section 7.2; counted by Grep over tests/): tests/release_prep/test_propose.py, test_check.py, test_script_rules.py, test_parity.py, conftest.py; tests/skills/test_release_prep_protocol.py, test_release_prep_recovery.py, test_post_release_base_branch.py, test_post_release_contract.py, test_post_release_manifest.py, test_post_release_resolve.py, post_release_fixtures.py, test_release_protocol.py, test_release_testing_protocol.py, test_worker_contract.py; tests/commands/test_release_prep_command.py, test_post_release_command.py, test_release_command.py; tests/docs/test_release_procedure.py, test_post_release_docs.py; tests/core/test_how_we_work_routing_table.py; tests/recommend/test_routing_refresh.py; tests/unit/test_cli_install.py. Also found by Grep and not named in the source: tests/cli/test_how_we_work_install.py, tests/commands/test_help_command.py, tests/commands/test_frontmatter_delimiters.py, tests/docs/test_retired_docs_absent.py (each to be re-read by the task that edits the file it pins).

## Pre-check

Floor (Grep, Glob, Read; no codegraph call, index_state error). Result: all 56 existing files named by tasks 1 to 14 exist at origin/integration acc38359b; the three new test files (tests/skills/test_post_release_anchor.py, tests/release_prep/test_docs_sync.py, tests/skills/test_release_prep_runs_post_release.py) do not exist yet, as the plan says; every symbol named by a task (`_dirty`, `_committed`, `_tree_step`, `_leg_scope`, `cmd_check`, `cmd_propose`, `cmd_baseline`, `cmd_stub`, `cmd_finish`, `COMMANDS`, `_default_branch`, `_parse`) resolves at the line the task gives. Dependents of the touched symbols that no task names: tests/cli/test_how_we_work_install.py, tests/commands/test_help_command.py and tests/docs/test_retired_docs_absent.py are named in Tasks 13 and 14 as files to read; tests/commands/test_frontmatter_delimiters.py reads command front matter (no task changes any front matter delimiter).
