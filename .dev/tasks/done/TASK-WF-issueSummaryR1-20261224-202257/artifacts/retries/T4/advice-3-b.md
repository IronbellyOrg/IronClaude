model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | The listed cases exist and were marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T4/review-2.md:7). The task failed on the scope finding (same file, review-2.md:11). Attempt 2 takes only the file names of the helper logs and never opens them (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T4/attempt-2.diff:245). A helper named in the main log therefore passes the check at attempt-2.diff:184, even when its own log holds a shell job or monitor that is still running. | Read the helper logs with the same start and end rules, and order starts and ends by record time. Keep all listed cases and add the helper cases in step 6. |
| T4.AC2 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T4/review-2.md:8). | Keep the field default. `_tail_from_bytes` also goes back to its original parameters. |
| T4.AC3 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T4/review-2.md:9). | None. Do not touch `_launch_folder`. |

differs-by: The helper logs are opened and fed into the same job tracker as the main log, and the latest start or end by record time decides whether a job is pending. Attempt 2 used only helper file names and one log's file order.

steps:

1. After the revert, reapply `/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T4/attempt-2.diff`. Steps 2 to 5 change only `/home/coder/workspaces/worktrees/IronClaude/issue-1699/src/superclaude/cli/sweep/probes.py`. Keep `_call`, `_notice` parsing, the expiry check and the `named` set as they are.

2. In `_Jobs`, replace the `pending` set with the last dated event of each job. Start `feed` with `self._at = parse_time(record.get("timestamp"))`. Replace `self.pending.add(str(job))` with `self._mark(str(job), True)`, and both `self.pending.discard(x)` calls with `self._mark(x, False)`.
   ```python
           self._at: datetime | None = None  # time of the record being fed
           self._last: dict[str, tuple[datetime, bool]] = {}  # job -> (time, still running)

       def _mark(self, job: str, running: bool) -> None:
           # Several logs are fed one after another, so the record time orders a start and an end.
           # A start without a time stays pending; an end without one never beats a dated start.
           at = self._at or (datetime.max if running else datetime.min).replace(
               tzinfo=timezone.utc
           )
           if job not in self._last or at >= self._last[job][0]:
               self._last[job] = (at, running)

       def idle(self) -> bool:
           return not self.wakes and not any(run for _, run in self._last.values())
   ```
   With equal times the event fed last wins. That keeps file order inside one log, and the existing tests need it because all their records share one time.

3. Change `_turn_end` to `_turn_end(records: Iterable[object], jobs: _Jobs) -> datetime | None`. Drop its `helpers` parameter and the docstring paragraph about it. Feed the given `jobs`, and end with `return ended if jobs.idle() else None`. In `_tail_from_bytes`, remove the `helpers` parameter and set `turn_ended_ts=_turn_end(parsed, _Jobs()) if readable else None`. Its comment should say that `_transcript` confirms the value against the whole log and the helper logs.

4. Rename `_helper_ids` to `_helper_logs` and return `dict[str, Path] | None`: helper id to `Path(e.path)`. Keep its symlink checks, `_check_inside`, `{}` for a missing folder and None for a folder that cannot be listed. Correct the docstring, because the logs are now opened. Replace `_turn_end_cut` with these two functions:
   ```python
   def _records(path: Path, size: int, budget: Budget | None) -> Iterator[dict]:
       """The records in the first ``size`` bytes of a log, line by line; no symlink is followed."""
       with open(path, "rb", opener=_nofollow_opener) as handle:
           read = 0
           while read < size:
               if budget is not None and budget.spent():
                   raise _BudgetSpent
               line = handle.readline(size - read)
               if not line:
                   return
               read += len(line)
               record = _json_or_none(line.decode("utf-8", "replace"))
               if isinstance(record, dict):
                   yield record


   def _turn_end_confirmed(
       path: Path,
       root: Path | None,
       size: int,
       complete: bool,
       ended: datetime,
       budget: Budget | None,
   ) -> datetime | None:
       """``ended`` (from the part read) checked against the whole log and the helper logs.

       A job a helper started is recorded only in the helper's log but reports to this session.
       None when something is pending, the turn is too old to matter, the budget ends or a log
       cannot be read.
       """
       helpers = _helper_logs(path, root)
       if complete and helpers == {}:
           return ended
       if helpers is None or (_utcnow() - ended).total_seconds() >= QUIET_AFTER_S:
           return None
       jobs = _Jobs()
       try:
           whole = _turn_end(_records(path, size, budget), jobs)
           if whole is None:
               return None  # the main log alone settles it: no helper log is opened
           for log in helpers.values():
               for record in _records(log, os.stat(log).st_size, budget):
                   jobs.feed(record)
       except (_BudgetSpent, OSError):
           return None
       # a helper that no log names has no known start or end, so it counts as pending
       return whole if jobs.idle() and helpers.keys() <= jobs.named else None
   ```
   This settles the design points:
   - **Starts and ends:** the same record forms count in every log. An end in the main log, in the starting helper's log or in another helper's log closes a job only if it is not older than the job's last start.
   - **Cost:** helper logs are opened only when the main log shows an ended turn with nothing pending, less than 45 minutes ago. They are read one line at a time, with a budget check before each line. An older turn already falls under today's 45 minute rule.
   - **Safety:** a symlinked or unreadable helper log raises `OSError`, which gives None.
   - **Wakeups:** a wakeup, cron or `worker-start` call inside a helper log also holds the value back, with no extra code.

