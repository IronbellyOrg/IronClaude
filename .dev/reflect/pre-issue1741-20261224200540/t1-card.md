---
claim_class: static_defect
evidence_class: source_read
mode: pre
---
# Tier 1 reflection card: rebuilt plan against its source (issue 1741)

All paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1741.
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-200437/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-200437/TASK-WF-issueSummary-20261224-200437.md

## Coverage matrix

| id | source | requirement | tasks |
|----|--------|-------------|-------|
| REQ-1741001 | parsed, source.md:46 | detect in three forms without more flags on prose or field lists | 1, 2 |
| REQ-1741002 | parsed, source.md:47 | tests catch early comma and semicolon in all three forms | 1 |
| REQ-1741003 | parsed, source.md:48 | tests cover prose and field lists without extra flags | 1, 2 |
| REQ-1741004 | parsed, source.md:49 | old against new over the saved issues, counts only | 3 |
| REQ-1741005 | parsed, source.md:50 | output and exit behaviour kept | 1, 4 |
| INF-001 | inferred, source.md:21 | "Make the shared scanner catch values with an early comma or semicolon, whether unquoted, quoted or in backticks." | 1 |
| INF-002 | inferred, source.md:21 | "It must not flag more ordinary prose or lists of field names than today." | 1, 2, 3 |
| INF-003 | inferred, source.md:21 | "The old and new scanner are to be compared on the saved list of issues, reporting only counts" | 3 |
| INF-004 | inferred, source.md:29 | "the only source file the issue allows changing" | Constraints |
| INF-005 | inferred, source.md:56 | three added shapes, each with a test that fails first, and the saved-issue comparison | 1, 2, 3 |
| INF-006 to INF-014 | inferred, source.md:60-69 | faults M1 to M8 and M10 to fix | M1 to Task 2; M2, M3, M5, M10 to Task 1; M4 to Task 1; M6, M7 to Task 2; M8 to Task 4 |
| INF-015 | inferred, source.md:73 | quiet tests cover the new name shapes with prose and field lists | 2 |
| INF-016 | inferred, source.md:74 | the comparison log holds counts only | 3 |

parsed 5, inferred 16, coverage 1.0, unmapped none. Inferred rows outnumber parsed rows (the source's labelling is sparse), which forbids stopping at this tier.

## Grounding checked

- comment_scan.py lines 26 to 29 hold the pattern the plan keeps unchanged; its joiner can cross a line end.
- validate_related_issues.py line 52, record.sh line 311 and fetch_candidates.py line 142 (`index_line`) exist as named.
- The plan author ran a throwaway prototype of the rules as written (not saved, because it holds made-up values): all 85 catching texts flagged; none of 42 quiet texts newly flagged; saved issues 10 old and 10 new, lines 15 and 15, index lines 0 and 0; no long input took over 0.1 s.

## Findings

- F1 Medium: the plan leaves known misses (a value made only of names and commas, a spaced value after "is", a value starting with a dollar sign and a brace or parenthesis). Each is stated in Task 4. Recommendation: keep, and have the coordinator accept them at plan approval.
- F2 Medium: an explanation after a quoted or underscore-joined name and a colon is refused (source M8), stated in Task 4. Recommendation: same approval.
- F3 Note: Task 1's rule list is long for a pattern that guards one kind; each clause answers a named fault and has a removal test.

Blocking findings: none. Deviation classes: not applicable before execution.

## Recommendations

- Put F1 and F2 to the coordinator in the plan-approval ask (success: a reply that check-approval applies).
- Then run /sc:implement on the plan (success: every task's quoted tests and logs exist).
