26a986cf0b3f9005d7d4e1fc1ed946a399e4d4f9
Review one task for spec compliance.

Task brief: (task id T3; AC ids T3.AC1.. in the order of the Acceptance criteria bullets)
## Task 3: Measure the sweep with the new window and keep it inside its budget

Depends on: Task 1

Source requirement R3. Run one read-only `superclaude sweep run --output <this checkout>/.dev/sweeps/probe-1142-c1c3-after` (it writes only that folder, which git ignores) and save the facts to `./artifacts/t3-sweep-cost.md`: the wall time, `ask_coverage.complete`, the number of `unknown_rows`, the `summary.counts` of the report and the unscanned rows whose reason is the time budget. Put them next to the values measured before the change and quoted in the source (wall time 86 s, `complete` false, 73 unknown rows of 151 transcript rows, counts 1 waiting on a person, 1 finished, 674 could not determine, total 676). The host changes between runs, so say which differences come from the host (a different number of sessions) and which from the window; do not claim more than the two runs show. Describe any change in the classification counts, without hiding it (the join of `_join_path_b` in `src/superclaude/cli/sweep/classify.py` now sees the first record time of transcripts between 256 KiB and the window).

If the run takes 90 s or more, or shows an unscanned row with the time-budget reason that the "before" run did not have, lower `TRANSCRIPT_TAIL` in `src/superclaude/cli/sweep/probes.py` to 2 MiB, then to 1 MiB if needed, update `test_byte_limits_are_pinned` and the user-guide bullet of Task 2 to the final value, re-run the sweep, and record the final value and its run in the same file.

Acceptance criteria:
- `./artifacts/t3-sweep-cost.md` holds the before and after values listed above, with the command and the time of each run.
- The recorded final run took under 90 s and shows no new time-budget unscanned row; the final window value in `probes.py`, `test_byte_limits_are_pinned` and `docs/user-guide/commands.md` agree.
- If the window was lowered, `uv run pytest tests/sweep -q` passes again with the lowered value.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/models.py` (a comment), `src/superclaude/cli/asks/relay.py` (one additive summary key), `tests/sweep/`, `tests/asks/`, `tests/paid/`, `docs/user-guide/commands.md` and this package. `src/superclaude/core/WORKER-CONTRACT.md` stays as it is (its S14 rule, "a cut tail is known only when a person's reply is in it", is unchanged). No `.claude/` path is edited or staged; the one permitted `.claude/` write is `make sync-dev`, which rewrites only gitignored `.claude/` copies and stages nothing, and only when `make test` fails on the stale-copy check (Task 5).
- Tasks 1 to 5 are free: no model call, no spend. Task 6 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the repo default caps of `tests/paid/budget.py` apply (25 USD, 22 USD admission, 600 calls, 540 admission, at most 2 failed cases) and no `IRONCLAUDE_PAID_*` cap variable is set.
- Task 6 runs C0 to C6 once and is never repeated: no second run to chase a green result, and a failed case is a finding.
- The work goes on branch `ironbelly/issue-1142-c1c3` (from `origin/integration`). The executor commits nothing and opens no pull request. After Task 6, outside the executor, the pull request is opened with `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude; its commit also holds the untracked evidence folders `.dev/issues/1142/` and `.dev/reflect/pre-briefFixSource-20261208152948/` and this plan's own review output; `.dev/tasks` is staged; no merge, no issue close, no tag.
- This changes a documented product limit (the 256 KiB window is a value "proposed (DESIGN 17 open item 19)"), so the owner may prefer another design; the plan is implemented only on the coordinator's go.
- UNVERIFIED until settled: that a 4 MiB window keeps one sweep inside its 90 s budget (Task 3); that C1's own relay pass was `coverage-unknown` for the same reason (its summary was never saved; Task 5 saves it); that with a complete scan C1 reaches `reply_observed` and C3 passes (Task 6); and whether the wider-than-asks coverage scope, recorded in the source and not fixed here, hits a real coordinator.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 26a986cf0b3f9005d7d4e1fc1ed946a399e4d4f9
Diff against the start snapshot: (git diff of tracked files against the start snapshot is empty: Task 3 changed no tracked file; its outputs are the new files below)

