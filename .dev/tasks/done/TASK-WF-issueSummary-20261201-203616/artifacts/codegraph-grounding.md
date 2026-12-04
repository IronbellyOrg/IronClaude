# Codegraph grounding: TASK-WF-issueSummary-20261201-203616

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-01T20:36:32Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921
- access: mcp
- degraded: graph:unresolved (status reports 189244 unresolved references from an interrupted index run, so caller edges can be missing); graph:empty (the change is Markdown templates, prose pins and test files, which the graph does not index)
- Lookups used: Grep, Glob and Read (floor). No graph row is cited.

## Resolved symbols

- `KNOWN_CORE_FILES` in `src/superclaude/cli/install_core.py:15-30` (frozenset of 12 names; the installer copies every `*.md` of `src/superclaude/core/`, glob at line 59).
- Rule 10: `src/superclaude/core/CLAUDE.md:43` (one line, starts "10. **Issues**").
- `RULE_10_LINE` in `tests/commands/test_issue_command.py:16-20`; the same sentence sits at `src/superclaude/skills/sc-issue-protocol/SKILL.md:20` and `src/superclaude/commands/issue.md:21`.
- Stubs `src/superclaude/core/ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`: four `##` headings each, pinned by `tests/cli/test_issue_body_templates.py:20-24,38-46`.
- Fix approach and Test plan bullets: `src/superclaude/skills/sc-issue-protocol/refs/create.md:85-86` (found by text under "Required plan sections").
- `_BUG_SIMPLE_BODY`, `BUG_COMPLEX`: `tests/skills/test_issue_protocol.py:48-73`.

## Dependents

Files that name the two stubs (Grep `ISSUE-BACKLOG|ISSUE-HANDOFF`, outside `.dev/` and `.claude/`): `tests/commands/test_issue_command.py`, `tests/cli/test_issue_body_templates.py`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/commands/issue.md`, `src/superclaude/cli/install_core.py`, `docs/developer-guide/technical-architecture.md`, `docs/designs/sc-issue-command.md`, `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md`, `CHANGELOG.md`, plus release history under `docs/testing/v5.0.0/`, `docs/testing/v6.0.0/` and `docs/releases/v5.0.0.md` (history, not edited).

Files that name the four `/sc:issue` templates (Grep `issue-(bug|feature)-(simple|complex)`): `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_estimate_filter.py`, eight `tests/skills/fixtures/issue_create/issue-*.json` fixtures, the four templates, `scripts/estimate_filter.py`, `refs/create.md`, `SKILL.md`, `docs/designs/sc-issue-command.md`.

Files that name "Root Cause Analysis" for the complex bug template: `tests/skills/test_issue_protocol.py`, `templates/issue-bug-complex.md`, `docs/designs/sc-issue-command.md` (other hits are unrelated agents and `RULES.md`).

## Pre-check

Checked 2026-12-01 with Grep, Glob and Read (no graph lookup). All 11 tasks name files that exist: the five pinned test files, `src/superclaude/commands/troubleshoot.md` (has `--scope`), `settle.sh`, the docs and `CHANGELOG.md` (`## [Unreleased]` at line 5), `issue_criteria.py:288` (`extract_items`), `refs/create.md`, the four templates. The three new core files (`ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-TIERS.md`) do not exist yet by design. Dependents of the touched files that no task edits on purpose: the eight `tests/skills/fixtures/issue_create/issue-*.json` fixtures, `scripts/estimate_filter.py`, the release-history files under `docs/testing/v5.0.0/`, `docs/testing/v6.0.0/` and `docs/releases/v5.0.0.md`. Result: 0 missing files, 0 unnamed dependents that need an edit.
