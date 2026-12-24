pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 4: Record from the session log that a turn ended with nothing pending
Acceptance criteria:
T4.AC1: Tests in `tests/sweep/` cover: an ended turn; a turn in a tool call; a later user record; a pending and then finished shell job; a pending background agent; a resumed agent; a persistent and a non-persistent monitor, with an ordinary monitor event not ending it; a stopped job; each of the three notification record forms; a scheduled wakeup; a fired scheduled task; a `worker-start` call; a positive `pendingBackgroundAgentCount`; a job started before the cut of a cut read; a rejected `TaskStop` (R2:Q2); a cron and a `worker-start` before the cut (R2:P1).
T4.AC2: Existing `TranscriptTail` users keep working (the field has a default).
T4.AC3: Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1079
Steps:
1. Reapply `attempt-2.diff`. Add the step 6 tests first and confirm that the "not reported" cases fail on that code.

2. In `_Jobs`, add two sets: `self.over` (ids with an end in this log) and `self.resumed` (resumed here and not ended here since).
   - Add `_end(task)`, which does `pending.discard`, `resumed.discard` and `over.add`. Call it in the two places that now call `self.pending.discard(...)`, in `_stopped` and `_notice`.
   - In `_started`, in the `resumedAgentId` branch, also do `self.resumed.add(str(job))`.
   - Leave `named`, the expiry-words check and the `shortcut:` comment as they are.

3. Change `_turn_end(records)` to return `(ended, jobs)`, and drop its `helpers` parameter. `ended` is None when `jobs.pending or jobs.wakes`. In `_tail_from_bytes`, remove the `helpers` parameter and use `_turn_end(parsed)[0]`.

4. Replace `_helper_ids` with `_helper_logs(path, root) -> tuple[Path, ...] | None`.
   - Keep the same checks and the same None and empty results, but return the `agent-*.jsonl` paths.
   - Do not filter out symlinks. Opening one must fail and give None, not be skipped.
   - In the `_helper_mtime` docstring, "never opened" should now read "not opened here".

5. Replace `_turn_end_cut` with one shared line reader and one confirm function. `_nofollow_opener`, `stat_codes`, `ReadFailed` and `_BudgetSpent` already exist in `probes.py`.

   ```python
   def _log_records(path: Path, budget: Budget | None, size: int | None = None) -> Iterator[dict]:
       with open(path, "rb", opener=_nofollow_opener) as handle:
           info = os.fstat(handle.fileno())
           if not stat_codes.S_ISREG(info.st_mode):
               raise ReadFailed("not a regular file")
           left = info.st_size if size is None else size
           while left > 0:
               if budget is not None and budget.spent():
                   raise _BudgetSpent
               line = handle.readline(left)
               if not line:
                   return
               left -= len(line)
               record = _json_or_none(line.decode("utf-8", "replace"))
               if isinstance(record, dict):
                   yield record


   def _turn_end_confirmed(path, size, tail_end, helpers, budget) -> datetime | None:
       if (_utcnow() - tail_end).total_seconds() >= QUIET_AFTER_S:
           return None
       try:
           ended, main = _turn_end(_log_records(path, budget, size))
           ids = {h.stem.removeprefix("agent-") for h in helpers}
           if ended is None or ids - main.named:
               return None
           pending, over = set(), set(main.over)
           for helper in helpers:
               jobs = _Jobs()
               for record in _log_records(helper, budget):
                   jobs.feed(record)
               # a resume reuses an id, so an end in another log may be the earlier run's
               if jobs.wakes or jobs.resumed:
                   return None
               pending |= jobs.pending
               over |= jobs.over
       except (_BudgetSpent, ReadFailed, OSError):
           return None
       return None if pending - over else ended
   ```

   Only `main.named` is compared with the file names, which keeps the F4.1 fix. In `_transcript`, after `_tail_from_bytes`:

   ```python
   if tail.turn_ended_ts is not None:
       helpers = _helper_logs(path, root)
       if helpers is None:
           tail = replace(tail, turn_ended_ts=None)
       elif helpers or not complete:
           ended = _turn_end_confirmed(path, size, tail.turn_ended_ts, helpers, budget)
           tail = replace(tail, turn_ended_ts=ended)
   ```

   A complete log with no helper logs is not read twice and keeps its value at any age. With helper logs, a turn older than 45 minutes gives None, because the 45 minute rule already covers it.

6. In `tests/sweep/test_turn_end.py`, let `_helper_log` take a list of records and write each with `isSidechain: True`. Patch `probes._utcnow` to `NOW` in the existing complete-read helper test, because the age check now applies there. Unless stated otherwise, the main log is `AGENT`, the end notice of `a1`, then `said()`. Add these cases:
   - The helper starts a shell job with no end anywhere: None. The same for a monitor.
   - The shell job's end is in the helper log as an attachment: ended.
   - The shell job's end is only in the main log, as a queue record: ended.
   - The helper stops its own shell job with `TaskStop`: ended.
   - The end is in a second helper's log, with both helpers named in the main log: ended.
   - The helper launches and then resumes `a2`, and the main log holds one end notice for `a2`: None.
   - The helper log holds a `ScheduleWakeup` call: None.
   - The helper log is a symlink: None.
   - The budget ends while the helper log is being read: None. Assert that the main log's lines were all read first.
   - The turn is 45 minutes old and a finished helper log exists: None.
   - A cut main log with an unreported shell job in the helper log: None.

7. Run `tests/sweep/test_turn_end.py`, `test_probes_allowlist.py`, `test_transcript_backward.py`, `test_asks.py`, `test_project_folder.py`, `test_classify.py` and `test_readonly.py`, all in `tests/sweep/`. Then repeat the reviewer's replay (`review-2.md:13`) and record counts only. The 12 wrong "ended" results should become None.

differs-by: The helper logs are opened and read. A job started in one log counts as over when any of the session's logs holds its end, so no order between logs is needed. The one id that is reused, a resumed helper, can be ended only by the log that resumed it.
