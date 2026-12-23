model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path none verified
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC1 | The last review marked this met (/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/retries/T7/review-2.md:5). The attempt was blocked by a false sentence in the same note (same file, line 8). The note said a guard that is slower on every run is still caught. The test takes only the slowest timed run and compares it with 3.5 s (/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py:1309 and :1321), so a guard that is slower on every run but stays under 3.5 s passes. | Keep `LARGE_RUNS = 10`. Write the risk line from the test's own pass condition (step 6). Produce every figure and recorded command again from this attempt's own runs. |
| T7.AC2 | Not missed: the last review marked it met (/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/retries/T7/review-2.md:6). It has to be written again only because the finding on line 8 of that file failed the attempt. | Give the approval its own line: "This reduces a test and needs the owner's yes before it can ever land." |

differs-by: Every sentence about what the test catches, in the note and in the patch comment, is written from the test's actual checks, with no general reassurance. The earlier approach kept its first draft and corrected only the sentences a reviewer flagged.

steps:
1. Work from the checkout root. Confirm that `git status --short -- tests/hooks/test_launch_level_guard.py` prints nothing.
2. Before any edit, run this exact command and save its duration lines and summary line to `S-03-before.txt`.
   `uv run pytest tests/hooks/test_launch_level_guard.py -k "test_speed_large_commands or test_speed_large_limit_catches" -q --durations=0 -p no:cacheprovider`
3. In the test file, change only `LARGE_RUNS` (line 1032) and the two comment lines above it. Use this comment:
   ```
   # 10 timed runs per case (issue 1420). The time limit below is checked on the
   # slowest of them; the 1MB-big case also checks the exit code.
   LARGE_RUNS = 10
   ```
   Do not repeat "0.5 to 0.9 s" from the old comment.
4. Run the same command again and save its output to `S-03-after.txt`. It must show 8 passed.
5. Save the patch with `git diff`, remove the change with `git apply -R`, run `git apply --check --verbose` from the checkout root with the full path, then `git status --short`. Record them in `S-03-check.txt` with the exact pytest command and both summary lines.
6. Write `S-03.md`: change (100 to 10 timed runs per case after one warm-up); what is still checked (slowest timed run under 3.5 s, 1MB-big exit code 2 on every timed run; the four control cases time a deliberately slow wrapper and do not run the timing loop of the four cases); a before and after table from the new files; expected saving (each case goes from 101 runs to 11, about 89% of its time; hosted 45, 44 and 32 s, the fourth not recorded and taken as at most 32 s, about 108 to 136 worker-seconds; does not shorten the longest shard alone); risk (10 samples, a rare slowdown is more likely missed; a slower guard under 3.5 s in all 10 runs passes, as it did with 100 runs); owner approval.
7. Write `S-01-check.txt` again from real runs.
8. Compare every number with the new saved files and every sentence about pass or fail with lines 1299 to 1360 of the test file.
