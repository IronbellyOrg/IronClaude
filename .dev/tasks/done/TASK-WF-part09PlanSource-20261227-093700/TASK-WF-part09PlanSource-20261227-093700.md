---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part09PlanSource-20261227-093700
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 09: say plainly which codebase-memory-mcp entry the installer removes

Source: ./source.md
Goal: No shipped description of the cleanup step claims that IronClaude proves it wrote a `codebase-memory-mcp` entry before removing it; the rule is stated instead.

## Constraints

- Nothing is built before the coordinator approves this plan.
- No behaviour changes: no test and no runtime message changes. In code only three descriptions change: the module docstring of `src/superclaude/cli/install_retired_mcp.py`, and the `install` help text and one comment in `src/superclaude/cli/main.py`. Each keeps its number of lines, because `docs/developer-guide/codegraph-integration.md` cites line numbers in both files.
- Release records (`docs/releases/`, older `CHANGELOG.md` entries, `docs/testing/`) are not changed. Wording about proof for receipt files and for retired commands, skills and agents stays.
- Never run `superclaude install`, `update` or `doctor`.
- No full local test run: the hosted checks on the pull request are the full gate. `.claude/` is never staged; `.dev/tasks` is always staged. No new GitHub issue. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 09)", with no closing word.

## Phase 1: The description

## Task 1: Correct the descriptions

Files: `src/superclaude/cli/install_retired_mcp.py`, `src/superclaude/cli/main.py`, `README.md`, `docs/user-guide/mcp-installation.md`, `docs/getting-started/installation.md`, `docs/getting-started/upgrading.md`, `docs/developer-guide/codegraph-integration.md`.

Read `_classify_cbm` and `_classify_serena` first. The rule to state: a user-scope `codebase-memory-mcp` entry is removed when its command is an absolute path to a file of that name, its type is stdio (or absent), and it has no arguments and no `env` or `headers`, also when a person added it by hand. It is kept when the path is `~/.local/bin/codebase-memory-mcp`, the binary exists and codegraph is not ready, or when the path ends in `/.local/bin/codebase-memory-mcp` under a different home folder. For Serena, proof of authorship holds only until codegraph is ready; no sentence may say it holds always.

The places: the docstring lines 1 to 7; `main.py` help text near line 63 and the comment near line 268; `README.md` line 64; `mcp-installation.md` line 66; `installation.md` lines 725 to 727; `upgrading.md` lines 36 to 37 and 143 to 144; `codegraph-integration.md` lines 99 and 103, and the two sentences on line 3 that say the cited files are unchanged since v6.0.0 and that the only changes in `main.py` are new commands after the cited lines. Short places (README, help text, comment, `upgrading.md` lines 36 to 37) may say "old registrations of a known shape" and need not repeat the whole rule.

Acceptance criteria:
- The full rule, with the words for a hand-added entry, is in the docstring, `mcp-installation.md`, `upgrading.md` and `codegraph-integration.md`; `installation.md` states it or links to one of these.
- None of the places above claims proof of authorship for `codebase-memory-mcp`, or for Serena once codegraph is ready.
- The line counts of the two source files are unchanged, and only docstring and comment lines differ.
- `tests/cli/test_install_retired_mcp.py` passes unchanged; ./artifacts/t1-tests.md is its evidence summary.

## Phase 2: Changelog and checks

## Task 2: Add the changelog entry and run the checks

Depends on: Task 1

Files: `CHANGELOG.md`.

Add one entry at the top of `## [Unreleased]`: "Changed: the guides say which codebase-memory-mcp entry the install step removes (issue 1766, part 09)", saying the behaviour is unchanged.

Acceptance criteria:
- The entry is at the top of `## [Unreleased]` and no other line of the file changes.
- `make lint` and `make verify-sync` end with exit code 0, and `tests/cli/test_verify_sync_hooks.py` passes; ./artifacts/t2-checks.md is their evidence summary.
