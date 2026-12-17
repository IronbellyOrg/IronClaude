# Codegraph grounding: TASK-WF-implementIssue12-20261211-192428

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-11T19:24Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
- projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
- access: mcp (status tool only used; lookups done with the Grep/Read floor)
- token: graph:unresolved (status reports 124731 references from an interrupted index run, so caller and impact rows may be missing; callers below come from Grep and Read)

## Resolved symbols

All read directly (Read), not taken from graph rows.

- src/superclaude/pr_submit/fsm.py: DEFAULT_CONFLICT_MAX_TIER (line 40), PROPOSE_PROMPT (49), SkillArgs (58-79), build_arg_parser (82-121), parse_args (124-158), RunConfig (933-975), _run_fallback (978-1108; own `ordinal = config.monitor_ordinal` at 1030, proposal set at 1055), run_skill (1111; `ordinal = config.monitor_ordinal` at 1128, proposal set at 1192).
- RunConfig has no draft-toggle seam: its seams are arm_monitor, verify, apply_edits, run_validation, do_push, do_reply, do_resolve, do_retrigger, invoke_auggie_review (lines 962-975).
- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: Required Input table 229-241, Output Contract 255-277, Wave 0 bullets 298-302 (plan gate at 299, merge-guard hook at 302), Wave 1 bullet 303, Wave 6b heading says "L2+" (311), Will Not Do 340-350.
- src/superclaude/commands/pr-submit.md: argument-hint line 8, Options table 44-58, Activation context 111, Boundaries Will Not 121.
- src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md: header purity note 8-12, section 5.2 starts at 70, 5.2a at 95.
- docs/user-guide/commands.md: syntax line 537, Merge guard paragraph 550. docs/user-guide/flags.md: PR Submit table 214-222.

## Dependents

- parse_args, SkillArgs, RunConfig: 20 files under src/superclaude/pr_submit and tests/pr_submit use one of them (Grep count: __init__.py, fsm.py, and 18 test files, 139 occurrences). Adding defaulted fields (frozen_head=False) keeps every existing call valid.
- Pinned text that the SKILL.md and docs edits must not break: tests/pr_submit/test_pre_pr_checks.py:271 (plan gate bullet, order before head binding), tests/pr_submit/test_merge_guard_protocol.py:375-404 (Wave 0 guard bullet pinned byte for byte, must sit before the Wave 1 bullet), :768-787 (user guide test; `--merge-guard` must stay the row right after `--conflict-max-tier` in flags.md), tests/pr_submit/test_static_grep.py:136 (test_tn50_core_pure_no_gh_git_tokens, scans state-machine.md for shell tokens).

## Pre-check

Floor (Read and Grep, graph:unresolved), read-only, 2026-12-11.

- Every file named by Tasks 1 to 8 exists in this checkout and every symbol and line cited was read in this run: fsm.py symbols, SKILL.md bullet positions, command file lines 8, 55, 111, 121, state-machine.md lines 70-95, commands.md lines 537 and 550, flags.md lines 214-222, and the test helpers (`_Recorder`, `_verified`, `engage`, `GUIDES`, `REPO_ROOT`, `SKILL_DIR`).
- Not read, so named only as helpers to look up when implementing: the release-decision helper near test_merge_guard.py line 830 and the command-file helpers near test_merge_guard_protocol.py lines 692-760.
- Dependents no task names: `src/superclaude/pr_submit/__init__.py` re-exports from fsm.py (4 matches), which stay valid because only defaulted fields and one constant are added. A frozen run's behaviour on `--resume` and the fact that SKILL.md Wave 6b is headed "L2+" while `_run_fallback` runs at any armed ordinal in the reference model are left as they are (design D19.3 allows the fallback review seam; Wave 6b wording is pinned).
- Count: 8 tasks, 0 missing files, 2 unread helper locations.
