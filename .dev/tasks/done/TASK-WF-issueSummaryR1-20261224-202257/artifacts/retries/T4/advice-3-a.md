model: claude-opus-5-6 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | The listed cases were met (`review-2.md:7`). The gap is outside the list: every helper-log test writes an empty log (`attempt-2.diff:459-462`), so no test showed a helper starting a job. That is the blocking finding (`review-2.md:11`). | Keep all existing cases. Add tests whose helper logs hold real start and end records (step 6). |
| T4.AC2 | Met (`review-2.md:8`): the new field has a default (`attempt-2.diff:321`). What was wrong is the value. The final check looks only at jobs from the main log and at helper ids (`attempt-2.diff:184-186`), and those ids come from file names without opening the logs (`attempt-2.diff:244-264`). | Keep the field and its default. Remove the `helpers` parameter from `_tail_from_bytes`, so its signature is the original one again. Confirm the value in `_transcript`. |
| T4.AC3 | Met (`review-2.md:9`). The miss was in the confirm step, which reads the main log only (`attempt-2.diff:212-216`) and runs only for cut reads (`attempt-2.diff:302-304`). | Leave `_launch_folder` and the launch path alone. Change only the confirm step and its helpers. |

differs-by: The helper logs are opened and read. A job started in one log counts as over when any of the session's logs holds its end, so no order between logs is needed. The one id that is reused, a resumed helper, can be ended only by the log that resumed it.

**Design points settled**
- **Main log:** its rules stay as in attempt 2. Anything still pending there gives None at once, whatever a helper log says.
- **Helper logs:** the same `_Jobs` reader is used, so starts, notices, `TaskStop` and wake-ups are recognised the same way. `_Jobs.feed` does not look at `isSidechain`, so helper records count.
- **Order between logs:** shell, monitor and first-launch ids are used once, so "an end exists anywhere" is enough. A resume reuses an id, and an older end in another log must not clear it.
- **Cost:** helper logs are read only when the main log already shows an ended turn less than 45 minutes old. The time budget is checked before every line.
- **Failure:** a spent budget, an unreadable file, a symlink or a non-regular file gives None.

steps:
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

Skipped: keeping a helper resume open for an end in another log. Such a session falls back to the 45 minute rule.

Not checked: I ran nothing, and I did not measure read time on sessions with many large helper logs. Helper logs in subfolders of `subagents` are not read; I found none in the one project folder I searched.

Risk: a helper's job that is killed without an end notice keeps that session on the 45 minute rule. That is late, but never wrong.
