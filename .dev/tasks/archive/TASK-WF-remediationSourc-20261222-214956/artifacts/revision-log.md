# Revision 2 log

- old package: TASK-WF-remediationSourc-20261222-214024
- new package: TASK-WF-remediationSourc-20261222-214956
- old plan sha256: eb67face62f0388c7cb4c5a0a867e179d45199352e5fc6c51364c2799c98a710
- review report: .dev/reflect/pre-remediationSourc-20261222203841/rereview-3-of-4.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "L1", "action": "applied", "reason": "In Task 6, the body's list of requirements lines to rewrite now includes 200, 674 and 832, the first acceptance bullet gained a sentence requiring those three lines to drop the old rule, and the git diff -U0 bullet's allowed hunks now include lines 200, 674 and 832, all tagged L1."}
{"id": "L2", "action": "applied", "reason": "In Task 3, the replay stop condition in the body now requires at least 3 outstanding entries with an L2 reason, and the ./artifacts/t3-replay.log bullet now says at least 3 outstanding entries so the sole-open rule cannot decide either sequential exchange."}
```
