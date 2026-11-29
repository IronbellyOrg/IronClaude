# Revision 1 log

- old package: TASK-WF-issueSummary-20261128-212940
- new package: TASK-WF-issueSummary-20261128-231401
- old plan sha256: 9628d486f3380fb9faebf8c07e734efd79bbec48b581a480d2ca2177eeb8f852
- review report: .dev/reflect/pre-issueSummary-20261128213309/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 1, "medium": 0, "note": 1}

## Fix map

# Workflow revision fix map

## Byte accounting
Measured with Python standard-library byte reads and SequenceMatcher, not the reviser's hand estimates: original file 7694 bytes; private replacement 7888 bytes; net +194. Excluding the helper's equal-length slug normalization, M1 adds 208 bytes and removes 14 bytes; only original source lines 35 and 48 differ. Both changed clauses cite M1. M6 unchanged. Original plan/review/checkout digests stayed identical before and after revision.

Schema-min passed: 2 tasks, 2 phases, source snapshot byte-exact, valid metadata/slug and no parser-confusing task lines or placeholders. Two initial checker errors were retained as negative evidence: first Python f-string syntax error; second checker incorrectly required an unquoted date. Corrected checker accepts the valid quoted frontmatter date and passed; neither error was a defect in the candidate.

## Fix map
```fixmap-v1
{"id":"M1","action":"applied","reason":"Task 1 records identity, evidence, intent and spent allowance before input, receipt-or-unknown afterward without refund; Task 2 explicitly protects both ordered clauses; additions cite M1."}
```