5. At the end of `_transcript`, keep `size` in the result tuple and replace the attempt 2 block with:
   ```python
       tail = _tail_from_bytes(path, data, complete, mtime, start_ts)
       if tail.turn_ended_ts is not None:
           ended = _turn_end_confirmed(
               path, root, size, complete, tail.turn_ended_ts, budget
           )
           tail = replace(tail, turn_ended_ts=ended)
   ```

6. In `/home/coder/workspaces/worktrees/IronClaude/issue-1699/tests/sweep/test_turn_end.py`:
   - Give `_helper_log` a `records=()` argument that it writes as JSON lines, and use `mkdir(parents=True, exist_ok=True)`.
   - In `test_a_helper_log_the_main_log_never_names_is_pending`, add `monkeypatch.setattr(probes, "_utcnow", lambda: NOW)`. Without it the new age check returns None for the `a1` case.
   - Add `_at(record, minutes)`, which returns `{**record, "timestamp": <ENDED minus minutes, same format as _record>}`.
   - Add one parametrized test. The main log is `[AGENT, as_user(notice("a1")), *main_extra, said()]`, the helper log is `a1`, and `_utcnow` is patched to `NOW`. `NESTED` is `result({"status": "async_launched", "agentId": "n1"})`.

   | case | main_extra | helper records | ended |
   |---|---|---|---|
   | shell job | none | `_at(SHELL, 3)` | no |
   | monitor | none | `_at(MONITOR, 3)` | no |
   | nested helper | none | `_at(NESTED, 3)` | no |
   | end in the helper log | none | `_at(SHELL, 3)`, `_at(as_attachment(notice("b1")), 2)` | yes |
   | end in the main log | `_at(as_queue(notice("b1")), 2)` | `_at(SHELL, 3)` | yes |
   | stop in the helper log | none | `_at(SHELL, 3)`, `_at(STOP, 2)`, `_at(STOPPED, 2)` | yes |
   | resume after an end in the main log | `_at(as_queue(notice("n1")), 3)` | `_at(NESTED, 4)`, then a result with `resumedAgentId` `n1` at 2 | no |

   - Add three None cases using the data of "end in the helper log":
     - The helper log is a symlink to a real file elsewhere.
     - `_utcnow` is `ENDED` plus 45 minutes.
     - A `Budget` whose `spent()` turns true after 3 calls (the main log has 3 lines) is passed to `probes._transcript(path, None, budget)`.
   - Add one cut-read case: `_cut_tail` with helper `a1` whose log holds `_at(SHELL, 3)` gives None.

7. Run ruff check and format on both files, then `uv run pytest tests/sweep tests/coord_watch tests/engine/test_allowlist_sweep.py tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py`. If the reviewer's 27 real cases (review-2.md:13) can be replayed, cut both the main log and the helper logs at the moment before each report. All 27 should give None.

Not checked: I could not run anything, and I did not look for helper logs in subfolders of `subagents/`. Only `agent-*.jsonl` files directly in that folder are read, as in the executor's measurement.

Risks:
- A helper job that dies without any end notice keeps the session on today's 45 minute rule. So does a helper that merely searches for the text `worker-start`.
- A session with very large helper logs can use up sweep time that later transcripts need. Those are then listed as unscanned, not lost.
