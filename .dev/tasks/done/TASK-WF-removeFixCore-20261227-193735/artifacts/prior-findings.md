Coordinator's review of `TASK-WF-removeFixCore-20261227-193057` (messages msg_01605162cab8 and msg_67cbe7c8a304). F1 is blocking. F2 to F4 are not blocking and the coordinator asked for them to be taken in. F5 to F8 are the Medium findings of review 2, which the worker told the coordinator it would take in.

F1 Blocking (Decision): a possible false `proved`. The plan puts `HOME` and `TMPDIR` in the box, not one per run, so a file left by the run with the fix can make both runs without it fail, and an unrelated test counts as proof. Fix: every run (each pytest call) gets its own new empty `HOME` and `TMPDIR`; add a test, written first, whose made-up test creates a marker file in `HOME` and fails when it already exists, and the case must not come out `proved`.
F2: git calls that take a path use `git --literal-pathspecs`.
F3: note in the module's opening comment that removing the fix leaves staged changes, so a test that needs a clean tree fails only without the fix.
F4: say in the module's opening comment that old code can still read your files and the parent process's tokens under `/proc`.
F5: the rule value `since` is `2026-11-27 00:00:00 +0000`.
F6: the rule file holds `frozen_extra`, the same list as `rules/weaker_tests.json`.
F7: the removal step covers every change status: `git rm` for `A`, `git checkout <case>^1` for every other status (a change of file type included), removals first.
F8: Task 2 also says its tests are written first and seen to fail before the code exists.