New file .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md (full contents, after the fix pass):
+++ b/.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md
@@ -0,0 +1,62 @@
+# Task 3: sweep cost with the 4 MiB transcript window (issue 1142)
+
+Host: this Coder workspace, load average 8 to 14 during all runs (other sessions are busy). Command of every run: `superclaude sweep run --output <this checkout>/.dev/sweeps/<folder>` (read-only; the folders are ignored by git). All values come from the report JSON of that run unless a line says otherwise.
+
+## 1. Before the change (quoted in the source, and the probe kept on disk)
+
+| Item | Value |
+|---|---|
+| Command, time | `superclaude sweep run --output .dev/sweeps/probe-1142-c1c3`, started 2026-12-08T17:41:24Z |
+| Wall time | 86 s (source); the report's own `collected` window is 17:41:24Z to 17:42:48Z = 84 s |
+| `ask_coverage.complete` | false |
+| `unknown_rows` | 73 (of 151 transcript rows) |
+| `unscanned_sources` | 0 |
+| `summary.counts` | waiting on a person 1, finished 1, could not determine 674, total 676 |
+
+## 2. After the change (TRANSCRIPT_TAIL = 4 MiB): the command the plan names, two runs
+
+| Item | First run (`.dev/sweeps/probe-1142-c1c3-after`) | Re-timed run, the final run (`.dev/sweeps/probe-1142-c1c3-retime`) |
+|---|---|---|
+| Started, ended | 2026-12-08T18:21:20Z, 18:22:50Z | 2026-12-08T18:33:59Z, 18:35:15Z |
+| Wall time | not timed exactly: `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps (one-second resolution, include the `uv run` start-up) give about 90 s | 75.96 s, timed with `date +%s%N` around the whole command |
+| `ask_coverage.complete` | false | false |
+| `unknown_rows` | 2 | 2 |
+| `unscanned_sources` | 0; no source has an unscanned reason that names a budget or time | 0; none names a budget or time |
+| `summary.counts` | waiting on a person 1, finished 1, could not determine 673, total 675 | waiting on a person 1, finished 1, could not determine 673, total 675 |
+
+The first run was close to 90 s and its exact wall time is not known, so the command was timed again exactly. The final run is the 75.96 s one, under the 90 s budget of `probes.Budget`, with no time-budget unscanned row. Both are reported; neither is dropped.
+
+## 3. Back-to-back runs on the same host, old window against new (in-process timer, order old, new, new, old)
+
+Run in one process each with `probes.TRANSCRIPT_TAIL` set to the value, output folders `.dev/sweeps/probe-1142-c1c3-ab-<label>`; the run lines are kept in `/tmp/ironclaude-t16-a2/ab.out`.
+
+| Run | Window | Elapsed | `complete` | `unknown_rows` | `unscanned_sources` | total rows | counts (waiting / finished / could not determine) |
+|---|---|---|---|---|---|---|---|
+| old1 | 256 KiB | 77.4 s | false | 74 | 0 | 676 | 1 / 1 / 674 |
+| new1 | 4 MiB | 77.1 s | false | 2 | 0 | 675 | 1 / 1 / 673 |
+| new2 | 4 MiB | 88.7 s | false | 2 | 0 | 675 | 1 / 1 / 673 |
+| old2 | 256 KiB | 52.5 s | false | 74 | 0 | 676 | 1 / 1 / 674 |
+
+## 4. What the window costs to read and parse (no Orca calls)
+
+Measured in `./artifacts/t3-window-read-bench.log`, with the loop `read_transcript_tail` over files, three rounds each.
+
+- 31 transcripts modified in the last 6 hours: the old window reads 8.1 MB in 0.08 s; the 4 MiB window reads 101.6 MB in 1.15 to 1.30 s.
+- All 1,578 transcripts of the project folders with IronClaude in the name (8.0 GB): the old window reads 411 MB in about 3.1 to 3.5 s; the 4 MiB window reads 3.44 GB in 35 to 39 s. The sweep does not read all of them.
+- The 150 transcript rows of the re-timed sweep (found by their ids): 38.1 MB read with the old window, 357.6 MB with 4 MiB (44 files over 4 MiB), 249.0 MB with 2 MiB. At the rate of the second measurement (about 93 MB per second) that is about 0.4 s, 3.8 s and 2.7 s: the 4 MiB window adds about 3.4 s to this sweep, and 2 MiB would save about 1.2 s of that.
+- The transcript loop in `_read_transcripts` has no time check, so a project folder with many large transcripts can spend much more than this (all 1,578 files: about 32 to 36 s more than the old window). This sweep is not that case; it is the reason the plan measures instead of assuming.
+
+## 5. Which differences come from the host and which from the window
+
+- From the window (the report JSONs show it in every new-window run and in no old-window run): `unknown_rows` 73 or 74 to 2. One transcript row, `transcript:8d2262e1-19ff-43f9-ac0d-0baec318d6d7` (2,323,644 bytes, last written Nov 9, outside the 6 h window), is in the old-window reports and absent from the new-window ones. With the whole file read, `_join_path_b` (`src/superclaude/cli/sweep/classify.py`) sees its first record time and joins it by pane to the Orca row `orca:ctx_c550255a3f0f` (its note "joined by pane" appears once after the change and never before; rows noted "transcript tail only" or "not observable" go from 8 to 6). That merge takes the total from 676 to 675 and the transcript rows from 151 to 150, and `could not determine` from 674 to 673.
+- No row changed class from the join: waiting on a person 1 and finished 1 in all runs, and the Orca row stays `could not determine`.
+- From the host: the elapsed time (52 to 89 s with the same window), and which sessions exist at the moment of the run. The total went 676, 675, 675, 676 in the order old, new, new, old, so it follows the window, not the clock.
+- Not claimed: that the window changes the total time of a sweep by more than the 3 to 4 s of section 4 (an estimate from byte counts and a measured read rate, not a timed sweep).
+
+## 6. The two rows that stay unknown with 4 MiB
+
+`transcript:13857fc3-5361-469e-ac84-7b1752b69f87` (37,572,452 bytes) and `transcript:300123bf-3b92-4dd3-b2db-83e7eb103c73` (4,659,528 bytes): long-lived Coordinator sessions larger than the window with no person's reply in their last 4 MiB. So `complete` is still false on this host; it is not the paid environment, whose transcripts are 1.28 to 1.44 MB (source section 1) and fit under the window.
+
+## 7. Decision under the Task 3 rule
+
+The final run took 75.96 s, under 90 s, and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep stays inside its time budget) is met on these runs: 88 s (collected), 75.96 s, 77.1 s and 88.7 s, with a thin margin on both windows that host load sets (the old window took 52.5 to 77.4 s). Lowering to 2 MiB would save about 1.2 s by section 4 and would leave the 2 to 4 MiB sessions cut, so it is not done. If a later run reaches 90 s, the plan's ladder applies: 2 MiB is the lowest value, and below 2 MiB the paid transcripts (up to 1.44 MB) would be cut again.

New file .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-window-read-bench.log (full contents):
+++ b/.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-window-read-bench.log
@@ -0,0 +1,19 @@
+# t3 read cost of the transcript window (not product code; scripts /tmp/ironclaude-t16-a2/bench_tail.py and bench_all.py)
+
+## A. transcripts modified in the last 6 h, project folders of worktrees/ (run 2026-12-08 18:23Z)
+transcripts modified in the last 6h: 31; total bytes 719082024
+window 262144: files over it 31, bytes read 8126464
+window 4194304: files over it 15, bytes read 101603208
+round 0 new: 1.30 s / old: 0.09 s; round 1 new: 1.20 s / old: 0.08 s; round 2 new: 1.15 s / old: 0.08 s
+
+## B. every transcript of the project folders with IronClaude in the name (all ages), same loop (run 2026-12-08T18:35:27Z)
+transcripts modified in the last 6h: 1578; total bytes 8032857766
+window 262144: files over it 1568, bytes read 411272433
+window 4194304: files over it 331, bytes read 3443666737
+round 0 new: 38.55 s, ask_coverage_unknown rows 23
+round 0 old: 3.33 s, ask_coverage_unknown rows 943
+round 1 new: 35.45 s, ask_coverage_unknown rows 23
+round 1 old: 3.52 s, ask_coverage_unknown rows 943
+round 2 new: 39.15 s, ask_coverage_unknown rows 23
+round 2 old: 3.09 s, ask_coverage_unknown rows 943
+{"new": {"min": 35.450582268997096, "max": 39.15040430199588}, "old": {"min": 3.091704241989646, "max": 3.5222442550002597}}

Codegraph context
index_state: fresh
checked_at: 2026-12-08T18:14:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no symbol changed in this task. The window value is unchanged from Task 1: src/superclaude/cli/sweep/probes.py:116, tests/sweep/test_probes_allowlist.py:1983 and docs/user-guide/commands.md:634 (4 MiB). The report JSON files of the runs are under .dev/sweeps/probe-1142-c1c3*/ (ignored by git); the run lines of the in-process runs are in /tmp/ironclaude-t16-a2/ab.out; the re-timed command run is /tmp/ironclaude-t16-a2/sweep-after/retime.txt.

Delta diff from the previous reviewed tree (empty on the first review): @@ -1,6 +1,6 @@
 # Task 3: sweep cost with the 4 MiB transcript window (issue 1142)
 
-Host: this Coder workspace, load average 10 to 14 during all runs (other sessions are busy). Command of every run: `superclaude sweep run --output <this checkout>/.dev/sweeps/<folder>` (read-only; the folders are ignored by git). All values come from the report JSON of that run.
+Host: this Coder workspace, load average 8 to 14 during all runs (other sessions are busy). Command of every run: `superclaude sweep run --output <this checkout>/.dev/sweeps/<folder>` (read-only; the folders are ignored by git). All values come from the report JSON of that run unless a line says otherwise.
 
 ## 1. Before the change (quoted in the source, and the probe kept on disk)
 
@@ -9,44 +9,49 @@
 | Command, time | `superclaude sweep run --output .dev/sweeps/probe-1142-c1c3`, started 2026-12-08T17:41:24Z |
 | Wall time | 86 s (source); the report's own `collected` window is 17:41:24Z to 17:42:48Z = 84 s |
 | `ask_coverage.complete` | false |
-| `unknown_rows` | 73 (of 151 transcript rows, source) |
+| `unknown_rows` | 73 (of 151 transcript rows) |
 | `unscanned_sources` | 0 |
 | `summary.counts` | waiting on a person 1, finished 1, could not determine 674, total 676 |
 
-## 2. After the change (TRANSCRIPT_TAIL = 4 MiB): the run the plan names
+## 2. After the change (TRANSCRIPT_TAIL = 4 MiB): the command the plan names, two runs
 
-| Item | Value |
-|---|---|
-| Command, time | `superclaude sweep run --output .dev/sweeps/probe-1142-c1c3-after`, started 2026-12-08T18:21:20Z, ended 18:22:50Z |
-| Wall time | `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps 18:21:20Z and 18:22:50Z give 90 s at one-second resolution and include the `uv run` start-up (an exact `time` was not taken: `bc` is not installed) |
-| `ask_coverage.complete` | false |
-| `unknown_rows` | 2 |
-| `unscanned_sources` | 0; no source has an unscanned reason that names a budget or time |
-| `summary.counts` | waiting on a person 1, finished 1, could not determine 673, total 675 |
+| Item | First run (`.dev/sweeps/probe-1142-c1c3-after`) | Re-timed run, the final run (`.dev/sweeps/probe-1142-c1c3-retime`) |
+|---|---|---|
+| Started, ended | 2026-12-08T18:21:20Z, 18:22:50Z | 2026-12-08T18:33:59Z, 18:35:15Z |
+| Wall time | not timed exactly: `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps (one-second resolution, include the `uv run` start-up) give about 90 s | 75.96 s, timed with `date +%s%N` around the whole command |
+| `ask_coverage.complete` | false | false |
+| `unknown_rows` | 2 | 2 |
+| `unscanned_sources` | 0; no source has an unscanned reason that names a budget or time | 0; none names a budget or time |
+| `summary.counts` | waiting on a person 1, finished 1, could not determine 673, total 675 | waiting on a person 1, finished 1, could not determine 673, total 675 |
 
-## 3. Back-to-back runs on the same host, old window against new (in-process timer, order old, new, new, old)
+The first run was close to 90 s and its exact wall time is not known, so the command was timed again exactly. The final run is the 75.96 s one, under the 90 s budget of `probes.Budget`, with no time-budget unscanned row. Both are reported; neither is dropped.
 
-Run in one process each with `probes.TRANSCRIPT_TAIL` set to the value, output folders `.dev/sweeps/probe-1142-c1c3-ab-<label>`.
-
-| Run | Window | Elapsed | `complete` | `unknown_rows` | `unscanned_sources` | counts (waiting / finished / could not determine) |
-|---|---|---|---|---|---|---|
-| old1 | 256 KiB | 77.4 s | false | 74 | 0 | 1 / 1 / 674 |
-| new1 | 4 MiB | 77.1 s | false | 2 | 0 | 1 / 1 / 673 |
-| new2 | 4 MiB | 88.7 s | false | 2 | 0 | 1 / 1 / 673 |
-| old2 | 256 KiB | 52.5 s | false | 74 | 0 | 1 / 1 / 674 |
-
-Final run with the final window value (4 MiB, the last new-window run): new2, 88.7 s, under the 90 s budget of `probes.Budget`, no time-budget unscanned row.
+## 3. Back-to-back runs on the same host, old window against new (in-process timer, order old, new, new, old)
 
-## 4. What the window alone costs (read and parse of the transcripts, no Orca calls)
+Run in one process each with `probes.TRANSCRIPT_TAIL` set to the value, output folders `.dev/sweeps/probe-1142-c1c3-ab-<label>`; the run lines are kept in `/tmp/ironclaude-t16-a2/ab.out`.
 
-31 transcripts of the project modified in the last 6 hours (719 MB in total): the old window reads 8.1 MB and takes 0.08 s; the 4 MiB window reads 101.6 MB and takes 1.15 to 1.30 s (three rounds each). So the window adds about 1 s on that set. The sweep reads every `*.jsonl` of each scoped project folder, so the real set is larger, but the whole-sweep time moves between 52 s and 89 s with host load alone (the same old window took 77.4 s and 52.5 s).
+| Run | Window | Elapsed | `complete` | `unknown_rows` | `unscanned_sources` | total rows | counts (waiting / finished / could not determine) |
+|---|---|---|---|---|---|---|---|
+| old1 | 256 KiB | 77.4 s | false | 74 | 0 | 676 | 1 / 1 / 674 |
+| new1 | 4 MiB | 77.1 s | false | 2 | 0 | 675 | 1 / 1 / 673 |
+| new2 | 4 MiB | 88.7 s | false | 2 | 0 | 675 | 1 / 1 / 673 |
+| old2 | 256 KiB | 52.5 s | false | 74 | 0 | 676 | 1 / 1 / 674 |
+
+## 4. What the window costs to read and parse (no Orca calls)
+
+Measured in `./artifacts/t3-window-read-bench.log`, with the loop `read_transcript_tail` over files, three rounds each.
+
+- 31 transcripts modified in the last 6 hours: the old window reads 8.1 MB in 0.08 s; the 4 MiB window reads 101.6 MB in 1.15 to 1.30 s.
+- All 1,578 transcripts of the project folders with IronClaude in the name (8.0 GB): the old window reads 411 MB in about 3.1 to 3.5 s; the 4 MiB window reads 3.44 GB in 35 to 39 s. The sweep does not read all of them.
+- The 150 transcript rows of the re-timed sweep (found by their ids): 38.1 MB read with the old window, 357.6 MB with 4 MiB (44 files over 4 MiB), 249.0 MB with 2 MiB. At the rate of the second measurement (about 93 MB per second) that is about 0.4 s, 3.8 s and 2.7 s: the 4 MiB window adds about 3.4 s to this sweep, and 2 MiB would save about 1.2 s of that.
+- The transcript loop in `_read_transcripts` has no time check, so a project folder with many large transcripts can spend much more than this (all 1,578 files: about 32 to 36 s more than the old window). This sweep is not that case; it is the reason the plan measures instead of assuming.
 
 ## 5. Which differences come from the host and which from the window
 
-- From the window: `unknown_rows` 73 or 74 to 2; `could not determine` 674 to 673 (one row now classified from a complete tail).
-- From the host: total rows 676 to 675 (one session fewer), the elapsed time (52 to 89 s with an unchanged window), the 73 against 74 unknown rows of the two old-window runs.
-- Not claimed: that the window changes the total time of a sweep by more than the measured second; the three new-window runs (88 s, 77.1 s and 88.7 s) stay under 90 s, but the margin to the budget is thin on both windows and is set by host load.
-- Classification: the waiting and finished counts are the same (1 and 1) in all runs; the only change is the one row above.
+- From the window (the report JSONs show it in every new-window run and in no old-window run): `unknown_rows` 73 or 74 to 2. One transcript row, `transcript:8d2262e1-19ff-43f9-ac0d-0baec318d6d7` (2,323,644 bytes, last written Nov 9, outside the 6 h window), is in the old-window reports and absent from the new-window ones. With the whole file read, `_join_path_b` (`src/superclaude/cli/sweep/classify.py`) sees its first record time and joins it by pane to the Orca row `orca:ctx_c550255a3f0f` (its note "joined by pane" appears once after the change and never before; rows noted "transcript tail only" or "not observable" go from 8 to 6). That merge takes the total from 676 to 675 and the transcript rows from 151 to 150, and `could not determine` from 674 to 673.
+- No row changed class from the join: waiting on a person 1 and finished 1 in all runs, and the Orca row stays `could not determine`.
+- From the host: the elapsed time (52 to 89 s with the same window), and which sessions exist at the moment of the run. The total went 676, 675, 675, 676 in the order old, new, new, old, so it follows the window, not the clock.
+- Not claimed: that the window changes the total time of a sweep by more than the 3 to 4 s of section 4 (an estimate from byte counts and a measured read rate, not a timed sweep).
 
 ## 6. The two rows that stay unknown with 4 MiB
 
@@ -54,4 +59,4 @@
 
 ## 7. Decision under the Task 3 rule
 
-The run did not reach 90 s by the sweep's own clock (88 s), and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep stays inside its time budget) is met on these runs, with the thin margin stated in section 5. Lowering to 2 MiB would save about 1 s here and would leave the 2 to 4 MiB sessions cut, so it is not done. If a later run reaches 90 s, the plan's ladder applies: 2 MiB is the lowest value, and below 2 MiB the paid transcripts (up to 1.44 MB) would be cut again.
+The final run took 75.96 s, under 90 s, and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep stays inside its time budget) is met on these runs: 88 s (collected), 75.96 s, 77.1 s and 88.7 s, with a thin margin on both windows that host load sets (the old window took 52.5 to 77.4 s). Lowering to 2 MiB would save about 1.2 s by section 4 and would leave the 2 to 4 MiB sessions cut, so it is not done. If a later run reaches 90 s, the plan's ladder applies: 2 MiB is the lowest value, and below 2 MiB the paid transcripts (up to 1.44 MB) would be cut again.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md:46-49 anchor=/tmp/ironclaude-t16-a2/ab.out:3 chk=n,y,n,n family=attribution fix=Rewrite sections 2, 3 and 5 from the report JSONs: row transcript:8d2262e1-19ff-43f9-ac0d-0baec318d6d7 (2,323,644 bytes) is in the before, old1 and old2 reports and absent from after, new1 and new2; it explains total 676 to 675 and could-not-determine 674 to 673; no row changed class. Remove "one session fewer" as a host cause and "one row now classified from a complete tail". first=A1 origin=new: section 5 puts the total drop on the host and the could-not-determine drop on a reclassification; the order old,new,new,old gives totals 676,675,675,676, so it tracks the window.
F1.2 sev=blocking trigger=B1 ac=T3.AC2 at=.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md:20-21,57 anchor="The recorded final run took under 90 s" chk=y,n,n,n family=budget-measure fix=Re-time the command the plan names with an exact wall clock; if 90 s or more apply the ladder (lower TRANSCRIPT_TAIL to 2 MiB, update the pinned test and the user guide, re-run, record), else record that timed CLI run as the final run. first=A1 origin=new: the named run's own stamps give 90 s and the recorded final run was an in-process run.

Saved-probe re-check hit locations (may be empty): attribution probe:
49:## 5. Which differences come from the host and which from the window
budget-measure probe:
18:| Item | First run (`.dev/sweeps/probe-1142-c1c3-after`) | Re-timed run, the final run (`.dev/sweeps/probe-1142-c1c3-retime`) |
21:| Wall time | not timed exactly: `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps (one-second resolution, include the `uv run` start-up) give about 90 s | 75.96 s, timed with `date 
27:The first run was close to 90 s and its exact wall time is not known, so the command was timed again exactly. The final run is the 75.96 s one, under the 90 s budget of `probes.Budget`, with no tim
62:The final run took 75.96 s, under 90 s, and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep 


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
