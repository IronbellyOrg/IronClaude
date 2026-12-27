# Revision 2 log

- old package: TASK-WF-issue1937HttpsGi-20261227-020917
- new package: TASK-WF-issue1937HttpsGi-20261227-021937
- old plan sha256: a005abb9926085a8cfa7830b745020c1f03ca5eb18ae24a0ab05318981d7dc41
- review report: .dev/reflect/rereview-issue1937-20261227021520/card.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 1}
- changed sections: Constraints, Task 1, Task 4, Task 5
- route: medium

## Fix map

# Fix map (Medium pass)

Reviser: `workflow-reviser`, brief `pass_kind: medium`, ids Q1 of `.dev/reflect/rereview-issue1937-20261227021520/card.md` and N3 to N7 of `.dev/reflect/pre-issue1937-20261227012300/adversarial/merged-card.md` (the merged card was added by hand as a second `--review` source, because the published report of that review has no findings block).

Size: 26450 bytes before, 27706 after. Added and deleted per id: Q1 251 and 0; N3 78 and 2; N4 261 and 0; N5 250 and 0; N6 460 and 168; N7 126 and 0.

Reviser remarks: N5 is repaired by a second `unresolved` line that the coordinating session adds (no new script option), and no acceptance check covers that line; for Q1, a run that stopped before any `mark` call still has no recorded number to read.

## Fix map

```fixmap-v1
{"id": "Q1", "action": "applied", "reason": "Task 5, section 6, the 'A Medium pass was placed' bullet now says a resumed run is this case and where its first number comes from."}
{"id": "N3", "action": "applied", "reason": "Task 4, the 'Check' bullet now compares only the blocking, medium and note counts and leaves out label_high."}
{"id": "N4", "action": "applied", "reason": "The full-panel definition in Constraints, the known limit, the Task 4 'When' bullet and the SKILL.md step 5.1 sentence now include a run that fell back to legacy."}
{"id": "N5", "action": "applied", "reason": "Task 5 gains a section 6 line that adds an unresolved entry naming the reports, and the SKILL.md Wave 5 sentence now keeps it."}
{"id": "N6", "action": "applied", "reason": "Task 1's identical-report rule now takes the stated count from the first copy that has one, with one new red-first test and a matching clause in Task 5 section 1."}
{"id": "N7", "action": "applied", "reason": "One new known limit under Constraints says an unparseable line with no stated count is counted as an unreadable Medium finding."}
```
