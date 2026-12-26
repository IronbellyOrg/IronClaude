Implementer claims (attempt 3 of Task 2, built from T2_brief-3.md), not verified by a reviewer:
- Restored all Task 2 code and tests of attempt 2 except the code-block handling.
- Replaced it with the scanner _lines_outside_fences of the brief: a stack of open list items and quotes, indentation removed per holder before a fence is looked for, an open fence ends with its holder, HTML comments handled.
- Added the brief's 15 hand-written bodies and the comparison test against markdown-it over every sequence of 0 to 3 lines of the TRICKY list (no HTML tags other than comment marks in that list).
- I believed T2.AC5 was met because the comparison test found no disagreement and both findings of review 2 have a passing test.
