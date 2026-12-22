# Revision 2 log

- old package: TASK-WF-rehearsalRunPlan-20261221-203651
- new package: TASK-WF-rehearsalRunPlan-20261221-211531
- old plan sha256: 3e3ff66c9b1fc09c3ca3488229441dcd0fb181cbcd1b90973a0640b623239c13
- review report: .dev/reflect/pre-rehearsalRunPlan-20261221203841/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 5, "medium": 6, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "N-01", "action": "applied", "reason": "Changed hunks in Task 2: the swap sentence now replaces the scratch Tests workflow with a one-job stub and drops the test-file edit, the last acceptance bullet now checks only the stub Tests run on scratch integration, and Task 8's runbook list now names the stub Tests workflow."}
{"id": "N-02", "action": "applied", "reason": "Changed hunk in Task 4: the first acceptance bullet now checks only the CODER_REPO default row of sc-release-testing-protocol/SKILL.md in the session copy and leaves the pipeline skill's pin steps alone."}
{"id": "N-03", "action": "applied", "reason": "Changed hunks: Task 2 description now corrects the pipeline skill's Coder Dockerfile path to templates/VSCode-AIDev02/image/Dockerfile.coder in the worktree and the scratch clone, only when it still reads the old one; a new Task 2 acceptance bullet greps the old and new path in both places; Task 10 body sentence names that fix."}
{"id": "N-04", "action": "applied", "reason": "Changed hunks in Task 3: the parent-issue sentence now creates GitHub release v6.5.0 on the scratch repository with --verify-tag only when gh release view finds none, and a new acceptance bullet checks gh release view v6.5.0 prints the tag."}
{"id": "N-05", "action": "applied", "reason": "Changed hunks in Task 4: the description now builds the session HOME with a .claude folder holding skills, commands and agents and sets the person's git identity and gh sign-in, and a new acceptance bullet checks that record.sh exists there, gh api user -q .login is not ironbelly and git config user.name is set."}
{"id": "N-06", "action": "applied", "reason": "Changed hunks in Task 3: the tag-message sentence now reads on the scratch remote, and the last acceptance bullet now fetches the tag with git fetch --force origin tag v6.5.0 and checks git ls-remote origin refs/tags/v6.5.0^{} instead of the local tag."}
{"id": "N-07", "action": "applied", "reason": "Changed hunk in Task 6: the last-but-one acceptance bullet now says the session approved no pull request and merged one only through promote.sh."}
{"id": "N-08", "action": "applied", "reason": "Changed hunks: Task 8 description defines one pull request file list used by Tasks 8, 9 and 10, Task 8's git diff --stat bullet checks against it, Task 9's acceptance bullet drops the runbook-and-test-only clause for it, and Task 10 stages exactly that list and its file-list bullet tests each file and any path outside it."}
```
