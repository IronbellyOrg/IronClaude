# Codegraph grounding: TASK-WF-review-20261215-055612

## Run state

- index_state: fresh
- checked_at: 2026-12-15T05:56:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
- access: mcp (the lookup tools codegraph_search, codegraph_node, codegraph_callers, codegraph_callees, codegraph_impact, codegraph_files are listed)
- status answer: 5806 files, 81117 nodes, "Changes since index: 0 added, 0 modified, 0 removed"
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: not set
- degraded tokens: none
- note: the index covers source and tests; the review's `.dev/issues/1388/review.md` and the plan folder are new files and are read with Read, not through the graph

## Resolved symbols

Every row is a lead; each task names a range only after it was read in this run (Read of the file at the cited lines).

| Symbol | File | Line | How it was confirmed |
|---|---|---|---|
| `gh_read` | scripts/staging_parity.py | 65 | Read 55-115 |
| `gh_graphql` | scripts/staging_parity.py | 95 | Read 55-115 |
| `secrets_and_environments` (reads the organization secrets and discards the body) | scripts/staging_parity.py | 531 (read at 542) | Read 530-560 |
| `_check_names`, `review_bots`, `ci_checks` | scripts/staging_parity.py | 576, 584, 602 | Read 530-660 |
| `installed_hooks`, `_stamp` | scripts/staging_parity.py | 417, 408 | Read 395-440 |
| `fake_world`, `parity`, `hooks_dir`, `run_parity` | tests/identity/conftest.py | 54, 170, 182, 192 | Read 1-205 |
| the 21-item suite and its helpers (`_FULL`, `_classic`, `_listing`) | tests/identity/test_staging_parity.py | 9, 22, 17 | Read 1-218 |
| `roles`, `BRANCH_NAME` | src/superclaude/cli/branch_roles.py | 32, 12 | Read 1-62 |
| `L2_RE_BR` | src/superclaude/hooks/scripts/launch-level-pre-push.sh | 32 | sed 32p |
| `parse_args` (the clamp), `SkillArgs.frozen_head`, `RunConfig.frozen_head`, `_effective_ordinal`, `_proposal` | src/superclaude/pr_submit/fsm.py | 141 (clamp 161-163), 88, 1020, 1023, 1030 | Read 128-171 and 1012-1042 |
| `RunLog.rebuild_state` (state dict at 219-240, one-way clamp fold at 282-293) | src/superclaude/pr_submit/run_log.py | 205-293 | Read 205-305 |
| `EventType.RUN_STARTED` (an enum member; no skill step writes it today) | src/superclaude/pr_submit/models.py | 46 | Grep of `run_started` over src, tests and docs: models.py:46, refs/loop-guard.md:96, and tests only |
| Wave 0 frozen head bullet, Wave 0 plan gate bullet, Wave 4, Wave 6b bullet, wave map | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 328, 323, 334, 338, 315 | Read 228-247, 270-343, 370-392 |
| Required Input rows for `--frozen-head` and `--worktree`, Output Contract, frozen paragraph | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 242, 243, 274-299 | Read |
| Will Not frozen line, Error Handling "Behind base branch" row | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 376, 387 | Read |
| the runbook steps R0 to R8, the proof paragraph, evidence P1 to P8, clean-up | docs/developer-guide/branch-protection.md | 88-98, 129, 133-142, 144 | Read 60-155 |
| frozen text in the command and the two user guides | src/superclaude/commands/pr-submit.md (39, 58, 117-119, 127), docs/user-guide/commands.md (635), docs/user-guide/flags.md (222) | as listed | Grep |
| the frozen state-machine paragraph | src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | 95-100 | Grep |
| the silence window sentence | src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md | 119 | Grep |
| the wording pins | tests/pr_submit/test_static_grep.py (900-927, 728-733), tests/skills/test_worker_contract.py (3329, the whole plan gate line is a registry key) | as listed | Read |
| slice 2 leftovers | src/superclaude/cli/reflect/config.py (44), src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md (5) | as listed | sed |

## Dependents

Callers and dependents of the symbols the tasks change. A graph row gives the caller's definition line, not a call site; a task names a dependent only as something that must keep working.

