**Review of Task 4 (the label and check-record formats), first review**

There were no earlier blocking findings, so there are no status lines.

**Acceptance criteria**

- **T4.AC1 (the tests cover the listed refusal cases and the byte-identical rewrite): met.** `T4.AC1@.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py:27`
  - Unknown version string, for both formats: `tests/test_formats_labels_checks.py:28` and `:36`.
  - Values outside the list for `answer`, `question` and `moment`: `:29`, `:30` and `:37`.
  - `arm` and `repeat` outside their lists, and `true` in `repeat`: `:31-33`.
  - Failed check with no file (null, or key missing), and passed check with a file named: `:38-40`.
  - `passed` as the string `"true"`: `:41`.
  - Write, read, write gives identical bytes: `:52-59`.
  - Each refusal is tested on both the writer and the reader (`:45-49`). The code behind it is at `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:282-293`.
- **T4.AC2 (a test says the format table holds exactly the five strings): met.** `T4.AC2@.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py:62`; the table is at `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:297-303`.
- **T4.AC3 (the failing and passing runs are saved): met.** `T4.AC3@.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t4-red.txt:1` (exit code 1, 17 failed, 107 passed) and `.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t4-green.txt:1` (exit code 0, 124 passed).

**Finding lines**

None.

**What I checked myself**

- The two code files on disk have the same hashes as in the reviewed tree.
- I reran the folder's tests with caching off: 124 passed.
- A check in memory showed that the label refuses empty or null `study`, `root_hash`, `case` and `finding`. Both formats refuse any missing field and write their keys in the order the task lists.

**Notes, not findings**

- The check record accepts an empty or null `study` and `root_hash`. The task requires non-empty text for these only on the label, so this is not a breach.
- The experiment folder now holds 1,456 counted lines against the 1,500 limit, and the README (up to 15 lines) is still to come. That leaves about 29 lines for any later fixes.

I did not rerun the failing run from before the code existed; I only checked that its saved counts agree with the tests. No repository file was changed.
