# Codegraph grounding for TASK-WF-designSpec-20261222-211729

## Run state

- index_state: fresh (`codegraph_status` showed 0 added, 0 modified, 0 removed; 5817 files indexed)
- checked_at: 2026-12-22T21:14:09Z (status call made at the start of this run; a second status call before Wave 1 symbol lookups showed the same state)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1582
- projectPath passed: /home/coder/workspaces/worktrees/IronClaude/issue-1582
- access: mcp (lookup tools listed); codegraph 1.6.2
- tokens: none. Markdown is not indexed, so every statement about the guide and the other documents was checked with Read, Grep and Bash (the permanent floor).

## Resolved symbols

| Symbol or file | Where | How resolved |
|---|---|---|
| `_the_one_line_starting(path, opening)` | tests/docs/test_post_release_docs.py:90 | `codegraph_search`, confirmed by Read of lines 80 to 106 |
| `ROOT` (reads `POST_RELEASE_DOCS_ROOT`) | tests/docs/test_post_release_docs.py:11 | `codegraph_node` symbols-only outline, confirmed by Read |
| `_guide(heading)` | tests/docs/test_post_release_docs.py:119 | outline; a name clash for the new helper, so the plan names the new helper `_guide_text` |
| `DEV_GUIDE` | tests/skills/test_closeout_protocol.py:3775 | `codegraph_search`; used once, at line 4299 |
| last existing test | tests/docs/test_post_release_docs.py:259 `test_the_changelog_entry_names_the_right_owner_of_the_stop_codes` | outline |
| `NEVER_AS_WORKER`, `P1_COMMANDS`, `UNATTENDED_EXPECT` | tests/skills/test_worker_contract.py:1100, 1122, 1162 | Grep |

## Dependents

- `_the_one_line_starting` has two callers (codegraph_callers): `test_developer_guide_never_as_worker_list_names_post_release` (line 101) and `test_orchestrator_page_never_worker_list_names_post_release` (line 109). The plan does not edit the helper; the second caller reads docs/user-guide/orchestrator-mode.md and is unaffected by the guide rewrite.
- `ROOT` is read by `_changelog` (17), `_guide_section` (29), the helper at 90, `_guide` (119) and several tests; a test at line 198 replaces it with `monkeypatch.setitem(globals(), "ROOT", tmp_path)`. The new helper must read `ROOT` at call time (Task 1).
- `DEV_GUIDE` is read only by `test_developer_guide_names_closeout_on_the_never_as_worker_list` (line 4296); it reads a fixed repository path, so it cannot be pointed at a saved old guide.
- The guide is linked by name from docs/developer-guide/README.md and by five anchors from docs/developer-guide/documentation-index.md (lines 104 to 108 and 169) and docs/developer-guide/orchestration-cli-internals.md (line 5); none is edited by this plan, so the five anchored headings keep their exact text (Constraints, Task 2).
- Design records that cite guide line numbers or subsection numbers in prose (docs/designs/sc-closeout.md, docs/designs/orchestrator-mode.md, docs/designs/sc-release-testing.md, docs/designs/sc-issue-command.md) are out of scope; subsections 3.6, 4.1 and 4.3 keep their numbers.

## Pre-check

Result, 2026-12-22: 16 tasks checked; every file a task names exists (25 repository files and the two installed files `~/.claude/WORKER-CONTRACT.md` and `~/.claude/CODEGRAPH.md`); the symbols and line anchors resolve (`## Usage` at src/superclaude/skills/sc-task-protocol/SKILL.md:42, LIGHT execution at 112 and the tier table row at 134, `performance-profile` at src/superclaude/commands/business-panel.md:6, the markdownlint hook at .pre-commit-config.yaml:87 to 90, `NEVER_AS_WORKER` and `UNATTENDED_EXPECT` in tests/skills/test_worker_contract.py). The guide holds no `/sc:iteration-plan` today (0 occurrences), which Task 2 and Task 11 rely on. Dependents of the touched symbols that no task names: none found; the only unnamed reader of the guide text is tests/skills/test_closeout_protocol.py, which Constraints and Tasks 2, 11 and 16 name. Notes: origin/integration is 15 commits ahead of HEAD 7959bdb7a, so Task 16 re-runs source counts if the base moves; pre-commit is not installed here, so markdownlint may not run (Task 16 logs it).

## Regeneration note

This package regenerates TASK-WF-designSpec-20261222-211729 after its first review (route regenerate). The readiness check of the run (Run state above) is reused: it is once per run. The Resolved symbols, Dependents and Pre-check sections describe the files and symbols the first plan named; the regenerated plan names the same files. The Pre-check is re-run below.

## Pre-check (regenerated plan)

Checked by Glob and shell test, no codegraph lookup (the grounded files are documents and one test file; the index state is the one recorded under Run state).

- 25 repo paths named in the regenerated plan: 24 exist; `src/superclaude/commands/summary.md` does not exist, and the plan names it on purpose as the dead path at old guide line 1312 that Task 14 removes.
- Installed files `~/.claude/WORKER-CONTRACT.md` and `~/.claude/CODEGRAPH.md` exist; Makefile, pyproject.toml and .pre-commit-config.yaml exist.
- Dependents of the symbols the plan touches are unchanged from the first plan: `_the_one_line_starting` (line 90), `ROOT` (line 11, replaced by a test at line 198), `_guide` (line 119, a different helper), the two pinned tests (lines 101 and 4296). New names `_guide_text`, `_section`, `_hits_message` collide with no existing name in tests/docs/test_post_release_docs.py.
