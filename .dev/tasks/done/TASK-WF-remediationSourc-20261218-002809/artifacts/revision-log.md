# Revision 1 log

- old package: TASK-WF-remediationSourc-20261217-232437
- new package: TASK-WF-remediationSourc-20261218-002809
- old plan sha256: af54fee40c1db5a54a6d77b895a1935d4ff43eb341118bec71d998fea34314e4
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/archive/TASK-WF-remediationSourc-20261217-232437/artifacts/reflect-pre-1/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 5}

## Fix map

# Fix map (workflow-reviser, surgical route, cycle 1)

Blocking findings repaired: MF-1, MF-2. Medium findings MF-3, MF-4, MF-5 and notes MF-6 to MF-10 were left alone by design (follow-up candidates in the review report).

```fixmap-v1
{"id": "MF-1", "action": "applied", "reason": "Edited the Task 3 paragraph beginning 'In `tests/sweep/test_classify.py`, add a test' so it passes each Orca outcome through the production to_json and asserts detail.dimensions.lifecycle (settled, unknown, running), and replaced the third Task 3 acceptance bullet with a stop-and-ask line instead of the drop-the-check fallback."}
{"id": "MF-2", "action": "applied", "reason": "Reworded the Constraints bullet 'Every exemption compares by exact equality' (its last sentence) and the Task 4 acceptance bullet ending 'a grep of the diff shows no' to ban only prefix, substring or regular-expression matches on lifecycle, note or reason text in the new exemption code, while allowing exact dispatch-id membership in gone_only, cut_shows, contract_gaps or cleaned and the unchanged startswith(UNREAD_NOTES) trigger."}
```

Reviser's own byte report (hand counts, about +445 bytes in total): MF-1 about 553 deleted and 621 added; MF-2 about 195 deleted and 572 added. It added no step, section, checkbox, numbered line or absolute path, and left frontmatter, headings, task numbers and `Depends on:` lines alone. The reviser did not grade its own work.
