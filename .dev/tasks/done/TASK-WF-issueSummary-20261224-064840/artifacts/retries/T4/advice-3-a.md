model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Attempt 2 said a skipped test moving to "another lane or lane group" is refused (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/attempt-2.diff:14). That is false between two lanes of one group, because the tool merges them first (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/review-2.md:6); the shard lanes all share the group `big` (tests/ci_support/lanes.yaml:26-32). Four more sentences are too broad. The lead sentence gives only one form of baseline and says "a ledger row" without excluding `keep` rows (attempt-2.diff:10, same folder). The rename sentence says a changed result "needs a ledger row", though a new result other than `passed` is refused even with one (attempt-2.diff:12). "Never accepts a changed result" ignores old and new ids listed on two separate lines, which are never compared with each other (attempt-2.diff:13). The passing test run did not test this prose (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/extras-2.log:24). | Define one word, "unit", for what is compared, then state every rule per unit using the text in step 3. Also rebuild the code and test change that fixed F1.1, so the duplicate-line sentence is true. |
| T4.AC2 | Not missed: review 2 marks it met (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/review-2.md:4). The revert removes it. | Restore the `old-id -> new-id` format and its example, as in step 3. |
| T4.AC3 | Not missed: review 2 marks it met, with one guide hunk (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T4/review-2.md:5). | Replace only the `check` bullet and its sub-bullets. |

differs-by: The guide defines the compared "unit" once (all lanes of a group together, or one ungrouped lane) and states every compare rule in terms of that unit. Earlier attempts used "lane or lane group" and the plan's "another lane" wording sentence by sentence.

steps:
1. In `scripts/ci_selection.py`, function `load_expected`, rebuild the F1.1 fix from attempt-2.diff:26-38. Collect rename pairs line by line, so that a repeated line is seen twice. Leave the duplicate check below it unchanged.
   ```python
       entries: dict[str, str] = {}
       # collected per line: ``entries`` holds a repeated rename line only once
       renames: list[tuple[str, str]] = []
       for line in text.splitlines():
           if not line.strip() or line.startswith("#"):
               continue
           entry, _, reason = line.partition("\t")
           entry = entry.strip()
           entries[entry] = reason.strip()
           if pair := _rename(entry):
               renames.append(pair)
   ```
2. In `tests/ci_support/test_selection_check.py`, rebuild the extra case of `test_two_rename_lines_that_reuse_an_id_are_unreadable_input` (attempt-2.diff:50-53).
   ```python
   @pytest.mark.parametrize(
       "second", [("test_a1", "test_a3"), ("test_a3", "test_a2"), ("test_a1", "test_a2")]
   )
   ```
3. In `docs/developer-guide/test-suite-and-ci.md`, replace the whole `check` bullet with this text. Do not write the literal name `ci-record-big`, because `tests/docs/test_test_suite_and_ci_page.py:123` forbids it.
   ```markdown
   - `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` checks a candidate's collected tests and their results against a baseline's. `--baseline` (job and summary) records the run and does not evaluate it. `compare` works on one unit at a time: the lanes of one group together are one unit, and a lane without a group is a unit of its own. The candidate side of a group is the merged records of its lanes. The baseline side of a group is the folder `ci-record-<group>` (the one-lane record of the unchanged workflow) when it holds a `record.json`, and the merged records of the same lanes otherwise. A test that is on only one side of a unit, or whose result changed, fails the check unless the `--expected FILE` or a ledger row accepts it, by these rules:
     - A ledger row counts only when its action is `drop`, `merge`, `move` or `reduce` and it names the test's id or its whole file (for a rename line that applies, the old or the new one). A `keep` row accepts no difference.
     - The expected file has one entry per line: a whole test file path, a full node id, or a rename written `old-id -> new-id` with two full node ids (for example `tests/a/test_a.py::test_old -> tests/a/test_a.py::test_new`), each optionally followed by a tab and a reason. Blank lines and lines that start with `#` are skipped. A test on only one side of a unit is accepted and printed as a note when its id or its whole file is listed, unless a rule below refuses it.
     - A rename line applies in a unit when the old id is only in the baseline side and the new id only in the candidate side of that unit. The two results are then compared. The same result is accepted and printed as a note, unless the last rule refuses it. A changed result needs a ledger row when the new result is `passed`, and is refused whatever the ledger says when it is not. A rename line that applies in no unit accepts nothing and is printed as unused. Two rename lines with the same old id, or the same new id, are an input error, even when the lines are identical.
     - The expected file never accepts a changed result of a test that has the same id on both sides of a unit, or of a rename line that applies. A ledger row still can, except for a rename whose new result is not `passed`. An old and a new id listed on two separate lines are not paired, so their results are not compared with each other.
     - A test that is only in the candidate side of a unit and whose result is not `passed` is refused whatever the expected file or the ledger says, unless a rename line that applies pairs it with an old test with the same result. So a skipped test that moves into a unit whose baseline does not hold its id is refused. A move between two lanes of one group is not a difference by itself.
     - The check fails when a candidate record lists the file of an expected entry (for a rename, the new id's file) as skipped as a whole, whatever the ledger says and whether or not a rename line applies, because that record holds no test ids for the file. A new file that is skipped as a whole and is not the file of such an entry is not reported.
   ```
4. Before review, compare each compare sentence with `load_expected`, `row_covers`, `approves` and `check_compare`. Check "same lanes otherwise" against the baseline folder choice, and "`keep` row" against `approves`.
5. Run `uv run pytest tests/ci_support/test_selection_check.py tests/docs/test_test_suite_and_ci_page.py`. Then run `uv run ruff check` and `uv run ruff format --check` on the two Python files.
6. Confirm that `git diff` for the guide, against the state at the start of Task 4, shows one hunk covering only the `check` bullet. Confirm that the Python changes are only those in steps 1 and 2.

Not checked: I read the code but ran no tests, and the guide page test does not appear in the attempt 2 log.
Risk: no test covers the wording, so step 4 is the only guard against another inaccurate sentence.
