# Revision 3 log

- old package: TASK-WF-issueSummaryR2-20261224-192212
- new package: TASK-WF-issueSummaryR2-20261224-192903
- old plan sha256: 3f8f0d8c7170fc498a30eaa2d881b7508d3e0946ec45ea1feac7c5df367fd67a
- review report: .dev/reflect/pre-issue-1717-r2-20261224193000/coordinator-changes.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 0, "note": 0}

## Fix map

## Fix map

```fixmap-v1
{"id": "C1", "action": "applied", "reason": "In the Goal line I replaced the open-exception wording with the plain limit for a seat launched as haiku, and in Constraints I replaced the 'Open exception (M1), not approved yet' bullet with the KEEP answer, which also removes the approval precondition."}
{"id": "C2", "action": "applied", "reason": "In Constraints I added a bullet after the KEEP answer saying 'Review panels never use GLM' is an engineering choice about picking seats and the owner's rule without exception is for tests."}
{"id": "C3", "action": "applied", "reason": "In Task 4 I added the haiku model pin paragraph, the failing-then-passing test criterion and a Start state bullet, and in the outside-files list in Constraints I added swarm/commands.py, eval/claude_process.py and its test file."}
{"id": "C4", "action": "applied", "reason": "In Task 5 I added the required sentence word for word for both documents, removed the two broader GLM promises from the document instructions, and replaced the old acceptance wording with a criterion that forbids a stronger or contradicting sentence."}
{"id": "C5", "action": "applied", "reason": "In Task 6, at the end of the named_fallback bullet, I added that never falling back to GLM for a model called by name is an engineering choice, not the owner's rule."}
```
