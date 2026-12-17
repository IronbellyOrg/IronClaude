47b602cacb74eb7c95eb63dc1e5bed7f87d8b781
Implementer claims (attempt 4, brief T4_brief-4.md; not verified):
- Installed the attempt-3 draft text (tree a306810f779dc8511bdc2585990d9a4c860e97b2) over the start state, as the brief's step 2 says; only register, gap-2, gap-3, gap-9 and gap-10 differ from D3.
- Built a census of the added fragments with a word-level split (603 rows from the start copy against the draft), flagged the ones that make search or count statements, and ran a field gate on the ones that name a command.
- Added the missing fields (command, kind, limit, count, total, read time) at the three F3.2 spots and at the S-242 sibling, the complete.advance grep and, as a file-level form, the git diff --stat statements that re-run at pin 2; re-ran the four grep counts at pin 2 at 2026-12-01T20:57:28Z (9, 1, 2 and the F3.2 count of 0 for stage) and added that time to the S-265 read-time column.
- Judgement call: the diff --stat and range-diff statements got "file-level, limit none, count N, total N" instead of a substring kind, because they are not body searches.
- Not re-done: the pin 2 reads and pull request blame maps behind each other sentence; they stand as reviewed in attempt 3.
