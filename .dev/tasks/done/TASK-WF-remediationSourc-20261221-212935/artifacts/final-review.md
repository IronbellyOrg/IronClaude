review: final, outside the 4-review cap

Orchestrator note: this is a condensed record of the final reviewer's reply (sonnet class, read-only). The reviewer's verbatim evidence block (the changed lines of `diff -w`) is not repeated here; the plan diff is in `plan.diff` of this package and the diff against the pre-pass plan was /tmp/sc-reflect-w0/diff-w-final.txt. The verdict line, the follow-up candidates and the findings block are verbatim.

Candidate: .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-212935/TASK-WF-remediationSourc-20261221-212935.md (sha256 29f758545b284d4bd35dd432ea64d693517f5fb4db3e899d7fb08fc23cb09958). Baseline: .dev/tasks/archive/TASK-WF-remediationSourc-20261221-212505/TASK-WF-remediationSourc-20261221-212505.md (sha256 d5bce28c9a5b6b3ce35ffe201cc00a5e47d5f460fdfa8ab8cc2cf8142aa82ffe). Self-check: 6 of 6 AFTER fragments found in the candidate and 6 of 6 BEFORE fragments found in the baseline.

## What the reviewer covered

The changed hunks and the plan text around them (Task 1, Task 6, Tasks 9 to 13) against source.md lines 12, 33, 46 and scripts/worktree_cleanup.py (Issue, IssueFacts and collect_issues 1838-1974, table_row 2293, check_save_paths and expand_nested 2548-2620, archive_worktree 3790-3860, the archive verb's removability decision at 5190).

- F7 (Task 1 bullet): the new test can pass at its position and matches spec line 46.
- F5 (Task 6): table_row prints "#N STATE" (line 2306); the criterion holds.
- F6 (Task 9): counting a nested folder's files with its .git matches what expand_nested lists (line 2612).
- F4 (Tasks 10 and 11): consistent with spec line 33 ("deleted at retire").
No changed line contradicts another stated text, none loses data beyond what the spec intends, and none has an acceptance criterion that cannot pass at its position. No blocking finding.

## Follow-up candidates (recorded, not repaired)

- N1 (MAJOR, not blocking, origin=changed): the F4 sentence "run dropped_path_ok on every path of that set (skipped and not-saved included ...)" does not say whether skips are matched before or after expand_nested; a skipped nested git folder could enter the dropped set as a folder path, fail dropped_path_ok and keep the worktree. The plan should say skips match against the expanded file paths, and say whether retire removes the worktree when a whole nested folder is skipped.
- N2 (MINOR, origin=unchanged): scripts/worktree_cleanup.py line 4798 rebuilds IssueFacts positionally and would drop the new notes field.
- N3 (MINOR, origin=unchanged): test_all_dropped_worktree_is_cleared_and_removed in Task 11 needs the nothing-kept-but-dropped behaviour that only Task 12 specifies.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "run dropped_path_ok on every path of that set (skipped and not-saved included, so each passes it before git clean)", "anchor2": "a skip that matches some files of a nested git folder but not all refuses", "refs": ["origin=changed"], "claim": "A skipped nested git folder may enter the dropped set as a folder path, fail dropped_path_ok, and keep the worktree at retire, because the plan does not say whether skips match before or after expand_nested."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "Add a notes field to IssueFacts as its last, defaulted member", "refs": ["origin=unchanged"], "claim": "The positional IssueFacts rebuild at worktree_cleanup.py line 4798 would silently drop the new notes field, and the plan does not name that place."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "unpassable-check", "anchor": "test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept, the worktree is cleared and removed)", "refs": ["origin=unchanged"], "claim": "This Task 11 test needs the nothing-kept-but-dropped archive behaviour that only Task 12 specifies, so it may not pass at Task 11 if tasks are built in order."}
```
