# Revision 1 log

- old package: TASK-WF-issueSummary-20261129-171648
- new package: TASK-WF-issueSummary-20261129-182834
- old plan sha256: 6ad2990d16ca3cdeb442c7b7afae5be90455645fd3480820b86a8dd92f96ff8f
- review report: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 1, "medium": 0, "note": 1}

## Fix map

# Plan repair fix map

Candidate: TASK-WF-issueSummary-20261129-182834.md
Blocking findings only: F1. The restricted reviser made four exact edits for this one finding; nothing else in the checkout changed. F2 was untouched.

The reviser reported approximate byte counts because its tools could not measure bytes. The coordinator measured UTF-8 lengths against the prepare-time copy with its mechanically updated slug: before 6151 bytes, after 6616 bytes; F1 added 465 bytes and deleted 0 (net +465). The original plan and review hashes and the checkout content digest stayed unchanged. Schema-min passed; source snapshot is byte-equal.

## Fix map

```fixmap-v1
{"id":"F1","action":"applied","reason":"Permit only the coupled packaged-tiers golden test-data regeneration after the final note edit, reconcile the scope carve-out, and require the pinned-profile test while preserving runtime data and frozen fixtures."}
```
