26a986cf0b3f9005d7d4e1fc1ed946a399e4d4f9
family attribution: a statement in the cost artifact that puts a count change on the host or on a reclassification that the report JSONs do not show.
command: grep -nE -e "one session fewer" -e "now classified" -e "only change is" -e "from the host" -- .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md
coupled sites: sections 2, 3, 5 and 7 of the same file (rows with totals, the host and window attribution, the decision).
before-output:
44:## 5. Which differences come from the host and which from the window
46:- From the window: `unknown_rows` 73 or 74 to 2; `could not determine` 674 to 673 (one row now classified from a complete tail).
47:- From the host: total rows 676 to 675 (one session fewer), the elapsed time (52 to 89 s with an unchanged window), the 73 against 74 unknown rows of the two old-window runs.
49:- Classification: the waiting and finished counts are the same (1 and 1) in all runs; the only change is the one row above.

family budget-measure: a statement that a run or the final run was under 90 s, resting on a timer other than the named command's.
command: grep -nE -e "final run" -e "under 90" -e "save about 1 s" -e "88 s" -- .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md
coupled sites: the section 2 time row, the section 3 closing line, the section 7 decision.
before-output:
21:| Wall time | `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps 18:21:20Z and 18:22:50Z give 90 s at one-second resolution and include the `uv run` start-up (an exact `time` was not taken: `bc` is not installed) |
48:- Not claimed: that the window changes the total time of a sweep by more than the measured second; the three new-window runs (88 s, 77.1 s and 88.7 s) stay under 90 s, but the margin to the budget is thin on both windows and is set by host load.
57:The run did not reach 90 s by the sweep's own clock (88 s), and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep stays inside its time budget) is met on these runs, with the thin margin stated in section 5. Lowering to 2 MiB would save about 1 s here and would leave the 2 to 4 MiB sessions cut, so it is not done. If a later run reaches 90 s, the plan's ladder applies: 2 MiB is the lowest value, and below 2 MiB the paid transcripts (up to 1.44 MB) would be cut again.
after-output:
attribution:
49:## 5. Which differences come from the host and which from the window
budget-measure:
18:| Item | First run (`.dev/sweeps/probe-1142-c1c3-after`) | Re-timed run, the final run (`.dev/sweeps/probe-1142-c1c3-retime`) |
21:| Wall time | not timed exactly: `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps (one-second resolution, include the `uv run` start-up) give
27:The first run was close to 90 s and its exact wall time is not known, so the command was timed again exactly. The final run is the 75.96 s one, under the 90 
62:The final run took 75.96 s, under 90 s, and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. Th
