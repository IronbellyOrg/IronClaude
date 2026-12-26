Review of Task 2 (the reader of a saved diff's lines). Paths starting `.dev/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`. Paths starting `./artifacts/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/`.

There are no earlier blocking findings, so there are no status lines.

**Acceptance criteria**

- **T2.AC1: met.** All twelve listed diff shapes are table rows with exact line sets and deleted counts, at `.dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py:19-74`, asserted at `:77-80`.
- **T2.AC2: met.** Every listed refusal is tested by its error code at `.dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py:83-86` and `:89-111`. The tab after a path is covered at `:69-73`. F1.1 is about the comment on three of these rows, not a missing row.
- **T2.AC3: met.** The source check is at `.dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py:114-117`. `.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:1-82` holds neither forbidden text.
- **T2.AC4: met.** The failing run is saved at `./artifacts/t2-red.txt:2` and `:14` (exit 2, the module could not be imported). The passing run is at `./artifacts/t2-green.txt:2` and `:7` (exit 0, 188 passed).

**Findings**

F1.1 ac=T2.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py:96 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:78 chk=n,y,n,n family=test-does-not-pin-rule fix=remove `"-c"` from the row at line 99, leaving `" a", " b"`; the real reader still refuses it, and the comment at line 96 becomes true: The comment says "the next three need the per-side counts", meaning the separate old-file and new-file line counts. This is false for the third row, "extra unchanged line while one count is open". With the per-side checks removed, only the first two rows fail, both in `./artifacts/t2-per-side-trial.txt` and in my own in-memory rerun. The third still passes because its trailing `-c` is refused anyway by the rule for leftover lines after a hunk. As a result, a reader that lets an unchanged line through a used-up count (with the "is the hunk still open" test written as `> 0`) passes all the refusal and reading rows. On the same input without `-c`, that reader returns shown lines {1, 2} instead of refusing.

F1.2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py:64 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:47 chk=n,n,n,n family=untested-branch fix=add a reading row with `"-x", "\\ No newline at end of file", "+y"` in one hunk: The plan says the "No newline at end of file" marker is skipped inside and outside a hunk, but the only test puts it after the hunk has ended. A reader that skips it only outside a hunk passes every row. Git puts it inside a hunk when the old file lacked a final newline. The current code handles that correctly (checked by running it), and T2.AC1 asks only for the tested position.

F1.3 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:71 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:71 chk=n,n,n,n family=unhandled-input fix=limit the digit count in the header pattern, for example `\d{1,9}`, so an oversized number is refused as an unreadable header: A hunk header with a 5000-digit count raises Python's plain `ValueError` instead of `DiffError` with code `hunk`. Only a hand-damaged or made-up diff would contain one.

**What I ran and did not check:** I ran only `tests/test_difflines.py` (27 passed, no cache files), not the whole 188-test folder or the linter. The code variants were built in memory, so no repository file changed.
