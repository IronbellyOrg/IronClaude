Task 2 review. No earlier blocking findings were passed in, so there are no status lines.

- **T2.AC1 (which findings match an accepted place): met.** The code is at `.dev/eval-workspaces/exp-find-then-disprove/ftd/catch.py:25-39`. It reuses the existing path lookup `grade.file_key`, and accepts a 10-line range but not an 11-line one (`catch.py:31`). The tests for every case the criterion names are at `.dev/eval-workspaces/exp-find-then-disprove/tests/test_catch.py:36-45`.
- **T2.AC2 (which findings block, for each of the three review methods): met.** The code is at `ftd/catch.py:17-22` and matches the plan's definition of each set. Each set has passing and failing examples at `tests/test_catch.py:48-59`. A finding in the right place that did not block is left out of the set.
- **T2.AC3 (one reader answer per claim, and the errors): met.**
  - The two questions about a planted defect share one answer key (`ftd/catch.py:8-10` and `:42-44`).
  - A conflicting answer, a label naming no finding, and an id naming two claims all raise an error (`ftd/catch.py:54-60`).
  - The tests are at `tests/test_catch.py:62-94`.
- **T2.AC4 (saved failing and passing runs): met.** Both files are under `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/`. The failing run stops because `catch` does not exist yet (`t2-red.md:18`). The passing run of the whole experiment folder shows 905 passed (`t2-green.md:8`).

**Findings:** none.

On the plan's limits: the diff adds only two files inside the experiment folder. The new module reads no files, network or clock. Its one import chain (`grade`, then `reply`, then `formats`) is within the experiment's own modules.

I did not run the tests; the passing count comes from the saved run. I did not open the raw log behind it.
