## In plain words

Background: an independent review of the second part 7 plan, made before anything is built.
What each answer does: No answer needed.
Risks: a file holding only spaces would not stop four commands.

Verdict: FAIL. 1 blocking, 2 medium, 4 notes.

## Findings

- F1 Blocking (Decision): the four "read one value" rows of source.md (conflicted path, issue search, title, trigger phrase) have no file check, and "${NAME:?}" accepts spaces, so the rule "a file that is empty or holds only blanks stops the step" is not met and no Task 2 test would see it. Fix: put the same jq check line before each of the four reads in source.md, and add a Task 2 acceptance line that runs those commands with a file of spaces and expects them to stop.
- F2 Medium: source.md test 3 looks only at command blocks; several body-file commands are inline spans or a table cell. Say "block or span".
- F3 Medium: refs/thread-reply.md:42 reply command gets no file check, only the rename.
- F4 Note: tests/skills/test_worker_contract.py:3532 is missing from the list of pinned text.
- F5 Note: the reply line starts with ": " although the plan lists six programs.
- F6 Note: a blank line inside a list file is not ruled out.
- F7 Note: refs/review-retrigger.md:37 types the Codex phrase.
