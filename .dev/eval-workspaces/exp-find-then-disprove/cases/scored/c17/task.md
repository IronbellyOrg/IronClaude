# Task

Drop the existing-issue quote in the rebuilt row of merge_related_issues.py

Change src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py. In _rebuilt_row (line 97) the statement at line 104 copies cells[4] for the kinds in QUOTED; make it keep cells[3] (the quote of the new description) only for those four kinds and write a dash into the existing-issue cell for every kind, so the row keeps five cells and the HEADER and NONE_ROW constants stay valid. Rewrite the module docstring (lines 15-33) and the _rebuilt_row docstring (lines 97-99): state the new rule, and replace the shortcut note of lines 29-33 with one that says the fifth column is kept, always a dash, so the file shape matches the judge replies, and that it may become a four-column file when no reader needs the shape. The callers that must keep working are merge (line 112, which calls _rebuilt_row at line 140 and reads the kind from cell 1 of each rebuilt row) and main (line 176, which calls merge at line 190); the tests tests/skills/test_issue_build_shortlist.py and tests/skills/test_issue_create_kinds.py load the script and are updated by later tasks.

Constraints:
- Option (a) only: do not build the variant that keeps the existing-issue quotes and removes the shell from the workers.
- The judge reply and scripts/validate_related_issues.py stay unchanged: the judge has no shell, and the validator's both-quotes rule is the guard against a fabricated quote.
- The four agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged, because tests pin it.
- The related-issue decisions, the recommendation phrases, the dependency pairs, the closed-issue state and the person's confirmation before any dependency is written keep their behaviour.
- Edit only files under src/superclaude/skills/sc-issue-protocol/, tests/skills/ and docs/designs/; the dev copies made by make sync-dev are never staged.

Acceptance criteria:
- For Duplicate, Overlap, Blocked by and Blocks the merged row is "| #N | kind | why | new-description quote | - |"; for Related and None both quote cells are a dash; the Why cell, the recommendation phrases and the dependency pairs come out exactly as before.
