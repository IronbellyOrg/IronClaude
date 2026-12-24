model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Both attempts reworded individual sentences and never defined what is being compared. The failing sentence says a move to "another lane" is refused (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/attempt-2.diff:14`). That is false between shard lanes, which are merged first (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/review-2.md:6`; `tests/ci_support/lanes.yaml:26-32`). Four more sentences are too broad; they are listed under this table. | Define "comparison", "difference" and "ledger row" once, then write every rule in those words. Rebuild the code and test fix for repeated rename lines. |
| T4.AC2 | Not missed. The reviewer marked it met (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/review-2.md:4`), but the revert removes it. | Restore the `old-id -> new-id` format, its example and the optional tab and reason (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/attempt-2.diff:11`). |
| T4.AC3 | Not missed. The reviewer marked it met (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/review-2.md:5`). | Keep one guide hunk that touches only the `check` bullet and its sub-bullets. |

Other sentences of attempt 2 that do not hold against the code (all in `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/attempt-2.diff`):
- **Baseline, line 10:** it names only the folder `ci-record-<group>`. When that folder has no `record.json`, `check_compare` merges the group's lane records instead.
- **Ledger row, line 10:** it says any "ledger row" counts. `approves` rejects `keep` rows.
- **Changed rename, line 12:** it says a changed result "needs a ledger row". If the new result is not `passed`, no row helps.
- **Changed result, line 13:** it says the expected file "never accepts a changed result". Two plain lines, for an old skipped test and a new passed one, are both accepted as notes. The claim holds only for a test found on both sides, or for an applied rename line.

differs-by: the guide defines the unit of comparison and which ledger rows count once, up front, and states every rule in those terms, instead of patching the one sentence that failed.

steps:
1. In `scripts/ci_selection.py`, function `load_expected`, reapply the change at `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/attempt-2.diff:26-38` exactly. It collects rename pairs line by line, so a repeated rename line is an input error.
2. In `tests/ci_support/test_selection_check.py`, reapply the added test case at `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/attempt-2.diff:50-53` exactly.
3. In `docs/developer-guide/test-suite-and-ci.md`, edit only the `check` bullet. Keep its text unchanged up to and including "`summary` needs a current record of every lane of the run, and". Replace the rest of the bullet with this text:

```markdown
 `compare` checks a candidate's collected tests and their results against a baseline's. `--baseline` (job and summary) records the run and does not evaluate it. In `compare`, the lanes of one group are compared together and every other lane on its own; each of these is one comparison. The candidate side of a group is the merged records of its lanes. Its baseline side is the folder `ci-record-<group>` (the one-lane record of the unchanged workflow) when that folder holds a `record.json`, and otherwise the merged records of its lanes. A difference is a test found on one side only, or a test whose result changed. It fails the check unless the `--expected FILE` or a ledger row accepts it under the rules below. A ledger row here means a row with an action other than `keep` that names the test or its file; for a rename, either id counts.
  - The file has one entry per line: a whole test file path, a full node id, or a rename written `old-id -> new-id` with two full node ids (for example `tests/a/test_a.py::test_old -> tests/a/test_a.py::test_new`), each optionally followed by a tab and a reason. A listed test, or a test of a listed file, that is found on one side only is accepted and printed as a note, except where a rule below refuses it.
  - A rename line applies when, inside one comparison, the old id is only in the baseline and the new id only in the candidate. The two results are then compared. The same result is printed as a note. A changed result needs a ledger row if the new result is `passed`, and is refused if it is anything else. A rename line that applies in no comparison is printed as unused and accepts nothing. Two rename lines with the same old id or the same new id, including one line written twice, are an input error.
  - The expected file never accepts a changed result of a test found on both sides, or of a rename line that applies. A ledger row can accept the first, and can accept the second only when the new result is `passed`.
  - A test found only in the candidate whose result is not `passed` is refused whatever the expected file or the ledger says, unless a rename line pairs it with an old test that had the same result. A test that moves from one comparison to another counts as a new test there; a move between the lanes of one group is not a difference.
  - Whatever the rules above say, an entry of the file fails the check when a candidate lane skipped its test file (for a rename, the new id's file) as a whole, because those tests left no result in that lane. A file skipped as a whole has no test ids, so `compare` does not report a new one that the expected file does not list.
```

4. Join the first line of that block to the kept text with a single space, so the bullet's opening stays one line. Leave the next bullet (`ledger --validate`) untouched.
5. Read each new sentence against `load_expected`, `_rename`, `approves`, `row_covers` and `check_compare` in the rebuilt script. Do not copy the plan's "moved to another lane" wording back in.
6. Run `uv run ruff check` and `uv run ruff format --check` on the two Python files.
7. Run `uv run pytest tests/ci_support/test_selection_check.py tests/docs/test_test_suite_and_ci_page.py`. The first file should give 110 passes, as in `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/extras-2.log:24`. The second file checks this guide page and does not appear in the attempt 2 log.
8. Check that `git diff` for the guide, against the state at the start of Task 4, shows one hunk covering only the `check` bullet.

I checked the wording by reading the code. I had no way to run commands, so no test or formatter has been run on this text. One rare case is left out of the guide: a test id whose parameter itself spells out a rename line is read as a rename.
