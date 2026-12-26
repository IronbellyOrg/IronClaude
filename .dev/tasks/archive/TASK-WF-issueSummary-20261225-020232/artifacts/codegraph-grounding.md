# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T02:03:46Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1247
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1247
- access: mcp
- tokens: none

## Resolved symbols

All ranges below were Read after the lookup.

- `run_validation_gates` — `src/superclaude/pr_submit/fsm.py:542-564`; constants `VALIDATION_GATES` (`:533`) and `MANDATORY_GATES` (`:539`).
- `evaluate_push_decision` — `src/superclaude/pr_submit/fsm.py:220`; predicate 2 is `validation_status == "validated"` (`:239`).
- `is_cross_cutting` — `src/superclaude/pr_submit/fsm.py:772`.
- `conflict_validation_status` — `src/superclaude/pr_submit/conflicts.py:1215-1225`; the conflict push gate's predicate 2 at `:1178`.
- VAL gate list — `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:371-383`; `--worktree` command rule at `:283`; base-branch read precedent (`git show origin/<base>:.github/branch-roles.conf`) at `:348`.
- Conflict VAL — `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:132-152`.
- Run-log events `validation_started` / `validation_completed` — `src/superclaude/pr_submit/models.py:70-71`; `RunLog.append(event: dict)` at `src/superclaude/pr_submit/run_log.py:115`.
- State text — `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:30` (a file `tests/pr_submit/test_static_grep.py:37` keeps free of the tokens `gh` and `git`).
- Manual test page — `docs/testing/v5.0.0/user/D07-pr-submit.md:291`.
- Command file — `src/superclaude/commands/pr-submit.md:102`.
- No `plugins/superclaude/skills` copy of the pr-submit skill exists (directory listing, 2026-12-25).

## Dependents

`codegraph_callers run_validation_gates`: 7 shown / 7 total.

- `conflict_validation_status` — `src/superclaude/pr_submit/conflicts.py:1222` — resolution: call-site-verified (Read).
- `tests/pr_submit/test_validation_gate.py:52,58,60,63,96,113` — resolution: call-site-verified (Grep with line numbers).
- Import pin: `tests/pr_submit/test_conflicts_core.py:2526` allows `conflicts.py` to import only `run_validation_gates` from `fsm` (Grep, Read).
- `conflict_validation_status` users (Grep): `tests/pr_submit/test_conflict_e2e.py:605,903`, `tests/pr_submit/test_conflicts_core.py:1554-1555`, `src/superclaude/pr_submit/__init__.py:48,174`, and the skill text `refs/conflict-mechanical.md:144`.
- Text pins on the sections this plan edits: `tests/pr_submit/test_worktree_protocol.py:22-39` (tokens of the `## Worktree binding` section), `tests/pr_submit/test_conflict_sync_protocol.py:131,249` (`uv lock --check`), `tests/pr_submit/test_static_grep.py:136-147` (no `gh`/`git` token in core-pure refs).

## Pre-check

- Tasks checked: 4. Files named by tasks: 11, all exist (`test -f`). Section headings named by tasks exist: `## VAL` (`SKILL.md:371`), `## Worktree binding` (`SKILL.md:278`), `## 6. VAL for a conflict cycle` (`conflict-mechanical.md:132`), `## Behavioral Flow` (`pr-submit.md:100`). The D07 page holds the citation `SKILL.md:284-288` once.
- Symbols resolve: `run_validation_gates`, `is_cross_cutting`, `conflict_validation_status`, `evaluate_push_decision`. The four new function names do not exist yet (Grep: no match), so no name clash.
- Dependents of touched symbols that no task names: none found. No existing symbol is edited; `run_validation_gates` keeps its 7 callers untouched.
