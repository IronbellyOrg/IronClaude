Issue 1366 (IronbellyOrg/IronClaude): give /sc:pr-submit a `--worktree <path>` option so a coordinator can run it for a branch that is checked out only in another worktree. Owner chose D1-a on 2026-12-14 (verbatim: "D1-a"). Source: GitHub issue 1366, Facts F1 to F5, Steps 1 to 5, Allowed files, Done when. Step 1: add --worktree <path> to src/superclaude/commands/pr-submit.md (options table) and to the protocol inputs in src/superclaude/skills/sc-pr-submit-protocol/SKILL.md; validate the path is a worktree of the same repository (git -C <path> rev-parse --git-common-dir equals the current one). Step 2: route every git call of the protocol (head binding, fix commit, push, conflict handling) and every script start in src/superclaude/skills/sc-pr-submit-protocol/scripts/ (finish-merge.sh, probe-merge.sh, collect-conflict-evidence.sh and others) through that folder (git -C <path>, scripts started with that folder as working directory). Step 3: keep the head binding against the named folder: the run must still halt with pr_head_mismatch when the named folder's branch or commit differs from the pull request head; refuse when another session's uncommitted changes are present there (existing OPERATOR_PENDING rule). Do not relax the head binding. A supervised worker's brief keeps 'Outward actions: none'; a worker must not run /sc:pr-submit. Step 4: reword standing order O3 in src/superclaude/core/WORKER-CONTRACT.md to name `--worktree <the worker's worktree>`, only after the worker has sent worker_done. Step 5: tests in tests/pr_submit/ pinning that each git step uses the named folder, including a head-binding test where the current folder is on another branch and --worktree names the right one (fails without the change, passes with it); update tests/skills/test_worker_contract.py if it pins O3; make sync-dev; mirror to plugins/superclaude/ where the files have copies. Allowed files: src/superclaude/commands/pr-submit.md, src/superclaude/skills/sc-pr-submit-protocol/**, src/superclaude/pr_submit/**, src/superclaude/core/WORKER-CONTRACT.md, their plugins/superclaude/ mirrors, tests/pr_submit/**, tests/skills/test_worker_contract.py; keep the diff under 800 changed lines. Another session (branch ironbelly/issue-1047-guard) is changing src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md and src/superclaude/pr_submit/merge_guard.py: avoid editing those two files unless needed. Done when: uv run pytest tests/pr_submit -q, make test, make lint, make verify-sync pass; only allowed files changed. Never stage .claude/ or .dev/issues/.

## Revision 1

- Replaces package: TASK-WF-issue1366Ironbel-20261214-205220 (archived under .dev/tasks/archive/TASK-WF-issue1366Ironbel-20261214-205220/)
- Review report: .dev/reflect/pre-issue1366-20261214205717/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1366Ironbel-20261214-213412 (archived under .dev/tasks/archive/TASK-WF-issue1366Ironbel-20261214-213412/)
- Review report: .dev/reflect/pre-issue1366-20261214205717/artifacts/review-2-card.yaml
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-issue1366Ironbel-20261214-214610 (archived under .dev/tasks/archive/TASK-WF-issue1366Ironbel-20261214-214610/)
- Review report: .dev/reflect/pre-issue1366-20261214205717/artifacts/review-3-card.yaml
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
