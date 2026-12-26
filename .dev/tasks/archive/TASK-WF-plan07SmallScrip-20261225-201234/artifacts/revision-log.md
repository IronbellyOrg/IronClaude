# Revision 2 log

- old package: TASK-WF-plan07SmallScrip-20261225-200801
- new package: TASK-WF-plan07SmallScrip-20261225-201234
- old plan sha256: f3fa76b41df54c42711d4042108981a17bd879d018da83793ce16ae09b6ada0a
- review report: .dev/reflect/rereview-plan07SmallScrip-20261225-2/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 0, "note": 0}

## Fix map

# Fix map of the second blocking pass (reviser output, 2026-12-25)

Byte size before 15,535, after 15,715. N1: 243 added, 63 deleted. The reviser also named a fourth way through the quick test (`"Edit"`, `ask-format-check.sh:126-128`), because the sentence would be false without it.

## Fix map

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "In Constraints, the 'Why the ask check change refuses nothing less' bullet ('Changed verdicts, all stricter' sentence) and the 'Written limits' bullet (the `--question` limit) now define the input by the quick test's `ask`, `DECISION NEEDED:`, `AskUserQuestion` and `\"Edit\"` routes."}
```
