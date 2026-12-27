# Round 2: advocate for variant-2 (qa card)

## Answers to the criticisms
- Cut-off reply, only three rows, missed test file: conceded.
- "Only the first row reaches code": true, and the other two do not block.

## The existence check: I concede Blocking (Decision)
I graded it Medium in Round 1. Under the strict rule that was too low. Line 49 puts the check inside the function and lets copy errors out; line 51 has the caller catch them. An implementer following that text wraps the whole call, so the check's errors are caught. Today the first `target.exists()` is outside every `try` in all five (checked again). Line 19 forbids the change. The Round 1 run on Python 3.11.15 showed it. It needs an unreadable target folder and risks no data. Python 3.14 should hide it (`exists()` returns False there), but the project supports 3.10 up.

## Variant-1's replacement text: accept, with two edits
Passing in the answer to the existence check keeps the skip inside the one function (source line 25) and keeps the check outside each `try`. The exception-clause order and the local list for `backups=None` are right.

1. In line 49, say "whether the target existed when the caller looked, which the function does not check again". Without this an implementer may add a second `exists()` inside.
2. In line 51, end with: "One accepted exception to line 19: in the four `Exception` callers, an error from the save step that is not an `OSError` would be reported for that file instead of propagating. No such error is expected."

Today's second `exists()`, inside the save step's `try`, disappears. That only matters if the folder's permissions change mid-run; no text needed.

## Final positions
- **C-001** (failure test file missing from the Task 2 run): Medium, not blocking. Add `tests/cli/test_install_failures.py`.
- **C-002** (no saved-copy list): Note. Covered by the line 51 text.
- **X-001** (full test run before the change is recorded): Medium, not blocking. Add one constraint sentence: "`make test` passes, on the coordinator's word, before the commit."
- **X-002** (pull request wording): Note.
- **S-001** (card completeness): Low. Variant-1 is more complete.
- **A-001** (other checks can pass): qualify. Nothing is shown impossible. The line-count check is still an estimate.
- **A-002** (caller creates the parent folder): qualify. Folder creation is safe; the moved existence check is Blocking and fixed by the text above.

## Verdict
Two blocking items, agreed with variant-1:
1. Line 56: narrow it to the five installer files, because `install_hooks.py:307` also calls `backup_if_differs` and may not be edited.
2. Lines 49 and 51: use variant-1's text with the two edits.
