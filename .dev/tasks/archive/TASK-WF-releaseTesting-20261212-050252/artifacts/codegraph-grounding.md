# Codegraph grounding (plan TASK-WF-releaseTesting-20261212-050252)

## Run state

- index_state: not trusted (graph:foreign_index not excluded). `codegraph_status` answered with 5573 files and 0 pending changes on 2026-12-12 but does not print the worktree root it indexes, so this run did not call lookup tools and used Glob, Grep and Read (the permanent floor).
- checked_at: 2026-12-12T05:03:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill (branch clayphi/issue-1267, from origin/integration 1b5ece8be)
- graph token: graph:foreign_index

## Resolved symbols

Read with Grep and Read on 12 Dec 2026 (file and size in lines):

- src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py (930 lines; `MAX_CALLS = 20` at line 64; `parse_args` 285; `validate` 300; `sync_issue_side` 505; `sync_project` 750; `prepare` 865; `main` 896; `ITEMS_QUERY` 109; `MOVE_MUTATION` 138)
- tests/skills/test_issue_prepare.py (845 lines, 46 tests, drift tests near line 782)
- src/superclaude/skills/sc-issue-protocol/refs/prepare.md (73 lines; lines 9, 58, 73 state the helper's flag limits and that it never removes an assignee)
- src/superclaude/skills/sc-closeout-protocol/ (SKILL.md 127 lines, scripts/settle.sh and scripts/branch-landed.sh: the model for shape), src/superclaude/commands/closeout.md (100 lines), tests/commands/test_closeout_command.py (176), tests/skills/test_closeout_protocol.py (6021)
- src/superclaude/core/WORKER-CONTRACT.md line 24 (never-as-worker list), tests/skills/test_worker_contract.py (`NEVER_AS_WORKER` at line 981, used at lines 1280 and 2049)
- src/superclaude/core/HOW-WE-WORK.md (392 lines) and its byte copy plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
- tests/recommend/test_routing_refresh.py line 37 (`_POST_REFRESH_ADDITIONS`), tests/core/test_how_we_work_routing_table.py line 27 (`_OTHER_COMMANDS`)
- docs/user-guide/commands.md (1476 lines), tests/cli/test_cli_registration.py (139 lines, roster at lines 31 to 43), tests/pr_submit/test_static_grep.py (958 lines, helpers at 31 and 71 to 133)
- docs/testing/v6.0.0/c-e2e-run.sh (214 lines), docs/testing/v5.0.0/ (the guides to reuse)
- The pr-submit option `--frozen-head` is present on origin/integration in src/superclaude/commands/pr-submit.md (line 57)

## Dependents

- A new command named `release-testing` is read by every enumerator the registration tasks list: the installer finds commands and skills by directory (no edit), the never-as-worker tuple, the two routing tests, the plugin parity test of HOW-WE-WORK.md, `make verify-sync`.
- `issue_prepare.py` is called by `/sc:issue --claim --prepare` and `--create --prepare` (refs/prepare.md); new flags are additive and default off, so those callers keep working.

## Pre-check

Checked 12 Dec 2026 with Glob, Grep and Read (graph:foreign_index, floor used):

- Existing files named by tasks (all exist): `issue_prepare.py`, `tests/skills/test_issue_prepare.py`, `refs/prepare.md` and `SKILL.md` of sc-issue-protocol, `refs/create.md`, `refs/labels.md`, `templates/issue-feature-simple.md`, `scripts/comment_scan.py`, `WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `HOW-WE-WORK.md` and its plugin copy, the two routing tests, `docs/user-guide/commands.md`, `tests/cli/test_cli_registration.py`, `tests/pr_submit/test_static_grep.py`, `docs/testing/v6.0.0/c-e2e-run.sh`, `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md`, `CLAUDE.md`, the closeout command, skill and their two test files.
- Files the plan creates (do not exist, by design): everything under `src/superclaude/skills/sc-release-testing-protocol/`, `src/superclaude/commands/release-testing.md`, `docs/testing/release/`, `docs/designs/sc-release-testing.md`, and the new tests.
- Dependents of touched symbols: `issue_prepare.py` is called only through `refs/prepare.md` (claim Wave 3b and create step 6b); the new flags default off. `NEVER_AS_WORKER` is read at `tests/skills/test_worker_contract.py` lines 1280 and 2049. Not yet named by a task: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 991 (named inside Task 25) and `src/superclaude/commands/README.md` (design says no edit).
- Unverified: whether `lint-architecture` is a Makefile target name (Task 16 names it; the executor must read the Makefile first).
