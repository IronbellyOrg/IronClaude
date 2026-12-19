# Codegraph grounding

## Run state

- index_state: fresh (`codegraph_status` at the start of Wave 1: 0 added, 0 modified, 0 removed; latest file indexed 2026-12-16T18:52:22Z)
- checked_at: 2026-12-16T19:51Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- access mode: MCP tools
- graph tokens: none. The work is prose (Markdown) and tests, so Grep, Read and the file lists did the lookups; codegraph rows would add nothing for Markdown.

## Resolved symbols

- `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` (187 lines before), `refs/*.md` (16 files), `data/error-codes.json` (38 codes, read by `scripts/lib/closeout.py:63`), `data/vocabulary.json` (`waves`, `unbuilt_waves` = [8, 12]).
- `src/superclaude/commands/iteration-plan.md` (101 lines before), `docs/user-guide/commands.md:463-509`, `docs/designs/sc-iteration-plan.md` (1253 lines before).
- `tests/skills/test_iteration_plan_protocol.py` (2781 lines before): helpers `_section`, `_files`, `_rel`, `_frontmatter`, `_table_rows`; constants `DENY_NAMES`, `DENY_BRANCHES`, `LITERAL_PATTERNS`.
- `tests/commands/test_iteration_plan_command.py` (669 lines before): checkers `check_options`, `check_boundaries`, `check_corrected_sentences`.

## Dependents

- `tests/commands/test_iteration_plan_command.py:13` imports `DENY_BRANCHES`, `DENY_NAMES` from the protocol test.
- The ClickUp skill (worktree `iteration-clickup-build-c1`) imports `DENY_NAMES`, `LITERAL_PATTERNS` and others from the protocol test: `tests/commands/test_iteration_clickup_command.py:13`, `tests/skills/iteration_clickup/test_api_facts.py:15`. Eight names in all must stay importable.
- `tests/skills/iteration_plan/test_approved_guard.py:128-140` plants a write into `refs/approve.md` and `SKILL.md` of a copy, so both files must still exist.
- `tests/skills/test_worker_contract.py` names `/sc:iteration-plan` in two lists and in source-label entries for `scripts/lib/gh.py` and `intake.py` (not the prose).
- No code, template, agent, hook or test names `refs/handoffs.md`, `refs/publish.md`, `refs/refresh.md` or `refs/dependencies.md` except `SKILL.md` and the protocol test (`SKILL_CALL_FILES`, `UNBUILT_REFS`, `BUILT_REFS`).

## Pre-check

(filled in Wave 4)
Wave 4 pre-check (Grep and `test -f`, no codegraph): every file the tasks name exists; the 15 refs and the 8 importable names of the protocol test resolve; the dependents listed above are the only ones found; no dependent of the four deleted refs exists outside `SKILL.md`, the protocol test and the design page (Task 8). Unnamed dependents: `tests/skills/test_worker_contract.py` and `tests/hooks/test_iterplan_worker_guard.py` run after the strip but need no edit.

Wave 4 pre-check and Wave 4R recorded: reviews 1 (2 blocking, 5 medium, 6 note) and 2 (PASS) in .dev/reflect/pre-resultStripPlann-20261216195900/.
