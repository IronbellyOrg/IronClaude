# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-27T02:27:19Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1576
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1576
- access: mcp
- tokens: graph:empty (the changed files are Markdown and a new shell script, which the index does not hold; Grep, Glob and Read were used for them)
- note: an index build was running at the first check; the check waited until it ended, then `codegraph_status` reported 0 added, 0 modified, 0 removed.

## Resolved symbols

- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:346`: the `- **Wave 0 (all ordinals):**` bullet; it holds "Then open the PR with `gh pr create --repo "$REPO" --base <base> --head <head> --title "..." --body "..."`" and the L0 sentence ending "byte-for-byte identical to today (AC-1)." (Read).
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:349`: the `- **Wave 0 evidence range check` bullet; line 350 is the `- **Wave 0 create-or-attach engage` bullet; line 351 is the `- **Wave 0 head binding` bullet (Read).
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:436-440`: the `## Error Handling` table; line 440 is the evidence range check row (Read).
- `src/superclaude/commands/pr-submit.md:26` (Required Input row), `:60` (`--title` / `--body` option row), `:110-111` (Activation) (Read).
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/`: eight existing `.sh` helpers; no body checker exists (Glob).
- `.github/PULL_REQUEST_TEMPLATE.md`: eleven `## ` headings, lines 3, 7, 11, 18, 25, 32, 38, 43, 55, 88 and 92 (Read; `grep -c` confirms 11).
- `plugins/superclaude/`: holds no copy of the pr-submit skill or command (Glob `plugins/superclaude/**/*pr-submit*`: no files).
- A search for `PULL_REQUEST_TEMPLATE` under `src/superclaude/` finds nothing (source accuracy check, row 1).

## Dependents

Found with Grep and Read; these read the files the plan changes.

- `tests/pr_submit/test_pre_pr_checks.py:371-403`: reads SKILL.md, pins the plan gate bullet and its place between the `- **Wave 0 (all ordinals):**` bullet and the `- **Wave 0 head binding` bullet.
- `tests/pr_submit/test_static_grep.py:664-667`: pins the L0 sentence of the first Wave 0 bullet verbatim; `:789` walks every file in the skill folder.
- `tests/pr_submit/test_worktree_protocol.py`: reads SKILL.md and the command file and pins the head binding bullet and the worktree section.
- `tests/pr_submit/test_merge_guard_protocol.py:1338` and `tests/pr_submit/test_conflict_sync_protocol.py:572`: walk every file in the skill folder.
- `tests/skills/test_worker_contract.py:3499`: quotes "Then open the PR with" from SKILL.md line 346.
- `tests/core/test_pr_template_headings.py` and `tests/core/test_pr_template_launch_contexts.py`: read the template, which the plan does not change.
- No Python symbol is changed, so no caller rows apply.

## Pre-check

Advisory, run after the Wave 3 gate passed, with Grep, Glob and Read (no new readiness check).

- Task 1: `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` and `tests/pr_submit/test_set_draft_state.py` exist; the two files the task creates do not exist yet. The three folder-walking tests it names exist.
- Task 2: SKILL.md lines 348, 349, 350, 351 and 440 hold the bullets and the row the task names; `tests/pr_submit/test_pre_pr_checks.py:371-403` and `tests/skills/test_worker_contract.py:3499` exist as cited.
- Task 3: `src/superclaude/commands/pr-submit.md:60` holds "PR title / body." and line 110 opens the Activation rule.
- Task 4: `Makefile` targets `lint`, `verify-sync` and `sync-dev` are named by the project `CLAUDE.md`; the two template tests under `tests/core/` exist.
- Dependents no task names: none found. Nothing else under `src/`, `tests/`, `docs/` or `plugins/` quotes the `--title` / `--body` row text or the Error Handling rows the plan touches.
- Result: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
