272fd5a0ffbf4064ccb58b9132cceac7283322b5
Review one task for spec compliance.

Task brief: ## Task 3: Publish on the sweep row the facts the proof needs

Covers: REQ-1264005

Depends on: Task 1

The published row has no session id of its own, no log path, no terminal, no "read completely" flag and no request times (`_row_detail` and the row builder, `src/superclaude/cli/sweep/report.py` lines 1041 to 1069 and 1325 to 1344). Add one object, `detail.request_loop`, to each published row, filled from data the sweep already reads and with no new read of any file:

- `session_id`: the session id of the joined log (`tail.session_id`; for a worker row the row id names the assignment, not the session, `src/superclaude/cli/sweep/classify.py` line 1307). Null when no log is joined.
- `log_path`: `SessionRow.transcript_path`. Null when none.
- `terminals`: the terminal handles of every terminal record whose session id equals `session_id` (`TabMapEntry`, `src/superclaude/cli/sweep/models.py` line 360; `inp.tab_map`). The proof needs exactly one.
- `kind`: `worker` for a row built from an Orca assignment, `coordinator` when the session's log folder is the checkout the engine runs for and a coordinator Run is bound to that session, else `unknown`. If the sweep cannot tell a coordinator from data it already has, the value set is `worker` and `unknown`, and the artifact says so.
- `log_complete`: true only under the definition of P3; it uses the flag `tail_complete` (true when the read reached the first byte, `src/superclaude/cli/sweep/probes.py` lines 1647 to 1655) or a record of type `assistant` or `user` found in the part read before the run's first request. False or null in every other case.
- `first_request_at`, `newest_request_at`: from `SessionRow.request_run`.
- `last_reply_at`: the time of the session log's own newest `assistant` record (not a sidechain record) that is not one of the client's own notices (model `<synthetic>`), from the records the sweep already parses; null when none is known, and null means no reply yet (M-03).
- `helper_newest_write_at`: the newest modification time among the session's helper logs that the sweep listed with `_helper_run_logs` (`src/superclaude/cli/sweep/probes.py` line 1520, which includes workflow folders, M-13), and `helpers_complete`: false only when that listing fails (it returns None, also past `HELPER_LIST_MAX` entries); the newest time is over all listed logs, read or not (F1).

The new paths go into a list of their own in `src/superclaude/cli/sweep/contract.py`, `UNSTICK_CONSUMED_FIELDS`. They are added to neither `WATCH_CONSUMED_FIELDS` nor `QUIET_FINGERPRINT_FIELDS` (lines 50 to 75), so a request time that moves every few minutes never makes the sweep publish a new report and never changes what the watcher compares.

Protected states of P6: write `./artifacts/t3-protected-states.md` with one line per state and per kind of row, each with the published field and the file and line that fills it, or the words "no source". Starting points, each to be confirmed by reading the code: waits on a person is `rows[].waiting_kind` not null, for every kind; a worker's permission prompt arrives through the same value (`_rule_waiting_signal`, `src/superclaude/cli/sweep/classify.py` lines 394 to 416), and for other kinds there is no field, but a permission dialog shows no busy status line (`tests/asks/fixtures/decide_screen/permission-prompt.json`), so P5 excludes it; an open ask the sweep saw is excluded by the mark itself (`retry_of`, line 729), and a row whose ask coverage is unknown is excluded by Task 4 (M-09); a settled attempt is `detail.dimensions.lifecycle` equal to `settled`, and a worker row must read `running` to be a candidate; a declared wait or sleep is started by a tool call, which is an `assistant` record and ends the run (`_RequestRunTracker.feed`, `src/superclaude/cli/sweep/probes.py` lines 1306 to 1311), so P4 excludes it. For "replaced attempt" the artifact must show, with file and line, whether a replaced attempt can still read `running`. Where the artifact ends on "no source" and no other clause is shown to exclude the state, Task 4 makes rows of that kind report-only.

Update `tests/sweep/test_watch_contract.py` and add tests for the new object under `tests/sweep/`.

Acceptance criteria:
- Tests under `tests/sweep/` pass and show, from rows the sweep builds out of fixture logs and fixture terminal records: a worker row, a row with one terminal record and a row with none each carry the right `session_id`, `log_path`, `terminals` and `kind`; a session with two terminal records lists both; `log_complete` is true for a log read from its first byte, true for a larger log whose read part holds a `user` record before the run, and false for a read that stopped inside the run, hit a read error or ran out of time; `helpers_complete` is true with 21 helper logs and false on a failed listing (F1).
- Tests show `last_reply_at` set by a real reply, null for a log with only an error notice, and not moved by a new run of requests without a reply (M-03).
- A test shows two scans of one unchanged hung session, 300 s apart with a newer request in the second, give the same quiet-tick fingerprint (`src/superclaude/cli/sweep/module.py` lines 319 to 328) and the same watcher observation (`_retry_of`, `src/superclaude/cli/coord_watch/observation.py` line 212).
- `./artifacts/t3-protected-states.md` holds a line for each of the six states of P6 and each kind of row, with file and line or "no source", and states for each kind whether it can be a candidate.
- `tests/sweep/`, `tests/coord_watch/` and `tests/skills/test_decide_pipeline_suite.py` pass; `retry_of` and the constants of `src/superclaude/cli/sweep/models.py` lines 286 to 299 are unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/registry.py:13


AC ids, in order of the bullets: T3.AC1, T3.AC2, T3.AC3, T3.AC4, T3.AC5, T3.AC6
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


