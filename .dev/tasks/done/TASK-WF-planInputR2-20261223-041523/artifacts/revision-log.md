# Revision 3 log

- old package: TASK-WF-planInputR2-20261223-041055
- new package: TASK-WF-planInputR2-20261223-041523
- old plan sha256: f28fa26837e9abc244ca29ae82b4a7a4914a317dee0582d51cd7b5ab5f8b69c3
- review report: .dev/reflect/pre-planInputR2-20261223040500/rereview/review-3-of-4.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 13, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id":"R2:M-07","action":"applied","reason":"Task 8 seat sentence and Task 2 probe paragraph request the gateway_alias id (a Claude model keeps its own id); a second reviser pass replaced the first wording, which named the bare saved model."}
{"id":"R2:M-08","action":"applied","reason":"The scoring task now ranks only on attempts that produced a finished record and shows failed-attempt tokens apart."}
{"id":"R2:M-09","action":"applied","reason":"The panel lookup command now passes --env gateway."}
{"id":"R2:M-10","action":"applied","reason":"The lock step now saves hashes only of the installed rule file, template and user settings, compared by the run command and not by the later verify command so later settings changes do not fail it."}
{"id":"R2:M-11","action":"applied","reason":"comment_scan.py is added to the list of locked files."}
{"id":"R2:M-12","action":"applied","reason":"The report's limitations now say the served-model check reads only Claude's own output."}
{"id":"R2:M-14","action":"applied","reason":"The labelling command now prints and records pairs still without a verdict, the lock step refuses while any is listed, and one test line covers it."}
```
