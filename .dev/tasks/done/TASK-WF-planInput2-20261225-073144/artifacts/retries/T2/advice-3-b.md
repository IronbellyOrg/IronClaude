model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path is verified on this install
outcome: ready

Full paths of the files cited below:
- review-2.md: `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/retries/T2/review-2.md`
- attempt-2.diff and extras-2.log: same folder

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: marked met (review-2.md:2). The capture tests are at attempt-2.diff:378-394. | None. Restore as is. |
| T2.AC2 | Not missed: marked met (review-2.md:3). The named tests are at attempt-2.diff:400-447. | None. Restore as is. |
| T2.AC3 | The test gives `agent-00` the newest time and `agent-20` the oldest (attempt-2.diff:486-487). It then expects `agent-00` to `agent-19` (attempt-2.diff:492-494), which a sort by file name also returns (review-2.md:10). The product sort is right (attempt-2.diff:233). The same test has a second weak spot: `agent-old` would rank 22nd (attempt-2.diff:488-490), so the limit of 20 alone keeps it unread, and "not read" is not proven by the window. | Make the oldest of the 21 logs one in the middle of the name order. Add a test with only a log older than the window, and a test for equal times. No product change. |
| T2.AC4 | Not missed: marked met (review-2.md:5), and the four named files passed (extras-2.log:1-5). The trap for a redo is that `/home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/sweep/test_transcript_backward.py:179` pins `str.splitlines` for the ask scan. | None. Keep `_log_pieces` (attempt-2.diff:116-128) and leave `_read_backward` alone. |
| T2.AC5 | Not missed: marked met (review-2.md:6). No hunk of attempt-2.diff:40-328 touches either list. | None. |

differs-by: The log that must be left out is in the middle of the name order (`agent-10`), so sorting by name ascending, by name descending or by creation order each gives a wrong set. Earlier attempts made time order follow name order. The reviewer's example, `60 * (21 - i)`, only reverses it, so a descending name sort would still pass.

steps:
1. Confirm the three files are at their task-start state. From the checkout root, run `git apply --check` and then `git apply` on attempt-2.diff. It holds the whole change, including the repair for Unicode line separators. If it does not apply, retype its hunks exactly.
2. Keep all product code from the diff unchanged:
   - `models.py`: `REQUEST_GAP_MAX_S`, `RequestRun` and the two new `TranscriptTail` fields.
   - `probes.py`: the `HELPER_RUN_*` constants, `_RequestRunTracker`, `_log_pieces`, the feed calls in `_tail_from_bytes`, `_helper_run_logs`, `_helper_request_runs`, and the changes in `collect` and `_read_transcripts`.
   - Do not edit `_read_backward`, `_helper_logs`, `ALLOWED_ORCA`, `ALLOWED_GIT` or any existing test.
3. In `tests/sweep/test_api_retry.py`, replace the body of `test_the_twenty_newest_helper_logs_are_read_and_the_rest_is_counted` with:
   ```python
       worktree, log = session
       # agent-10 is the oldest inside the window: neither name order nor creation order,
       # forward or backward, leaves out the same log as the modification time does.
       for i in range(21):
           age_s = 7200 if i == 10 else 60 * (i + 1)
           _helper(log, f"agent-{i:02d}.jsonl", age_s=age_s)
       _helper(log, "agent-old.jsonl", age_s=25 * 3600)  # before the window
       tail, rows = _read(worktree)
       assert sorted(r.log for r in tail.helper_request_runs) == [
           f"agent-{i:02d}.jsonl" for i in range(21) if i != 10
       ]
       assert [(r.coverage, r.unscanned) for r in rows] == [
           ("1 not read", "not all helper logs in the window were read")
       ]
   ```
4. Directly after it, add these two tests:
   ```python
   def test_a_helper_log_older_than_the_window_is_neither_read_nor_counted(session):
       worktree, log = session
       _helper(log, "agent-old.jsonl", age_s=25 * 3600)
       tail, rows = _read(worktree)
       assert tail.helper_request_runs == () and rows == []


   def test_helper_logs_of_the_same_age_are_picked_by_file_name(session):
       worktree, log = session
       for i in reversed(range(21)):
           _helper(log, f"agent-{i:02d}.jsonl", age_s=60)
       tail, rows = _read(worktree)
       assert [r.log for r in tail.helper_request_runs] == [
           f"agent-{i:02d}.jsonl" for i in range(20)
       ]
       assert [r.coverage for r in rows] == ["1 not read"]
   ```
5. Leave every other test in that file as the diff has it.
6. Prove the tests catch the fault. Make each change below alone in `probes.py`, run `uv run pytest tests/sweep/test_api_retry.py -q`, record which test fails, and undo it:
   - Sort key `item[1].name` only: the 21-log test must fail.
   - The same key with `reverse=True`: the 21-log test must fail.
   - `if mtime >= since.timestamp():` changed to `if True:`: the older-than-the-window test must fail, and so must the 21-log test (count 2).

   Afterwards, check that the diffs of `probes.py` and `models.py` against the task start equal those in attempt-2.diff.
7. Run `uv run pytest tests/sweep/test_api_retry.py tests/sweep/test_transcript_backward.py tests/sweep/test_turn_end.py tests/sweep/test_readonly.py tests/sweep/test_probes_allowlist.py -q`, then `uv run pytest tests/sweep -q`.
8. Run `uv run ruff format tests/sweep/test_api_retry.py`, then `uv run ruff check` and `uv run ruff format --check` on `src/superclaude/cli/sweep` and `tests/sweep/test_api_retry.py`.
9. Put the results of steps 6 to 8 in the attempt's log and approach note, so the reviewer sees the failing runs.

Not checked: I am read-only, so I ran none of these tests or the patch. The 64 KiB read limit, a symlinked helper log and a budget that runs out partway through the helper logs still have no test of their own. I read that code and found no fault, and no acceptance criterion asks for those tests.