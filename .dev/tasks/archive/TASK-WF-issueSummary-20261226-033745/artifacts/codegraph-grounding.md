# Codegraph grounding

## Run state

- index_state: unknown (the status tool reported "Changes since index: unknown (measurement timed out or failed)" and pending references from an interrupted index run)
- checked_at: 2026-12-26T03:38Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1228
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1228
- access mode: MCP tool `codegraph_status`, one call
- token: graph:stale (not fresh, so every lookup of this run used Grep, Glob and Read)

## Resolved symbols

The change is to prose and one test constant, found with Grep and Read.

- `CLAUDE.md:80` heading of the section "Never Hardcode `src/superclaude/` Paths in Installed Primitives"; `CLAUDE.md:91` the core doc row of its table; `CLAUDE.md:96` the "Dual surface" paragraph that gets the sentence.
- `tests/core/test_project_claude_md_absolute_rules.py:28-30` `_HARDCODE_RULE`; line 42 its entry in `_SECTION_SHA256`; lines 36-38 the issue 1689 comment whose style the new comment follows; lines 60-74 `_section`, `_sha256` and `test_rule_section_is_unchanged`; line 93 `_MAX_CLAUDE_MD_BYTES = 18846`; lines 100-105 `test_claude_md_does_not_grow`.
- `CLAUDE.md` is 18,785 bytes (`wc -c`), so 61 bytes are free under the ceiling.

## Dependents

Tests that read the text of the root `CLAUDE.md` (Grep for the quoted file name in `tests/**/*.py`, then the path each hit builds):

- `tests/core/test_project_claude_md_absolute_rules.py:15` reads it; fingerprint, key phrases and size ceiling. The fingerprint of the changed section must be refreshed; the two key phrases of that section (`make sync-dev`, `~/.claude/skills/<name>/SKILL.md`) stay in the text.
- `tests/core/test_claude_md_worktree_rule.py:5` reads it; checks the worktree section, which is not touched.
- `tests/core/test_default_branch_agreement.py:24` reads the `gh pr create ... --base` line, which is not touched.
- `tests/core/test_how_we_work_routing_table.py:346` scans it for a forbidden `@` import of the routing guide; the sentence adds none.

Hits that read a different file and are not dependents: `tests/cli/test_bash_inspection_policy.py:32`, `tests/cli/test_issue_body_templates.py:19`, `tests/core/test_claude_md_routing_block.py:16`, `tests/core/test_codegraph_guide.py:138` (all `src/superclaude/core/CLAUDE.md`); `tests/cli/test_init_lite.py`, `tests/hooks/test_freshness_subagent_start_policy.py:134`, `tests/review/decide/eval/test_cases.py`, `tests/identity/test_no_typed_names.py:121`, `tests/complexity_facts/test_complexity_facts.py` (temporary files or the file name only).

`tests/skills/test_primitive_dual_surface_lookup.py` does not read the root `CLAUDE.md` (accuracy check row 6); it is run because the issue names it.

Other maintained copies of the paragraph: none. Grep for "Dual surface" outside `.dev/` returns only `CLAUDE.md:96`; the 49 other tracked hits are under `.dev/` (archived transcripts, saved evidence, research), listed in `.dev/issues/1228/accuracy-check.md`.

## Pre-check

Done with Grep and Read (index not fresh; no second readiness check).

- Task 1: both files it names exist (`CLAUDE.md`, `tests/core/test_project_claude_md_absolute_rules.py`); the lines it cites (80, 91, 96; 36-38, 42, 93) hold the text it describes; the four dependent test files and `tests/skills/test_primitive_dual_surface_lookup.py` exist.
- Dependents of the touched text that the task does not name: 0.
- Count: 1 task checked, 0 missing files, 0 unnamed dependents.
- Note: the plan has one phase and one task although depth `standard` names 4 to 8 phases; the coordinator's brief for issue 1228 orders a single task, and `.dev/tasks/done/TASK-WF-remediationSourc-20261223-034556` is an earlier one-task plan at the same depth.