Start sha: 272fd5a0ffbf4064ccb58b9132cceac7283322b5
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-protected-states.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-protected-states.md
new file mode 100644
index 0000000000..58b892b768
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-protected-states.md
@@ -0,0 +1,34 @@
+# Task 3: where each protected state of P6 comes from
+
+Line numbers are those of the changed files. `report.py`, `classify.py` and `probes.py` are in `src/superclaude/cli/sweep/`.
+
+Row kinds the sweep publishes: `worker` (built from an Orca assignment) and `unknown` (built from a session log). The sweep cannot tell a coordinator from data it already has, so there is no `coordinator` value.
+
+An `unknown` row may still be a worker's log that could not be tied to its attempt, so its `detail.request_loop.replaced` is false only when the attempt list is whole, no join was declined for the log and no attempt with a skipped detail read sits at its terminal (`classify.py:1440`); null otherwise.
+
+| State | `worker` rows | `unknown` rows |
+|---|---|---|
+| Waits on a person | `rows[].waiting_kind` (`report.py:1354`), from `classify.py:395` and `classify.py:420` | same field, from `classify.py:420` |
+| Permission prompt | `waiting_kind` from the Orca wait signal (`classify.py:395`) | no source; excluded by P5: a permission dialog shows no busy status line (`tests/asks/fixtures/decide_screen/permission-prompt.json`) |
+| Open ask | no mark is set when the row holds one (`classify.py:731`); unknown ask coverage is in `ask_coverage.unknown_rows` (`report.py:1216`), excluded by Task 4 | same |
+| Settled attempt | `detail.dimensions.lifecycle` (`report.py:1054`, `classify.py:1176`); a candidate must read `running` | no lifecycle; `replaced` false only means no listed attempt is seen behind the log (`classify.py:1313`, `classify.py:1440`), with the gaps named below the table |
+| Replaced attempt | `detail.request_loop.replaced` (`classify.py:1329`), from the Task id of the worker list row, the retry link and the start times (`probes.py:757`); null when the list is not whole, or an attempt of the same Task has no detail read | the same field, under the rule above |
+| Declared wait or sleep | no field; a tool call writes an `assistant` record, which ends the request run (`_RequestRunTracker.feed` in `probes.py`), so P4 excludes it | same |
+
+Can a replaced attempt still read `running`? Yes: lifecycle comes only from the attempt's own outcome (`classify.py:1176`), so a lost attempt with no outcome report reads `running` after a later one started. That is why the field `replaced` was added.
+
+A skipped detail read of an unrelated finished attempt does not blank the field: the sweep skips such reads on almost every scan on this machine.
+
+Not seen by that field, so it can read false although the session is superseded:
+
+- A worker session resumed in another terminal pane. It is no longer linked to its old attempt. Nothing in this task or in the planned proof excludes it: the session can be busy and can show the loop. This is an open limit.
+- A retry made as a new Task with no link to the old one (the contract's normal retry). The contract allows the new Task only after the old attempt reported or was lost; a lost or ended session shows no busy status line, so P5 stops the sender on the old session.
+- An attempt the sweep dropped before classifying because its worktree is gone or outside the project.
+
+## Candidates by kind
+
+- `worker`: can be a candidate only with `lifecycle` `running` and `replaced` false.
+- `unknown`: can be a candidate only with `replaced` false and exactly one recorded terminal.
+- Pull request and inbox rows carry no `request_loop` and are never candidates.
+
+`terminals` is published empty when the terminal records were only partly read.
diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-tests.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-tests.md
new file mode 100644
index 0000000000..5260f6c359
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-tests.md
@@ -0,0 +1,9 @@
+# Task 3 test run
+
+Command: `uv run pytest tests/sweep tests/coord_watch tests/skills/test_decide_pipeline_suite.py -q`
+
+Result line: `2512 passed, 1 warning in 42.11s`
+
+Lint with ruff: passed.
+
+`retry_of` and the constants of `src/superclaude/cli/sweep/models.py` were not edited.
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 6eb46cc3c1..8882624f4e 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -32,6 +32,7 @@ from .models import (
     Classification,
     ClassifiedRow,
     ContractRecord,
+    LoopFacts,
     OrcaObservation,
     PackageRecord,
     RequestRun,
@@ -1285,6 +1286,69 @@ def _show_cut(sources: tuple[SourceCoverage, ...]) -> set[str]:
     }
 
 
+def _loop_facts(tail: TranscriptTail | None, inp: SweepInput, kind: str) -> LoopFacts:
+    """The sender's facts of one row (issue 1264): from the joined log and the terminal records."""
+    if tail is None:
+        return LoopFacts(kind=kind)
+    # a partly read set of terminal records could show one terminal for a session with two
+    partial = any(s.name == "ccsession orca-tabs" and s.unscanned for s in inp.sources)
+    terminals = tuple(
+        sorted(
+            {e.terminal_handle for e in inp.tab_map if e.session_id == tail.session_id}
+            if not partial
+            else ()
+        )
+    )
+    return LoopFacts(
+        session_id=tail.session_id,
+        terminals=terminals if tail.session_id is not None else (),
+        kind=kind,
+        log_complete=tail.log_complete,
+        last_reply_at=tail.model_reply_ts,
+        helper_newest_write_at=tail.helper_newest_ts,
+        helpers_complete=tail.helpers_complete,
+    )
+
+
+def _attempts_listed(inp: SweepInput, rows: list[OrcaObservation]) -> bool:
+    """Whether every attempt was listed, with its Task id (issue 1264).
+
+    A skipped detail read does not count against this: the sweep skips the reads of finished
+    attempts on almost every scan, and the list row already names the Task and the terminal.
+    """
+    return (
+        inp.orca_available
+        and not inp.truncated
+        and not any(
+            s.unscanned and s.name.startswith("orca worker-list") for s in inp.sources
+        )
+        and all(o.task_id is not None for o in rows if o.status != "ready")
+    )
+
+
+def _replaced(
+    o: OrcaObservation, rows: list[OrcaObservation], listed: bool
+) -> bool | None:
+    """Whether another attempt of the scan took over from ``o`` (issue 1264, P6).
+
+    None when that cannot be ruled out. A retry made as a new Task with no link is not seen: the
+    contract lets a coordinator do that only after the old attempt reported or was lost.
+    """
+    if o.task_id is None or o.dispatch_started is None:
+        return None
+    unread_sibling = False
+    for other in rows:
+        if other.retry_of_dispatch == o.dispatch:
+            return True
+        if other.task_id != o.task_id or other.dispatch == o.dispatch:
+            continue
+        if other.dispatch_started is None:  # which of the two is newer is not known
+            unread_sibling = True
+        elif other.dispatch_started > o.dispatch_started:
+            return True
+    return False if listed and not unread_sibling else None
+
+
 def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
     """Join, classify and summarise every row; the result ignores input order."""
     orca_rows, conflicts = _merge_dispatches(inp.orca_rows)
@@ -1299,6 +1363,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
     clock = replace(ctx, now=max(ctx.now, inp.collected_end))
 
     built: list[tuple[SessionRow, tuple[str, ...], tuple[str, ...], str]] = []
+    listed = _attempts_listed(inp, orca_rows)
     for o in orca_rows:
         tail = joins.joined.get(o.dispatch)
         contract = _contract_for(o, inp.contracts, orca_rows)
@@ -1325,6 +1390,10 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             transcript_folder=tail.launch_folder if tail is not None else None,
             request_run=tail.request_run if tail is not None else None,
             helper_request_runs=tail.helper_request_runs if tail is not None else (),
+            loop=replace(
+                _loop_facts(tail, inp, "worker"),
+                replaced=_replaced(o, orca_rows, listed),
+            ),
         )
         forced = list(joins.forced.get(o.dispatch, ()))
         if o.dispatch in conflicts:
@@ -1364,6 +1433,16 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             request_run=tail.request_run,
             helper_request_runs=tail.helper_request_runs,
         )
+        # False when the list is whole, no join was declined for this log and no unread
+        # attempt sits at its terminal. A log no longer linked to the terminal of its old
+        # attempt (resumed in another pane) also reads False.
+        facts = _loop_facts(tail, inp, "unknown")
+        maybe_unread = any(
+            o.dispatch_started is None and o.listed_terminal in facts.terminals
+            for o in orca_rows
+        )
+        clear = listed and idx not in joins.left and not maybe_unread
+        row = replace(row, loop=replace(facts, replaced=False if clear else None))
         flags = _source_flags(inp.sources, None, tail.path)
         built.append((row, notes, flags, source))
 
diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index c5e9da5bfc..7127b5c671 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -74,6 +74,25 @@ WATCH_CONSUMED_FIELDS = (
 # subset of ``WATCH_CONSUMED_FIELDS`` without ``observed_at``.
 QUIET_FINGERPRINT_FIELDS = tuple(p for p in WATCH_CONSUMED_FIELDS if p != "observed_at")
 
+# The paths the sender (``cli/unstick``, issue 1264) reads besides the watched ones. In neither list
+# above: a request time that moves every few minutes must not publish a report or wake anyone.
+UNSTICK_CONSUMED_FIELDS = tuple(
+    f"rows[].detail.request_loop.{name}"
+    for name in (
+        "session_id",
+        "log_path",
+        "terminals",
+        "kind",
+        "log_complete",
+        "first_request_at",
+        "newest_request_at",
+        "last_reply_at",
+        "helper_newest_write_at",
+        "helpers_complete",
+        "replaced",
+    )
+)
+
 
 def field_values(data: object, path: str) -> list:
     """Every value the path points at, in document order; ``[]`` in a step means "each entry"."""
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 335175901b..fafc99274e 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -231,6 +231,12 @@ class OrcaObservation:
     # the tab. The tab map names its files by it (":" written as "+"), while ``session_join``
     # (the terminal handle) changes on every relaunch.
     pane_key: str | None = None
+    # Issue 1264, so a replaced attempt is known: the Task id and the terminal of the worker
+    # list row (both there also when the detail read was skipped) and the retry link of
+    # worker-show ``dispatch.retryOfDispatchId``.
+    task_id: str | None = None
+    listed_terminal: str | None = None
+    retry_of_dispatch: str | None = None
 
 
 @dataclass(frozen=True)
@@ -354,6 +360,31 @@ class TranscriptTail:
     # per helper log read whose current run is not empty.
     request_run: RequestRun | None = None
     helper_request_runs: tuple[RequestRun, ...] = ()
+    # Issue 1264 (the sender's proof): the newest reply of a model in this log (not a helper's and
+    # not the client's own ``<synthetic>`` notice); whether the part read reaches back to before the
+    # current request run (None when unknown); the newest write of any listed helper log; and
+    # whether that listing succeeded.
+    model_reply_ts: datetime | None = None
+    log_complete: bool | None = None
+    helper_newest_ts: datetime | None = None
+    helpers_complete: bool = False
+
+
+@dataclass(frozen=True)
+class LoopFacts:
+    """What the sender needs to know of a row's session (issue 1264): read by the sweep anyway."""
+
+    session_id: str | None = None
+    terminals: tuple[str, ...] = ()
+    kind: str = "unknown"  # "worker" or "unknown": the sweep cannot tell a coordinator
+    log_complete: bool | None = None
+    last_reply_at: datetime | None = None
+    helper_newest_write_at: datetime | None = None
+    helpers_complete: bool = False
+    # A worker row: a later attempt of the same Task, or one that names this one as retried, is in
+    # the scan. A row built from a log: False when no listed attempt is seen behind it. None when
+    # not known (the rules are in ``classify``).
+    replaced: bool | None = None
 
 
 @dataclass(frozen=True)
@@ -409,6 +440,7 @@ class SessionRow:
     # helper runs. After ``classify_all`` the second holds only the helper logs that count as hung.
     request_run: RequestRun | None = None
     helper_request_runs: tuple[RequestRun, ...] = ()
+    loop: LoopFacts = LoopFacts()
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 4dcd0287b8..fc54c26feb 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -751,6 +751,11 @@ def parse_worker_show(
                 _get(list_row, "projection", "nextAction", "kind"),
             )
         ),
+        task_id=_text(
+            _first(_get(list_row, "taskId"), _get(show, "dispatch", "taskId"))
+        ),
+        listed_terminal=_text(_get(list_row, "terminal")),
+        retry_of_dispatch=_text(_get(show, "dispatch", "retryOfDispatchId")),
     )
 
 
