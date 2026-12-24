---
claim_class: static_defect
evidence_class: source_read
mode: pre
---
# Tier 1 reflection card: plan against its source (issue 1741)

All paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1741.
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md

## Coverage matrix

| id | source | requirement | tasks |
|----|--------|-------------|-------|
| REQ-1741001 | parsed, source.md:46 | detect in plain, quoted, backticked forms without more flags on prose or field lists | 1, 2 |
| REQ-1741002 | parsed, source.md:47 | tests catch early comma and semicolon in all three forms | 1 |
| REQ-1741003 | parsed, source.md:48 | tests cover prose and field lists without extra flags | 1, 2 |
| REQ-1741004 | parsed, source.md:49 | old against new over the saved issues, counts only | 3 |
| REQ-1741005 | parsed, source.md:50 | output kinds only and exit behaviour kept | 1, 4 |
| INF-001 | inferred, source.md:22 | "Make the shared scanner catch values with an early comma or semicolon, whether unquoted, quoted or in backticks." | 1 |
| INF-002 | inferred, source.md:22 | "It must not flag more ordinary prose or lists of field names than today." | 1, 2, 3 |
| INF-003 | inferred, source.md:22 | "The old and new scanner are to be compared on the saved list of issues, reporting only counts, and the output (kinds of secret found, never the text) and exit codes stay as they are." | 3, 1 |
| INF-004 | inferred, source.md:29 | "The pattern to fix; the only source file the issue allows changing." | Constraints |

parsed 5, inferred 4, coverage 1.0, unmapped none.

## Grounding checked

- comment_scan.py lines 26 to 29 hold the assignment pattern the plan keeps unchanged.
- validate_related_issues.py line 52 `_scan_kinds` and record.sh line 311 `check_secrets` exist as named.
- tests/skills/test_issue_post_guards.py line 323 starts the scanner tests; test_release_testing_record.py and test_issue_create_kinds.py exist.
- The trial script jev_trial.py (sibling branch) calls kinds_found on single lines (line 245), which supports the per-line comparison in Task 3.
- A prototype of the planned rule, run by the plan author on made-up values and on the 687 saved issues, gave: all planned catching shapes caught, no flag on the quiet shapes, held issues 10 old and 10 new, held lines 15 old and 15 new.

## Findings

- F1 Medium: a password made only of letters with a comma or semicolon inside (no digit, no other symbol) reads as a list of names and is still not flagged (plan Task 1, name-list rule). This narrows REQ-1741001. It cannot be told apart from a field list by shape, and source.md:13 makes not flagging field lists a requirement. Task 4 states the limit in the scanner. Recommendation: keep, and put the trade-off to the coordinator at plan approval.
- F2 Medium: an unquoted value with a space after its early comma is read as ending at the comma, so it is not flagged (plan Task 1 value rule). Same reason and same handling as F1.
- F3 Note: Task 2 and the space rule of Task 1 cover three shapes that source.md:38 lists as a follow-up. The plan's Constraints quote the coordinator's later issue comment that moves them into scope, so this is authorised, not drift.
- F4 Note: names joined to a prefix now include code such as assigning a function result to a `_token` name, which the added check flags, as the existing pattern already does for a bare `token` name. The saved-issue prototype showed no newly held issue or line.

Blocking findings: none. Deviation classes: not applicable before execution.

## Recommendations

- Run Task 1 to Task 4 as written with /sc:implement on the plan.
- At plan approval, ask the coordinator to accept the F1 and F2 limits (verifiable: an answer to the ask).
