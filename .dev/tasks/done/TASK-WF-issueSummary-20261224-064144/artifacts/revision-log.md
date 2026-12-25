# Revision 2 log

- old package: TASK-WF-issueSummary-20261224-063734
- new package: TASK-WF-issueSummary-20261224-064144
- old plan sha256: 67c94a3d3bb1431b41937657f233b0bc2b47e5c5affb84ba03fb4c014ee8df34
- review report: .dev/reflect/pre-issue1685-20261224063500/medium/medium-findings.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 1}
- route: medium

## Fix map

The reviser returned its map as plain lines with the ids without the `R1:` prefix; restated here in the fixmap form, one line per brief id, wording unchanged.

```fixmap-v1
{"id": "R1:B2", "action": "applied", "reason": "Task 3 now names the three routing tests (lines 98-117, 128-130 and 335-339) that change with the new rule."}
{"id": "R1:B3", "action": "applied", "reason": "Task 3 names the two reply-text test ranges that need the worker check stubbed, and Task 4 names all four command test ranges it changes."}
{"id": "R1:B4", "action": "applied", "reason": "Task 4 now also adds `ASK_TYPE` to `POLICIES` in the call inventory test."}
{"id": "R1:F1", "action": "applied", "reason": "Task 4 now says the screen read needs its own `CALLS` row and a strict terminal-name pattern that does not match the paid test harness's read."}
{"id": "R1:F2", "action": "applied", "reason": "Task 4 now requires one bare-shell capture from a pane right after Claude exits, including any leftover input box."}
```
