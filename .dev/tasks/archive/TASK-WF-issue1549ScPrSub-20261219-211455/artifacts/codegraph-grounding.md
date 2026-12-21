# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 5381 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-19T21:12:39Z)
- checked_at: 2026-12-19T21:15Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1549
- access mode: mcp

## Resolved symbols

- `final_release_decision`, `FinalEvidence`, `GuardDecision`: `src/superclaude/pr_submit/merge_guard.py` (lines 124-130, 550-571, 596-671; each read in full).
- `codex_security_review`, `open_bot_threads`, `fresh_poll_evidence`: `src/superclaude/pr_submit/reviewers.py` (lines 217-312; read in full). `_augment_entries`, `_sha` are imported at the top of that file.
- Exports: `src/superclaude/pr_submit/__init__.py` lines 118 and 122 (imports), 226 and 234 (`__all__`).
- Prose: `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` lines 179-233 (Final release), 308-327 (Exit report); `SKILL.md` lines 285 (result field table), 341, 344 (Wave 8 and Wave 8b).
- Reused as they are: `refs/finding-verify.md` line 31 (Wave 3 already confirms a finding's line is within the diff hunks); `/sc:issue --create`; `scripts/set-draft-state.sh`.

## Dependents

- `final_release_decision` callers: `tests/pr_submit/test_merge_guard.py` (`final`, line 1164; line 1105), `tests/pr_submit/test_merge_guard_scenarios.py` (`final_release` 633, `_ready_call` 594), `__init__.py` re-export.
- `codex_security_review` callers: `fresh_poll_evidence` (reviewers.py:288), `tests/pr_submit/test_codex_security_review.py` (many), `tests/pr_submit/test_merge_guard_scenarios.py` (`security_of` 2073, 2134), `__init__.py` re-export.
- Tests that pin the old hold rules and change with the decision: `test_merge_guard.py` (rows 11 and 12, lines 1271-1280; 1343-1375), `test_merge_guard_scenarios.py` (HOLD `review_pending` asserted at 1398, 2046, 2111, 2120, 2441, 2644, 2717, 2746), `test_merge_guard_protocol.py` (245, 349-350, 824).
- Docs that state the old rule: `docs/developer-guide/pr-submit-merge-guard.md` lines 55 and 63-64 and the `FinalEvidence.security_review` paragraph; `docs/user-guide/flags.md` line 235.

## Pre-check

All files named by the nine tasks exist (src and tests paths, `refs/merge-guard.md`, `SKILL.md`, the two docs, `CHANGELOG.md`). Every symbol named resolved by Read or codegraph in Wave 1/2: `final_release_decision`, `FinalEvidence`, `GuardDecision.notes`, `codex_security_review`, `fresh_poll_evidence`, the helpers `final`, `run_guard`, `clean_evidence`, `check` (test_merge_guard.py 1132-1173) and the four scenario test names. Dependents of the touched symbols not named by a task: none found (callers listed above are all covered by Tasks 3, 4, 5 and 8).

One lead found by the pre-check, for the Wave 4 review: Task 6 names `in_diff` as the way the session tells that a finding is outside the pull request's changed lines. `Finding.in_diff` exists (`src/superclaude/pr_submit/models.py:185`) and the router reads it (`severity_router.py:178`), but the only setter is `raw.get("in_diff", True)` at `severity_router.py:112`; no code in `pr_submit/` sets it false for a bot thread, and `refs/finding-verify.md:31-33` describes dropping an ungroundable finding, not tagging one. Whether the session can evaluate "outside the changed lines" through `in_diff` is therefore unproven.
