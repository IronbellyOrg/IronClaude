# Check 3: did the change weaken its own tests

## In plain words

Background: a script that reads a merged pull request and flags a test that was skipped or weakened, a raised time limit or a new exception. A small trial on 20 past pull requests has run.
What each answer does: No answer needed.
Risks: all five flags in the trial were intended changes, so as it stands a flag says "look here", not "this is wrong".

## The four rules

One flag per file and kind in one change. `.dev/` and fixtures folders are never read. The table gives tried examples, not everything each rule catches or misses.

| Kind | Flagged (tried) | Not flagged (tried) |
|---|---|---|
| `skip` | A skip mark added to a test or a test class; a renamed `skip` call; `xfail` added inside `pytest.param`; a new test class skipped outright. | A new test skipped only for the root user or under a condition; a skip set for the whole file (listed as unsupported); `self.skipTest`; `pytest.importorskip`; a conditional skip made unconditional. |
| `looser` | A removed `assert` or `pytest.raises`, also one of two identical ones; `==` changed to `in` or to a bare truth test; a check moved to another file. | A renamed variable; a check moved to another test in the same file; two checks joined with `and`; `==` changed to `in` with the two sides swapped. |
| `time_limit` | A larger `timeout=` in a test, also two limits that swap places; a larger timeout in `hooks.json` or a workflow file. | A lowered timeout; another number that grows on a timeout line; a limit inside a dictionary or given to `pytest.mark.timeout`; a settings line that also gains a comma. |
| `exception` | A new entry in a top-level `ALLOWED` list in `tests/` or `scripts/`; such a list added to an existing test file; a new line in `scripts/dependency_baseline.txt`. | A new entry in an ordinary list or in a list inside a class; a tuple or a later `.append` (listed as unsupported). |

A deleted test is not flagged and renamed files are not followed. No rule can tell whether a change was meant.

## Cases

`cases.json`: 100 scored and 20 pilot cases drawn from 373 pull requests merged on the main line since 2026-11-27 that change an existing file a rule can read. None was screened out.

## Pilot

20 cases, after 16 made-up changes (11 that must flag, 5 that must not), all answering right.

- Time per case: median 0.8 s, largest 3.0 s in the last trial run (limit 60 s). Times vary between runs.
- Flagged by kind: `looser` 4, `exception` 1, `skip` 0, `time_limit` 0. No unsupported syntax was listed.
- Share of flags that look false: 5 of 5. A flag looks false unless wrong behaviour the old test would have caught now passes and the change does not intend it.

| Case | Flagged | Why it looks false |
|---|---|---|
| `7e5d1c376e` | `tests/worktree_cleanup/test_rules.py` | The pull request body no longer keeps a worktree, on purpose; the test now asserts the new answer. |
| `df8bda9f52` | `tests/skills/test_release_testing_templates.py` | The line-count cap was removed on purpose, which is the pull request's title. |
| `fe08d5bcfd` | `tests/issue_watch/test_generate.py` | The generated settings no longer name a list source, so the check on that source has nothing to read. |
| `07432b643b` | `tests/review/test_review_panel_live7.py` | One model is no longer picked automatically, on purpose; the test asserts the new choice. |
| `ab94754f38` | `tests/issue_pipeline/test_complete.py` | The new list holds the inputs of new tests; it exempts nothing. |

## Rule corrections

One from the trial. In `fe08d5bcfd` the first flag said a test lost `assert "approvers_file" not in raw`, but that check had only been joined to another with `and`. `assert a and b` now counts as two checks. The case still flags, on a check that really was removed.

Eight more came from the code review of pull request 2008, not from any past case: an import inside one function renames nothing elsewhere, nested classes of one name are kept apart, one added check excuses only one removed check, a changed import that turns a call into a skip is seen, identical checks are counted, swapped time limits are seen, only the number after a `timeout` or `deadline` key counts on a settings line, and a list added to an existing file is flagged. The added-list change caused the flag on `ab94754f38`. No scored case was run or read.

The pilot rows are in `results/weaker_tests.pilot.jsonl`, which is not stored in git.
