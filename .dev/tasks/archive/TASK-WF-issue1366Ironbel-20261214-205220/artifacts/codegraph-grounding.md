# Codegraph grounding: TASK-WF-issue1366Ironbel-20261214-205220

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-14T20:53:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1366
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1366
- access: mcp (lookup tools listed)
- note: the status answer also reports 234410 unresolved references from an interrupted index run, so some caller and impact edges may be missing. Caller rows are leads; every dependent below was confirmed with Grep and Read. Token: graph:truncated is not used (no list was cut); none recorded.

## Resolved symbols

- `superclaude.pr_submit.fsm.pr_head_ok` and `pr_branch_ok`: src/superclaude/pr_submit/fsm.py:661 and :634 (pure string checks, no `git` or `gh` token allowed in this file by tests/pr_submit/test_static_grep.py `test_tn50_core_pure_no_gh_git_tokens`).
- `worktree_same_repo`: no match in the index (new symbol).
- Scripts with git calls (Grep floor): src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh (25 git lines), finish-merge.sh (33), collect-conflict-evidence.sh (13). The five other scripts only read `git remote get-url origin` for the `$REPO` fallback.
- Protocol sites that run git in prose: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md Wave 0 (lines 306 to 312), Wave 4 (318), Wave 6 (320), Wave 8a; refs/conflict-mechanical.md (21 lines) and refs/conflict-intent.md (5 lines).

## Dependents

- `pr_head_ok` callers (codegraph, confirmed by Grep): tests/pr_submit/test_pre_pr_checks.py (five head-binding tests), tests/pr_submit/test_conflict_e2e.py (`head_check` at line 203, `pre_push_guard` at line 309). No production Python caller: the SKILL.md prose calls it.
- Script dependents: tests/pr_submit/test_conflict_scripts.py (`PROBE`, `FINISH`, evidence script, `make_repos` fixture), tests/pr_submit/test_conflict_e2e.py (imports the same names), refs/conflict-mechanical.md lines 27, 86, 112 and refs/conflict-intent.md line 19 (script invocations).
- SKILL.md pins in tests/pr_submit/test_static_grep.py (`test_skill_binds_checkout_and_push_target_to_pr_head`, `test_frozen_head_*`, `test_wait_only_sentences_*`) quote SKILL.md, the command file and refs text byte-exactly: edits must keep those strings.
- O3 (src/superclaude/core/WORKER-CONTRACT.md line 324): pinned by the O3 row of tests/skills/test_worker_contract.py (lines 5093 to 5102). Mentioned, not edited: src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md line 5 and docs/designs/issue-watcher-chain-map.md (both outside the allowed files).
- Mirrors: no `plugins/superclaude/` copy exists of the command, the skill or WORKER-CONTRACT.md (`git ls-files plugins`), so nothing to mirror.

## Pre-check

Run 2026-12-14 (Grep, Glob and Read; codegraph rows only as leads):

- Files named by the tasks exist: fsm.py, the three scripts, SKILL.md, the command file, both conflict refs, WORKER-CONTRACT.md, tests/skills/test_worker_contract.py, tests/pr_submit/test_conflict_scripts.py, test_conflict_e2e.py, test_conflicts_core.py, test_conflict_sync_protocol.py, test_merge_guard_protocol.py, test_pre_pr_checks.py, test_static_grep.py.
- Symbols resolve: `pr_head_ok` (fsm.py:661), `make_repos`, `Repos`, `PROBE`, `FINISH`, `EVIDENCE` (test_conflict_scripts.py:1219).
- Fixed in the draft before review: the plan named `test_conflict_core.py`; the real file is `test_conflicts_core.py`. fsm.py has no path import, so Task 1 adds `import posixpath`.
- Dependents no task edits: `src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md` (O3 mention), `docs/designs/issue-watcher-chain-map.md`; Task 7 reports them.
- Count: 7 tasks, 0 unnamed dependents of the touched symbols found.
