# Reviewer 1 brief (persona: analyzer, model class: opus slot)

You audit a PROPOSED tasklist against its driving spec BEFORE any code is written. You are read-only: you may Read, Grep and Glob; you run nothing. Return your findings as one card in the format given at the end. Cite only file:line ranges you Read yourself.

## T1 card excerpt

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/source.md (28 lines)
Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/TASK-WF-issueSummary-20261203-092429.md (10 tasks, 5 phases)

Self-found candidates from the first-pass author (treat as leads, confirm or refute each by Reading the code):

- C1 ordering: Task 4 replaces `_rule3` with a check that reads the count of commits on no remote, but the allowlisted command for it (`git rev-list --count HEAD --not --remotes`) is added only in Task 5, which depends on Task 4.
- C2 mechanism guess: Task 2 judges an unreadable process entry by `/proc/<pid>/cmdline`. Not verified.
- C3 unverified: Task 6 assumes a nested git repo is listed by `git status --porcelain -z --ignored --untracked-files=all` as one directory path.
- C4 unverified: Task 7 builds a folder name from `folder_name`'s convention, only partly read.
- Task 8 and Task 5 each pack several behaviours.

Your lens: does each task describe a change that will really work against the code as it is? Look for tasks that contradict the code, wrong function names or behaviours, allowlist (`Runner.check_allowed`) gaps that would make a described command refuse at run time, rules that would let something be lost, ordering or dependency errors, and acceptance criteria that cannot be met or cannot fail.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T09:26:48Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-881 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-881 (stale: do not call codegraph; use Read and Grep)

Read these ranges yourself before you cite them (all in scripts/worktree_cleanup.py on this checkout):

### scripts/worktree_cleanup.py:73-94
`BUILD_OUTPUT_NAMES` (frozenset of names) and `BUILD_OUTPUT_PATHS` (pairs matched by `_is_generated_copy` via `zip(parts, parts[1:])`).

### scripts/worktree_cleanup.py:953-983
`classify_status`: `under_dev` is `parts[0] == ".dev"`; `!!` entries go to ignored_dev, ignored_build (name in BUILD_OUTPUT_NAMES), ignored_generated (pair match) or ignored_unknown.

### scripts/worktree_cleanup.py:1152-1198
`scan_processes`: a `PermissionError` on `<pid>/cwd` for the user's own uid returns `ProcScan(False, failure=...)`.

### scripts/worktree_cleanup.py:1678-1752
`_rule2` (no pull request / not merged), `_rule3` (commits after the pull request), `_rule5` (local state).

### scripts/worktree_cleanup.py:205-240 and 320-443
`_GIT_READ_SHAPES` (diff allows only `--quiet`; rev-list only `--count`) and `Runner._check_git` / `_check_git_evidence`.

### scripts/worktree_cleanup.py:2274-2436
`archive_worktree` (first guard: `pr is None or pr.state != "MERGED"`).

### scripts/worktree_cleanup.py:2463-2626
`remove_worktree` steps 1 to 7.

### scripts/worktree_cleanup.py:3107-3174
`_one_worktree` (archive and retire verbs).

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 `--as` on archive and retire | Tasks 3, 4, 7, 8 | covered | source.md:11 |
| INF-002 patch, bundle, refuse on loss | Tasks 5, 7, 8 | covered | source.md:11 |
| INF-003 save `.superclaude/` | Task 1 | covered | source.md:11 |
| INF-004 uv cache and `.superclaude/.gitignore` not local state | Task 1 | covered | source.md:11 |
| INF-005 unreadable process outside worktree | Task 2 | covered | source.md:11 |
| INF-006 open decision 1 | Task 9 and Constraints | covered | source.md:11 |

## Output format

Write the card as markdown. Start with `reviewer: 1`, `persona: analyzer`, then `## Deviations` as a table with columns: id, task, claim (one sentence), evidence (file:line you Read), grade. Grade each as `Blocking (decision|missing|safety)`, `Medium: <reason>` or `Note: <reason>`; Blocking only when correcting the text would change a decision, a required behaviour, or the finding names a real loss/safety risk (state the affected action and evidence). Then `## Confirmed or refuted leads` (C1 to C4, one line each), `## Reviewer confidence` (0 to 1 with one sentence), and a last line `reviewer_model_self_report: <the model you run as>`. A zero-finding result must say what you checked.
