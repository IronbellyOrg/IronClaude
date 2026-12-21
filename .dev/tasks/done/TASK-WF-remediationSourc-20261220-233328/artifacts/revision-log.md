# Revision 2 log

- old package: TASK-WF-remediationSourc-20261220-232853
- new package: TASK-WF-remediationSourc-20261220-233328
- old plan sha256: dfbeefb880de73709ec23b3adb948275e803b6b79fd3043d895d7adf40ec6884
- review report: .dev/reflect/pre-remediationSourc-20261220223715/rereview-1/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 0}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:M-01", "action": "applied", "reason": "Tasks 2 and 4 now say to write the test first, record the failing run in progress.md, then apply Task 1 or revert it through a temporary WIP commit, never a bare git stash."}
{"id": "R2:M-02", "action": "applied", "reason": "Task 4's existing fixture sentence was edited in place to drop env and patch_git, build the Orca fake, clock patch and sweep_home directly, use git init under tmp_path, copy or import _isolated_git, add the git skipif, and cite _run at 184-188."}
{"id": "R2:M-03", "action": "applied", "reason": "Task 4 now names the no-.gitignore setup and its status criterion allows only the new .md and .json pair and latest.json as untracked."}
{"id": "R2:M-04", "action": "applied", "reason": "Task 5's documentation sentence now states the inherited GIT_INDEX_FILE or absolute GIT_DIR exposure as an accepted risk, with no production-code change."}
```
