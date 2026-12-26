# Revision 3 log

- old package: TASK-WF-plan07SmallScrip-20261225-201234
- new package: TASK-WF-plan07SmallScrip-20261225-201527
- old plan sha256: 06baf328399cea45dbec2aa6b64a4ed49a6a32cabe15c9ab6f5b09ea4fd8b2f1
- review report: .dev/reflect/rereview-plan07SmallScrip-20261225-3/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 0}
- route: medium

## Fix map

# Fix map of the Medium pass (reviser output, 2026-12-25)

Bytes (the reviser's hand counts): R3:M3 206 added, 0 deleted; R3:M4 146 added, 60 deleted; R3:M5 127 added, 0 deleted.

## Fix map

```fixmap-v1
{"id": "R3:M3", "action": "applied", "reason": "Added the command orca orchestration task-show --ques\\tion x (a real backslash) to the group of tests that must pass before and after, so a build that forgets the backslash rule now fails a test."}
{"id": "R3:M4", "action": "applied", "reason": "The check in Task 4 now asks for the GOOD and BAD reply tests to pass in both the first test log and the acceptance log, instead of comparing printed results the log does not hold."}
{"id": "R3:M5", "action": "applied", "reason": "The constraint now excepts the 'unavailable' log row written today when the superclaude program is missing or its run fails."}
```
