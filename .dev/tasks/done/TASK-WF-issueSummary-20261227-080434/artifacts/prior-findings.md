review: 4 of 4

# Final review of TASK-WF-issueSummary-20261227-074446

## In plain words

Background: fourth and last review of the offline secret scan plan.
What each answer does: Allow one more repair: the plan is changed so the output check replaces only files the review itself wrote, then reviewed once more. Stop: the plan stays marked failed and nothing is built.
Risks: built as written, the output check can overwrite a user's own file, with no backup.

Verdict: FAIL. The earlier blocker F1 is resolved. One new blocker is open.

## Findings

F5. Blocking (Safety): `outputs` overwrites every file with a hit in the output folder, not only files this run wrote. The user chooses the folder (`src/superclaude/commands/auggie-review.md:56`) and nothing requires it to be new or empty (`src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:117`). Fix: replace only files this run wrote, report hits in other files without changing them, and test that an existing file with a planted value stays unchanged.
F6. Medium: no contract field tells the coordinator that the output check failed.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "F5", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "anchor": "it replaces the whole content of each file with a hit with a short notice that holds no value", "refs": ["REQ-1854004", "Task 3", "Task 4"], "claim": "outputs irreversibly overwrites any file with a hit in a user-chosen output folder, although the review did not write it."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "say the coordinator does not post after a non-zero exit (F1)", "refs": ["REQ-1854004", "Task 4"], "claim": "No field tells the coordinator the output check exited non-zero."}
```