| Changed symbol | Dependents | resolution | Notes |
|---|---|---|---|
| `gh_read` (scripts/staging_parity.py:65) | 23 functions, all in scripts/staging_parity.py: `_effective` 159, `_check_names` 576, `ci_checks` 602, `classic_protection` 271, `_workflow_names` 560, `ruleset_file` 213, `secrets_and_environments` 531, `required_checks` 287, `codeowners` 386, `branch_exists` 167, `coder_monitor` 436, `default_branch` 181, `_rulesets` 149, `repo_wide_settings` 302, `hooks_and_keys` 499, `workflows` 344, `_listing` 336, `ruleset_bypass` 236, `actions_settings` 482, `_is_admin` 144, `dependency_bots` 460, `review_bots` 584, `installed_apps` 513 | def-line (shown 23 of 23) | Items that read a 404 as an ordinary answer (`branch_exists`, the protection reads, `codeowners`) must keep their status; tests/identity replaces `gh_read` with `fake_world` so only a test that patches `subprocess.run` exercises the real reader |
| `RunLog.rebuild_state` (src/superclaude/pr_submit/run_log.py) | 50 callers; in source `recovery.py:45` (`resume`) and `recovery.py:188` (`resolve_crash_window_plan`); the rest are tests under tests/pr_submit (test_run_log.py, test_crash_recovery.py, test_idempotency.py, test_conflict_e2e.py, test_codex_reviews.py, test_merge_guard_scenarios.py, test_edge_cases.py) | def-line (shown 40 of 50, graph:truncated) | A new `frozen_head` key is additive; the tests that compare a whole rebuilt dict must keep passing, and `len(EventType) == 45` (test_codex_reviews.py:441) must not change, so the freeze rides on the existing `run_started` event |
| `_effective_ordinal` (src/superclaude/pr_submit/fsm.py:1023) | `_run_fallback` (1035), `run_skill` (1168) | def-line | The reference model reads `RunConfig.frozen_head`; a resumed run must set it from the log |
| the Wave 0 plan gate line (SKILL.md:323) | tests/skills/test_worker_contract.py:3329 holds the whole line as a registry key | text | Not edited by this plan (the review's cheapest option leaves it) |

## Pre-check

Run after the plan passed the gate (checked_at 2026-12-15T05:56:30Z state; no new readiness check). Read-only: `test -e` over 40 named files, grep of named symbols, `git cat-file` on two remote design files, `gh issue view` of issue 1379.

- Files: all 40 files the 18 tasks name exist, and all eight top-skill `SKILL.md` files exist.
- Symbols: `should_arm_ci_wait` (ci.py), `test_tn50`, `test_the_user_guides_document_the_frozen_head_flag`, `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies`, `_resume` (test_crash_recovery.py), `HOOKS` and `--hooks-dir` (staging_parity.py), `name: Tests` (test.yml), `len(EventType) == 45` (test_codex_reviews.py:441) all resolve.
- Flags: `--remediation-offer` and `--no-remediation-offer` are both declared in `src/superclaude/commands/auggie-review.md` (lines 8, 53, 54), so Task 9's frozen clause is allowed.
- Remote design files: `origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md` and `origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md` are readable; neither is in this checkout. Issue 1379 is OPEN.
- Dependents no task named, found by the pre-check and added to the plan (the plan was edited, not this note only):
  - `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md` (section 2, the invocation block and flag table) holds the fallback invocation; `tests/pr_submit/test_static_grep.py` lines 272-290 pin the byte-exact string `--depth quick --remediation-offer` in both the ref and `SKILL.md`. Added to Task 8 (pin) and Task 9 (edit).
  - `tests/pr_submit/test_merge_guard_protocol.py` lines 1065-1095 pin `type --frozen-head again with --resume` in `docs/user-guide/commands.md` and require the token `--resume` in the `flags.md` row. Added to Task 13.
  - Tests that slice the skill with `index("\n- **Wave 6b")` (test_static_grep.py 671 and 880, test_conflict_sync_protocol.py 778) keep working because the Wave 6b bullet keeps its `- **Wave 6b` start; no edit.
  - `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` lines 269-270 (`## Worktree binding` resume sentence) says `--worktree` must be typed again; unchanged on purpose (it still has no record).
- Dependents that remain unnamed on purpose: the 50 callers of `rebuild_state` beyond the 40 shown (graph:truncated; they are tests plus `recovery.py`, and the additive key leaves them working; Task 11 runs the whole folder).
- Nothing in the plan cites a caller as "calls X" from a graph row alone; each is named as something that must keep working.
