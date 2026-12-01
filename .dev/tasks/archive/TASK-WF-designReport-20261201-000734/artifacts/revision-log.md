# Revision 1 log

- old package: TASK-WF-designReport-20261130-204955
- new package: TASK-WF-designReport-20261201-000734
- old plan sha256: 86d70193c70c6ee45128b3096c3407c5534221e8e26c9eced04fd7788cad2298
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 0, "medium": 7, "note": 2}

## Fix map

# Fix map (second repair, owner choice b, 2026-12-01)

```fixmap-v1
{"id": "M-F1", "action": "applied", "reason": "Tasks 12, 13 and 15 now edit the pinned tests in test_issue_protocol.py and test_worker_contract.py, with acceptance lines that the rewritten tests pass at each checkpoint."}
{"id": "M-F2", "action": "applied", "reason": "The plugin guard mirror is added to the Constraints paths and Task 17's edit list, with a cmp acceptance line and the existing mirror tests kept unedited."}
{"id": "M-F3", "action": "applied", "reason": "Task 4 acceptance 1 now gives intent-exists only for the crash case and conflict or refusal for a second mark at start-reserved; Task 6 and Task 15 H7 match."}
{"id": "M-F4", "action": "applied", "reason": "Task 5 gains --first-tab, --worktree-status and repeatable --warning with a CLI round-trip acceptance line, and Task 12's call passes them."}
{"id": "M-F5", "action": "applied", "reason": "Task 13's edit list now names SKILL.md lines 3, 17, 131-132, 162, 187 and 191, and leaves launch-entry and retired-path lines alone."}
{"id": "M-F6", "action": "applied", "reason": "Task 13 acceptance 1 is now a grep-style check at its own checkpoint, and the agreement text test is left to Task 18."}
{"id": "M-F7", "action": "applied", "reason": "worktree_key may be null for a ready handoff after a created worktree, --match-key is optional, and acceptance covers both the null-key fixture and the existing-worktree key."}
```

Bytes (estimates from edit-string lengths): M-F1 +2150/-0; M-F2 +560/-0; M-F3 +930/-265; M-F4 +855/-190; M-F5 +620/-0; M-F6 +330/-165; M-F7 +1115/-365. Plan size 48798 to 53640 bytes (measured).
