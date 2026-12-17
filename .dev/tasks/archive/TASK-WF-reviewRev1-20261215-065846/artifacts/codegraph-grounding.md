# Codegraph grounding: TASK-WF-reviewRev1-20261215-065846

This run regenerated the plan of the archived package TASK-WF-review-20261215-055612. The readiness check was run once in that run and its record is reused here (a regenerate run is one run; no second check).

## Run state

- index_state: fresh
- checked_at: 2026-12-15T05:56:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
- access: mcp (codegraph_search, codegraph_node, codegraph_callers, codegraph_callees, codegraph_impact, codegraph_files are listed)
- status answer: 5806 files, 81117 nodes, no changes since index
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: not set
- degraded tokens: none
- note: new files (the review copy, the plan folders) are read with Read, not through the graph

## Resolved symbols

Each row is a lead; the plan names a range only after it was read in this run. Rows carry over from the archived package's artifact (same files, same commit db78c8a88), with the additions of this regeneration marked new.

| Symbol | File | Line | How it was confirmed |
|---|---|---|---|
| `gh_read`, `gh_graphql` | scripts/staging_parity.py | 65, 95 | Read |
| `secrets_and_environments` (secrets read at 542), `_check_names`, `review_bots`, `ci_checks` | scripts/staging_parity.py | 531, 576, 584, 602 | Read |
| `installed_hooks`, `_stamp`, `HOOKS`, `_STAMP`, `--hooks-dir` (new) | scripts/staging_parity.py | 417, 408, 52, 56, 688 | Grep |
| `fake_world`, `parity`, `hooks_dir`, `run_parity` | tests/identity/conftest.py | 54, 170, 182, 192 | Read |
| the 21-item suite | tests/identity/test_staging_parity.py | 9 to 218 | Read |
| `BRANCH_NAME` | src/superclaude/cli/branch_roles.py | 12 | Read |
| `L2_RE_BR` in the source hook and in its plugin copy (new: plugin copy) | src/superclaude/hooks/scripts/launch-level-pre-push.sh, plugins/superclaude/hooks/scripts/launch-level-pre-push.sh | 32 | Grep |
| the runbook tests (new: test names) | tests/docs/test_branch_protection_rulesets.py | 86 to 206 | Grep of `def test_` |
| `parse_args` clamp, `SkillArgs.frozen_head`, `RunConfig.frozen_head`, `_effective_ordinal`, `_proposal` | src/superclaude/pr_submit/fsm.py | 161-163, 88, 1020, 1025, 1032 | Read and Grep |
| `RunLog.rebuild_state` | src/superclaude/pr_submit/run_log.py | 205-293 | Read |
| `EventType.RUN_STARTED` | src/superclaude/pr_submit/models.py | 46 | Grep |
| `should_arm_ci_wait` (new) | src/superclaude/pr_submit/ci.py | 79 | Grep |
| the `pr_conflicting` skip rule (new: located) | src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md (34), refs/conflict-mechanical.md (215), SKILL.md (341), commands/pr-submit.md (79) | as listed | Grep |
| Wave 0 frozen head bullet, plan gate bullet, Wave 4, Wave 6b, wave map, Will Not, Error row | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 328, 323, 334, 338, 315, 376, 387 | Read |
| the silence window (new: wording) | src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md | 119 (default 300 seconds, clamped to `--timeout`) | Grep |
| the release script's frozen command (new) | src/superclaude/skills/sc-release-protocol/scripts/release.sh | 537 (`--monitor 3 --frozen-head ... --timeout 1800`) | Grep |
| the runbook | docs/developer-guide/branch-protection.md | 88-98, 129, 133-142 | Read |
| wording pins | tests/pr_submit/test_static_grep.py, tests/pr_submit/test_merge_guard_protocol.py, tests/pr_submit/test_conflict_sync_protocol.py (444-445, 509-513), tests/skills/test_worker_contract.py (3329) | as listed | Read |

## Dependents

| Changed symbol | Dependents | resolution | Notes |
|---|---|---|---|
| `gh_read` | 23 functions, all in scripts/staging_parity.py | def-line (23 of 23) | a 404 is an ordinary answer for `branch_exists`, the protection reads and `codeowners`; Task 4 keeps it |
| `ci_checks` and `_check_names` | `run_parity` item list; tests in tests/identity/test_staging_parity.py | def-line | Task 5 changes the compare and moves two override cases |
| `RunLog.rebuild_state` | 50 callers (recovery.py `resume` and `resolve_crash_window_plan` in source; tests under tests/pr_submit) | def-line (40 of 50 shown, graph:truncated) | additive key; `_NEW_KEY_DEFAULTS` in test_run_log.py (350-356) and its exact key-set assertions (442-443) are edited by Task 11 |
| `RunConfig` and `_effective_ordinal` | `_run_fallback`, `run_skill` in fsm.py | def-line | Task 12 adds `recorded_frozen_head`; the pure core reads no log |
| Wave 0 plan gate line (SKILL.md:323) | tests/skills/test_worker_contract.py:3329 (whole-line registry key) | text | not edited |
| Error Handling "Behind base branch" row (SKILL.md:387) | tests/pr_submit/test_conflict_sync_protocol.py:444-445 and 509-513 | text | not edited (this fixes the first plan's Task 9 defect) |

## Pre-check

Read-only, after the Wave 3 gate of this plan (no new readiness check).

- Files: all 17 files the new tasks name that were not in the earlier check exist (the runbook tests, identity tests, both hook copies, release.sh, command, refs, `ci.py`, developer guide), as do the 40 files of the earlier check.
- Symbols: `HOOKS`, `_STAMP`, `--hooks-dir`, `L2_RE_BR` (both copies), `should_arm_ci_wait`, `RunConfig.frozen_head`, the release script's frozen command, and the silence window sentence resolve.
- Correction made to the plan during the pre-check: the `pr_conflicting` skip rule lives in `refs/ci-poll.md` and `SKILL.md`, not in `ci.py`; Task 9 now names `should_arm_ci_wait`, `refs/ci-poll.md` and the Wave 8a bullet.
- Dependents unnamed on purpose: the 10 callers of `rebuild_state` beyond the 40 shown (tests and `recovery.py`; the additive key leaves them working; Task 11 runs the folder).
- Nothing in the plan cites a caller as "calls X" from a graph row alone.
