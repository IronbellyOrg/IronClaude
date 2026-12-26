# Task 2: cause of exit code 139 of the real-file check

Holds counts, file names, function names of this tool, error names and times only. No text of a saved session.

## Conclusion

Cause found, in two parts.

1. Exit code 139 (a crash by memory fault) does not come from `expcost`. It comes from the measuring wrapper that
   was put around the check: the wrapper asked Python's fault handler for a stack dump of all threads at a fixed
   interval (`faulthandler.dump_traceback_later(<seconds>, repeat=True)`). That dump is written by a second thread
   while the main thread is inside the regular-expression compiler, and it crashed there. Two runs with such a
   wrapper ended with exit code 139 and the same signature (a dump cut off in the middle of a `_compiler.py`
   frame). The run of the check exactly as the plan writes it, without the periodic dump, did not crash.
2. The reason a wrapper with a time watch was needed at all: the check never ended. `sessions._uses(command, name)`
   built two search patterns anew for every written file for every shell command of a session file
   (`sessions._raw_calls`, the loop over `written`). Python keeps only a small number of compiled patterns, so
   nearly every call compiled again. In every stack dump taken after the reading phase the main thread was in
   `_uses` and under it in the pattern compiler.

Memory: the memory watchers of runs A and B read the wrong process (the starter, not the Python process), so
their figures (about 36 to 40 MB) say nothing and are not used. Measured afterwards inside the Python process
itself (`resource.getrusage`, 23:03 UTC, exit code 0): the reading step `realcheck.candidates` on the 5 newest
packages reaches a peak of 1927720 KB (about 1.9 GB) and took 177 s. That is below the 8 GB stop line of the
coordinator and below the 8 GiB address-space cap of run A. A breach of that cap would end Python with a
`MemoryError` and exit code 1, not with exit code 139, and both stack dumps of the crashes are in the pattern
compiler, after the reading step. So the evidence does not point to memory as the cause of exit code 139. The
1.9 GB of the reading step is a real cost of the check and is unchanged by this fix.

## Evidence

Size of the input on 2026-12-26: 249 entries in the tasks done folder; 484 projects folders whose name holds
`IronClaude`; 2160 session files (15798 MB, largest 494 MB, 20 over 100 MB); 24282 helper files (31049 MB).
`realcheck.candidates` reads each of them once in full.

| Run | Command | Start (UTC) | Running time | Exit code | Output lines | What the stack dumps show |
|---|---|---|---|---|---|---|
| earlier run of part 01 | wrapper `/tmp/realcheck1666b.py`, periodic dump every 2300 s | 2026-12-26 | 38 min 20 s | 139 | 0 | first dump printed `Timeout (0:38:20)!`, two `_compiler.py` frames, then cut off in the middle of a frame line |
| run A | wrapper `/tmp/repro1947.py`: periodic dump every 120 s, address space capped at 8 GiB, `nice -n 10`, `timeout --signal=ABRT 40m` | 22:02:55 | 8 min 0 s | 139 | 0 | 2 min: `realcheck.candidates` (file read); 4 min and 6 min: `realcheck.main` to `_writes_record` to `sessions.tool_calls` to `_raw_calls` to `_uses` to the pattern compiler; 8 min: dump cut off in the middle of a `_compiler.py` frame, then the crash. No line `Fatal Python error` |
| run B | the plan's command: `nice -n 10 uv run timeout --signal=ABRT 40m python -X faulthandler -m expcost.realcheck <repo root>/.dev/tasks/done ~/.claude/projects --max 5` | about 22:13 | 2404 s | 124 (the 40-minute limit of `timeout`) | 0 | one dump at the abort: `realcheck.main` (line 97) to `record.rows` to `sessions.tool_calls` to `_raw_calls` (line 394) to `_uses` (line 259) to `re.match` to the pattern compiler. First line `Fatal Python error: Aborted` |

Counts for the 5 newest packages, taken after the fix with a counting script that used timers around the two
steps (22:52 UTC, `nice -n 10`, exit code 0): the reading step `realcheck.candidates` took 148 s. The session
files that hold one of the 5 package names, with their helper files, are 1774 files (4, 4, 4, 4 and 6 session
files per package). They hold 19882 shell calls and 3337 written files. Shell calls times written files, summed
per file, is 4022403 (an upper bound of the `_uses` checks per pass; each check built up to four patterns before
the fix). The largest single file has 8150 shell calls and 235 written files. Reading all tool calls of these 1774
files once took 34 s with the fix, with 2121 pattern pairs built. Before the fix, run B did not get through its
first package in the about 37 minutes that were left after the reading step.

Run A deviates from the plan's command: it used a wrapper with a periodic stack dump, to see where the time goes.
That wrapper is what crashed. Run B is the plan-exact reproducing run. The "38-minute limit" of the earlier run was
the interval of its periodic dump (2300 s), not a limit that ended the run: the first dump crashed the process.

The crash inside the fault handler was not traced further into the interpreter (Python 3.12.13). What is shown is
that it happened only with the periodic dump (2 of 2 runs) and not without it (1 of 1 run), at the same place.

## Fix

- `expcost/sessions.py`: `_use_patterns(name)` builds the two patterns of one file name once and keeps them
  (`functools.lru_cache`); `_uses` returns at once when the command does not hold the name. The patterns and the
  results are the same as before.
- `expcost/realcheck.py`: `--limit-seconds` (default 1800, 0 switches it off). At the limit the check prints one line
  that names the limit and its value and ends with exit code 3 (`LIMIT_EXIT`), so no outer wrapper is needed to end
  a run that takes too long.
- Tests written first: `tests/test_totals_calls.py`
  (`test_the_patterns_of_a_written_file_are_built_once_and_only_when_a_command_names_it`) and
  `tests/test_realcheck.py` (`test_the_check_stops_at_its_own_limit_with_one_line_and_its_own_exit_code`,
  `test_a_check_that_ends_in_time_leaves_no_timer_running`). Their failing run is in `t2-fails-first.md`
  (3 failed). After that run one expected count in the first test was corrected from 2 to 1: with the early return
  only the one name that a command holds gets patterns.

Whether the fixed check ends on the real files within its limit is measured in Task 3, not here.
