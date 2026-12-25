# Revision 1 log

- old package: TASK-WF-issueSummary-20261224-061123
- new package: TASK-WF-issueSummary-20261224-063734
- old plan sha256: 156c8a44d96e61d15d9318eb0f145bf9bd17964a3df70c298d0ab60618cc2149
- review report: .dev/reflect/pre-issue1685-20261224063500/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 3, "note": 1}

## Fix map

```fixmap-v1
{"id": "A1", "action": "applied", "reason": "Task 4's type-answer paragraph now has a last screen check that refuses `not_idle`, its criteria require real screen captures, and Task 5's criteria pin the probe-first and never-retype rules in the coordinator step test."}
{"id": "P1", "action": "applied", "reason": "Task 1's paragraph and criteria now treat any record holding the typed line's opening as machine text, narrow the sentence about a person's own words, and keep that check out of the list Task 2 uses to tell whether a person typed."}
{"id": "P2", "action": "applied", "reason": "Task 4's screen check now says a prompt mark alone is not Claude Code's input box, and a new criterion requires bare-shell screens, one using that mark, to be refused."}
```
