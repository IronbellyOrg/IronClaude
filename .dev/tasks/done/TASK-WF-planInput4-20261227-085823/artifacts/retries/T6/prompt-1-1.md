77705666419e1102add3303e992ffb3e4824208f
Review one task for spec compliance.

Task brief: ## Task 6: Register the sender as an engine job that fits the tick, runs in one checkout and is off by default

Covers: REQ-1264002, REQ-1264006

Depends on: Task 5

First, before the job is added to `MODULES` (F2; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", B1 and B5, and "Revision 2: the budget is 300 seconds", which replaces the numbers, F3): set `TICK_BUDGET_S` (`src/superclaude/cli/engine/registry.py` line 19) and `TERM_AFTER_S` (`src/superclaude/cli/engine/worker.py` line 55, the value that kills) to 300.0; `TICK_OVERHEAD_S` stays 30. Update every test, code comment, docstring and document that states the 240 s tick budget or the 210 s usable time: `tests/engine/test_worker.py` line 177; `tests/engine/test_registry.py` lines 27 to 33 and 84 to 91; `tests/engine/test_workspace.py` lines 218 to 231 and 272 to 279; `src/superclaude/cli/engine/registry.py` line 38; the comments at `src/superclaude/cli/asks/module.py` line 441 and `src/superclaude/cli/coord_watch/module.py` line 150; `docs/developer-guide/sweep-engine.md` line 56; `docs/developer-guide/sweep-engine-runbook.md` line 109; `docs/user-guide/cli-groups.md` line 187; `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md` lines 217 and 237. Search for `240` and `210` to find any other; a 240 that is not the tick's (the issue watcher's cycle deadline, the change watcher's 240 s between two sightings) stays.

Add `src/superclaude/cli/unstick/module.py` with a module object and a `SPEC` in the shape of the watcher's (`src/superclaude/cli/coord_watch/module.py` line 146): `name="unstick"`, `trigger="engine-tick"`, `needs=("sweep",)`, an `Allowlist` built from the Task 1 policy only. Add it to `MODULES` in `src/superclaude/cli/engine/registry.py` after the watcher. Per tick the job does, in this order: close unfinished incidents (below); then, only if the time left covers `UNSTICK_STEP_BUDGET_S`, act on at most one candidate, the first in Task 4's order; then, with the time left, send the messages of Task 7 that are still owed, so that message work can never stop the sending (M-05). A message there is no time for is sent on a later tick; it is not part of the keyed sequence.

Seconds. The keyed sequence of Task 5 has at most 10 terminal calls: one screen read at check A, Escape, read, second Escape, read, clearing, read, and the line (one call, or three if Task 2 fixed text and Enter apart: the text, the screen read before Enter, Enter, F2); plus 4 settle waits of 2 s, 5 when text and Enter are apart. At 4 s per call that is 10 x 4 + 10 = 50 s of calls and waits at most (M-12, M-14). Write the exact count for the sequence Task 2 fixed into `./artifacts/t6-seconds.md`. `UNSTICK_STEP_BUDGET_S` is that count plus a stated time for the log reads and helper listings of the sequence: their number times the time one read of a 32 MiB log takes on this machine, measured and recorded there, rounded up. The job's `timeout_s` is that value plus a margin of 6 s for what runs before the sequence (M-14). The job's `timeout_s` is at most 65 s (F4): the tick has 300 s, of which 30 are overhead, 100 the sweep, 45 the asks job (`src/superclaude/cli/asks/module.py` line 441) and 60 the watcher (`src/superclaude/cli/coord_watch/module.py` line 150), checked by `validate` in `src/superclaude/cli/engine/registry.py`. No job limit is lowered and the limit per call stays 4 s. A counted `timeout_s` above 65 s ends the task blocked with the numbers; neither the budget nor another limit is changed further. `./artifacts/t6-seconds.md` also counts the message work: the lookup's read of the repository name, each page of the Run list and the send (M-05).

No continuation. The first Escape is sent only when the time left covers `UNSTICK_STEP_BUDGET_S` (Task 5's budget check). On each tick, before anything else, every incident in the state that has a recorded step and no final outcome is closed as `interrupted_not_resumed` when its first step is `escape-1` or later, and reported by Task 7; nothing is sent for it.

One sender per project. The engine state is kept per checkout (`root_key`, `src/superclaude/cli/engine/state.py` lines 127 to 129), while a sweep covers the main checkout and its worktrees (`src/superclaude/cli/sweep/scope.py` lines 34 to 43). The job sends only when the checkout it runs for is the project's main checkout (`ProjectScope.main` equals the root); in any other checkout, and when the scope is unknown, it runs with sending off.

Switch. The job sends only when the environment variable `SUPERCLAUDE_UNSTICK_SEND` in the engine's process holds the absolute path of this project's main checkout; in every other case sending is off. One value therefore switches on one project, also when one engine start serves every project of a workspace with one environment (M-15).

Sweep output. Only a missing or unusable sweep output gives no candidate. A degraded output (`src/superclaude/cli/sweep/module.py` lines 356 to 362) is used row by row: P3's `log_complete` decides for each row. A tick with no candidate writes no output line and no attempt record; it does store the marks of this scan. The job's output payload names the outcome of the tick and never holds log or screen text.

Update `tests/engine/test_registry_modules.py` (the 235 s assertion), and extend `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_import_boundaries.py`, `tests/engine/test_callsite_inventory.py` and `tests/engine/test_callsite_static.py` as each requires for a new job. Add `tests/unstick/test_module.py`.

Acceptance criteria:
- `tests/engine/` passes; the registry test states the new sum, at most 300, with the job's `timeout_s` at most 65 and the sweep, asks and watcher limits unchanged; `./artifacts/t6-seconds.md` gives the call count of the fixed sequence, the measured read time (M-14) and the resulting `timeout_s`; or it gives the numbers above 65 s and says the task ended blocked (F4).
- `tests/unstick/test_module.py` passes and shows: with the variable unset, empty, `1`, a relative path or another project's main checkout nothing is sent; with this main checkout's absolute path one candidate is acted on per tick, and of two projects of one workspace only the named one sends; with that path in a worktree checkout and with an unknown scope nothing is sent (M-15).
- A test starts the job with its real `timeout_s`, spends the margin before the sequence and reaches the first Escape (M-14).
- It shows: a missing or unusable sweep output yields no candidate; a degraded output with one row whose `log_complete` is true on two scans yields that row as a candidate, and a row whose own log was not read is not one.
- It shows over two ticks: the first tick with a newly marked session writes no output line and no attempt record and stores the mark; the second makes it a candidate; an unchanged incident with a final outcome causes no output on later ticks.
- It shows: an incident left with `escape-1` and no outcome by a simulated crash is closed as `interrupted_not_resumed` and reported on the next tick, with no key sent; an incident whose time left was too short has no recorded step and is a candidate again.
- The import boundary test shows `src/superclaude/cli/sweep/` and `src/superclaude/cli/coord_watch/` do not import `src/superclaude/cli/unstick/`, and the allowlist isolation test shows the sender's forms are in no other job's list.
- Start state: engine tick started by cron, fresh process, no Run bound, `SUPERCLAUDE_UNSTICK_SEND` unset; id: session id and terminal handle from the object `detail.request_loop` in the sweep job's output of the same tick; lookups: 0; expected: the job ends with sending off, starts no send command and records at most `would_act` or the failed clause, with no message (M-19); evidence: ./artifacts/t6-start.md


AC ids, in order of the bullets: T6.AC1, T6.AC2, T6.AC3, T6.AC4, T6.AC5, T6.AC6, T6.AC7, T6.AC8
Global constraints: ## Constraints

- Proof rule. A session is proven hung only when every clause holds. A clause that is false, unknown, unreadable or missing means the session is not touched and nothing is typed.
- (P1) Mark. The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
- (P2) Age. The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
- (P3) Confirmed. The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans. "Read completely" means: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request.
- (P4) Fresh log. Read again immediately before every key, the session log holds no `assistant` or `user` record after the run's first request, and the run is still the current one. A message still queued (a `queue-operation` record `enqueue` that no later `dequeue` or `remove` record answers, one for one) means not proven (M-07). After the sender's own Escape one record is excepted: the client's interrupt notice as Task 2 recorded it, written after that Escape; the run is then not asked to be current (M-08).
- (P5) Fresh screen and same conversation. Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw; no other session log in the same log folder was written after the run's first request (stricter than the check `session_moved` of `src/superclaude/cli/asks/decide_worker.py` line 191, which only asks whether another log is the newest); the screen positively shows the client's busy status line; and the terminal read reports no unsent text in the input box.
- (P6) Protected states. The row does not wait on a person or a permission prompt, has no open ask, is not a settled or replaced attempt, and has no declared wait or sleep. Task 3 names the source of each state for each kind of row; a state without a source for a kind of row makes rows of that kind report-only.
- (P7) Helpers. No helper log of the session was written after the run's first request. At check A the helper logs are listed again, and no helper log last written less than `HELPER_OPEN_CALL_MAX_AGE_S` = 7200 s before the check may end in a tool call without a result, because a helper running one long command writes nothing; an older one does not block (F5 of coord-review2); a failed listing or an unreadable log means not proven (M-13).
- (P8) Limits. No step is recorded for this incident, and no attempt is recorded for this session that is not followed in its log by a real reply: an `assistant` record whose model is not `<synthetic>` (M-03).
- (P9) Uncertain delivery or evidence never counts as proof.
- Only a session with exactly one recorded terminal can be acted on. The sweep calls a session "started by a person" only when it finds no terminal record (`src/superclaude/cli/sweep/classify.py` lines 1140 to 1145), so such a session is reported and never typed into. This is the widest reading of the owner's "For all sessions" (owner, in chat, 2026-12-26 22:03 UTC, as relayed by the coordinator) that the terminal records allow.
- The job sends only from the project's main checkout and only with its switch on. The sender is off by default; this plan never switches it on and makes no supervised live run. Both need the owner's go in chat.
- No key is sent to any real session while this plan is executed. The only session that receives keys is the throwaway session the hang test program (`tests/skills/api_retry_hang_harness.py`) starts itself against its scripted stand-in gateway.
- The resume line is fixed text that starts with `[coordinator`. No text read from a log or a screen is ever typed, and the line is typed only into an input box shown to be empty.
- The sweep (`src/superclaude/cli/sweep/`) and the change watcher (`src/superclaude/cli/coord_watch/`) gain no send or key command. The mark thresholds in `src/superclaude/cli/sweep/models.py`, `retry_of` and the watcher's wake rule do not change. The tick budget (`TICK_BUDGET_S`) and the kill time (`TERM_AFTER_S`) go from 240 s to 300 s in Task 6; no job limit changes (F1; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", which supersedes fact 4 and correction 8 of `./source.md` on 240 s, and "Revision 2: the budget is 300 seconds", which replaces its numbers, F3).
- The S12 rule of `src/superclaude/core/WORKER-CONTRACT.md` for a session idle at a prompt after an API error keeps its wording and its cap.
- Edit rules and skills under `src/superclaude/`, then run `make sync-dev`; nothing under `.claude/` is staged. `.dev/tasks/` is staged.
- No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit. Never merge, never force push, never rebase.
- The work branch must contain origin/integration before Task 1 starts (the checkout was 230 commits behind on 2026-12-26). The worker asks the coordinator to bring it up to date and does not rebase. Line numbers in this plan are those of commit 1724d02ba; after the update each task finds its place by the quoted name, not by the number.
- The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias (owner, 2026-12-26, verbatim: "A6 -recomment sonnet"); line 1 of each advice file records the model.
- The launch guard of a worker session refuses commands that name the Orca program (the program that runs the terminals) outside its mail commands, and commands that start Claude Code. Where a task needs such a command's output, the worker asks the coordinator to run it and records who ran it; it never works around the guard.
- A task that ends blocked writes its artifact, reports blocked to the coordinator and builds nothing further. Blocked is a valid end of this plan.


Start sha: 77705666419e1102add3303e992ffb3e4824208f
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-seconds.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-seconds.md
new file mode 100644
index 0000000000..752492e9de
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-seconds.md
@@ -0,0 +1,40 @@
+# Task 6: the seconds of one sender step
+
+## Terminal calls of the fixed sequence
+
+| # | Call |
+|---|---|
+| 1 | terminal show (check A, observation O9) |
+| 2 | display read (check A) |
+| 3 | Escape |
+| 4 | display read |
+| 5 | second Escape |
+| 6 | display read |
+| 7 | clearing |
+| 8 | display read |
+| 9 | the line, without Enter |
+| 10 | display read before Enter |
+| 11 | Enter |
+
+11 calls at 4 s are 44 s. 5 settle waits of 2 s are 10 s. Calls and waits: 54 s at most. The plan's "at most 10 calls" did not count the `terminal show` call that observation O9 added.
+
+## Log reads
+
+Session log reads in the sequence: 6 (check A, after each Escape, after clearing, after the line, after Enter), plus one helper listing with the reads of recent helper logs, counted as a seventh.
+
+Measured on 2026-12-27T10:01:30Z, load average about 21, on the five largest session logs of this machine (226 to 573 MiB, of which the last 32 MiB are read): one read and check took 0.50 to 0.61 s; a built 32.0 MiB log took median 0.499 s, longest 0.542 s over 5 runs. 7 x 0.61 s = 4.3 s, rounded up to 5 s.
+
+## Result
+
+- `UNSTICK_STEP_BUDGET_S` = 54 + 5 = 59
+- margin before the sequence = 6
+- `timeout_s` = 65, at the limit of 65 s
+- tick: 100 (sweep) + 45 (asks) + 65 (unstick) + 60 (watcher) + 30 overhead = 300 s of 300 s. No job limit was lowered.
+
+## Message work (Task 7)
+
+Not part of the keyed sequence. Per message: one read of the repository name (up to 10 s), each page of the Run list (up to 20 pages, one call of at most 4 s each) and one send (4 s). A message there is no time for stays owed and goes on a later tick.
+
+## Limits
+
+The log read was not measured at the higher loads seen that morning (up to 87). A session with many large helper logs written in the last 2 hours costs more than the one read counted here. Either case can only make a call late: the first key is not sent unless 59 s are left, and a step the job's deadline cuts is closed as `interrupted_not_resumed` on the next tick.
diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-start.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-start.md
new file mode 100644
index 0000000000..7b5ecd060e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-start.md
@@ -0,0 +1,8 @@
+# Task 6: the start state of the job
+
+Start: an engine tick from cron, a fresh process, no Run bound, `SUPERCLAUDE_UNSTICK_SEND` unset.
+
+- Ids: the session id and terminal handle come from the object `detail.request_loop` of the sweep output of the same tick (`src/superclaude/cli/unstick/module.py`, `_target`).
+- Lookups for those ids: 0.
+- With the switch unset the job starts no send command: `tests/unstick/test_module.py`, `test_without_this_checkouts_path_nothing_is_sent`. With a candidate it runs check A, which reads (terminal show, one display read, the log), records `would_act` or the failed clause, and sends no key and no message.
+- No tick was started on this machine by this task: nothing was installed and the cron line was not read or changed.
diff --git a/docs/developer-guide/sweep-engine-runbook.md b/docs/developer-guide/sweep-engine-runbook.md
index 019eae2c78..aaf1ca2ec6 100644
--- a/docs/developer-guide/sweep-engine-runbook.md
+++ b/docs/developer-guide/sweep-engine-runbook.md
@@ -106,7 +106,7 @@ Stage two starts only when X-006 is met (results table), the check above shows e
 
 ## Workspace cron line
 
-Issue 1561. The cron line above scans one folder, `--root`. The Coder template points it at `${HOME}/.aidev/engine-root`, an empty folder that is not a git checkout, so the sweep sees no project at all while it reports `success`. `engine tick --workspace <folder>` fixes that: one tick scans every ready checkout directly under the folder, one after the other, the least recently scanned first, each with its own state folder, tick lock and `.dev/sweeps` reports. A checkout is ready when its `.git` is a real folder and its `HEAD` resolves, so a clone that is still being written waits for the next tick. A folder that holds no ready checkout prints `no_project` and starts nothing; a folder that has never held one also leaves no file behind. A tick has 210 seconds to use (the 240-second tick minus 30 seconds of overhead). Each project gets at most the summed timeouts of the modules the tick may run (100 seconds with `--module sweep`, 145 with `--module asks`, which runs the sweep first, 205 without a module), and never more than what is left of the 210 seconds less 35 seconds for its own overhead and kill grace; a project that would get under 20 seconds of work time (fewer than 55 seconds left) is `deferred` to the next tick, together with every later one. When every project is deferred, nothing ran and the overall `status` is `deferred`, not `ran`. The tick also reads the repositories Orca lists (`orca repo list --json`) when Orca answers, and it works without Orca. That call is made as the worker's own children are: in the worker's folder with the worker's filtered environment, so an Orca executable that sits in the folder the tick was started from, or in the workspace, is never run. Every project's worker gets that same filtered environment: no `PATH`, `ORCA_CLI_COMMAND`, loader or `PYTHONPATH` entry under the workspace or under the repository the tick was started in (the topmost folder with a `.git` at or above the start folder; a start folder that is no checkout, such as a cron job's home folder, keeps its own installations), and no `ORCA_AGENT_SESSION_ID` or `ORCA_TERMINAL_HANDLE`, so the sweep of one project never binds to the Run of the terminal that started the tick.
+Issue 1561. The cron line above scans one folder, `--root`. The Coder template points it at `${HOME}/.aidev/engine-root`, an empty folder that is not a git checkout, so the sweep sees no project at all while it reports `success`. `engine tick --workspace <folder>` fixes that: one tick scans every ready checkout directly under the folder, one after the other, the least recently scanned first, each with its own state folder, tick lock and `.dev/sweeps` reports. A checkout is ready when its `.git` is a real folder and its `HEAD` resolves, so a clone that is still being written waits for the next tick. A folder that holds no ready checkout prints `no_project` and starts nothing; a folder that has never held one also leaves no file behind. A tick has 270 seconds to use (the 300-second tick minus 30 seconds of overhead). Each project gets at most the summed timeouts of the modules the tick may run (100 seconds with `--module sweep`, 145 with `--module asks`, which runs the sweep first, 270 without a module), and never more than what is left of the 270 seconds less 35 seconds for its own overhead and kill grace; a project that would get under 20 seconds of work time (fewer than 55 seconds left) is `deferred` to the next tick, together with every later one. When every project is deferred, nothing ran and the overall `status` is `deferred`, not `ran`. The tick also reads the repositories Orca lists (`orca repo list --json`) when Orca answers, and it works without Orca. That call is made as the worker's own children are: in the worker's folder with the worker's filtered environment, so an Orca executable that sits in the folder the tick was started from, or in the workspace, is never run. Every project's worker gets that same filtered environment: no `PATH`, `ORCA_CLI_COMMAND`, loader or `PYTHONPATH` entry under the workspace or under the repository the tick was started in (the topmost folder with a `.git` at or above the start folder; a start folder that is no checkout, such as a cron job's home folder, keeps its own installations), and no `ORCA_AGENT_SESSION_ID` or `ORCA_TERMINAL_HANDLE`, so the sweep of one project never binds to the Run of the terminal that started the tick.
 
 **Workspace line.** It has the shape of the stage-one line, with `--workspace` in place of `--root`, and the block below keeps its `--module sweep` limit: issue 1561 added `--workspace` and did not lift the limit. The stage-two form of the workspace line is the same line without `--module`, as for `--root`, so the `asks` module keeps running; lifting the limit is the owner's `go wake`. `--module coord_watch` is not that form: it would run the watcher and the sweep it needs and stop the `asks` module, the live ask safety net.
 
diff --git a/docs/developer-guide/sweep-engine.md b/docs/developer-guide/sweep-engine.md
index 2df562183d..8b4191a6d7 100644
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -52,8 +52,9 @@ Stage 3 (issue 1399) moves the ask relay onto the tick as the `asks` module: it
 | `sweep` | `engine-tick` | 300 | 100 |
 | `asks` | `engine-tick`, `needs` `sweep` | 300 (not used: it is due in each tick where the sweep ran) | 45 |
 | `coord_watch` | `engine-tick`, `needs` `sweep` | 300 (not used: it is due in each tick where the sweep ran) | 60 |
+| `unstick` (issue 1264) | `engine-tick`, `needs` `sweep` | 300 (not used: it is due in each tick where the sweep ran) | 65 |
 
-`engine/registry.py` `validate` rejects a set of tick modules unless each has `timeout_s < cadence_s` and the timeouts plus 30 s fit in 240 s (Stage 1: 100 + 30 = 130; with `coord_watch`: 100 + 60 + 30 = 190; with `asks` too: 100 + 45 + 60 + 30 = 235, which is `TICK_OVERHEAD_S` plus the three `timeout_s` values). It also rejects a `needs` entry that names the module itself, an unknown module, a module that is not `engine-tick`, or one that comes later in `MODULES`.
+`engine/registry.py` `validate` rejects a set of tick modules unless each has `timeout_s < cadence_s` and the timeouts plus 30 s fit in 300 s (Stage 1: 100 + 30 = 130; with `coord_watch`: 100 + 60 + 30 = 190; with `asks` too: 100 + 45 + 60 + 30 = 235; with `unstick` too: 100 + 45 + 60 + 65 + 30 = 300, which is `TICK_OVERHEAD_S` plus the four `timeout_s` values). It also rejects a `needs` entry that names the module itself, an unknown module, a module that is not `engine-tick`, or one that comes later in `MODULES`.
 
 **The hand-off (issue 1347).** A module with `needs` is due exactly in a tick where every need was due, and `--module NAME` also runs the modules `NAME` needs. The worker keeps each module's `ModuleOutput` in memory for the rest of the tick and gives it to the dependent as `ctx.upstream`; a dependent whose need did not end `success` or `degraded` is skipped and its record stays as it was. The sweep module puts its parsed scan in `payload["sweep"]`; `coord_watch` reads that and writes nothing under the checkout. The watcher's own data is `watch.json` in its state folder. Its reason tokens, shown by `superclaude engine status`, are `state_invalid`, `send_refused`, `send_uncertain`, `not_seeded` (a first scan that was read but is not complete, so no `watch.json` exists yet), `run_mismatch`, `input_unusable`, `watch_degraded` and `stuck_partial` (a row left unread for 6 scans in a row, so the watcher's coverage has stalled). `run_mismatch` means the coordinator Run named `COORD-<RepoName>` was not found, was ambiguous (two or more), could not be read, or there was no time to look for it (under 30 s of the module's time left), so nothing is sent and no state changes; the payload `detail` says which. The watcher finds that Run itself, with every page of `orchestration run-list --json --limit 100 [--cursor <c>]` (`read_run_list` in `engine/orca.py`: at most 20 pages; a page that cannot be read, or a later page that would start with under 30 s of the module's time left, makes the lookup unreadable, never "not found") and `git -C <root> remote get-url origin` (`target.py`, once per tick that has a usable scan), so the number of Runs in the scan no longer matters (the sweep's inbox source, `sweep/inbox_source.py`, runs the same lookup inside the sweep Budget: the git read takes up to 10 s and each Orca page up to 30 s, and the peek after it keeps `per_call_s`, so the Budget must hold 30 s plus `per_call_s` when the lookup starts, and a Budget that does not is reported as unscanned with the Budget reason); the lookup also finds a coordinator Run that has been idle for more than 7 days, which the sweep's own ledger fallback would leave out. An unusable scan still ends `input_unusable` before any lookup, and a pending wake is resent to the Run it was first addressed to. A damaged `watch.json` (an unreadable file, an unknown version, or an entry the detector could not read) is left untouched and ends as `state_invalid` until the owner runs the recovery entry of the runbook; a `watch.json.invalid-*` file is renamed to `watch.json.recovered-*` by the first tick that finds a valid state with no recovery bootstrap waiting, so a run that died after the bootstrap was accepted does not leave it behind.
 
diff --git a/docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md b/docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md
index bd60f06280..cd56075667 100644
--- a/docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md
+++ b/docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md
@@ -214,7 +214,7 @@ flock -n "$T/home/.local/state/superclaude/engine/$K/tick.lock" -c "env -i HOME=
 ec status --root "$T/root" --json | jq -r '.modules[] | "\(.name) \(.trigger) \(.cadence_s)"'
 ```
 
-**Expected result:** `sweep engine-tick 300.0`, `asks orca-automation 300.0`, `coord_watch engine-tick 300.0` (real run; the cadence is a float in the JSON). The module limits are not printed by any command; they come from the source (`SPEC` blocks), read by the tester if wanted: `sweep` timeout 100 s (`sweep/module.py:382-389`); `asks` timeout 120 s, not run by `tick` (`asks/module.py:95-110`); `coord_watch` timeout 60 s, `needs=("sweep",)`, and its own cadence is unused (it is due in the ticks where the sweep ran, `coord_watch/module.py:145-158`). The whole tick budget is 240 s (`registry.py:19-20`): `100 + 60 s` plus 30 s overhead is 190 s.
+**Expected result:** `sweep engine-tick 300.0`, `asks orca-automation 300.0`, `coord_watch engine-tick 300.0` (real run; the cadence is a float in the JSON). The module limits are not printed by any command; they come from the source (`SPEC` blocks), read by the tester if wanted: `sweep` timeout 100 s (`sweep/module.py:382-389`); `asks` timeout 120 s, not run by `tick` (`asks/module.py:95-110`); `coord_watch` timeout 60 s, `needs=("sweep",)`, and its own cadence is unused (it is due in the ticks where the sweep ran, `coord_watch/module.py:145-158`). The whole tick budget is 300 s (`registry.py:19-20`; 240 s at the tag, raised by issue 1264): `100 + 60 s` plus 30 s overhead is 190 s.
 
 **Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`
 
@@ -234,7 +234,7 @@ env -i HOME="$T/home" PATH="$T/bin" "$SC" asks relay --help | sed -n 1,12p
 
 **Do:** on a host where Orca runs, with a checkout of the repository whose `origin` is a GitHub URL: `superclaude engine tick --root <checkout>`, then `superclaude engine status --root <checkout>`.
 
-**Expected result:** UNVERIFIED (not run: needs a running Orca; the writer was told never to run `tick` against a real Orca). Per code: one JSON line with `schema_version` 1, `status` `ran`, `root`, and one row per due module; `exit=0` even when a module's own attempt failed (`cli.py:46-69`). Afterwards `status` shows `status=<s> reason_code=<c>` on each tick-module line, and `healthy` while the last complete scan is at most 600 s old (`cli.py:125-137`). A sweep that completes writes `last_success_at` and `last_complete_scan_at` (`state.py:250-267`). A tick takes at most 240 s: at that age the controller ends the worker's process group, waits 5 s, kills what is left, and a record left at `running` becomes `interrupted` at the next tick (`worker.py:54-59,260-282`; `state.py:281-295`).
+**Expected result:** UNVERIFIED (not run: needs a running Orca; the writer was told never to run `tick` against a real Orca). Per code: one JSON line with `schema_version` 1, `status` `ran`, `root`, and one row per due module; `exit=0` even when a module's own attempt failed (`cli.py:46-69`). Afterwards `status` shows `status=<s> reason_code=<c>` on each tick-module line, and `healthy` while the last complete scan is at most 600 s old (`cli.py:125-137`). A sweep that completes writes `last_success_at` and `last_complete_scan_at` (`state.py:250-267`). A tick takes at most 300 s (240 s at the tag, raised by issue 1264): at that age the controller ends the worker's process group, waits 5 s, kills what is left, and a record left at `running` becomes `interrupted` at the next tick (`worker.py:54-59,260-282`; `state.py:281-295`).
 
 **Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`
 
diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index 4dfc5b3d7e..c1a7fbabda 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -184,7 +184,7 @@ New since 6.1.0. Operator only. It runs the periodic modules of the sweep engine
 **`engine tick`.**
 
 - It takes a non-waiting lock. A tick that finds the lock held prints `status` `skipped_overlap` and exits `0`; a tick with nothing due prints `nothing_due` and starts no worker; otherwise it starts one worker, in its own process group, runs the due modules in it and prints `ran`.
-- The object holds `schema_version`, `status`, `root` and `modules`: for each module that ran, its `name`, `status`, `reason_code` and `duration_s`. A tick is stopped at 240 seconds.
+- The object holds `schema_version`, `status`, `root` and `modules`: for each module that ran, its `name`, `status`, `reason_code` and `duration_s`. A tick is stopped at 300 seconds.
 - `--module NAME` runs that module and the modules it needs, so `--module coord_watch` also runs `sweep`, and `--module sweep` runs `sweep` alone. A name that is not a registered engine-tick module, such as `asks`, is a usage error (exit `2`).
 - Exit codes: `0` also when a module's own attempt failed (so cron does not mail on every failed attempt); `2` for a usage error; `1` only when the controller itself fails, with the exception class on standard error.
 
diff --git a/src/superclaude/cli/asks/module.py b/src/superclaude/cli/asks/module.py
index 90b5a3cf23..14279e87a5 100644
--- a/src/superclaude/cli/asks/module.py
+++ b/src/superclaude/cli/asks/module.py
@@ -438,7 +438,7 @@ SPEC = ModuleSpec(
     module="superclaude.cli.asks.module:MODULE",
     trigger="engine-tick",
     cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran (every 5 minutes)
-    timeout_s=45.0,  # 100 (sweep) + 45 + 60 (coord_watch) + 30 overhead = 235 s of the 240 s tick
+    timeout_s=45.0,  # 100 (sweep) + 45 + 60 (coord_watch) + 65 (unstick) + 30 = 300 s of the 300 s tick
     allowlist=Allowlist(
         orca=ASK_ORCA.templates,
         git=ASK_GIT.templates,
diff --git a/src/superclaude/cli/coord_watch/module.py b/src/superclaude/cli/coord_watch/module.py
index b84d845db1..1bc10daa62 100644
--- a/src/superclaude/cli/coord_watch/module.py
+++ b/src/superclaude/cli/coord_watch/module.py
@@ -147,7 +147,7 @@ SPEC = ModuleSpec(
     module="superclaude.cli.coord_watch.module:MODULE",
     trigger="engine-tick",
     cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
-    timeout_s=60.0,  # 100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick
+    timeout_s=60.0,  # 100 (sweep) + 60 + 30 overhead = 190 s of the 300 s tick
     allowlist=Allowlist(
         orca=WATCH_ORCA.templates,
         git=WATCH_READ_GIT.templates,
diff --git a/src/superclaude/cli/engine/registry.py b/src/superclaude/cli/engine/registry.py
index 81c4d88abe..23c5749cc8 100644
--- a/src/superclaude/cli/engine/registry.py
+++ b/src/superclaude/cli/engine/registry.py
@@ -14,9 +14,10 @@ MODULES = (
     "superclaude.cli.sweep.module:SPEC",
     "superclaude.cli.asks.module:SPEC",
     "superclaude.cli.coord_watch.module:SPEC",
+    "superclaude.cli.unstick.module:SPEC",
 )
 
-TICK_BUDGET_S = 240.0  # the controller kills the worker group at this age
+TICK_BUDGET_S = 300.0  # the controller kills the worker group at this age
 TICK_OVERHEAD_S = 30.0  # time for state writes and the controller itself
 
 
@@ -35,7 +36,7 @@ def validate(specs: Iterable[ModuleSpec]) -> None:
     """Raise ``ValueError`` unless the set fits one tick.
 
     Every tick module needs ``timeout_s < cadence_s``, and the ``timeout_s`` of the
-    ``engine-tick`` modules (a module with ``needs`` included) plus 30 s must be at most 240 s.
+    ``engine-tick`` modules (a module with ``needs`` included) plus 30 s must be at most 300 s.
     A ``needs`` entry must name another ``engine-tick`` module that comes earlier in the list.
     """
     specs = tuple(specs)
diff --git a/src/superclaude/cli/engine/worker.py b/src/superclaude/cli/engine/worker.py
index 228d7b00fa..6879d65577 100644
--- a/src/superclaude/cli/engine/worker.py
+++ b/src/superclaude/cli/engine/worker.py
@@ -52,7 +52,7 @@ from .state import (
 )
 
 TERM_AFTER_S = (
-    240.0  # the controller terminates the group at this age (tests shorten it)
+    300.0  # the controller terminates the group at this age (tests shorten it)
 )
 KILL_GRACE_S = (
     5.0  # then waits this long before it kills what is left (tests shorten it)
diff --git a/src/superclaude/cli/unstick/module.py b/src/superclaude/cli/unstick/module.py
new file mode 100644
index 0000000000..8fe7edb140
--- /dev/null
+++ b/src/superclaude/cli/unstick/module.py
@@ -0,0 +1,147 @@
+"""The sender as an engine job (issue 1264): at most one proven session per tick, off by default.
+
+Per tick: close the incidents a crash left unfinished (nothing is sent for them), then run the proof
+over the sweep's output of this tick and act on the first candidate, if the time left covers the
+whole sequence. It sends only from the project's main checkout, and only when the environment
+variable ``SUPERCLAUDE_UNSTICK_SEND`` holds that checkout's absolute path. Without that it runs the
+first check, records what it would do and sends nothing.
+
+The payload names the outcome of the tick and never holds log or screen text.
+"""
+
+from __future__ import annotations
+
+import functools
+import os
+import time
+from collections.abc import Mapping
+from datetime import datetime, timezone
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.engine.allowlist import check
+from superclaude.cli.engine.contract import (
+    Allowlist,
+    ModuleContext,
+    ModuleOutput,
+    ModuleSpec,
+    remaining_s,
+)
+from superclaude.cli.sweep import probes
+from superclaude.cli.sweep.scope import project_scope
+
+from . import proof
+from .act import INTERRUPTED, Deps, Target, act
+from .policy import UNSTICK_ORCA
+from .state import SenderState
+
+SWITCH = "SUPERCLAUDE_UNSTICK_SEND"
+
+# The whole sequence: 11 terminal calls of at most 4 s, 5 waits of 2 s and 7 reads of a full log.
+UNSTICK_STEP_BUDGET_S = 59.0
+# what runs before the sequence: closing, the proof and the state writes
+UNSTICK_MARGIN_S = 6.0
+
+
+def may_send(root: Path) -> bool:
+    """Only the main checkout of the project the switch names (M-15)."""
+    scope = project_scope(root)
+    value = os.environ.get(SWITCH, "")
+    if scope.main is None or scope.main != scope.root or not os.path.isabs(value):
+        return False
+    return Path(value) == scope.main
+
+
+def _terminals(session_id: str) -> list[str] | None:
+    """Every terminal record that names the session; None when they cannot all be read."""
+    state = Path(os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state"))
+    entries, problem = probes._tab_map(state)
+    if problem:
+        return None
+    return sorted({e.terminal_handle for e in entries if e.session_id == session_id})
+
+
+def _target(output: Mapping, verdict: proof.Verdict) -> Target:
+    """The candidate's log and terminal; the proof has checked the fields' types."""
+    row = next(r for r in output["rows"] if r.get("row_id") == verdict.row_id)
+    loop = row["detail"]["request_loop"]
+    return Target(
+        key=verdict.key,
+        session_id=verdict.session_id,
+        first_request_at=datetime.fromisoformat(verdict.first_request_at),
+        log_path=Path(loop["log_path"]),
+        terminal=loop["terminals"][0],
+    )
+
+
+class UnstickModule:
+    """``unstick`` behind the four-stage contract."""
+
+    now = staticmethod(lambda: datetime.now(timezone.utc))
+    sleep = staticmethod(time.sleep)
+
+    def gather(self, ctx: ModuleContext) -> Any:
+        upstream = ctx.upstream.get("sweep")
+        payload = upstream.payload if upstream is not None else None
+        return payload.get("sweep") if isinstance(payload, dict) else None
+
+    def ingest(self, raw: Any, ctx: ModuleContext) -> Mapping | None:
+        """The sweep's output when it has rows, else None: no candidate."""
+        usable = isinstance(raw, Mapping) and isinstance(raw.get("rows"), list)
+        return raw if usable else None
+
+    def process(self, rows: Mapping | None, ctx: ModuleContext) -> Mapping | None:
+        return rows
+
+    def output(self, result: Mapping | None, ctx: ModuleContext) -> ModuleOutput:
+        state = SenderState.load(ctx.state_dir)
+        if state.damaged:  # never overwritten, and nothing is sent while it is there
+            return _done("state_damaged", "state_damaged", file=str(state.path))
+        for key in state.unfinished():  # no continuation: report it, send nothing
+            state.close(key, INTERRUPTED)
+        if result is None:
+            return _done("no_sweep")
+        verdicts = proof.decide(result, state.record(), ctx.now)
+        state.store_scan(verdicts)
+        first = next((v for v in verdicts if v.verdict == proof.CANDIDATE), None)
+        if first is None:
+            return _done("no_candidate")
+        deps = Deps(
+            now=self.now,
+            sleep=self.sleep,
+            remaining_s=lambda: remaining_s(ctx),
+            terminals=_terminals,
+        )
+        acted = act(
+            _target(result, first),
+            state,
+            deps,
+            send_enabled=may_send(ctx.root),
+            step_budget_s=UNSTICK_STEP_BUDGET_S,
+        )
+        if acted is None:
+            return _done("no_time", row_id=first.row_id)
+        return _done(acted.outcome, row_id=first.row_id, clause=acted.clause)
+
+
+def _done(outcome: str, reason: str | None = None, **facts: object) -> ModuleOutput:
+    return ModuleOutput(
+        ok=True, payload={"outcome": outcome, **facts}, reason=reason, exit_code=0
+    )
+
+
+MODULE = UnstickModule()  # what the tick worker loads through ``SPEC.module``
+
+SPEC = ModuleSpec(
+    name="unstick",
+    module="superclaude.cli.unstick.module:MODULE",
+    trigger="engine-tick",
+    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
+    # 100 (sweep) + 45 (asks) + 60 (coord_watch) + 65 + 30 overhead = 300 s of the 300 s tick
+    timeout_s=UNSTICK_STEP_BUDGET_S + UNSTICK_MARGIN_S,
+    allowlist=Allowlist(
+        orca=UNSTICK_ORCA.templates,
+        check_orca=functools.partial(check, UNSTICK_ORCA),
+    ),
+    needs=("sweep",),
+)
diff --git a/tests/engine/test_allowlist_isolation.py b/tests/engine/test_allowlist_isolation.py
index 3c4794b8f9..83fdbfabbf 100644
--- a/tests/engine/test_allowlist_isolation.py
+++ b/tests/engine/test_allowlist_isolation.py
@@ -14,6 +14,7 @@ import subprocess
 import pytest
 
 from superclaude.cli.asks import module as ask_module
+from superclaude.cli.engine import registry
 from superclaude.cli.engine.allowlist import ArgvRejected, check
 from superclaude.cli.sweep import probes
 
@@ -160,3 +161,11 @@ def test_the_ask_policies_are_not_each_others_vectors():
             if other != own:
                 with pytest.raises(ArgvRejected):
                     check(other_policy, argv)
+
+
+def test_the_senders_terminal_forms_are_in_no_other_jobs_list():
+    specs = {spec.name: spec for spec in registry.modules()}
+    own = [t for t in specs.pop("unstick").allowlist.orca if t[0] == "terminal"]
+    assert len(own) == 6
+    for name, spec in specs.items():
+        assert not set(own) & set(spec.allowlist.orca), name
diff --git a/tests/engine/test_cli.py b/tests/engine/test_cli.py
index ac8ac48f4e..8a14c899f1 100644
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -182,8 +182,8 @@ def test_the_real_module_set_passes_validate_and_keeps_its_order():
 
     registry.validate(
         specs
-    )  # raises nothing: 100 + 45 + 60 + 30 is within the tick budget
-    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch"]
+    )  # raises nothing: 100 + 45 + 60 + 65 + 30 is within the tick budget
+    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch", "unstick"]
 
 
 def test_tick_module_asks_is_no_longer_a_usage_error_and_runs_the_sweep_it_needs(
@@ -449,10 +449,11 @@ def status_json(where):
     return json.loads(result.stdout)
 
 
-def test_status_lists_exactly_the_three_modules(where):
+def test_status_lists_exactly_the_four_modules(where):
     body = status_json(where)
 
-    sweep, asks, watch = body["modules"]
+    sweep, asks, watch, unstick = body["modules"]
+    assert unstick["name"] == "unstick"
     assert (watch["name"], watch["trigger"], watch["cadence_s"]) == (
         "coord_watch",
         "engine-tick",
@@ -471,7 +472,7 @@ def test_status_lists_exactly_the_three_modules(where):
     )
     # issue 1399: the ask relay is a tick module, so it has a state record and health like the others
     assert asks["state"] is None and asks["health"]["healthy"] is False
-    assert len(body["modules"]) == 3
+    assert len(body["modules"]) == 4
 
 
 def test_status_writes_nothing_and_takes_no_lock(where, monkeypatch):
@@ -646,13 +647,18 @@ def test_status_workspace_with_one_project_prints_one_block(where, wspace):
 
     [project] = body["projects"]
     assert project["root"] == str(a)
-    assert [m["name"] for m in project["modules"]] == ["sweep", "asks", "coord_watch"]
+    assert [m["name"] for m in project["modules"]] == [
+        "sweep",
+        "asks",
+        "coord_watch",
+        "unstick",
+    ]
     assert 90 <= project["modules"][0]["age_s"] < 150
     assert project["modules"][1]["age_s"] is None
     lines = text.splitlines()
     assert lines[0] == f"project: {a}"
     assert f"last_attempt_finished_at={finished} age=" in lines[1]
-    assert len(lines) == 4
+    assert len(lines) == 5
 
 
 def test_status_workspace_with_many_projects_prints_a_block_each(where, wspace):
@@ -759,12 +765,14 @@ def test_status_root_output_is_byte_identical_to_the_task_8_output(where, monkey
         f"reason_code=send_refused last_attempt_finished_at={done} age=30s\n"
         "asks: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)\n"
         "coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)\n"
+        "unstick: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)\n"
     )
     body = json.loads(as_json.stdout)
     assert list(body) == ["checked_at", "modules", "root", "schema_version"]
     assert (body["checked_at"], body["root"]) == (iso_utc(NOW), str(where.root))
     assert as_json.stdout.endswith("\n") and as_json.stdout.count("\n") == 1
-    sweep, asks, watch = body["modules"]
+    sweep, asks, watch, unstick = body["modules"]
+    assert unstick["name"] == "unstick"
     assert sweep == {
         "name": "sweep",
         "trigger": "engine-tick",
diff --git a/tests/engine/test_import_boundaries.py b/tests/engine/test_import_boundaries.py
index 0ec00b6e4a..a99f821e13 100644
--- a/tests/engine/test_import_boundaries.py
+++ b/tests/engine/test_import_boundaries.py
@@ -216,3 +216,14 @@ def test_the_sweep_module_takes_only_the_contract_and_policy_types_from_the_engi
         "superclaude.cli.engine.allowlist",  # Policy, for RUN_LEDGER_ORCA (Task 15)
         "superclaude.cli.engine.contract",
     ]
+
+
+@pytest.mark.parametrize("package", ["sweep", "coord_watch"])
+def test_the_sweep_and_the_watcher_never_import_the_sender(package):
+    hits = [
+        (path.name, name)
+        for path in sorted((SRC / package).glob("*.py"))
+        for name in names_in(path, top_level_only=False)
+        if name.startswith("superclaude.cli.unstick")
+    ]
+    assert hits == []
diff --git a/tests/engine/test_registry.py b/tests/engine/test_registry.py
index bd25fccd22..740f288898 100644
--- a/tests/engine/test_registry.py
+++ b/tests/engine/test_registry.py
@@ -24,13 +24,13 @@ def test_a_set_of_100_plus_30_is_accepted():
     registry.validate([spec("sweep", timeout_s=100.0)])
 
 
-def test_the_sum_of_the_tick_timeouts_plus_30_may_be_240():
-    registry.validate([spec("a", timeout_s=100.0), spec("b", timeout_s=110.0)])
+def test_the_sum_of_the_tick_timeouts_plus_30_may_be_300():
+    registry.validate([spec("a", timeout_s=100.0), spec("b", timeout_s=170.0)])
 
 
-def test_a_sum_above_210_is_rejected():
+def test_a_sum_above_270_is_rejected():
     with pytest.raises(ValueError, match="tick budget"):
-        registry.validate([spec("a", timeout_s=100.0), spec("b", timeout_s=110.5)])
+        registry.validate([spec("a", timeout_s=100.0), spec("b", timeout_s=170.5)])
 
 
 def test_a_tick_module_with_timeout_not_below_cadence_is_rejected():
@@ -83,17 +83,18 @@ def test_a_need_that_comes_later_in_the_list_is_rejected():
 
 def test_the_tick_budget_counts_the_timeout_of_a_module_with_needs():
     registry.validate(
-        [spec("a", timeout_s=100.0), spec("b", timeout_s=110.0, needs=("a",))]
+        [spec("a", timeout_s=100.0), spec("b", timeout_s=170.0, needs=("a",))]
     )
     with pytest.raises(ValueError, match="tick budget"):
         registry.validate(
-            [spec("a", timeout_s=100.0), spec("b", timeout_s=110.5, needs=("a",))]
+            [spec("a", timeout_s=100.0), spec("b", timeout_s=170.5, needs=("a",))]
         )
 
 
-def test_the_registry_lists_the_three_modules_by_name_only():
+def test_the_registry_lists_the_four_modules_by_name_only():
     assert registry.MODULES == (
         "superclaude.cli.sweep.module:SPEC",
         "superclaude.cli.asks.module:SPEC",
         "superclaude.cli.coord_watch.module:SPEC",
+        "superclaude.cli.unstick.module:SPEC",
     )
diff --git a/tests/engine/test_registry_modules.py b/tests/engine/test_registry_modules.py
index f9ed24e7c1..a7453bf461 100644
--- a/tests/engine/test_registry_modules.py
+++ b/tests/engine/test_registry_modules.py
@@ -10,19 +10,22 @@ from superclaude.cli.engine.allowlist import ORCA_INBOX_PEEK
 from superclaude.cli.engine.contract import ModuleSpec
 from superclaude.cli.sweep import module as sweep_module
 from superclaude.cli.sweep import probes
+from superclaude.cli.unstick import module as unstick_module
+from superclaude.cli.unstick.policy import UNSTICK_ORCA
 
 
-def test_modules_loads_the_three_specs_in_registry_order():
+def test_modules_loads_the_four_specs_in_registry_order():
     specs = registry.modules()
 
-    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch"]
+    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch", "unstick"]
     assert all(isinstance(s, ModuleSpec) for s in specs)
     assert specs[0] is sweep_module.SPEC
     assert specs[1] is ask_module.SPEC
     assert specs[2] is watch_module.SPEC
+    assert specs[3] is unstick_module.SPEC
 
 
-def test_validate_accepts_the_three_specs():
+def test_validate_accepts_the_four_specs():
     registry.validate(registry.modules())
 
 
@@ -65,11 +68,23 @@ def test_the_asks_spec_values():
     )
 
 
-def test_the_three_tick_modules_count_against_the_tick_budget_as_235_seconds():
+def test_the_four_tick_modules_count_against_the_tick_budget_as_300_seconds():
     tick = [s for s in registry.modules() if s.trigger == "engine-tick"]
-    assert [s.name for s in tick] == ["sweep", "asks", "coord_watch"]
+    assert [s.name for s in tick] == ["sweep", "asks", "coord_watch", "unstick"]
     total = sum(s.timeout_s for s in tick) + registry.TICK_OVERHEAD_S
-    assert total == 235.0 <= registry.TICK_BUDGET_S  # 100 + 45 + 60 + 30
+    assert total == 300.0 <= registry.TICK_BUDGET_S  # 100 + 45 + 60 + 65 + 30
+
+
+def test_the_unstick_spec_values():
+    spec = unstick_module.SPEC
+    assert (spec.trigger, spec.cadence_s, spec.needs) == (
+        "engine-tick",
+        300,
+        ("sweep",),
+    )
+    assert spec.timeout_s <= 65
+    assert spec.allowlist.orca == UNSTICK_ORCA.templates
+    assert (spec.allowlist.git, spec.allowlist.gh) == ((), ())
 
 
 def test_the_watcher_loads_its_module_object_by_the_name_of_its_spec():
diff --git a/tests/engine/test_worker.py b/tests/engine/test_worker.py
index 8ee4670239..b8d01e2270 100644
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -173,8 +173,8 @@ def test_the_worker_adds_no_click_command():
     assert "click" not in imported
 
 
-def test_the_default_constants_are_240_and_5_seconds():
-    assert (worker.TERM_AFTER_S, worker.KILL_GRACE_S) == (240.0, 5.0)
+def test_the_default_constants_are_300_and_5_seconds():
+    assert (worker.TERM_AFTER_S, worker.KILL_GRACE_S) == (300.0, 5.0)
 
 
 # --- a normal tick ----------------------------------------------------------------------------------------
diff --git a/tests/engine/test_workspace.py b/tests/engine/test_workspace.py
index 0c64277dd0..49f8383059 100644
--- a/tests/engine/test_workspace.py
+++ b/tests/engine/test_workspace.py
@@ -213,21 +213,21 @@ def test_the_budget_is_shared_and_a_project_is_not_started_with_under_20_seconds
     for n in "abc":
         make_checkout(ws, n)
     clock = Clock()
-    runner = Runner(clock, cost={"a": 100.0, "b": 75.0})
+    runner = Runner(clock, cost={"a": 100.0, "b": 135.0})
     result = run(ws, runner, clock=clock)
     usable = TICK_BUDGET_S - TICK_OVERHEAD_S
-    assert usable == 210.0
+    assert usable == 270.0
     assert runner.calls == [
         ("a", 100.0),
-        ("b", 75.0),
-    ]  # 210 - 100 - 35, then 100 s of cap
+        ("b", 100.0),
+    ]  # 270 - 100 - 35, then 100 s of cap
     assert [Path(r).name for r in result.deferred] == ["c"]
     assert [Path(p.root).name for p in result.projects] == ["a", "b"]
 
 
 @pytest.mark.parametrize(
     ("spent", "started"),
-    [(155.0, True), (155.5, False), (180.0, False)],  # 210 - spent - 35 against 20
+    [(215.0, True), (215.5, False), (240.0, False)],  # 270 - spent - 35 against 20
 )
 def test_a_slow_discovery_spends_part_of_the_budget(ws, spent, started):
     a = make_checkout(ws, "a")
@@ -273,7 +273,7 @@ def test_a_project_that_uses_most_of_the_budget_defers_every_later_one(ws):
     for n in "abc":
         make_checkout(ws, n)
     clock = Clock()
-    runner = Runner(clock, cost={"a": 180.0})
+    runner = Runner(clock, cost={"a": 240.0})
     result = run(ws, runner, clock=clock)
     assert runner.names == ["a"]
     assert [Path(r).name for r in result.deferred] == ["b", "c"]
diff --git a/tests/unstick/test_module.py b/tests/unstick/test_module.py
new file mode 100644
index 0000000000..fbf7a586e7
--- /dev/null
+++ b/tests/unstick/test_module.py
@@ -0,0 +1,193 @@
+"""The engine job: the switch, one checkout, one candidate per tick (issue 1264)."""
+
+from __future__ import annotations
+
+import time
+from dataclasses import replace
+from datetime import timedelta
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.engine import orca
+from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
+from superclaude.cli.unstick import module as unstick
+from superclaude.cli.unstick.state import FILE_NAME, SenderState
+
+from .scans import NOW, log, scan, terminals
+from .test_act import HANDLE, KEY, KEYS, SID, Terminal
+
+
+def checkout(folder: Path) -> Path:
+    (folder / ".git").mkdir(parents=True)
+    return folder.resolve()
+
+
+@pytest.fixture
+def lab(tmp_path, monkeypatch):
+    return Lab(tmp_path, monkeypatch)
+
+
+class Lab:
+    def __init__(self, tmp_path: Path, monkeypatch) -> None:
+        self.term = Terminal(tmp_path / "project")
+        monkeypatch.setattr(orca, "orca_runner", self.term)
+        xdg = tmp_path / "xdg"
+        tabs = xdg / "ccsession" / "orca-tabs"
+        tabs.mkdir(parents=True)
+        (tabs / "p0").write_text(f"{SID}\n/somewhere\n{HANDLE}\n")
+        monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
+        monkeypatch.delenv(unstick.SWITCH, raising=False)
+        self.env = monkeypatch
+        self.main = checkout(tmp_path / "ws" / "main")
+        self.state_dir = tmp_path / "engine"
+        self.output = scan(log(path=self.term.log), tab_map=terminals(HANDLE))
+        self.module = unstick.UnstickModule()
+        self.module.now = lambda: self.term.now
+
+        def sleep(seconds: float) -> None:
+            self.term.now += timedelta(seconds=seconds)
+
+        self.module.sleep = sleep
+
+    def switch(self, value: object = None) -> None:
+        self.env.setenv(unstick.SWITCH, str(self.main if value is None else value))
+
+    def tick(
+        self, output=..., *, root: Path | None = None, left: float | None = None
+    ) -> ModuleOutput:
+        output = self.output if output is ... else output
+        upstream = {}
+        if output is not None:
+            upstream["sweep"] = ModuleOutput(True, {"sweep": output}, None, 0)
+        left = unstick.SPEC.timeout_s if left is None else left
+        ctx = ModuleContext(
+            now=NOW,
+            deadline=time.monotonic() + left,
+            root=root or self.main,
+            state_dir=self.state_dir,
+            params={},
+            upstream=upstream,
+        )
+        raw = self.module.gather(ctx)
+        rows = self.module.process(self.module.ingest(raw, ctx), ctx)
+        return self.module.output(rows, ctx)
+
+    def state(self) -> SenderState:
+        return SenderState.load(self.state_dir)
+
+
+def outcome(got: ModuleOutput) -> str:
+    assert got.ok and got.exit_code == 0
+    return got.payload["outcome"]
+
+
+def test_the_first_tick_marks_and_the_second_acts_once(lab):
+    lab.switch()
+    assert outcome(lab.tick()) == "no_candidate"
+    assert (lab.term.sent, lab.state().record().stepped) == ([], frozenset())
+    assert lab.state().record().marks == {KEY: True}
+    assert outcome(lab.tick()) == "resumed"
+    assert lab.term.sent == KEYS
+    for _ in range(3):
+        assert outcome(lab.tick()) == "no_candidate"
+    assert lab.term.sent == KEYS
+
+
+@pytest.mark.parametrize("value", [None, "", "1", "ws/main", "/srv/other/main"])
+def test_without_this_checkouts_path_nothing_is_sent(lab, value):
+    if value is not None:
+        lab.switch(value)
+    lab.tick()
+    got = lab.tick()
+    assert (outcome(got), got.payload["clause"]) == ("would_act", None)
+    assert (lab.term.sent, lab.state().record().stepped) == ([], frozenset())
+
+
+def test_one_value_switches_on_one_project(lab, tmp_path):
+    other = checkout(tmp_path / "ws" / "other")
+    lab.switch()
+    assert (unstick.may_send(lab.main), unstick.may_send(other)) == (True, False)
+
+
+def test_a_worktree_checkout_and_an_unknown_project_never_send(lab, tmp_path):
+    tree = tmp_path / "ws" / "tree"
+    tree.mkdir()
+    (lab.main / ".git" / "worktrees" / "tree").mkdir(parents=True)
+    (tree / ".git").write_text(f"gitdir: {lab.main}/.git/worktrees/tree\n")
+    bare = tmp_path / "bare"
+    bare.mkdir()
+    for value in (lab.main, tree, bare):
+        lab.switch(value)
+        assert not unstick.may_send(tree)
+        assert not unstick.may_send(bare)
+
+
+def test_spending_the_margin_still_reaches_the_first_escape(lab):
+    lab.switch()
+    lab.tick()
+    left = unstick.SPEC.timeout_s - unstick.UNSTICK_MARGIN_S + 0.5
+    assert outcome(lab.tick(left=left)) == "resumed"
+
+
+def test_too_little_time_leaves_the_candidate_for_the_next_tick(lab):
+    lab.switch()
+    lab.tick()
+    short = unstick.UNSTICK_STEP_BUDGET_S - 1
+    assert outcome(lab.tick(left=short)) == "no_time"
+    assert lab.state().record().stepped == frozenset()
+    assert outcome(lab.tick()) == "resumed"
+
+
+@pytest.mark.parametrize("output", [None, {}, {"rows": "none"}])
+def test_a_missing_or_unusable_sweep_output_gives_no_candidate(lab, output):
+    lab.switch()
+    lab.tick()
+    assert outcome(lab.tick(output)) == "no_sweep"
+    assert lab.term.sent == []
+
+
+def test_a_degraded_scan_is_used_row_by_row(lab):
+    lab.switch()
+    lab.output["ask_coverage"]["complete"] = False
+    lab.tick()
+    assert outcome(lab.tick()) == "resumed"
+
+
+def test_a_row_whose_own_log_was_not_read_is_no_candidate(lab):
+    lab.switch()
+    lab.output["rows"][0]["detail"]["request_loop"]["log_complete"] = False
+    lab.tick()
+    assert outcome(lab.tick()) == "no_candidate"
+    assert lab.term.sent == []
+
+
+def test_an_incident_a_crash_left_open_is_closed_and_nothing_is_sent(lab):
+    lab.switch()
+    lab.state().record_step(KEY, SID, "escape-1", NOW)
+    assert outcome(lab.tick()) == "no_candidate"
+    assert lab.state().outcome(KEY) == "interrupted_not_resumed"
+    assert lab.term.sent == []
+
+
+def test_a_damaged_state_file_stops_the_job_and_stays(lab):
+    lab.switch()
+    lab.state_dir.mkdir()
+    (lab.state_dir / FILE_NAME).write_text("{")
+    got = lab.tick()
+    assert (outcome(got), got.reason) == ("state_damaged", "state_damaged")
+    assert (lab.state_dir / FILE_NAME).read_text() == "{"
+    assert lab.term.sent == []
+
+
+def test_a_failed_first_check_is_named_and_holds_no_screen_text(lab):
+    lab.switch()
+    lab.tick()
+    lab.term.screen = {**lab.term.screen, "draft": "secret words"}
+    got = lab.tick()
+    assert got.payload == {
+        "outcome": "not_sent",
+        "row_id": lab.output["rows"][0]["row_id"],
+        "clause": "box_not_empty",
+    }
+    assert replace(got, payload=None) == ModuleOutput(True, None, None, 0)

--- new file src/superclaude/cli/unstick/module.py ---
"""The sender as an engine job (issue 1264): at most one proven session per tick, off by default.

Per tick: close the incidents a crash left unfinished (nothing is sent for them), then run the proof
over the sweep's output of this tick and act on the first candidate, if the time left covers the
whole sequence. It sends only from the project's main checkout, and only when the environment
variable ``SUPERCLAUDE_UNSTICK_SEND`` holds that checkout's absolute path. Without that it runs the
first check, records what it would do and sends nothing.

The payload names the outcome of the tick and never holds log or screen text.
"""

from __future__ import annotations

import functools
import os
import time
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
    remaining_s,
)
from superclaude.cli.sweep import probes
from superclaude.cli.sweep.scope import project_scope

from . import proof
from .act import INTERRUPTED, Deps, Target, act
from .policy import UNSTICK_ORCA
from .state import SenderState

SWITCH = "SUPERCLAUDE_UNSTICK_SEND"

# The whole sequence: 11 terminal calls of at most 4 s, 5 waits of 2 s and 7 reads of a full log.
UNSTICK_STEP_BUDGET_S = 59.0
# what runs before the sequence: closing, the proof and the state writes
UNSTICK_MARGIN_S = 6.0


def may_send(root: Path) -> bool:
    """Only the main checkout of the project the switch names (M-15)."""
    scope = project_scope(root)
    value = os.environ.get(SWITCH, "")
    if scope.main is None or scope.main != scope.root or not os.path.isabs(value):
        return False
    return Path(value) == scope.main


def _terminals(session_id: str) -> list[str] | None:
    """Every terminal record that names the session; None when they cannot all be read."""
    state = Path(os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state"))
    entries, problem = probes._tab_map(state)
    if problem:
        return None
    return sorted({e.terminal_handle for e in entries if e.session_id == session_id})


def _target(output: Mapping, verdict: proof.Verdict) -> Target:
    """The candidate's log and terminal; the proof has checked the fields' types."""
    row = next(r for r in output["rows"] if r.get("row_id") == verdict.row_id)
    loop = row["detail"]["request_loop"]
    return Target(
        key=verdict.key,
        session_id=verdict.session_id,
        first_request_at=datetime.fromisoformat(verdict.first_request_at),
        log_path=Path(loop["log_path"]),
        terminal=loop["terminals"][0],
    )


class UnstickModule:
    """``unstick`` behind the four-stage contract."""

    now = staticmethod(lambda: datetime.now(timezone.utc))
    sleep = staticmethod(time.sleep)

    def gather(self, ctx: ModuleContext) -> Any:
        upstream = ctx.upstream.get("sweep")
        payload = upstream.payload if upstream is not None else None
        return payload.get("sweep") if isinstance(payload, dict) else None

    def ingest(self, raw: Any, ctx: ModuleContext) -> Mapping | None:
        """The sweep's output when it has rows, else None: no candidate."""
        usable = isinstance(raw, Mapping) and isinstance(raw.get("rows"), list)
        return raw if usable else None

    def process(self, rows: Mapping | None, ctx: ModuleContext) -> Mapping | None:
        return rows

    def output(self, result: Mapping | None, ctx: ModuleContext) -> ModuleOutput:
        state = SenderState.load(ctx.state_dir)
        if state.damaged:  # never overwritten, and nothing is sent while it is there
            return _done("state_damaged", "state_damaged", file=str(state.path))
        for key in state.unfinished():  # no continuation: report it, send nothing
            state.close(key, INTERRUPTED)
        if result is None:
            return _done("no_sweep")
        verdicts = proof.decide(result, state.record(), ctx.now)
        state.store_scan(verdicts)
        first = next((v for v in verdicts if v.verdict == proof.CANDIDATE), None)
        if first is None:
            return _done("no_candidate")
        deps = Deps(
            now=self.now,
            sleep=self.sleep,
            remaining_s=lambda: remaining_s(ctx),
            terminals=_terminals,
        )
        acted = act(
            _target(result, first),
            state,
            deps,
            send_enabled=may_send(ctx.root),
            step_budget_s=UNSTICK_STEP_BUDGET_S,
        )
        if acted is None:
            return _done("no_time", row_id=first.row_id)
        return _done(acted.outcome, row_id=first.row_id, clause=acted.clause)


def _done(outcome: str, reason: str | None = None, **facts: object) -> ModuleOutput:
    return ModuleOutput(
        ok=True, payload={"outcome": outcome, **facts}, reason=reason, exit_code=0
    )


MODULE = UnstickModule()  # what the tick worker loads through ``SPEC.module``

SPEC = ModuleSpec(
    name="unstick",
    module="superclaude.cli.unstick.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
    # 100 (sweep) + 45 (asks) + 60 (coord_watch) + 65 + 30 overhead = 300 s of the 300 s tick
    timeout_s=UNSTICK_STEP_BUDGET_S + UNSTICK_MARGIN_S,
    allowlist=Allowlist(
        orca=UNSTICK_ORCA.templates,
        check_orca=functools.partial(check, UNSTICK_ORCA),
    ),
    needs=("sweep",),
)

--- new file tests/unstick/test_module.py ---
"""The engine job: the switch, one checkout, one candidate per tick (issue 1264)."""

from __future__ import annotations

import time
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
from superclaude.cli.unstick import module as unstick
from superclaude.cli.unstick.state import FILE_NAME, SenderState

from .scans import NOW, log, scan, terminals
from .test_act import HANDLE, KEY, KEYS, SID, Terminal


def checkout(folder: Path) -> Path:
    (folder / ".git").mkdir(parents=True)
    return folder.resolve()


@pytest.fixture
def lab(tmp_path, monkeypatch):
    return Lab(tmp_path, monkeypatch)


class Lab:
    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        self.term = Terminal(tmp_path / "project")
        monkeypatch.setattr(orca, "orca_runner", self.term)
        xdg = tmp_path / "xdg"
        tabs = xdg / "ccsession" / "orca-tabs"
        tabs.mkdir(parents=True)
        (tabs / "p0").write_text(f"{SID}\n/somewhere\n{HANDLE}\n")
        monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
        monkeypatch.delenv(unstick.SWITCH, raising=False)
        self.env = monkeypatch
        self.main = checkout(tmp_path / "ws" / "main")
        self.state_dir = tmp_path / "engine"
        self.output = scan(log(path=self.term.log), tab_map=terminals(HANDLE))
        self.module = unstick.UnstickModule()
        self.module.now = lambda: self.term.now

        def sleep(seconds: float) -> None:
            self.term.now += timedelta(seconds=seconds)

        self.module.sleep = sleep

    def switch(self, value: object = None) -> None:
        self.env.setenv(unstick.SWITCH, str(self.main if value is None else value))

    def tick(
        self, output=..., *, root: Path | None = None, left: float | None = None
    ) -> ModuleOutput:
        output = self.output if output is ... else output
        upstream = {}
        if output is not None:
            upstream["sweep"] = ModuleOutput(True, {"sweep": output}, None, 0)
        left = unstick.SPEC.timeout_s if left is None else left
        ctx = ModuleContext(
            now=NOW,
            deadline=time.monotonic() + left,
            root=root or self.main,
            state_dir=self.state_dir,
            params={},
            upstream=upstream,
        )
        raw = self.module.gather(ctx)
        rows = self.module.process(self.module.ingest(raw, ctx), ctx)
        return self.module.output(rows, ctx)

    def state(self) -> SenderState:
        return SenderState.load(self.state_dir)


def outcome(got: ModuleOutput) -> str:
    assert got.ok and got.exit_code == 0
    return got.payload["outcome"]


def test_the_first_tick_marks_and_the_second_acts_once(lab):
    lab.switch()
    assert outcome(lab.tick()) == "no_candidate"
    assert (lab.term.sent, lab.state().record().stepped) == ([], frozenset())
    assert lab.state().record().marks == {KEY: True}
    assert outcome(lab.tick()) == "resumed"
    assert lab.term.sent == KEYS
    for _ in range(3):
        assert outcome(lab.tick()) == "no_candidate"
    assert lab.term.sent == KEYS


@pytest.mark.parametrize("value", [None, "", "1", "ws/main", "/srv/other/main"])
def test_without_this_checkouts_path_nothing_is_sent(lab, value):
    if value is not None:
        lab.switch(value)
    lab.tick()
    got = lab.tick()
    assert (outcome(got), got.payload["clause"]) == ("would_act", None)
    assert (lab.term.sent, lab.state().record().stepped) == ([], frozenset())


def test_one_value_switches_on_one_project(lab, tmp_path):
    other = checkout(tmp_path / "ws" / "other")
    lab.switch()
    assert (unstick.may_send(lab.main), unstick.may_send(other)) == (True, False)


def test_a_worktree_checkout_and_an_unknown_project_never_send(lab, tmp_path):
    tree = tmp_path / "ws" / "tree"
    tree.mkdir()
    (lab.main / ".git" / "worktrees" / "tree").mkdir(parents=True)
    (tree / ".git").write_text(f"gitdir: {lab.main}/.git/worktrees/tree\n")
    bare = tmp_path / "bare"
    bare.mkdir()
    for value in (lab.main, tree, bare):
        lab.switch(value)
        assert not unstick.may_send(tree)
        assert not unstick.may_send(bare)


def test_spending_the_margin_still_reaches_the_first_escape(lab):
    lab.switch()
    lab.tick()
    left = unstick.SPEC.timeout_s - unstick.UNSTICK_MARGIN_S + 0.5
    assert outcome(lab.tick(left=left)) == "resumed"


def test_too_little_time_leaves_the_candidate_for_the_next_tick(lab):
    lab.switch()
    lab.tick()
    short = unstick.UNSTICK_STEP_BUDGET_S - 1
    assert outcome(lab.tick(left=short)) == "no_time"
    assert lab.state().record().stepped == frozenset()
    assert outcome(lab.tick()) == "resumed"


@pytest.mark.parametrize("output", [None, {}, {"rows": "none"}])
def test_a_missing_or_unusable_sweep_output_gives_no_candidate(lab, output):
    lab.switch()
    lab.tick()
    assert outcome(lab.tick(output)) == "no_sweep"
    assert lab.term.sent == []


def test_a_degraded_scan_is_used_row_by_row(lab):
    lab.switch()
    lab.output["ask_coverage"]["complete"] = False
    lab.tick()
    assert outcome(lab.tick()) == "resumed"


def test_a_row_whose_own_log_was_not_read_is_no_candidate(lab):
    lab.switch()
    lab.output["rows"][0]["detail"]["request_loop"]["log_complete"] = False
    lab.tick()
    assert outcome(lab.tick()) == "no_candidate"
    assert lab.term.sent == []


def test_an_incident_a_crash_left_open_is_closed_and_nothing_is_sent(lab):
    lab.switch()
    lab.state().record_step(KEY, SID, "escape-1", NOW)
    assert outcome(lab.tick()) == "no_candidate"
    assert lab.state().outcome(KEY) == "interrupted_not_resumed"
    assert lab.term.sent == []


def test_a_damaged_state_file_stops_the_job_and_stays(lab):
    lab.switch()
    lab.state_dir.mkdir()
    (lab.state_dir / FILE_NAME).write_text("{")
    got = lab.tick()
    assert (outcome(got), got.reason) == ("state_damaged", "state_damaged")
    assert (lab.state_dir / FILE_NAME).read_text() == "{"
    assert lab.term.sent == []


def test_a_failed_first_check_is_named_and_holds_no_screen_text(lab):
    lab.switch()
    lab.tick()
    lab.term.screen = {**lab.term.screen, "draft": "secret words"}
    got = lab.tick()
    assert got.payload == {
        "outcome": "not_sent",
        "row_id": lab.output["rows"][0]["row_id"],
        "clause": "box_not_empty",
    }
    assert replace(got, payload=None) == ModuleOutput(True, None, None, 0)

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-seconds.md ---
# Task 6: the seconds of one sender step

## Terminal calls of the fixed sequence

| # | Call |
|---|---|
| 1 | terminal show (check A, observation O9) |
| 2 | display read (check A) |
| 3 | Escape |
| 4 | display read |
| 5 | second Escape |
| 6 | display read |
| 7 | clearing |
| 8 | display read |
| 9 | the line, without Enter |
| 10 | display read before Enter |
| 11 | Enter |

11 calls at 4 s are 44 s. 5 settle waits of 2 s are 10 s. Calls and waits: 54 s at most. The plan's "at most 10 calls" did not count the `terminal show` call that observation O9 added.

## Log reads

Session log reads in the sequence: 6 (check A, after each Escape, after clearing, after the line, after Enter), plus one helper listing with the reads of recent helper logs, counted as a seventh.

Measured on 2026-12-27T10:01:30Z, load average about 21, on the five largest session logs of this machine (226 to 573 MiB, of which the last 32 MiB are read): one read and check took 0.50 to 0.61 s; a built 32.0 MiB log took median 0.499 s, longest 0.542 s over 5 runs. 7 x 0.61 s = 4.3 s, rounded up to 5 s.

## Result

- `UNSTICK_STEP_BUDGET_S` = 54 + 5 = 59
- margin before the sequence = 6
- `timeout_s` = 65, at the limit of 65 s
- tick: 100 (sweep) + 45 (asks) + 65 (unstick) + 60 (watcher) + 30 overhead = 300 s of 300 s. No job limit was lowered.

## Message work (Task 7)

Not part of the keyed sequence. Per message: one read of the repository name (up to 10 s), each page of the Run list (up to 20 pages, one call of at most 4 s each) and one send (4 s). A message there is no time for stays owed and goes on a later tick.

## Limits

The log read was not measured at the higher loads seen that morning (up to 87). A session with many large helper logs written in the last 2 hours costs more than the one read counted here. Either case can only make a call late: the first key is not sent unless 59 s are left, and a step the job's deadline cuts is closed as `interrupted_not_resumed` on the next tick.

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t6-start.md ---
# Task 6: the start state of the job

Start: an engine tick from cron, a fresh process, no Run bound, `SUPERCLAUDE_UNSTICK_SEND` unset.

- Ids: the session id and terminal handle come from the object `detail.request_loop` of the sweep output of the same tick (`src/superclaude/cli/unstick/module.py`, `_target`).
- Lookups for those ids: 0.
- With the switch unset the job starts no send command: `tests/unstick/test_module.py`, `test_without_this_checkouts_path_nothing_is_sent`. With a candidate it runs check A, which reads (terminal show, one display read, the log), records `would_act` or the failed clause, and sends no key and no message.
- No tick was started on this machine by this task: nothing was installed and the cron line was not read or changed.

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
