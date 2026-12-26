model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

Citations: `review-2.md`, `attempt-2.diff` and `extras-2.log` are the files in `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/retries/T2/`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: marked met at `review-2.md:2`. The capture tests are at `attempt-2.diff:378-394`. | None. Restore exactly as in attempt 2. |
| T2.AC2 | Not missed: marked met at `review-2.md:3`. The named tests are at `attempt-2.diff:400-447`. | None. Restore exactly as in attempt 2. |
| T2.AC3 | The test sets `age_s=60 * (i + 1)`, so file-name order and newest-first order are the same (`attempt-2.diff:486-487`). It then expects `agent-00` to `agent-19` (`attempt-2.diff:492-494`), which a sort by name alone also gives (`review-2.md:10`). The product sort by time, then name, is correct (`attempt-2.diff:233`). | Change tests only. Make the oldest of the 21 logs `agent-10`, in the middle of the name order, and expect every log except that one. Add one test for a log older than the window on its own, and one for the tie rule. |
| T2.AC4 | Not missed: marked met at `review-2.md:5`. The named test files passed at `extras-2.log:5`. | None. Keep the `str.splitlines` pieces for the ask scan (`attempt-2.diff:116-128`), which `/home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/sweep/test_transcript_backward.py:176-189` pins. |
| T2.AC5 | Not missed: marked met at `review-2.md:6`. No hunk of the change touches either allowlist (`attempt-2.diff:40-327`). | None. Do not touch either allowlist. |

differs-by: The log that must be left out sits in the middle of the name order (`agent-10`), so only a choice by modification time gives the expected 20. The fix suggested in the review (`age_s=60 * (21 - i)`, `review-2.md:10`) is not enough: a sort by name in descending order would still pass it.

steps:
1. After the revert, work from `/home/coder/workspaces/worktrees/IronClaude/issue-1264`. Run `git apply --check` and then `git apply` on the full path of `attempt-2.diff`, without `--index`. This restores all three files, including the fixes for F1.1, F1.2 and F2.1. If the check refuses, enter the same hunks by hand with no other difference.

2. Make no further edit to `src/superclaude/cli/sweep/models.py` or `src/superclaude/cli/sweep/probes.py`. In particular, keep these parts as they are in the diff:
   - the sort key `(-item[0], item[1].name)` (`attempt-2.diff:233`)
   - `_log_pieces` (`attempt-2.diff:116-128`)
   - the newline-only split in the helper read (`attempt-2.diff:252`)
   - the per-entry and per-folder `FileNotFoundError` handling (`attempt-2.diff:183-188` and `204-207`)
   - the `read=False` counting (`attempt-2.diff:295-300`)

3. In `tests/sweep/test_api_retry.py`, replace the whole function `test_the_twenty_newest_helper_logs_are_read_and_the_rest_is_counted` with these three tests. Change no other test.

```python
def test_the_twenty_newest_helper_logs_are_read_and_the_rest_is_counted(session):
    worktree, log = session
    # agent-11 is the newest and agent-10 the oldest, so the log left out is in the middle of
    # the name order: no sort by name, in either direction, picks the same 20.
    for i in range(21):
        _helper(log, f"agent-{i:02d}.jsonl", age_s=60 * ((i - 11) % 21 + 1))
    # before the window: not a candidate, so not in the count either
    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
    tail, rows = _read(worktree)
    assert sorted(r.log for r in tail.helper_request_runs) == [
        f"agent-{i:02d}.jsonl" for i in range(21) if i != 10
    ]
    assert [(r.coverage, r.unscanned) for r in rows] == [
        ("1 not read", "not all helper logs in the window were read")
    ]


def test_a_helper_log_older_than_the_window_is_neither_read_nor_counted(session):
    worktree, log = session
    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
    tail, rows = _read(worktree)
    assert tail.helper_request_runs == () and rows == []


def test_helper_logs_of_the_same_time_are_picked_by_file_name(session):
    worktree, log = session
    for i in range(21):
        _helper(log, f"agent-{i:02d}.jsonl", age_s=60)
    tail, _ = _read(worktree)
    assert sorted(r.log for r in tail.helper_request_runs) == [
        f"agent-{i:02d}.jsonl" for i in range(20)
    ]
```

   The separate old-log test is needed because, in the 21-log test, an old log would fall outside the 20 anyway. That test therefore proves "not counted" but not "not read".

4. Prove that the first test can fail. In `_helper_request_runs`, temporarily change the sort key and run only that test each time:
   - `key=lambda item: item[1].name` must fail, because it leaves out `agent-20`.
   - The same key with `reverse=True` must fail, because it leaves out `agent-00`.
   - `key=lambda item: (item[0], item[1].name)` (oldest first) must fail, because it leaves out `agent-11`.

   Restore the original line after the last run. Record the three failures in the approach notes.

5. Confirm the restore. `git diff 6fda5b3b6fad9366c292082c93c9af68fe0b3df6 -- src/superclaude/cli/sweep/models.py src/superclaude/cli/sweep/probes.py` must show the same added and removed lines as `attempt-2.diff:1-328`. The start commit is the one named at `review-2.md:1`.

6. Run the checks:
   - `uv run pytest tests/sweep/test_api_retry.py tests/sweep/test_transcript_backward.py tests/sweep/test_turn_end.py tests/sweep/test_readonly.py tests/sweep/test_probes_allowlist.py -q`. Expect 674 passed: the 672 at `extras-2.log:5` plus the two new tests.
   - `uv run pytest tests/sweep -q`
   - `uv run ruff check src/superclaude/cli/sweep tests/sweep/test_api_retry.py`
   - `uv run ruff format --check` on the same paths. If it reports only the new tests, format that test file and rerun step 6.

7. Confirm with `git diff --stat` against the same start commit that none of the four existing test files named in T2.AC4 changed. Confirm that `ALLOWED_ORCA` and `ALLOWED_GIT` appear in no changed line.

Not checked: I have no shell here, so I did not run the new tests, the three sort-key checks or `git apply`. The expected results come from reading the code. The remaining risk is small, because the product code stays as the last review accepted it.