@@ -1354,10 +1359,33 @@ def _tail_from_bytes(
     session_id: str | None = None
     last_ts: datetime | None = None
     reply_ts: datetime | None = None
+    model_reply_ts: datetime | None = None  # issue 1264: a model's own reply only
+    turn_times: list[datetime] = []  # assistant and user records outside side chains
     requests = _RequestRunTracker()
+
+    def turn(record: dict) -> None:
+        nonlocal model_reply_ts
+        ts = parse_time(record.get("timestamp"))
+        kind = record.get("type")
+        if ts is None or kind not in ("assistant", "user"):
+            return
+        if record.get("isSidechain") is True:
+            return
+        turn_times.append(ts)
+        message = record.get("message")
+        if (
+            kind == "assistant"
+            and isinstance(message, dict)
+            and message.get("model") != "<synthetic>"
+        ):
+            model_reply_ts = ts
+
     for line, cut_record in _log_pieces(data.decode("utf-8", "replace")):
-        if isinstance(cut_record, dict):
+        if isinstance(
+            cut_record, dict
+        ):  # a record cut at U+2028: its pieces never parse
             requests.feed(cut_record)
+            turn(cut_record)
         if not line.strip():
             continue
         record = _json_or_none(line)
@@ -1365,6 +1393,7 @@ def _tail_from_bytes(
             continue  # a last line cut mid-object, or not an object
         parsed.append(record)
         requests.feed(record)
+        turn(record)
         ts = parse_time(record.get("timestamp"))
         sid = record.get("sessionId")
         if ts is not None:
@@ -1381,6 +1410,12 @@ def _tail_from_bytes(
     # A cut tail is known only when a person's reply is in it: a worker's own later messages
     # settle no ask, so an unsettled ask can sit before the cut (WORKER-CONTRACT.md S14).
     saw_reply = has_human_reply(parsed)
+    run = requests.run(path.name) if readable else None
+    log_complete = None
+    if readable:
+        log_complete = complete or (
+            run is not None and any(t < run.first_ts for t in turn_times)
+        )
     return TranscriptTail(
         path=path,
         session_id=session_id,
@@ -1398,7 +1433,9 @@ def _tail_from_bytes(
         # from the records read here only: ``_transcript`` confirms it against the whole log
         # and the helper logs
         turn_ended_ts=_turn_end(parsed)[0] if readable else None,
-        request_run=requests.run(path.name) if readable else None,
+        request_run=run,
+        model_reply_ts=model_reply_ts if readable else None,
+        log_complete=log_complete,
     )
 
 
@@ -1578,8 +1615,9 @@ def _helper_request_runs(
     since: datetime,
     budget: Budget | None,
     read: bool = True,
-) -> tuple[tuple[RequestRun, ...], int, bool]:
-    """Request runs of the session's helper logs, the count not read, and listing failed.
+) -> tuple[tuple[RequestRun, ...], int, bool, datetime | None]:
+    """Request runs of the session's helper logs, the count not read, listing failed, and the
+    newest write time over every listed log, read or not (issue 1264).
 
     Of the logs modified at or after ``since`` the ``HELPER_RUN_LOGS`` newest are read (ties by
     file name), each at most its last ``HELPER_RUN_TAIL`` bytes, until the budget is spent.
@@ -1587,9 +1625,14 @@ def _helper_request_runs(
     """
     listed = _helper_run_logs(path, root, since)
     if listed is None:
-        return (), 0, True
+        return (), 0, True, None
+    newest = (
+        datetime.fromtimestamp(max(m for m, _ in listed), timezone.utc)
+        if listed
+        else None
+    )
     if not read:
-        return (), len(listed), False
+        return (), len(listed), False, newest
     ordered = sorted(listed, key=lambda item: (-item[0], item[1].name))
     runs: list[RequestRun] = []
     unread = max(0, len(ordered) - HELPER_RUN_LOGS)
@@ -1620,7 +1663,7 @@ def _helper_request_runs(
         run = tracker.run(log.name)
         if run is not None:
             runs.append(run)
-    return tuple(runs), unread, False
+    return tuple(runs), unread, False, newest
 
 
 def _transcript(
@@ -1676,6 +1719,10 @@ def _transcript(
         return unreadable(mtime, "transcript not readable")
     data, complete, start_ts, size = result  # type: ignore[misc]
     tail = _tail_from_bytes(path, data, complete, mtime, start_ts)
+    if (
+        reason is not None
+    ):  # issue 1264: a read with an error is never "read completely"
+        tail = replace(tail, log_complete=False)
     if tail.turn_ended_ts is not None:
         helpers = _helper_logs(path, root)
         if helpers is None:
@@ -3580,7 +3627,7 @@ def _read_transcripts(
                     )
                 )
                 if since is not None:  # its helper logs are counted, never dropped
-                    _, unread, unlisted = _helper_request_runs(
+                    _, unread, unlisted, _ = _helper_request_runs(
                         path, folder, since, budget, read=False
                     )
                     helpers_unread += unread
@@ -3588,10 +3635,15 @@ def _read_transcripts(
                 continue
             tail, reason = _transcript(path, folder, budget)
             if since is not None:
-                runs, unread, unlisted = _helper_request_runs(
+                runs, unread, unlisted, newest = _helper_request_runs(
                     path, folder, since, budget, read=tail.readable
                 )
-                tail = replace(tail, helper_request_runs=runs)
+                tail = replace(
+                    tail,
+                    helper_request_runs=runs,
+                    helper_newest_ts=newest,
+                    helpers_complete=not unlisted,
+                )
                 helpers_unread += unread
                 helpers_unlisted = helpers_unlisted or unlisted
             tails[path] = tail
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 6f36bf8b25..f3458873a9 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -1066,6 +1066,31 @@ def _row_detail(
             NEXT_INSPECTION.get(r.classification.rule, _NEXT_DEFAULT)
         ),
         "source": dict(_DETAIL_SOURCE),
+        "request_loop": _request_loop(r),
+    }
+
+
+def _request_loop(r: ClassifiedRow) -> dict[str, object]:
+    """The facts the sender's proof reads (issue 1264). In no watched or fingerprinted field."""
+    loop, run = r.row.loop, r.row.request_run
+
+    def stamp(value: datetime | None) -> str | None:
+        return None if value is None else value.isoformat()
+
+    return {
+        "session_id": None if loop.session_id is None else sanitize(loop.session_id),
+        "log_path": None
+        if r.row.transcript_path is None
+        else sanitize(r.row.transcript_path),
+        "terminals": [sanitize(t) for t in loop.terminals],
+        "kind": loop.kind,
+        "log_complete": loop.log_complete,
+        "first_request_at": stamp(None if run is None else run.first_ts),
+        "newest_request_at": stamp(None if run is None else run.newest_ts),
+        "last_reply_at": stamp(loop.last_reply_at),
+        "helper_newest_write_at": stamp(loop.helper_newest_write_at),
+        "helpers_complete": loop.helpers_complete,
+        "replaced": loop.replaced,
     }
 
 
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 09f495045a..661307a49d 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -998,6 +998,20 @@ _ROW = {
             "summary": str,
             "recommendation": str,
         },
+        # Issue 1264, additive: what the sender's proof reads; unknown values are null.
+        "request_loop": {
+            "session_id": (str, type(None)),
+            "log_path": (str, type(None)),
+            "terminals": list,
+            "kind": str,
+            "log_complete": (bool, type(None)),
+            "first_request_at": (str, type(None)),
+            "newest_request_at": (str, type(None)),
+            "last_reply_at": (str, type(None)),
+            "helper_newest_write_at": (str, type(None)),
+            "helpers_complete": bool,
+            "replaced": (bool, type(None)),
+        },
     },
 }
 _WORKTREE = {
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index e8a2281ff8..c70e0ba634 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -2158,6 +2158,19 @@ def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
             "summary": "derived",
             "recommendation": "derived",
         },
+        "request_loop": {  # issue 1264: a row built without a log
+            "session_id": None,
+            "log_path": None,
+            "terminals": [],
+            "kind": "unknown",
+            "log_complete": None,
+            "first_request_at": None,
+            "newest_request_at": None,
+            "last_reply_at": None,
+            "helper_newest_write_at": None,
+            "helpers_complete": False,
+            "replaced": None,
+        },
     }
 
 
diff --git a/tests/sweep/test_request_loop_facts.py b/tests/sweep/test_request_loop_facts.py
new file mode 100644
index 0000000000..75dcb860a4
--- /dev/null
+++ b/tests/sweep/test_request_loop_facts.py
@@ -0,0 +1,337 @@
+"""``detail.request_loop``: the facts the sender's proof reads off a sweep row (issue 1264)."""
+
+from __future__ import annotations
+
+import json
+import os
+from dataclasses import replace
+from datetime import datetime, timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.coord_watch.observation import _retry_of
+from superclaude.cli.sweep import contract, probes, report
+from superclaude.cli.sweep.classify import classify_all
+from superclaude.cli.sweep.models import SourceCoverage
+
+from .test_classify import (  # noqa: F401  (path_b is a fixture, used by name)
+    HOUR,
+    at,
+    by_id,
+    entry,
+    make_ctx,
+    pane_row,
+    path_b,
+    sweep_input,
+    tail,
+)
+from .test_module_stages import world  # noqa: F401  (world is a fixture)
+
+T0 = datetime(2026, 11, 8, 11, 0, tzinfo=timezone.utc)
+NOW = at(12)
+
+
+def _iso(value: datetime) -> str:
+    return value.strftime("%Y-%m-%dT%H:%M:%S.000Z")
+
+
+def _record(kind: str, at_s: float, **extra) -> dict:
+    stamp = _iso(T0 + timedelta(seconds=at_s))
+    return {"type": kind, "sessionId": "s1", "timestamp": stamp, **extra}
+
+
+def request(at_s: float) -> dict:
+    return _record("api-request", at_s)
+
+
+def reply(at_s: float, model: str = "claude-opus-5-6", **extra) -> dict:
+    return _record("assistant", at_s, message={"model": model}, **extra)
+
+
+def _tail(records: list[dict], complete: bool = True):
+    data = "\n".join(json.dumps(r) for r in records).encode()
+    return probes._tail_from_bytes(Path("/logs/s1.jsonl"), data, complete, T0)
+
+
+def _facts(result, row_id: str) -> dict:
+    return report._row_detail(by_id(result)[row_id], {})["request_loop"]
+
+
+@pytest.mark.usefixtures("path_b")
+def test_a_worker_row_and_rows_with_one_and_no_terminal_record():
+    worker = tail("s-worker", at(11))
+    one = tail("s-one", at(11))
+    none = tail("s-none", at(11))
+    two = tail("s-two", at(11))
+    result = classify_all(
+        sweep_input(
+            NOW,
+            orca_rows=[pane_row("D1", at(10))],
+            transcripts=[worker, one, none, two],
+            tab_map=[
+                entry("s-worker", handle="term_w"),
+                entry("s-one", pane="p1", handle="term_1"),
+                entry("s-two", pane="p2", handle="term_2b"),
+                entry("s-two", pane="p3", handle="term_2a"),
+            ],
+        ),
+        make_ctx(NOW),
+    )
+    got = {
+        row: _facts(result, row)
+        for row in (
+            "orca:D1",
+            "transcript:s-one",
+            "transcript:s-none",
+            "transcript:s-two",
+        )
+    }
+    assert [
+        (f["session_id"], f["log_path"], f["terminals"], f["kind"])
+        for f in got.values()
+    ] == [
+        ("s-worker", str(worker.path), ["term_w"], "worker"),
+        ("s-one", str(one.path), ["term_1"], "unknown"),
+        ("s-none", str(none.path), [], "unknown"),
+        ("s-two", str(two.path), ["term_2a", "term_2b"], "unknown"),
+    ]
+
+
+@pytest.mark.usefixtures("path_b")
+def test_a_row_without_a_log_has_empty_facts():
+    result = classify_all(
+        sweep_input(NOW, orca_rows=[pane_row("D1", at(10))]), make_ctx(NOW)
+    )
+    assert _facts(result, "orca:D1") == {
+        "session_id": None,
+        "log_path": None,
+        "terminals": [],
+        "kind": "worker",
+        "log_complete": None,
+        "first_request_at": None,
+        "newest_request_at": None,
+        "last_reply_at": None,
+        "helper_newest_write_at": None,
+        "helpers_complete": False,
+        "replaced": None,
+    }
+
+
+def test_log_complete_needs_the_first_byte_or_a_turn_before_the_run():
+    requests = [request(100), request(400)]
+    assert _tail(requests, complete=True).log_complete is True
+    assert _tail([_record("user", 0), *requests], complete=False).log_complete is True
+    assert _tail(requests, complete=False).log_complete is False
+    side = _record("assistant", 0, isSidechain=True, message={"model": "m"})
+    assert _tail([side, *requests], complete=False).log_complete is False
+    assert _tail([request(100)], complete=True).log_complete is True
+
+
+def test_a_log_that_could_not_be_read_is_not_complete(tmp_path):
+    missing = probes._transcript(tmp_path / "gone.jsonl", tmp_path)[0]
+    assert (missing.readable, missing.log_complete) == (False, None)
+
+
+def test_a_log_that_changes_under_both_reads_is_not_complete(tmp_path, monkeypatch):
+    path = tmp_path / "s1.jsonl"
+    path.write_text(json.dumps(_record("user", 0)) + "\n")
+
+    def changed(*args):
+        raise probes.ReadFailed("changed while reading")
+
+    monkeypatch.setattr(probes, "_stable", changed)
+    read, reason = probes._transcript(path, tmp_path)
+    assert (reason, read.log_complete) == ("changed while reading", False)
+
+
+def test_the_last_reply_is_a_models_own_and_a_later_run_does_not_move_it():
+    answered = [reply(10), request(100), request(400)]
+    assert _tail(answered).model_reply_ts == T0 + timedelta(seconds=10)
+    notice = [_record("user", 0), reply(20, model="<synthetic>")]
+    assert _tail(notice).model_reply_ts is None
+    assert _tail([reply(10), reply(20, isSidechain=True)]).model_reply_ts == (
+        T0 + timedelta(seconds=10)
+    )
+
+
+def _helpers(log: Path, count: int) -> None:
+    folder = log.parent / log.stem / "subagents"
+    folder.mkdir(parents=True)
+    for n in range(count):
+        path = folder / f"agent-{n}.jsonl"
+        path.write_text("{}\n")
+        os.utime(path, (T0.timestamp() + n, T0.timestamp() + n))
+
+
+def test_twenty_one_helper_logs_are_a_complete_listing(tmp_path):
+    log = tmp_path / "s1.jsonl"
+    _helpers(log, 21)
+    since = T0 - timedelta(hours=1)
+    for read in (True, False):
+        _, unread, unlisted, newest = probes._helper_request_runs(
+            log, tmp_path, since, None, read=read
+        )
+        assert (unlisted, newest) == (False, T0 + timedelta(seconds=20))
+    assert unread == 21
+
+
+def test_a_failed_listing_is_not_complete(tmp_path, monkeypatch):
+    monkeypatch.setattr(probes, "_helper_run_logs", lambda *a: None)
+    got = probes._helper_request_runs(tmp_path / "s1.jsonl", tmp_path, T0, None)
+    assert got == ((), 0, True, None)
+
+
+@pytest.mark.parametrize("listing_fails", [False, True])
+def test_rows_built_from_log_files_carry_the_facts(world, monkeypatch, listing_fails):  # noqa: F811
+    stamp = world.now - timedelta(seconds=2000)
+    records = [
+        {"type": "user", "sessionId": "s-file", "timestamp": _iso(stamp)},
+        {
+            "type": "assistant",
+            "sessionId": "s-file",
+            "timestamp": _iso(stamp + timedelta(seconds=5)),
+            "message": {"model": "claude-opus-5-6"},
+        },
+        {
+            "type": "api-request",
+            "sessionId": "s-file",
+            "timestamp": _iso(stamp + timedelta(seconds=10)),
+        },
+    ]
+    raw = "".join(json.dumps(r) + "\n" for r in records).encode()
+    log = world.sweep_root.transcript(session_id="s-file", raw=raw)
+    _helpers(log, 21)
+    if listing_fails:
+        monkeypatch.setattr(probes, "_helper_run_logs", lambda *a: None)
+    since = world.now - timedelta(days=400)
+
+    def rows(budget=None) -> list[dict]:
+        tails = probes._read_transcripts((world.root,), [], budget, since)
+        result = classify_all(
+            sweep_input(world.now, transcripts=list(tails)), make_ctx(world.now)
+        )
+        return [report._row_detail(c, {})["request_loop"] for c in result.rows]
+
+    (got,) = rows()
+    assert got["log_complete"] is True
+    assert got["helpers_complete"] is not listing_fails
+    assert got["helper_newest_write_at"] == (
+        None if listing_fails else (T0 + timedelta(seconds=20)).isoformat()
+    )
+    assert got["last_reply_at"] == (stamp + timedelta(seconds=5)).isoformat()
+    assert got["first_request_at"] == (stamp + timedelta(seconds=10)).isoformat()
+
+    class Spent:
+        def spent(self):
+            return True
+
+        def budget_reason(self):
+            return "time budget spent"
+
+    assert rows(Spent()) == []  # out of time: the log is skipped, so no row
+
+
+@pytest.mark.usefixtures("path_b")
+def test_a_newer_request_changes_no_watched_value():
+    """Two scans 300 s apart of one hung session: only the sender's own field moves."""
+
+    def scan(last_s: int):
+        records = [_record("user", 0)]
+        records += [request(at_s) for at_s in range(100, last_s + 1, 300)]
+        log = replace(_tail(records), session_id="s1")
+        now = T0 + timedelta(seconds=last_s + 60)
+        ctx = make_ctx(now, window=6 * HOUR)
+        result = classify_all(sweep_input(now, transcripts=[log]), ctx)
+        return (
+            report._row_detail(by_id(result)["transcript:s1"], {}),
+            contract.fingerprint(report.to_json(result, ctx, "")),
+        )
+
+    (first, print_one), (second, print_two) = scan(1000), scan(1300)
+    retry = (first["dimensions"]["retry"], second["dimensions"]["retry"])
+    assert retry == ("hung", "hung")
+    assert print_one == print_two
+    assert first["request_loop"] != second["request_loop"]
+    assert first["dimensions"] == second["dimensions"]
+    assert _retry_of(first["dimensions"]) == _retry_of(second["dimensions"])
+    watched = (*contract.WATCH_CONSUMED_FIELDS, *contract.QUIET_FINGERPRINT_FIELDS)
+    assert not [p for p in watched if "request_loop" in p]
+
+
+@pytest.mark.usefixtures("path_b")
+def test_every_sender_path_is_in_the_row_detail():
+    result = classify_all(
+        sweep_input(NOW, transcripts=[tail("s1", at(11))]), make_ctx(NOW)
+    )
+    facts = _facts(result, "transcript:s1")
+    assert [p.rsplit(".", 1)[1] for p in contract.UNSTICK_CONSUMED_FIELDS] == list(
+        facts
+    )
+
+
+@pytest.mark.usefixtures("path_b")
+def test_a_replaced_attempt_is_published_as_replaced():
+    """P6: a later attempt of the same Task, or a retry link, marks the older one."""
+    old = pane_row("D1", at(9), task_id="t1")
+    later = pane_row("D2", at(10), task_id="t1", join="p9")
+    linked = pane_row("D3", at(8), task_id="t3", join="p8")
+    retry = pane_row("D4", at(11), task_id="t4", join="p7", retry_of_dispatch="D3")
+    unshown = pane_row("D5", None, join="p6")
+
+    def replaced_of(rows: list) -> dict:
+        result = classify_all(sweep_input(NOW, orca_rows=rows), make_ctx(NOW))
+        return {
+            o.dispatch: _facts(result, f"orca:{o.dispatch}")["replaced"] for o in rows
+        }
+
+    read = [old, later, linked, retry]
+    assert replaced_of(read) == {"D1": True, "D2": False, "D3": True, "D4": False}
+    # an unread attempt of another Task changes nothing
+    other = pane_row("D5", None, join="p6", task_id="t9")
+    assert replaced_of([*read, other])["D2"] is False
+    # an unread attempt of the same Task: which one is newer is not known
+    assert replaced_of([*read, replace(other, task_id="t4")])["D4"] is None
+    # an attempt with no Task id at all: "not replaced" can no longer be claimed
+    assert replaced_of([*read, unshown])["D2"] is None
+
+
+@pytest.mark.usefixtures("path_b")
+def test_a_log_row_is_unsure_only_for_an_unread_attempt_at_its_terminal():
+    log = tail("s-one", at(11))
+
+    def replaced_of(*rows) -> object:
+        inp = sweep_input(
+            NOW,
+            transcripts=[log],
+            tab_map=[entry("s-one", handle="term_1")],
+            orca_rows=list(rows),
+        )
+        return _facts(classify_all(inp, make_ctx(NOW)), "transcript:s-one")["replaced"]
+
+    unread = pane_row("D9", None, join="p9", task_id="t9", listed_terminal="term_9")
+    assert replaced_of() is False
+    assert replaced_of(unread) is False
+    assert replaced_of(replace(unread, listed_terminal="term_1")) is None
+    assert replaced_of(replace(unread, task_id=None)) is None
+
+
+def test_partly_read_terminal_records_publish_no_terminal():
+    inp = sweep_input(
+        NOW,
+        transcripts=[tail("s-one", at(11))],
+        tab_map=[entry("s-one", handle="term_1")],
+        sources=(SourceCoverage("ccsession orca-tabs", "unscanned", None, "bad file"),),
+    )
+    result = classify_all(inp, make_ctx(NOW))
+    assert _facts(result, "transcript:s-one")["terminals"] == []
+
+
+def test_a_reply_that_holds_a_line_separator_still_counts():
+    """A raw U+2028 cuts a record into pieces; the whole record is still the reply."""
+    said = reply(20)
+    said["message"]["content"] = "one two"
+    line = json.dumps(said, ensure_ascii=False).encode()
+    data = json.dumps(_record("user", 0)).encode() + b"\n" + line
+    read = probes._tail_from_bytes(Path("/logs/s1.jsonl"), data, True, T0)
+    assert read.model_reply_ts == T0 + timedelta(seconds=20)
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
index dece177e8c..e3e441b291 100644
--- a/tests/sweep/test_watch_contract.py
+++ b/tests/sweep/test_watch_contract.py
@@ -237,6 +237,13 @@ def test_a_key_renamed_in_to_json_fails_the_presence_check(
     assert missing_fields(out.payload["sweep"]) == ["window"]
 
 
+def test_the_senders_paths_are_published_and_watched_by_nobody(payload):
+    """Issue 1264: every sender path is in a real scan, and in neither watcher list."""
+    assert missing_fields(payload, contract.UNSTICK_CONSUMED_FIELDS) == []
+    watched = {*contract.WATCH_CONSUMED_FIELDS, *contract.QUIET_FINGERPRINT_FIELDS}
+    assert not watched & set(contract.UNSTICK_CONSUMED_FIELDS)
+
+
 def test_no_progress_path_is_watched_or_part_of_the_quiet_fingerprint():
     """Issue 1099: ``progress`` rides in every published scan but is read only by the observer,
     so the watcher neither consumes it nor lets a ledger change end a quiet tick."""

--- new file tests/sweep/test_request_loop_facts.py ---
"""``detail.request_loop``: the facts the sender's proof reads off a sweep row (issue 1264)."""

from __future__ import annotations

import json
import os
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch.observation import _retry_of
from superclaude.cli.sweep import contract, probes, report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import SourceCoverage

from .test_classify import (  # noqa: F401  (path_b is a fixture, used by name)
    HOUR,
    at,
    by_id,
    entry,
    make_ctx,
    pane_row,
    path_b,
    sweep_input,
    tail,
)
from .test_module_stages import world  # noqa: F401  (world is a fixture)

T0 = datetime(2026, 11, 8, 11, 0, tzinfo=timezone.utc)
NOW = at(12)


def _iso(value: datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%S.000Z")


def _record(kind: str, at_s: float, **extra) -> dict:
    stamp = _iso(T0 + timedelta(seconds=at_s))
    return {"type": kind, "sessionId": "s1", "timestamp": stamp, **extra}


def request(at_s: float) -> dict:
    return _record("api-request", at_s)


def reply(at_s: float, model: str = "claude-opus-5-6", **extra) -> dict:
    return _record("assistant", at_s, message={"model": model}, **extra)


def _tail(records: list[dict], complete: bool = True):
    data = "\n".join(json.dumps(r) for r in records).encode()
    return probes._tail_from_bytes(Path("/logs/s1.jsonl"), data, complete, T0)


def _facts(result, row_id: str) -> dict:
    return report._row_detail(by_id(result)[row_id], {})["request_loop"]


@pytest.mark.usefixtures("path_b")
def test_a_worker_row_and_rows_with_one_and_no_terminal_record():
    worker = tail("s-worker", at(11))
    one = tail("s-one", at(11))
    none = tail("s-none", at(11))
    two = tail("s-two", at(11))
    result = classify_all(
        sweep_input(
            NOW,
            orca_rows=[pane_row("D1", at(10))],
            transcripts=[worker, one, none, two],
            tab_map=[
                entry("s-worker", handle="term_w"),
                entry("s-one", pane="p1", handle="term_1"),
                entry("s-two", pane="p2", handle="term_2b"),
                entry("s-two", pane="p3", handle="term_2a"),
            ],
        ),
        make_ctx(NOW),
    )
    got = {
        row: _facts(result, row)
        for row in (
            "orca:D1",
            "transcript:s-one",
            "transcript:s-none",
            "transcript:s-two",
        )
    }
    assert [
        (f["session_id"], f["log_path"], f["terminals"], f["kind"])
        for f in got.values()
    ] == [
        ("s-worker", str(worker.path), ["term_w"], "worker"),
        ("s-one", str(one.path), ["term_1"], "unknown"),
        ("s-none", str(none.path), [], "unknown"),
        ("s-two", str(two.path), ["term_2a", "term_2b"], "unknown"),
    ]


@pytest.mark.usefixtures("path_b")
def test_a_row_without_a_log_has_empty_facts():
    result = classify_all(
        sweep_input(NOW, orca_rows=[pane_row("D1", at(10))]), make_ctx(NOW)
    )
    assert _facts(result, "orca:D1") == {
        "session_id": None,
        "log_path": None,
        "terminals": [],
        "kind": "worker",
        "log_complete": None,
        "first_request_at": None,
        "newest_request_at": None,
        "last_reply_at": None,
        "helper_newest_write_at": None,
        "helpers_complete": False,
        "replaced": None,
    }


def test_log_complete_needs_the_first_byte_or_a_turn_before_the_run():
    requests = [request(100), request(400)]
    assert _tail(requests, complete=True).log_complete is True
    assert _tail([_record("user", 0), *requests], complete=False).log_complete is True
    assert _tail(requests, complete=False).log_complete is False
    side = _record("assistant", 0, isSidechain=True, message={"model": "m"})
    assert _tail([side, *requests], complete=False).log_complete is False
    assert _tail([request(100)], complete=True).log_complete is True


def test_a_log_that_could_not_be_read_is_not_complete(tmp_path):
    missing = probes._transcript(tmp_path / "gone.jsonl", tmp_path)[0]
    assert (missing.readable, missing.log_complete) == (False, None)


def test_a_log_that_changes_under_both_reads_is_not_complete(tmp_path, monkeypatch):
    path = tmp_path / "s1.jsonl"
    path.write_text(json.dumps(_record("user", 0)) + "\n")

    def changed(*args):
        raise probes.ReadFailed("changed while reading")

    monkeypatch.setattr(probes, "_stable", changed)
    read, reason = probes._transcript(path, tmp_path)
    assert (reason, read.log_complete) == ("changed while reading", False)


def test_the_last_reply_is_a_models_own_and_a_later_run_does_not_move_it():
    answered = [reply(10), request(100), request(400)]
    assert _tail(answered).model_reply_ts == T0 + timedelta(seconds=10)
    notice = [_record("user", 0), reply(20, model="<synthetic>")]
    assert _tail(notice).model_reply_ts is None
    assert _tail([reply(10), reply(20, isSidechain=True)]).model_reply_ts == (
        T0 + timedelta(seconds=10)
    )


def _helpers(log: Path, count: int) -> None:
    folder = log.parent / log.stem / "subagents"
    folder.mkdir(parents=True)
    for n in range(count):
        path = folder / f"agent-{n}.jsonl"
        path.write_text("{}\n")
        os.utime(path, (T0.timestamp() + n, T0.timestamp() + n))


def test_twenty_one_helper_logs_are_a_complete_listing(tmp_path):
    log = tmp_path / "s1.jsonl"
    _helpers(log, 21)
    since = T0 - timedelta(hours=1)
    for read in (True, False):
        _, unread, unlisted, newest = probes._helper_request_runs(
            log, tmp_path, since, None, read=read
        )
        assert (unlisted, newest) == (False, T0 + timedelta(seconds=20))
    assert unread == 21


def test_a_failed_listing_is_not_complete(tmp_path, monkeypatch):
    monkeypatch.setattr(probes, "_helper_run_logs", lambda *a: None)
    got = probes._helper_request_runs(tmp_path / "s1.jsonl", tmp_path, T0, None)
    assert got == ((), 0, True, None)


@pytest.mark.parametrize("listing_fails", [False, True])
def test_rows_built_from_log_files_carry_the_facts(world, monkeypatch, listing_fails):  # noqa: F811
    stamp = world.now - timedelta(seconds=2000)
    records = [
        {"type": "user", "sessionId": "s-file", "timestamp": _iso(stamp)},
        {
            "type": "assistant",
            "sessionId": "s-file",
            "timestamp": _iso(stamp + timedelta(seconds=5)),
            "message": {"model": "claude-opus-5-6"},
        },
        {
            "type": "api-request",
            "sessionId": "s-file",
            "timestamp": _iso(stamp + timedelta(seconds=10)),
        },
    ]
    raw = "".join(json.dumps(r) + "\n" for r in records).encode()
    log = world.sweep_root.transcript(session_id="s-file", raw=raw)
    _helpers(log, 21)
    if listing_fails:
        monkeypatch.setattr(probes, "_helper_run_logs", lambda *a: None)
    since = world.now - timedelta(days=400)

    def rows(budget=None) -> list[dict]:
        tails = probes._read_transcripts((world.root,), [], budget, since)
        result = classify_all(
            sweep_input(world.now, transcripts=list(tails)), make_ctx(world.now)
        )
        return [report._row_detail(c, {})["request_loop"] for c in result.rows]

    (got,) = rows()
    assert got["log_complete"] is True
    assert got["helpers_complete"] is not listing_fails
    assert got["helper_newest_write_at"] == (
        None if listing_fails else (T0 + timedelta(seconds=20)).isoformat()
    )
    assert got["last_reply_at"] == (stamp + timedelta(seconds=5)).isoformat()
    assert got["first_request_at"] == (stamp + timedelta(seconds=10)).isoformat()

    class Spent:
        def spent(self):
            return True

        def budget_reason(self):
            return "time budget spent"

    assert rows(Spent()) == []  # out of time: the log is skipped, so no row


@pytest.mark.usefixtures("path_b")
def test_a_newer_request_changes_no_watched_value():
    """Two scans 300 s apart of one hung session: only the sender's own field moves."""

    def scan(last_s: int):
        records = [_record("user", 0)]
        records += [request(at_s) for at_s in range(100, last_s + 1, 300)]
        log = replace(_tail(records), session_id="s1")
        now = T0 + timedelta(seconds=last_s + 60)
        ctx = make_ctx(now, window=6 * HOUR)
        result = classify_all(sweep_input(now, transcripts=[log]), ctx)
        return (
            report._row_detail(by_id(result)["transcript:s1"], {}),
            contract.fingerprint(report.to_json(result, ctx, "")),
        )

    (first, print_one), (second, print_two) = scan(1000), scan(1300)
    retry = (first["dimensions"]["retry"], second["dimensions"]["retry"])
    assert retry == ("hung", "hung")
    assert print_one == print_two
    assert first["request_loop"] != second["request_loop"]
    assert first["dimensions"] == second["dimensions"]
    assert _retry_of(first["dimensions"]) == _retry_of(second["dimensions"])
    watched = (*contract.WATCH_CONSUMED_FIELDS, *contract.QUIET_FINGERPRINT_FIELDS)
    assert not [p for p in watched if "request_loop" in p]


@pytest.mark.usefixtures("path_b")
def test_every_sender_path_is_in_the_row_detail():
    result = classify_all(
        sweep_input(NOW, transcripts=[tail("s1", at(11))]), make_ctx(NOW)
    )
    facts = _facts(result, "transcript:s1")
    assert [p.rsplit(".", 1)[1] for p in contract.UNSTICK_CONSUMED_FIELDS] == list(
        facts
    )


@pytest.mark.usefixtures("path_b")
def test_a_replaced_attempt_is_published_as_replaced():
    """P6: a later attempt of the same Task, or a retry link, marks the older one."""
    old = pane_row("D1", at(9), task_id="t1")
    later = pane_row("D2", at(10), task_id="t1", join="p9")
    linked = pane_row("D3", at(8), task_id="t3", join="p8")
    retry = pane_row("D4", at(11), task_id="t4", join="p7", retry_of_dispatch="D3")
    unshown = pane_row("D5", None, join="p6")

    def replaced_of(rows: list) -> dict:
        result = classify_all(sweep_input(NOW, orca_rows=rows), make_ctx(NOW))
        return {
            o.dispatch: _facts(result, f"orca:{o.dispatch}")["replaced"] for o in rows
        }

    read = [old, later, linked, retry]
    assert replaced_of(read) == {"D1": True, "D2": False, "D3": True, "D4": False}
    # an unread attempt of another Task changes nothing
    other = pane_row("D5", None, join="p6", task_id="t9")
    assert replaced_of([*read, other])["D2"] is False
    # an unread attempt of the same Task: which one is newer is not known
    assert replaced_of([*read, replace(other, task_id="t4")])["D4"] is None
    # an attempt with no Task id at all: "not replaced" can no longer be claimed
    assert replaced_of([*read, unshown])["D2"] is None


@pytest.mark.usefixtures("path_b")
def test_a_log_row_is_unsure_only_for_an_unread_attempt_at_its_terminal():
    log = tail("s-one", at(11))

    def replaced_of(*rows) -> object:
        inp = sweep_input(
            NOW,
            transcripts=[log],
            tab_map=[entry("s-one", handle="term_1")],
            orca_rows=list(rows),
        )
        return _facts(classify_all(inp, make_ctx(NOW)), "transcript:s-one")["replaced"]

    unread = pane_row("D9", None, join="p9", task_id="t9", listed_terminal="term_9")
    assert replaced_of() is False
    assert replaced_of(unread) is False
    assert replaced_of(replace(unread, listed_terminal="term_1")) is None
    assert replaced_of(replace(unread, task_id=None)) is None


def test_partly_read_terminal_records_publish_no_terminal():
    inp = sweep_input(
        NOW,
        transcripts=[tail("s-one", at(11))],
        tab_map=[entry("s-one", handle="term_1")],
        sources=(SourceCoverage("ccsession orca-tabs", "unscanned", None, "bad file"),),
    )
    result = classify_all(inp, make_ctx(NOW))
    assert _facts(result, "transcript:s-one")["terminals"] == []


def test_a_reply_that_holds_a_line_separator_still_counts():
    """A raw U+2028 cuts a record into pieces; the whole record is still the reply."""
    said = reply(20)
    said["message"]["content"] = "one two"
    line = json.dumps(said, ensure_ascii=False).encode()
    data = json.dumps(_record("user", 0)).encode() + b"\n" + line
    read = probes._tail_from_bytes(Path("/logs/s1.jsonl"), data, True, T0)
    assert read.model_reply_ts == T0 + timedelta(seconds=20)

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-protected-states.md ---
# Task 3: where each protected state of P6 comes from

Line numbers are those of the changed files. `report.py`, `classify.py` and `probes.py` are in `src/superclaude/cli/sweep/`.

Row kinds the sweep publishes: `worker` (built from an Orca assignment) and `unknown` (built from a session log). The sweep cannot tell a coordinator from data it already has, so there is no `coordinator` value.

An `unknown` row may still be a worker's log that could not be tied to its attempt, so its `detail.request_loop.replaced` is false only when the attempt list is whole, no join was declined for the log and no attempt with a skipped detail read sits at its terminal (`classify.py:1440`); null otherwise.

| State | `worker` rows | `unknown` rows |
|---|---|---|
| Waits on a person | `rows[].waiting_kind` (`report.py:1354`), from `classify.py:395` and `classify.py:420` | same field, from `classify.py:420` |
| Permission prompt | `waiting_kind` from the Orca wait signal (`classify.py:395`) | no source; excluded by P5: a permission dialog shows no busy status line (`tests/asks/fixtures/decide_screen/permission-prompt.json`) |
| Open ask | no mark is set when the row holds one (`classify.py:731`); unknown ask coverage is in `ask_coverage.unknown_rows` (`report.py:1216`), excluded by Task 4 | same |
| Settled attempt | `detail.dimensions.lifecycle` (`report.py:1054`, `classify.py:1176`); a candidate must read `running` | no lifecycle; `replaced` false only means no listed attempt is seen behind the log (`classify.py:1313`, `classify.py:1440`), with the gaps named below the table |
| Replaced attempt | `detail.request_loop.replaced` (`classify.py:1329`), from the Task id of the worker list row, the retry link and the start times (`probes.py:757`); null when the list is not whole, or an attempt of the same Task has no detail read | the same field, under the rule above |
| Declared wait or sleep | no field; a tool call writes an `assistant` record, which ends the request run (`_RequestRunTracker.feed` in `probes.py`), so P4 excludes it | same |

Can a replaced attempt still read `running`? Yes: lifecycle comes only from the attempt's own outcome (`classify.py:1176`), so a lost attempt with no outcome report reads `running` after a later one started. That is why the field `replaced` was added.

A skipped detail read of an unrelated finished attempt does not blank the field: the sweep skips such reads on almost every scan on this machine.

Not seen by that field, so it can read false although the session is superseded:

- A worker session resumed in another terminal pane. It is no longer linked to its old attempt. Nothing in this task or in the planned proof excludes it: the session can be busy and can show the loop. This is an open limit.
- A retry made as a new Task with no link to the old one (the contract's normal retry). The contract allows the new Task only after the old attempt reported or was lost; a lost or ended session shows no busy status line, so P5 stops the sender on the old session.
- An attempt the sweep dropped before classifying because its worktree is gone or outside the project.

## Candidates by kind

- `worker`: can be a candidate only with `lifecycle` `running` and `replaced` false.
- `unknown`: can be a candidate only with `replaced` false and exactly one recorded terminal.
- Pull request and inbox rows carry no `request_loop` and are never candidates.

`terminals` is published empty when the terminal records were only partly read.

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t3-tests.md ---
# Task 3 test run

Command: `uv run pytest tests/sweep tests/coord_watch tests/skills/test_decide_pipeline_suite.py -q`

Result line: `2512 passed, 1 warning in 42.11s`

Lint with ruff: passed.

`retry_of` and the constants of `src/superclaude/cli/sweep/models.py` were not edited.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F4.2 ac=T3.AC4: a log no longer linked to its old attempt reads not replaced while the text said false rules out an attempt behind the log
F5.1 ac=T3.AC4: the comment on the replaced field said null for a row built from a log, which can be false
F5.2 ac=T3.AC1: a record cut at a raw line separator was not counted for the last model reply or the turn times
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
