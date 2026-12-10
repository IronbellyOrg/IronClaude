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
Diff against the start snapshot: (git diff of tracked files against the start snapshot is empty: Task 3 changed no tracked file; its output is the new file below)

New file .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md (full contents):
+++ b/.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/t3-sweep-cost.md
@@ -0,0 +1,57 @@
+# Task 3: sweep cost with the 4 MiB transcript window (issue 1142)
+
+Host: this Coder workspace, load average 10 to 14 during all runs (other sessions are busy). Command of every run: `superclaude sweep run --output <this checkout>/.dev/sweeps/<folder>` (read-only; the folders are ignored by git). All values come from the report JSON of that run.
+
+## 1. Before the change (quoted in the source, and the probe kept on disk)
+
+| Item | Value |
+|---|---|
+| Command, time | `superclaude sweep run --output .dev/sweeps/probe-1142-c1c3`, started 2026-12-08T17:41:24Z |
+| Wall time | 86 s (source); the report's own `collected` window is 17:41:24Z to 17:42:48Z = 84 s |
+| `ask_coverage.complete` | false |
+| `unknown_rows` | 73 (of 151 transcript rows, source) |
+| `unscanned_sources` | 0 |
+| `summary.counts` | waiting on a person 1, finished 1, could not determine 674, total 676 |
+
+## 2. After the change (TRANSCRIPT_TAIL = 4 MiB): the run the plan names
+
+| Item | Value |
+|---|---|
+| Command, time | `superclaude sweep run --output .dev/sweeps/probe-1142-c1c3-after`, started 2026-12-08T18:21:20Z, ended 18:22:50Z |
+| Wall time | `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps 18:21:20Z and 18:22:50Z give 90 s at one-second resolution and include the `uv run` start-up (an exact `time` was not taken: `bc` is not installed) |
+| `ask_coverage.complete` | false |
+| `unknown_rows` | 2 |
+| `unscanned_sources` | 0; no source has an unscanned reason that names a budget or time |
+| `summary.counts` | waiting on a person 1, finished 1, could not determine 673, total 675 |
+
+## 3. Back-to-back runs on the same host, old window against new (in-process timer, order old, new, new, old)
+
+Run in one process each with `probes.TRANSCRIPT_TAIL` set to the value, output folders `.dev/sweeps/probe-1142-c1c3-ab-<label>`.
+
+| Run | Window | Elapsed | `complete` | `unknown_rows` | `unscanned_sources` | counts (waiting / finished / could not determine) |
+|---|---|---|---|---|---|---|
+| old1 | 256 KiB | 77.4 s | false | 74 | 0 | 1 / 1 / 674 |
+| new1 | 4 MiB | 77.1 s | false | 2 | 0 | 1 / 1 / 673 |
+| new2 | 4 MiB | 88.7 s | false | 2 | 0 | 1 / 1 / 673 |
+| old2 | 256 KiB | 52.5 s | false | 74 | 0 | 1 / 1 / 674 |
+
+Final run with the final window value (4 MiB, the last new-window run): new2, 88.7 s, under the 90 s budget of `probes.Budget`, no time-budget unscanned row.
+
+## 4. What the window alone costs (read and parse of the transcripts, no Orca calls)
+
+31 transcripts of the project modified in the last 6 hours (719 MB in total): the old window reads 8.1 MB and takes 0.08 s; the 4 MiB window reads 101.6 MB and takes 1.15 to 1.30 s (three rounds each). So the window adds about 1 s on that set. The sweep reads every `*.jsonl` of each scoped project folder, so the real set is larger, but the whole-sweep time moves between 52 s and 89 s with host load alone (the same old window took 77.4 s and 52.5 s).
+
+## 5. Which differences come from the host and which from the window
+
+- From the window: `unknown_rows` 73 or 74 to 2; `could not determine` 674 to 673 (one row now classified from a complete tail).
+- From the host: total rows 676 to 675 (one session fewer), the elapsed time (52 to 89 s with an unchanged window), the 73 against 74 unknown rows of the two old-window runs.
+- Not claimed: that the window changes the total time of a sweep by more than the measured second; the three new-window runs (88 s, 77.1 s and 88.7 s) stay under 90 s, but the margin to the budget is thin on both windows and is set by host load.
+- Classification: the waiting and finished counts are the same (1 and 1) in all runs; the only change is the one row above.
+
+## 6. The two rows that stay unknown with 4 MiB
+
+`transcript:13857fc3-5361-469e-ac84-7b1752b69f87` (37,572,452 bytes) and `transcript:300123bf-3b92-4dd3-b2db-83e7eb103c73` (4,659,528 bytes): long-lived Coordinator sessions larger than the window with no person's reply in their last 4 MiB. So `complete` is still false on this host; it is not the paid environment, whose transcripts are 1.28 to 1.44 MB (source section 1) and fit under the window.
+
+## 7. Decision under the Task 3 rule
+
+The run did not reach 90 s by the sweep's own clock (88 s), and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep stays inside its time budget) is met on these runs, with the thin margin stated in section 5. Lowering to 2 MiB would save about 1 s here and would leave the 2 to 4 MiB sessions cut, so it is not done. If a later run reaches 90 s, the plan's ladder applies: 2 MiB is the lowest value, and below 2 MiB the paid transcripts (up to 1.44 MB) would be cut again.

Codegraph context
index_state: fresh
checked_at: 2026-12-08T18:14:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no symbol changed in this task. The final window value is unchanged from Task 1: src/superclaude/cli/sweep/probes.py:116, tests/sweep/test_probes_allowlist.py:1983 and docs/user-guide/commands.md:634 (4 MiB). The report JSON files of the runs are under .dev/sweeps/probe-1142-c1c3*/ (ignored by git).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
