Implementer claims for attempts 1 and 2 (not verified facts).
Built: rewrote the compare part of the check bullet in docs/developer-guide/test-suite-and-ci.md as a lead sentence plus five sub-bullets.
Why: one paragraph could not hold the rename format, the refusals and the limits readably.
AC1 (every compare sentence true): believed met by reading load_expected and check_compare. Attempt 1 missed that a repeated rename line was accepted; attempt 2 fixed the code (collect rename pairs per line) and added a test row.
AC1 miss still open: the sentence about a skipped test moving was copied from the plan constraint wording "another lane".
AC2 (rename format shown): second sub-bullet and first sub-bullet example. AC3 (no other section): the diff is one hunk.
