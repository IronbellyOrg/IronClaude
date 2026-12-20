# Revision 2 log

- old package: TASK-WF-issue1550Release-20261220-175338
- new package: TASK-WF-issue1550Release-20261220-180002
- old plan sha256: 71eb476c0f40c8c23c44fba05423ec5bcad5e80e0318ef9e6be7a63344afe1ed
- review report: .dev/reflect/rereview-issue1550Release-20261220175706/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 12, "note": 0}
- route: medium

## Fix map

# Fix map (workflow-reviser, pass_kind: medium)

Report holding the ids (R2): .dev/reflect/pre-issue1550Release-20261220163853/adversarial/merged-card.md, Medium ids F6 to F11. Routing source: `remediate.py medium-ids --review .dev/reflect/rereview-issue1550Release-20261220175706/REPORT.md --review <that card>` printed ids R2:F6 to R2:F11 and unreadable 6 (the package's `artifacts/prior-findings.md` is review 2's REPORT.md, which summarizes the same six Medium findings in prose with no findings block).
Bytes (reviser hand counts, approximate): R2:F6 +188/-68, R2:F7 +92/-0, R2:F8 +266/-0, R2:F9 +363/-0, R2:F10 +427/-158, R2:F11 +193/-0.

```fixmap-v1
{"id": "R2:F6", "action": "applied", "reason": "Merged the first two filing tests into the one the issue names, kept the refusal test on purpose with the comparison-note record, and fixed the test counts."}
{"id": "R2:F7", "action": "applied", "reason": "Task 6 now names docs/user-guide/commands.md line 839 and why it changes."}
{"id": "R2:F8", "action": "applied", "reason": "The Constraints now state, for the owner's approval, that an unchanged template makes a fast parent read as full."}
{"id": "R2:F9", "action": "applied", "reason": "Task 6 now has the pull request body name the reuse list and compare the measured size with the 300-line estimate, and keeps the staged .dev/tasks Markdown out of the prose figure."}
{"id": "R2:F10", "action": "applied", "reason": "The mode_conflict error row now matches each cause to the way out that works and notes that post --decision NO-GO is refused too."}
{"id": "R2:F11", "action": "applied", "reason": "Task 4 now says the stop questions in SKILL.md and refs/run.md offer new evidence or dropping the candidate in fast mode."}
```
