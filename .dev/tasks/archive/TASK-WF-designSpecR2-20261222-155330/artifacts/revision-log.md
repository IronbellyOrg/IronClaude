# Revision 1 log

- old package: TASK-WF-designSpecR2-20261222-145506
- new package: TASK-WF-designSpecR2-20261222-155330
- old plan sha256: 1a0b24bdaecc976452042b4d1d1a24a5ebd0b13cf8243b813a6d74aebe360d58
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/archive/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 3}

## Fix map

# Fix map (blocking pass, reviser output)

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Edited the Constraints sentence on existing assertions (insertion-only edits allowed), the Task 16 first acceptance bullet (pytest clause removed), the Task 17 body (the five tests named, insertion-only rule) and the Task 17 first acceptance bullet (the file passes after this task)."}
{"id": "F2", "action": "applied", "reason": "Edited the Task 1 acceptance sentence to name all three messages no mutation produces and say Task 3 defines the call, and added the Task 3 body sentence for the in-memory check outside the 28 items with its one-line result in ./artifacts/t3-red-run.txt."}
{"id": "F3", "action": "applied", "reason": "Edited the Constraints Scope bullet (tests/skills/test_worker_contract.py added, classification keys only), the Task 19 body and a new Task 19 acceptance bullet for that file, and the Task 21 focused run and outside-the-list notes."}
```

Checks by the coordinator after the reviser returned: ids equal the brief's (F1, F2, F3); the original plan sha256 (1a0b24bd...), the review report sha256 (41e42a92...) and the checkout content digest (370cb1d1...) are unchanged (the digest was computed without the submodule part, because the launch guard blocks `git submodule foreach`); the format checks on the copy are listed in the run notes.
