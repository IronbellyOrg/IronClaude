30d3cae4d27d45b2842d49127387a12039f8760c
Review one task for spec compliance.

Task brief: 
## Task 3: Mark rows stuck in a request loop, publish the mark as a compared field, and wake once

Depends on: Task 2

Covers: REQ-1264001, REQ-1264003, REQ-1264005, REQ-1264006

In `src/superclaude/cli/sweep/classify.py` add one pure function that decides the retry state of a row from fixed rules, with every threshold a named constant, and a field `retry` with default `none` on `SessionRow` (`src/superclaude/cli/sweep/models.py:333`). The two row constructions (`classify.py:1246` and `:1285`) copy the log's `request_run` and `helper_request_runs` onto two new `SessionRow` fields of the same names (M-03). `retry` is set with `replace` in the loop after `classify()`, from the `waiting_kind` that `classify()` returned before the doubtful-row override clears it (M-03). The report text uses the two run fields, and the JSON never publishes them (M-03). The values are `none`, `hung` and `helper_hung`.

A log is hung at scan time when all of these hold. Its current run holds at least `REQUEST_RUN_MIN` (2) request records. The scan time minus the timestamp of the run's first record is at least `REQUEST_RUN_AGE_S` (900 seconds). The scan time minus the timestamp of the run's newest record is at most `REQUEST_GAP_MAX_S` (420 seconds), so a session that sat idle after an interrupted request is not marked. The row has no open ask and no person or permission prompt (`waiting_kind` is None), and its lifecycle is not settled. A row whose own log is hung gets `hung`; otherwise a row with at least one hung helper log gets `helper_hung`. A helper log counts only when the parent's own log holds no record newer than that helper's newest request record; a parent that wrote since has moved on. Limits, each printed in the report section: a hang that writes no second request record is not detected (one request that never ends and is never retried); a loop shorter than 900 seconds is never marked; a session that died inside a loop can stay marked for up to 420 seconds after its last record; a background helper that hangs while its parent keeps working is not marked; a second hung helper under a row already `helper_hung` causes no second wake. The report section prints four more limits (M-05). A client that retries more than 420 seconds apart is never marked (M-05). A session with an open ask is never marked, however old the ask is (M-05). A settled worker that was resumed and hangs is never marked (M-05). A helper's mark can clear and return when its parent writes any record, and that can give extra wakes (M-05). The report also prints these wake limits (M-02). The watcher wakes for the mark when it appears on a row it reads in full and already holds unmarked and is still there at a second scan at least 240 seconds later (M-02) (R3-1). A mark that clears before that second scan wakes nobody (M-02). A row already marked when it is first recorded (the first scan of a new watcher state, a worker row that joins silently, a held row that is promoted) gets no wake of its own for the mark (M-02). A worker row that is still hung and turns live but silent after 45 minutes without a reply wakes once more (M-02). Rows in these cases still appear in the report section (M-02). A turn the client ended itself is never marked, because its assistant notice empties the run. A slow healthy reply is never marked, because it writes one request record.

The row keeps its class and rule; no class is added to `CLASSES` (`models.py:135`) and no note is added. In `src/superclaude/cli/sweep/report.py` publish the value as `rows[].detail.dimensions.retry` beside `progress` (`report.py:941-946`; the rows built at `:981` and `:1015` publish `none`), and add a short report section that lists the marked rows with the count of request records, the age of the first and of the newest one, every hung helper log by file name, the limits above, and this sentence in plain words: on this machine 4 of 9 such loops got a reply by themselves within 24 minutes, so a mark is a request to look and not proof that the session needs help. The ages and the count are printed in the report text only, never in the JSON, so an unchanged incident leaves the published value unchanged from scan to scan. Add the path `rows[].detail.dimensions.retry` to `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py:50`; `QUIET_FINGERPRINT_FIELDS` follows from it.

The change watcher compares a fixed field list that holds no notes, so the mark must be one of its fields. In `src/superclaude/cli/coord_watch/observation.py` add `retry: str = "none"` to `Row`, read it where `progress` is read (`_progress_of`, line 212, and its use at line 236), add `"retry"` to `FINGERPRINT_FIELDS` (line 106) and to `Row.fields()` (line 157), and make `_stored` (line 514) return `none` for a stored record that has no `retry` key, the same way it treats `progress`. A baseline written before this change therefore differs from no unmarked row. `src/superclaude/cli/coord_watch/changes.py` is not edited. A row with a note the watcher lists as unread (today every row whose `person_started` is True carries the "origin not proved" note, `src/superclaude/cli/sweep/classify.py:1084-1085`) is shown in the report section only and wakes nobody; the section prints how many marked rows are in that state.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` has one named case each for: a confirmed loop (`hung`); the `silent` capture of Task 1 scanned 900 seconds or more after its first request record and at most 420 seconds after its newest (`hung`), scanned under 900 seconds after its first (`none`), and scanned more than 420 seconds after its newest (`none`); the `error` and `slow` captures (`none`); two request records hours apart with nothing between them (`none`); a single request record of any age (`none`); a loop that ended in a reply and one that ended in the `<synthetic>` notice (`none`); a run emptied by an interrupt notice or a typed `continue` (`none`); an open ask, or a person or permission prompt (`none`); a settled row (`none`); a worker row, a person-started row and a row whose `person_started` is unknown (all `hung` on the same evidence); a hung helper under a silent parent (`helper_hung`); a hung helper under a parent that wrote since (`none`); two hung helpers, both listed in the report section; unrelated bookkeeping records between the request records (still `hung`).
- `tests/coord_watch/test_observation.py` gains cases showing `retry` is read from the sweep payload, is in `fields()`, and that `diff_fields` of a stored record without a `retry` key against a row with `retry` `none` is empty.
- `tests/coord_watch/test_changes.py` gains a case where `retry` goes from `none` to `hung` on a row in two observations at least `HYSTERESIS_S` apart and exactly one change is produced, a case where it stays `hung` in later observations and no change is produced, and one case whose payload comes from `classify_all` and `report.to_json`: a worker row that becomes `hung` gives exactly one change, and a row with `person_started` True that becomes `hung` appears in the report section and gives no change.
- `tests/sweep/test_quiet_publication.py` gains a case where two scans of an unchanged incident, taken minutes apart and with a different number of unread helper logs, above zero both times, have the same fingerprint, so the second publishes no new report pair (M-04); `tests/sweep/test_watch_contract.py` pins the new path against `report.to_json`.
- `tests/sweep/test_classify.py` and `tests/sweep/test_report.py` pass; the nine classes are unchanged, and the exact-key pins of the published row in `tests/sweep/test_cli_contract.py` and `tests/sweep/test_report.py` are updated for the one new key `retry` and nothing else.
- A test asserts that a scan with a marked row starts no process beyond those of the same scan unmarked (the fake runner records the same calls), and writes only the sweep's own report and state files.
- `./artifacts/t3-sweep-duration.md` records the sweep job's `duration_s` values found in the engine state on this host before the change (or the words `no engine state on this host`), and the result of a test that scans a fixture of 30 sessions with 20 helper logs each inside the sweep's existing time limit.
(AC ids: T3.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-040844`. The section "Hang test of 2026-12-25 and the Decide answer" in `./source.md` says why: Claude Code 2.1.358 writes no retry record for the reproduced hangs, so detection counts `api-request` records instead.
- Detection and reporting only. No task presses Escape, types into a terminal, starts a Claude Code process, adds an engine job, or changes a line of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`. The three owner questions (may a program press Escape in a busy session; are sessions a person started acted on or only reported; who sends) stay open and gate nothing in this plan. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Detection is read-only and lives in the existing sweep job. It adds no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted. Detection reads only these fixed fields of a record: `type`, `timestamp`, `sessionId`, `isSidechain`, and `message.model` of an assistant record. No message text, error text or request content is read or stored.
- Words used below. A request record is a log record whose `type` is `api-request` and whose `timestamp` parses. A record ends a run when its `type` is `assistant` or `user`, whatever it holds (a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge); in a session log a record with `isSidechain` true ends nothing, in a helper log every such record counts. The current run of a log is the request records after the newest record that ends a run, cut again at every gap longer than `REQUEST_GAP_MAX_S` (420 seconds): a request record that follows the one before it by more than that starts the run anew with itself as the first record. A reply is an assistant record whose `message.model` is not `<synthetic>`.
- The numbers come from measurements: attempts of a never-answered request are 305 to 341 seconds apart; a read-only recount that reads whole lines (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt`) gave 9 marks and 0 false marks under the rule below (M-01). Task 1 reruns the count, and its outputs are the figures of record (M-01).
- A mark is a request to look, never proof that a session needs help: 4 of the 9 marked loops got a real reply by themselves after 15 to 24 minutes.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.
Start sha: 30d3cae4d27d45b2842d49127387a12039f8760c
Diff against the start snapshot: 
git diff 30d3cae4d27d45b2842d49127387a12039f8760c <snapshot of the working tree, untracked files included> -- <the files this task touched>. Files are under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ ; read the current files at their absolute paths.

diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md
new file mode 100644
index 000000000..9107632d7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md
@@ -0,0 +1,32 @@
+# Task 3: how long the sweep job takes, and what the helper log read adds
+
+## Sweep job durations in the engine state on this host, before the change
+
+Read on 2026-12-25 from the two `sweep/state.json` files under
+`/home/coder/.local/state/superclaude/engine/<root-key>/`. The engine that wrote them is the
+installed one, which does not hold this branch's change. `duration_s` is `finished_at` minus
+`started_at`, the same way `src/superclaude/cli/engine/worker.py` (`_summary`) computes it.
+
+| Root key (first 8) | status | reason_code | started_at | finished_at | duration_s |
+|---|---|---|---|---|---|
+| 3c97a012 | degraded | coverage_incomplete | 2026-12-25T09:04:02Z | 2026-12-25T09:05:33Z | 91.0 |
+| e2430b75 | success | none | 2026-12-25T09:02:02Z | 2026-12-25T09:02:07Z | 5.0 |
+
+Each state file holds only the last run, so these are two values, not a series.
+
+The first row matters: on that checkout the sweep already ran into its own time limit of 90
+seconds (`Budget.total_s` in `src/superclaude/cli/sweep/probes.py`) before this change, and ended
+with incomplete coverage. The helper log read uses the same limit and adds no time to it. When
+the limit is reached, helper logs are counted as not read and the `helper logs` source row says
+so; a session whose helper logs were not read cannot get the value `helper_hung`.
+
+## Fixture scan: 30 sessions with 20 helper logs each
+
+Test: `tests/sweep/test_api_retry.py::test_thirty_sessions_with_twenty_helper_logs_each_are_read_inside_the_time_limit`.
+It reads 30 session logs and their 600 helper logs with the sweep's own `Budget()` (90 seconds)
+and asserts the limit was not reached, all 30 logs came back, each with 20 helper runs, and no
+`helper logs` source row was written.
+
+Result on this host, 2026-12-25: passed; the test call took 0.11 seconds (`pytest --durations`).
+Each session log holds one record and each helper log two, so this measures the listing and opening of 630 files, not
+the reading of large logs; each helper log read is capped by the limits of Task 2.
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index fbd577850..e69a0c749 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -30,15 +30,15 @@ from superclaude.cli.sweep import classify
 from superclaude.cli.sweep.classify import (
     NOTE_CONTRACT_UNREADABLE,
     NOTE_EXITED_UNREADABLE,
-    NOTE_INCONSISTENT,
-    NOTE_ORCA_NOT_OBSERVED,
-    NOTE_TRANSCRIPT_UNREADABLE,
 )
 from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
 from superclaude.cli.sweep.models import (
     JSON_SCHEMA_VERSION,
     PROGRESS_ADVANCING,
     PROGRESS_QUIET,
+    RETRY_HELPER_HUNG,
+    RETRY_HUNG,
+    RETRY_NONE,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
 )
@@ -86,20 +86,10 @@ def source_of(row_id: str) -> str:
 
 
 # A row note that says the row was not read completely (section 6.3, rule 1): the five named
-# constants and every ``NOTE_ORIGIN_*`` value of the classifier. For a settled row ``_unread_rows``
+# constants and every ``NOTE_ORIGIN_*`` value of the classifier, kept in ``classify.UNREAD_NOTES``
+# (issue 1264: the sweep counts marked rows with such a note). For a settled row ``_unread_rows``
 # sets two of them aside by exact text (issue 1443).
-UNREAD_NOTES = (
-    NOTE_CONTRACT_UNREADABLE,
-    NOTE_TRANSCRIPT_UNREADABLE,
-    NOTE_INCONSISTENT,
-    NOTE_EXITED_UNREADABLE,
-    NOTE_ORCA_NOT_OBSERVED,
-    *(
-        value
-        for name, value in sorted(vars(classify).items())
-        if name.startswith("NOTE_ORIGIN_") and isinstance(value, str)
-    ),
-)
+UNREAD_NOTES = classify.UNREAD_NOTES
 CUT_SHOW_REASONS = (SHOW_CAP_REASON, TIME_BUDGET_REASON)
 TERMINAL_ASK = "terminal_ask"
 # The fields whose change the detector looks at (section 6.2, "in fingerprint").
@@ -111,6 +101,7 @@ FINGERPRINT_FIELDS = (
     "person_started",
     "result",
     "progress",
+    "retry",
 )
 # The fields that move when a finished worker's worktree is removed (issue 1443): its row becomes
 # "could not determine", or live but silent with quiet progress when Orca still calls the worker live
@@ -141,6 +132,9 @@ class Row:
     # ``detail.dimensions.progress`` of the sweep row (issue 1599). A payload without it reads as
     # ``advancing``, so a sweep that does not publish it never produces a change.
     progress: str = PROGRESS_ADVANCING
+    # ``detail.dimensions.retry`` of the sweep row (issue 1264): ``hung`` or ``helper_hung`` when the
+    # sweep marked a loop of repeated model requests with no reply. Anything else reads as ``none``.
+    retry: str = RETRY_NONE
     # ``detail.dimensions.lifecycle`` is ``settled``. Stored in the baseline and snapshot records, but
     # not in ``fields()`` or the fingerprint: ``changes._own_work`` reads it (issue 1599).
     settled: bool = False
@@ -163,6 +157,7 @@ class Row:
             "person_started": self.person_started,
             "result": self.result,
             "progress": self.progress,
+            "retry": self.retry,
         }
 
 
@@ -214,6 +209,11 @@ def _progress_of(dims: object) -> str:
     return PROGRESS_QUIET if value == PROGRESS_QUIET else PROGRESS_ADVANCING
 
 
+def _retry_of(dims: object) -> str:
+    value = dims.get("retry") if isinstance(dims, dict) else None
+    return value if value in (RETRY_HUNG, RETRY_HELPER_HUNG) else RETRY_NONE
+
+
 def _parse_row(raw: object) -> dict[str, Any] | None:
     """The fields of one JSON row, or None when the row is malformed."""
     if not isinstance(raw, dict):
@@ -234,6 +234,9 @@ def _parse_row(raw: object) -> dict[str, Any] | None:
         "lifecycle": dims.get("lifecycle") if isinstance(dims, dict) else None,
         # anything but ``quiet`` reads as ``advancing`` (no change), so it is not in the validity clause
         "progress": _progress_of(dims),
+        "retry": _retry_of(
+            dims
+        ),  # like ``progress``: an absent or odd value is no mark
         "notes": notes,
     }
     ok = (
@@ -475,6 +478,7 @@ def observe(
                 cleaned=r["row_id"] in cleaned,
                 waived=r["row_id"] in waived,
                 progress=r["progress"],
+                retry=r["retry"],
                 settled=r["lifecycle"] == SETTLED,
             )
             for r in rows
@@ -512,9 +516,12 @@ def diff_fields(record: dict[str, Any], row: Row) -> list[str]:
 
 
 def _stored(record: dict[str, Any], name: str) -> Any:
-    """A stored field; a record written before ``progress`` existed reads as ``advancing`` (issue 1599)."""
+    """A stored field; a record written before ``progress`` existed reads as ``advancing`` (issue 1599),
+    and one written before ``retry`` existed as ``none`` (issue 1264)."""
     if name == "progress":
         return record.get(name, PROGRESS_ADVANCING)
+    if name == "retry":
+        return record.get(name, RETRY_NONE)
     return record.get(name)
 
 
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index d8014a4e1..6f362e494 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -20,6 +20,12 @@ from .models import (
     PROGRESS_QUIET,
     PROGRESS_UNKNOWN,
     QUIET_AFTER_S,
+    REQUEST_GAP_MAX_S,
+    REQUEST_RUN_AGE_S,
+    REQUEST_RUN_MIN,
+    RETRY_HELPER_HUNG,
+    RETRY_HUNG,
+    RETRY_NONE,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
     WC4_KEYS,
@@ -28,6 +34,7 @@ from .models import (
     ContractRecord,
     OrcaObservation,
     PackageRecord,
+    RequestRun,
     SafeToClose,
     SessionRow,
     SourceCoverage,
@@ -135,6 +142,23 @@ _GATE_LINE = re.compile(
 # ---------------------------------------------------------------------------
 
 
+# A row note that says the row was not read completely (the change watcher's section 6.3, rule 1):
+# the five named constants and every ``NOTE_ORIGIN_*`` value. ``coord_watch.observation`` reads this
+# tuple; ``classify_all`` uses it to count marked rows whose mark wakes nobody (issue 1264).
+UNREAD_NOTES = (
+    NOTE_CONTRACT_UNREADABLE,
+    NOTE_TRANSCRIPT_UNREADABLE,
+    NOTE_INCONSISTENT,
+    NOTE_EXITED_UNREADABLE,
+    NOTE_ORCA_NOT_OBSERVED,
+    *(
+        value
+        for name, value in sorted(globals().items())
+        if name.startswith("NOTE_ORIGIN_") and isinstance(value, str)
+    ),
+)
+
+
 def _settled(orca: OrcaObservation | None) -> bool:
     # ``stopped`` is an Orca outcome only, never a contract worker_status (issue 1699)
     return orca is not None and orca.outcome in (*_SETTLED_OUTCOMES, "stopped")
@@ -674,6 +698,38 @@ def classify(row: SessionRow, ctx: SweepContext) -> Classification:
     return result
 
 
+def _run_hung(run: RequestRun, now: datetime) -> bool:
+    """A loop of repeated model requests with no reply: old enough, and still going."""
+    return (
+        run.count >= REQUEST_RUN_MIN
+        and (now - run.first_ts).total_seconds() >= REQUEST_RUN_AGE_S
+        and (now - run.newest_ts).total_seconds() <= REQUEST_GAP_MAX_S
+    )
+
+
+def hung_helpers(row: SessionRow, now: datetime) -> tuple[RequestRun, ...]:
+    """The row's hung helper logs; one counts only while the session's own log is not newer."""
+    last = row.last_activity
+    return tuple(
+        run
+        for run in row.helper_request_runs
+        if _run_hung(run, now) and (last is None or last <= run.newest_ts)
+    )
+
+
+def retry_of(row: SessionRow, waiting_kind: str | None, now: datetime) -> str:
+    """``RETRY_*`` of a row (issue 1264): pure, from the request runs read off its logs.
+
+    Never marked: a row that waits on a person (``waiting_kind``), has an open ask, or is settled.
+    The mark is a request to look, never proof that the session needs help.
+    """
+    if waiting_kind is not None or row.asks or row.lifecycle == "settled":
+        return RETRY_NONE
+    if row.request_run is not None and _run_hung(row.request_run, now):
+        return RETRY_HUNG
+    return RETRY_HELPER_HUNG if hung_helpers(row, now) else RETRY_NONE
+
+
 def policy_of(row: SessionRow) -> str | None:
     """``"frozen"`` or None, independent of the class (GQ-96)."""
     contract = row.contract
@@ -1263,6 +1319,8 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             if tail is not None
             else False,
             transcript_folder=tail.launch_folder if tail is not None else None,
+            request_run=tail.request_run if tail is not None else None,
+            helper_request_runs=tail.helper_request_runs if tail is not None else (),
         )
         forced = list(joins.forced.get(o.dispatch, ()))
         if o.dispatch in conflicts:
@@ -1299,6 +1357,8 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             ask_coverage_unknown=tail.ask_coverage_unknown and not excluded,
             ask_coverage_excluded=excluded,
             transcript_folder=tail.launch_folder,
+            request_run=tail.request_run,
+            helper_request_runs=tail.helper_request_runs,
         )
         flags = _source_flags(inp.sources, None, tail.path)
         built.append((row, notes, flags, source))
@@ -1317,6 +1377,9 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
     classified: list[ClassifiedRow] = []
     for row, info, forced, source in sorted(built, key=lambda b: b[0].row_id):
         cls = classify(row, clock)
+        # Issue 1264: from the ``waiting_kind`` the rules gave, before a forced note clears it.
+        row = replace(row, helper_request_runs=hung_helpers(row, clock.now))
+        row = replace(row, retry=retry_of(row, cls.waiting_kind, clock.now))
         by_log = _by_log(cls, row, clock)
         doubtful = bool(forced)  # keeps progress ``unknown`` (issue 1599)
         if row.orca is None:
@@ -1368,6 +1431,14 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
         # not scanned" (report.py header and "What I could not determine"); make it
         # conditional when remote hosts are scanned.
         "total_is_lower_bound": True,
+        # Issue 1264, report text only: marked rows the change watcher does not read in full
+        # because of a note, so the mark on them wakes nobody.
+        "retry_unread": tuple(
+            c.row.row_id
+            for c in classified
+            if c.row.retry != RETRY_NONE
+            and any(note.startswith(UNREAD_NOTES) for note in c.classification.notes)
+        ),
     }
     return SweepResult(
         rows=tuple(classified),
diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index c8d7efd5c..c5e9da5bf 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -62,6 +62,7 @@ WATCH_CONSUMED_FIELDS = (
     "rows[].notes",
     "rows[].detail.dimensions.result",
     "rows[].detail.dimensions.progress",  # a row going quiet must publish a report (issue 1599)
+    "rows[].detail.dimensions.retry",  # the request-loop mark the watcher compares (issue 1264)
     "sources[].name",
     "sources[].unscanned",
     "ask_coverage.complete",
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 0ac811d21..f56d501e1 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -284,6 +284,16 @@ class AskEvidence:
 # Issue 1264: attempts of a never-answered model request were 305 to 341 seconds apart in the
 # hang capture; a longer gap between two request records starts a new run.
 REQUEST_GAP_MAX_S = 420
+# Issue 1264: a log is hung when its current run holds at least ``REQUEST_RUN_MIN`` request
+# records, the first at least ``REQUEST_RUN_AGE_S`` old and the newest at most
+# ``REQUEST_GAP_MAX_S`` old (``classify.retry_of``).
+REQUEST_RUN_MIN = 2
+REQUEST_RUN_AGE_S = 900
+RETRY_NONE = "none"
+RETRY_HUNG = "hung"  # the session's own log is in a request loop
+RETRY_HELPER_HUNG = (
+    "helper_hung"  # a helper log is, and the session wrote nothing since
+)
 
 
 @dataclass(frozen=True)
@@ -388,6 +398,13 @@ class SessionRow:
     last_reply: datetime | None = None
     # Issue 1699: the turn ended then with nothing pending and no helper log is newer; else None.
     turn_ended: datetime | None = None
+    # Issue 1264: ``RETRY_*``, set by ``classify_all`` (``classify.retry_of``). A request to look,
+    # never proof of a stall.
+    retry: str = RETRY_NONE
+    # Issue 1264, report text only, never JSON: the current run of the session's own log, and the
+    # helper runs. After ``classify_all`` the second holds only the helper logs that count as hung.
+    request_run: RequestRun | None = None
+    helper_request_runs: tuple[RequestRun, ...] = ()
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index f6015c087..1a5cf03a4 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -34,7 +34,8 @@ transcript sources). The ask relay reads it instead of the report text.
 JSON v1 key ``rows[].detail`` (issue 706, additive): ``worktree_path``, ``branch``, ``origin_repo``,
 ``links`` (``issue`` read from the branch name, ``pull_request`` always null), ``dimensions``
 (``lifecycle``, ``health``, ``result``, ``freshness``, ``progress``: issue 1599, ``advancing``,
-``quiet`` or ``unknown`` for a worker row, null for a pull request or inbox row), ``summary``, ``recommendation`` (the
+``quiet`` or ``unknown`` for a worker row, null for a pull request or inbox row; ``retry``: issue 1264,
+``none``, ``hung`` or ``helper_hung``, always ``none`` for a pull request or inbox row), ``summary``, ``recommendation`` (the
 report's own "Next inspection" sentence for the row's rule, tagged ``derived``) and
 ``source``; each ``worktrees[]`` entry also gains ``branch`` and ``origin_repo``.
 """
@@ -57,10 +58,15 @@ from .models import (
     JSON_SCHEMA_VERSION,
     PR_ROW_CLASS,
     PR_ROW_RULE,
+    REQUEST_GAP_MAX_S,
+    REQUEST_RUN_AGE_S,
+    REQUEST_RUN_MIN,
+    RETRY_NONE,
     SCAN_CAP_REASON,
     ClassifiedRow,
     InboxMessage,
     PullRequest,
+    RequestRun,
     SourceCoverage,
     SweepContext,
     SweepResult,
@@ -677,7 +683,96 @@ def _dimension_cells(r: ClassifiedRow) -> tuple[str, ...]:
     )
 
 
+REQUEST_LOOP_HEADING = "### Sessions in a request loop ({n})"
+REQUEST_LOOP_LINE = (
+    "These sessions show a loop of repeated model requests with no reply between them "
+    f"(at least {REQUEST_RUN_MIN} requests, the first at least {REQUEST_RUN_AGE_S} seconds ago, the "
+    f"newest at most {REQUEST_GAP_MAX_S} seconds ago), in their own log or in a helper log. On this "
+    "machine 4 of 9 such loops got a reply by themselves within 24 minutes, so a mark is a "
+    "request to look and not proof that the session needs help."
+)
+REQUEST_LOOP_UNREAD = (
+    "Marked rows with a note the change watcher lists as unread (shown here only, they wake "
+    "nobody): {n}"
+)
+REQUEST_LOOP_LIMITS = (
+    "A hang that writes no second request record is not detected (one request that never ends "
+    "and is never retried).",
+    f"A loop shorter than {REQUEST_RUN_AGE_S} seconds is never marked.",
+    f"A session that died inside a loop can stay marked for up to {REQUEST_GAP_MAX_S} seconds "
+    "after its last record.",
+    "A background helper that hangs while its parent keeps working is not marked.",
+    "A second hung helper under a row already marked helper_hung causes no second wake.",
+    f"A client that retries more than {REQUEST_GAP_MAX_S} seconds apart is never marked.",
+    "A session with an open ask is never marked, however old the ask is.",
+    "A settled worker that was resumed and hangs is never marked.",
+    "A helper's mark can clear and return when its parent writes any record, and that can give "
+    "extra wakes.",
+    "A run whose first record lies before the bytes the sweep read (a log above 4 MiB is read "
+    "from its end) looks younger than it is.",
+    "The change watcher wakes for the mark when it appears on a row it reads in full and already "
+    "holds unmarked, and is still there at a second scan at least 240 seconds later.",
+    "A mark that clears before that second scan wakes nobody.",
+    "A row already marked when it is first recorded (the first scan of a new watcher state, a "
+    "worker row that joins silently, a held row that is promoted) gets no wake of its own for "
+    "the mark.",
+    "A worker row that is still hung and turns live but silent after 45 minutes without a reply "
+    "wakes once more.",
+    "Rows in these cases still appear in this section.",
+)
+
+
+def _run_text(run: RequestRun, now: datetime) -> str:
+    first = _age_text(int((now - run.first_ts).total_seconds()))
+    newest = _age_text(int((now - run.newest_ts).total_seconds()))
+    return f"{run.count} requests, first {first} ago, newest {newest} ago"
+
+
+def _request_loops(result: SweepResult, ctx: SweepContext) -> list[str]:
+    """The marked rows of issue 1264, or nothing when no row is marked.
+
+    The count and the ages are report text only: the JSON holds the value alone, so an unchanged
+    incident publishes the same value from scan to scan.
+    """
+    rows = sorted(
+        (r for r in result.rows if r.row.retry != RETRY_NONE),
+        key=lambda r: r.row.row_id,
+    )
+    if not rows:
+        return []
+    now = _age_now(result, ctx)
+    body = [
+        (
+            r.row.row_id,
+            r.row.retry,
+            _run_text(r.row.request_run, now) if r.row.request_run else "",
+            "; ".join(
+                f"{h.log} ({_run_text(h, now)})" for h in r.row.helper_request_runs
+            ),
+        )
+        for r in rows
+    ]
+    unread = result.summary.get("retry_unread", ())
+    return [
+        "",
+        REQUEST_LOOP_HEADING.format(n=len(rows)),
+        "",
+        REQUEST_LOOP_LINE,
+        "",
+        _table(("ID", "Retry", "Own log", "Hung helper logs"), body),
+        "",
+        REQUEST_LOOP_UNREAD.format(n=len(unread)),  # type: ignore[arg-type]
+        "",
+        "Limits of this mark:",
+        *(f"- {line}" for line in REQUEST_LOOP_LIMITS),
+    ]
+
+
 def _sessions(result: SweepResult, ctx: SweepContext) -> str:
+    return "\n".join([_sessions_table(result, ctx), *_request_loops(result, ctx)])
+
+
+def _sessions_table(result: SweepResult, ctx: SweepContext) -> str:
     rows = sorted(
         (r for r in result.rows if r.classification.class_name != _IDLE),
         key=lambda r: r.row.row_id,
@@ -944,6 +1039,7 @@ def _row_detail(
             "result": r.row.result,
             "freshness": r.row.freshness,
             "progress": r.row.progress,
+            "retry": r.row.retry,
         },
         "summary": sanitize(
             f"{r.classification.class_name}: {r.classification.evidence}"
@@ -984,6 +1080,7 @@ def pull_request_row(pr: PullRequest) -> dict[str, object]:
                 "result": None,
                 "freshness": None,
                 "progress": None,
+                "retry": RETRY_NONE,
             },
             "summary": sanitize(f"{PR_ROW_CLASS}: #{pr.number} {pr.title}"),
         },
@@ -1018,6 +1115,7 @@ def inbox_row(msg: InboxMessage) -> dict[str, object]:
                 "result": None,
                 "freshness": None,
                 "progress": None,
+                "retry": RETRY_NONE,
             },
             "summary": sanitize(f"{INBOX_ROW_CLASS}: {msg.line}"),
         },
diff --git a/tests/coord_watch/test_changes.py b/tests/coord_watch/test_changes.py
index 1f1ac1b5d..b01a2774d 100644
--- a/tests/coord_watch/test_changes.py
+++ b/tests/coord_watch/test_changes.py
@@ -32,6 +32,18 @@ from superclaude.cli.coord_watch.observation import (
     fold,
     observe,
 )
+from superclaude.cli.sweep import report as sweep_report
+from superclaude.cli.sweep.classify import classify_all
+from superclaude.cli.sweep.models import RequestRun
+from tests.sweep.test_classify import at as clock
+from tests.sweep.test_classify import (  # noqa: F401  (path_b is a fixture)
+    entry,
+    make_ctx,
+    pane_row,
+    path_b,
+    sweep_input,
+    tail,
+)
 
 T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
 RUN = "run_aaaaaaaaaaaa"
@@ -51,6 +63,7 @@ def row(
     result=None,
     progress="advancing",
     settled=False,
+    retry="none",
 ):
     return Row(
         row_id=row_id,
@@ -64,6 +77,7 @@ def row(
         unread=unread,
         progress=progress,
         settled=settled,
+        retry=retry,
     )
 
 
@@ -140,6 +154,7 @@ def test_a_new_row_that_is_a_decision_is_only_a_new_row_check_p():
             "person_started": False,
             "result": None,
             "progress": "advancing",
+            "retry": "none",
         },
     }
     assert result.snapshot["orca:d2"]["waiting_kind"] == "a"
@@ -1776,3 +1791,103 @@ def test_observe_reads_the_settled_flag_from_the_lifecycle(
     }
 
     assert observe(payload, tmp_path).rows["orca:d1"].settled is settled
+
+
+# --- the request-loop mark of the sweep (issue 1264) --------------------------------------------
+
+
+def test_a_row_that_becomes_hung_sends_one_wake_and_then_nothing_while_it_stays_hung():
+    state = seeded(row("orca:d1"))
+    hung = row("orca:d1", retry="hung")
+
+    first = detect(obs(300, hung), state, at(300))
+    assert first.quiet  # the first observation only creates a candidate
+
+    woke = detect(obs(300 + HYSTERESIS_S, hung), first.state(), at(300 + HYSTERESIS_S))
+    assert kinds(woke) == [("class_changed", "orca:d1")]
+    assert (woke.changes[0]["from"], woke.changes[0]["to"]) == (
+        {"retry": "none"},
+        {"retry": "hung"},
+    )
+
+    state = adopted(woke)
+    for n in (2, 3, 10):
+        later = detect(
+            obs(300 + n * HYSTERESIS_S, hung), state, at(300 + n * HYSTERESIS_S)
+        )
+        assert not later.changes and not later.candidates
+        state = later.state()
+
+
+def test_a_mark_that_clears_before_the_second_scan_wakes_nobody():
+    state = seeded(row("orca:d1"))
+
+    first = detect(obs(300, row("orca:d1", retry="hung")), state, at(300))
+    second = detect(
+        obs(300 + HYSTERESIS_S, row("orca:d1")), first.state(), at(300 + HYSTERESIS_S)
+    )
+
+    assert not second.changes and not second.candidates
+
+
+def _sweep_scan(minute: int, second: int, hung: bool, worker: bool):
+    """One real scan of one session: a worker row (D1), or a session with no Orca row (P)."""
+    now = clock(12, minute, second)
+    ctx = make_ctx(now)
+    name = "S" if worker else "P"
+    log = tail(
+        name, now - timedelta(seconds=30), first=clock(10, 5), reply=clock(11, 40)
+    )
+    if hung:
+        loop = RequestRun(
+            f"{name}.jsonl",
+            clock(12, 5) - timedelta(seconds=1000),
+            now - timedelta(seconds=30),
+            4,
+        )
+        log = replace(log, request_run=loop)
+    d1 = pane_row("D1", clock(10), None, "dispatched", outcome="in_progress")
+    inp = sweep_input(
+        now,
+        orca_rows=[d1] if worker else [],
+        transcripts=[log],
+        tab_map=(entry("S"),) if worker else (),
+    )
+    result = classify_all(inp, ctx)
+    scan = observe(sweep_report.to_json(result, ctx, ""), ctx.root)
+    assert isinstance(scan, Observation)
+    return result, ctx, scan
+
+
+def _three_scans(worker: bool):
+    """Unmarked, then hung in two scans ``HYSTERESIS_S`` apart; the detection of the last one."""
+    _, _, before = _sweep_scan(0, 0, False, worker)
+    result, ctx, one = _sweep_scan(5, 0, True, worker)
+    late = 300 + HYSTERESIS_S
+    _, _, two = _sweep_scan(late // 60, late % 60, True, worker)
+    first = detect(one, seeded(*before.rows.values()), one.observed_at)
+    assert not first.changes
+    return result, ctx, one, detect(two, first.state(), two.observed_at)
+
+
+def test_a_worker_row_of_a_real_scan_that_becomes_hung_wakes_once_and_a_person_started_row_does_not(
+    path_b,  # noqa: F811
+):
+    result, ctx, one, woke = _three_scans(worker=True)
+    assert result.rows[0].row.retry == "hung"
+    assert (one.rows["orca:D1"].retry, one.rows["orca:D1"].unread) == ("hung", False)
+    assert "| orca:D1 | hung |" in sweep_report.render(result, ctx)
+    assert kinds(woke) == [("class_changed", "orca:D1")]
+    assert woke.changes[0]["to"] == {"retry": "hung"}
+
+    result, ctx, one, silent = _three_scans(worker=False)
+    row_p = result.rows[0].row
+    assert (row_p.person_started, row_p.retry) == (True, "hung")
+    assert (one.rows["transcript:P"].retry, one.rows["transcript:P"].unread) == (
+        "hung",
+        True,
+    )
+    text = sweep_report.render(result, ctx)
+    assert "| transcript:P | hung |" in text
+    assert sweep_report.REQUEST_LOOP_UNREAD.format(n=1) in text
+    assert not silent.changes
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 21a891fcb..42d78c866 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -62,6 +62,8 @@ def row(
         dims["lifecycle"] = lifecycle
     if progress is not None:  # None leaves the key out: a payload with no progress
         dims["progress"] = progress
+    if "retry" in kw:  # absent leaves the key out: a payload written before issue 1264
+        dims["retry"] = kw["retry"]
     return {
         "row_id": row_id,
         "class": cls,
@@ -921,6 +923,7 @@ def test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid():
         "person_started",
         "result",
         "progress",
+        "retry",
     )
     assert set(built(cleaned=True).fields()) == set(observation.FINGERPRINT_FIELDS)
     assert built().cleaned is False  # a Row built without it, as the other tests do
@@ -1207,3 +1210,48 @@ def test_a_truly_unreadable_contract_beside_a_large_worktree_keeps_its_row_unrea
 
     assert unread_ids(obs) == ["orca:d3"]
     assert obs.complete is False
+
+
+# --- the request-loop mark of the sweep (issue 1264) --------------------------------------------
+
+
+@pytest.mark.parametrize(
+    ("published", "read"),
+    [
+        ("hung", "hung"),
+        ("helper_hung", "helper_hung"),
+        ("none", "none"),
+        ("something else", "none"),
+        (None, "none"),
+    ],
+)
+def test_retry_is_read_from_the_sweep_payload_and_is_one_of_the_compared_fields(
+    tmp_path, published, read
+):
+    rows = [row("orca:d1", retry=published)]
+    got = observe(payload(tmp_path, rows=rows), tmp_path).rows["orca:d1"]
+
+    assert got.retry == read
+    assert got.fields()["retry"] == read
+    assert "retry" in observation.FINGERPRINT_FIELDS
+
+
+def test_a_payload_without_the_retry_key_reads_as_none(tmp_path):
+    got = observe(payload(tmp_path, rows=[row("orca:d1")]), tmp_path).rows["orca:d1"]
+
+    assert got.retry == "none"
+
+
+def test_a_record_stored_before_retry_existed_differs_from_no_unmarked_row(tmp_path):
+    unmarked = observe(
+        payload(tmp_path, rows=[row("orca:d1", retry="none")]), tmp_path
+    ).rows["orca:d1"]
+    record = fold(None, unmarked, T0)
+    old = {k: v for k, v in record.items() if k != "retry"}
+    assert "retry" in record and "retry" not in old
+
+    assert diff_fields(old, unmarked) == []
+    marked = observe(
+        payload(tmp_path, rows=[row("orca:d1", retry="hung")]), tmp_path
+    ).rows["orca:d1"]
+    assert diff_fields(old, marked) == ["retry"]
diff --git a/tests/sweep/test_api_retry.py b/tests/sweep/test_api_retry.py
index a4f2fe42c..44720b5b5 100644
--- a/tests/sweep/test_api_retry.py
+++ b/tests/sweep/test_api_retry.py
@@ -7,13 +7,36 @@ from __future__ import annotations
 
 import json
 import os
+from dataclasses import replace
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import pytest
 
-from superclaude.cli.sweep import probes
-from superclaude.cli.sweep.models import REQUEST_GAP_MAX_S, RequestRun
+from superclaude.cli.sweep import probes, report
+from superclaude.cli.sweep.classify import classify_all, hung_helpers, retry_of
+from superclaude.cli.sweep.models import (
+    CLASSES,
+    REQUEST_GAP_MAX_S,
+    REQUEST_RUN_AGE_S,
+    AskEvidence,
+    OrcaObservation,
+    RequestRun,
+    SessionRow,
+)
+
+from .test_classify import (  # noqa: F401  (path_b is a fixture)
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
+from .test_module_stages import run_sweep, world  # noqa: F401  (world is a fixture)
 
 CAPTURES = Path(__file__).parents[1] / "skills" / "fixtures" / "api_retry_hang"
 T0 = datetime(2026, 12, 25, 5, 0, tzinfo=timezone.utc)
@@ -292,3 +315,310 @@ def test_a_helper_reply_holding_a_unicode_line_separator_still_ends_the_run(sess
     os.utime(path, (at, at))
     tail, _ = _read(worktree)
     assert tail.helper_request_runs == ()
+
+
+# --- the retry state of a row (Task 3) ------------------------------------------------------
+
+LOOP = RequestRun(
+    "s1.jsonl", NOW - timedelta(seconds=1000), NOW - timedelta(seconds=60), 5
+)
+
+
+def _row(run: RequestRun | None = None, helpers=(), **kw) -> SessionRow:
+    base: dict = dict(
+        id="x",
+        person_started=False,
+        orca=None,
+        contract=None,
+        transcript_path=None,
+        transcript_readable=True,
+        last_activity=None,
+        gate_policy=None,
+        row_id="orca:D1",
+        request_run=run,
+        helper_request_runs=tuple(helpers),
+    )
+    return SessionRow(**{**base, **kw})
+
+
+def _state(run: RequestRun | None, now: datetime = NOW, kind=None, **kw) -> str:
+    return retry_of(_row(run, **kw), kind, now)
+
+
+def test_a_confirmed_loop_is_hung():
+    assert _state(LOOP) == "hung"
+
+
+def _silent() -> RequestRun:
+    run = _capture_run("silent-session.jsonl")
+    assert run is not None
+    return run
+
+
+def test_the_silent_capture_is_hung_once_old_enough_and_still_recent():
+    run = _silent()
+    when = run.first_ts + timedelta(seconds=REQUEST_RUN_AGE_S)
+    assert when <= run.newest_ts + timedelta(seconds=REQUEST_GAP_MAX_S)
+    assert _state(run, when) == "hung"
+    assert _state(run, run.newest_ts + timedelta(seconds=REQUEST_GAP_MAX_S)) == "hung"
+
+
+def test_the_silent_capture_scanned_under_900_seconds_after_its_first_request_is_not_marked():
+    run = _silent()
+    when = run.first_ts + timedelta(seconds=REQUEST_RUN_AGE_S - 1)
+    assert _state(run, when) == "none"
+
+
+def test_the_silent_capture_scanned_over_420_seconds_after_its_newest_request_is_not_marked():
+    run = _silent()
+    when = run.newest_ts + timedelta(seconds=REQUEST_GAP_MAX_S + 1)
+    assert when >= run.first_ts + timedelta(seconds=REQUEST_RUN_AGE_S)
+    assert _state(run, when) == "none"
+
+
+@pytest.mark.parametrize("name", ["error-session.jsonl", "slow-session.jsonl"])
+def test_the_error_and_slow_captures_are_not_marked(name):
+    assert _state(_capture_run(name), T0 + timedelta(hours=1)) == "none"
+
+
+def test_two_requests_hours_apart_with_nothing_between_are_not_marked():
+    run = _run([request(0), request(7200)])
+    assert run is not None and run.count == 1
+    assert _state(run, T0 + timedelta(seconds=7260)) == "none"
+
+
+@pytest.mark.parametrize("age_s", [10, 1000, 100_000])
+def test_a_single_request_of_any_age_is_not_marked(age_s):
+    assert _state(_run([request(0)]), T0 + timedelta(seconds=age_s)) == "none"
+
+
+LONG = [request(0), request(300), request(600), request(900)]
+AT_LONG = T0 + timedelta(seconds=960)
+
+
+def test_the_long_loop_of_the_next_cases_is_hung_as_it_stands():
+    assert _state(_run(LONG), AT_LONG) == "hung"
+
+
+@pytest.mark.parametrize("model", ["claude-opus-5-6", "<synthetic>"])
+def test_a_loop_ended_by_a_reply_or_by_the_synthetic_notice_is_not_marked(model):
+    end = _record("assistant", 910, message={"model": model})
+    assert _state(_run([*LONG, end]), AT_LONG) == "none"
+
+
+@pytest.mark.parametrize(
+    "content",
+    [[{"type": "text", "text": "[Request interrupted by user]"}], "continue"],
+    ids=["interrupt-notice", "typed-continue"],
+)
+def test_a_run_emptied_by_an_interrupt_notice_or_a_typed_continue_is_not_marked(
+    content,
+):
+    end = _record("user", 910, message={"content": content})
+    assert _state(_run([*LONG, end]), AT_LONG) == "none"
+
+
+def test_a_row_with_an_open_ask_is_not_marked():
+    ask = AskEvidence(ask_id="a1", kind="marker", question="Merge it?")
+    assert _state(LOOP, asks=(ask,)) == "none"
+
+
+@pytest.mark.parametrize("kind", ["a", "b"], ids=["person-prompt", "permission-prompt"])
+def test_a_row_at_a_person_or_permission_prompt_is_not_marked(kind):
+    assert _state(LOOP, kind=kind) == "none"
+
+
+def test_a_settled_row_is_not_marked():
+    assert _state(LOOP, lifecycle="settled") == "none"
+
+
+@pytest.mark.parametrize(
+    "origin",
+    [
+        dict(person_started=False, orca=OrcaObservation(dispatch="D1", run="R1")),
+        dict(person_started=True, row_id="transcript:s1"),
+        dict(person_started=None, row_id="transcript:s1"),
+    ],
+    ids=["worker", "person-started", "origin-unknown"],
+)
+def test_a_worker_a_person_started_and_an_unknown_row_are_all_hung_on_the_same_evidence(
+    origin,
+):
+    assert _state(LOOP, **origin) == "hung"
+
+
+HELPER = RequestRun(
+    "agent-a.jsonl", NOW - timedelta(seconds=1000), NOW - timedelta(seconds=60), 4
+)
+
+
+def test_a_hung_helper_under_a_silent_parent_is_helper_hung():
+    silent_since = NOW - timedelta(seconds=1200)
+    assert _state(None, helpers=[HELPER], last_activity=silent_since) == "helper_hung"
+
+
+def test_a_hung_helper_under_a_parent_that_wrote_since_is_not_marked():
+    wrote = HELPER.newest_ts + timedelta(seconds=1)
+    assert _state(None, helpers=[HELPER], last_activity=wrote) == "none"
+    assert hung_helpers(_row(helpers=[HELPER], last_activity=wrote), NOW) == ()
+
+
+def test_unrelated_bookkeeping_records_between_the_requests_leave_the_loop_hung():
+    between = [_record("attachment", 100), _record("system", 400), {"type": "mode"}]
+    run = _run(
+        [request(0), *between, request(300), *between, request(600), request(900)]
+    )
+    assert run is not None and run.count == 4
+    assert _state(run, AT_LONG) == "hung"
+
+
+def _scan(tails, rows=(), tab_map=()):
+    """``classify_all`` at 12:00 on 2026-11-08 over the given logs (builders of test_classify)."""
+    now = at(12)
+    ctx = make_ctx(now)
+    inp = sweep_input(now, orca_rows=rows, transcripts=tails, tab_map=tab_map)
+    return classify_all(inp, ctx), ctx
+
+
+def _worker():
+    return pane_row("D1", at(10), None, "dispatched", outcome="in_progress")
+
+
+def test_two_hung_helpers_are_both_listed_in_the_report_section(path_b):  # noqa: F811
+    now = at(12)
+    helpers = tuple(
+        RequestRun(name, now - timedelta(seconds=1000), now - timedelta(seconds=30), 3)
+        for name in ("agent-a.jsonl", "agent-b.jsonl")
+    )
+    stale = RequestRun("agent-c.jsonl", now - 3 * HOUR, now - 2 * HOUR, 9)
+    parent = replace(
+        tail("S", now - timedelta(seconds=1200), first=at(10, 5)),
+        helper_request_runs=(*helpers, stale),
+    )
+    result, ctx = _scan([parent], [_worker()], (entry("S"),))
+
+    row = by_id(result)["orca:D1"].row
+    assert row.retry == "helper_hung"
+    assert [h.log for h in row.helper_request_runs] == [
+        "agent-a.jsonl",
+        "agent-b.jsonl",
+    ]
+    text = report.render(result, ctx)
+    assert report.REQUEST_LOOP_HEADING.format(n=1) in text
+    line = next(
+        ln for ln in text.splitlines() if ln.startswith("| orca:D1 | helper_hung")
+    )
+    assert "agent-a.jsonl (3 requests" in line and "agent-b.jsonl (3 requests" in line
+    assert "agent-c.jsonl" not in text
+    assert report.REQUEST_LOOP_LINE in text
+    for limit in report.REQUEST_LOOP_LIMITS:
+        assert f"- {limit}" in text
+    data = report.to_json(result, ctx, "")
+    assert [r["detail"]["dimensions"]["retry"] for r in data["rows"]] == ["helper_hung"]
+    assert "agent-a.jsonl" not in json.dumps(data)  # the runs are report text only
+
+
+def test_a_scan_with_no_marked_row_prints_no_request_loop_section(path_b):  # noqa: F811
+    quiet = tail("S", at(11, 59), first=at(10, 5))
+    result, ctx = _scan([quiet], [_worker()], (entry("S"),))
+    assert by_id(result)["orca:D1"].row.retry == "none"
+    assert "request loop" not in report.render(result, ctx)
+
+
+def test_the_mark_adds_no_class_and_no_note_and_keeps_the_rows_class_and_rule(
+    path_b,  # noqa: F811
+):
+    now = at(12)
+    plain = tail("S", now - timedelta(seconds=30), first=at(10, 5), reply=at(11, 40))
+    loop = RequestRun(
+        "S.jsonl", now - timedelta(seconds=1000), now - timedelta(seconds=30), 4
+    )
+    marked = replace(plain, request_run=loop)
+    one = by_id(_scan([plain], [_worker()], (entry("S"),))[0])["orca:D1"]
+    two = by_id(_scan([marked], [_worker()], (entry("S"),))[0])["orca:D1"]
+    assert (one.row.retry, two.row.retry) == ("none", "hung")
+    assert one.classification == two.classification
+    assert len(CLASSES) == 9
+
+
+# --- nothing new is started or written, and the helper read stays inside the time limit -----
+
+SID_C = "00000000-0000-4000-8000-0000000000c3"
+
+
+def _stamp(when: datetime) -> str:
+    return when.strftime("%Y-%m-%dT%H:%M:%S.000Z")
+
+
+def _session_log(world, hung: bool) -> Path:  # noqa: F811
+    """One session log of the fake world: a user record, then four requests when ``hung``."""
+    first = world.now - timedelta(seconds=1000)
+    records = [
+        {"type": "user", "uuid": "u1", "sessionId": SID_C, "timestamp": _stamp(first)}
+    ]
+    for age in (1000, 700, 400, 100) if hung else ():
+        when = _stamp(world.now - timedelta(seconds=age))
+        records.append({"type": "api-request", "sessionId": SID_C, "timestamp": when})
+    raw = ("\n".join(json.dumps(r) for r in records) + "\n").encode()
+    return world.sweep_root.transcript(session_id=SID_C, raw=raw)
+
+
+def _files(root: Path) -> dict[str, bytes]:
+    return {str(p): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}
+
+
+def _calls(*fakes) -> list:
+    return [c["args"] for fake in fakes for c in fake.calls]
+
+
+def test_a_scan_with_a_marked_row_starts_no_other_call_and_writes_only_sweep_files(
+    world,  # noqa: F811
+    tmp_path,
+    patch_orca,
+    patch_git,
+    monkeypatch,
+):
+    # the collection end is read from the real clock; pin it to the scan time of the fixture
+    monkeypatch.setattr(probes, "_utcnow", lambda: world.now)
+    _session_log(world, hung=False)
+    assert run_sweep(world).exit_code == 0
+    unmarked = _calls(patch_orca, patch_git)
+    patch_orca.calls.clear()
+    patch_git.calls.clear()
+
+    _session_log(world, hung=True)
+    before = _files(tmp_path)
+    # the autouse guard of conftest.py fails any real process start in this run
+    assert run_sweep(world).exit_code == 0
+
+    assert unmarked and _calls(patch_orca, patch_git) == unmarked
+    after = _files(tmp_path)
+    changed = [p for p in after if before.get(p) != after[p]]
+    assert changed and all(p.startswith(str(world.sweeps)) for p in changed)
+    assert not set(before) - set(after)
+    latest = json.loads((world.sweeps / "latest.json").read_text())
+    scan = json.loads(Path(latest["report_path"]).with_suffix(".json").read_text())
+    assert [r["detail"]["dimensions"]["retry"] for r in scan["rows"]] == ["hung"]
+
+
+def test_thirty_sessions_with_twenty_helper_logs_each_are_read_inside_the_time_limit(
+    tmp_path, monkeypatch
+):
+    monkeypatch.setattr(Path, "home", lambda: tmp_path)
+    worktree = tmp_path / "work"
+    folder = tmp_path / ".claude" / "projects" / probes._project_key(worktree)
+    folder.mkdir(parents=True)
+    for s in range(30):
+        log = folder / f"s{s:02d}.jsonl"
+        first = {**_record("user", 0), "sessionId": f"s{s:02d}"}
+        log.write_text(json.dumps(first) + "\n")
+        for h in range(20):
+            _helper(log, f"agent-{h:02d}.jsonl", age_s=60 + h)
+    budget = probes.Budget()  # the sweep's own limit: 90 seconds in all
+    sources: list = []
+    tails = probes._read_transcripts((worktree,), sources, budget, since=SINCE)
+
+    assert not budget.spent()
+    assert len(tails) == 30
+    assert all(len(t.helper_request_runs) == 20 for t in tails)
+    assert [s for s in sources if s.name == "helper logs"] == []
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index d60cc2233..09f495045 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -983,6 +983,8 @@ _ROW = {
             "freshness": str,
             # Issue 1599, additive: advancing, quiet or unknown (null on a pull request or inbox row).
             "progress": (str, type(None)),
+            # Issue 1264, additive: none, hung or helper_hung.
+            "retry": str,
         },
         "summary": (str, type(None)),
         # Issue 706, stage 2, additive: the report's own "Next inspection" sentence.
diff --git a/tests/sweep/test_quiet_publication.py b/tests/sweep/test_quiet_publication.py
index 08207fb5c..d49afcaea 100644
--- a/tests/sweep/test_quiet_publication.py
+++ b/tests/sweep/test_quiet_publication.py
@@ -10,13 +10,14 @@ pair. ``superclaude sweep run`` is unchanged: it publishes a pair on every run.
 from __future__ import annotations
 
 import json
+import os
 from datetime import timedelta, timezone
 from pathlib import Path
 
 import pytest
 
 from superclaude.cli.engine.contract import ModuleContext
-from superclaude.cli.sweep import commands, contract
+from superclaude.cli.sweep import commands, contract, probes
 from superclaude.cli.sweep import module as sweep_module
 
 from .test_module_stages import (  # noqa: F401  (world is a fixture)
@@ -498,3 +499,52 @@ def test_scans_that_differ_only_in_one_rows_progress_are_not_a_quiet_tick():
         scan("quiet")
     )
     assert contract.fingerprint(scan("quiet")) == contract.fingerprint(scan("quiet"))
+
+
+def test_an_unchanged_request_loop_with_a_different_count_of_unread_helper_logs_is_a_quiet_tick(
+    world,  # noqa: F811
+    state_dir,
+    monkeypatch,
+):
+    """Issue 1264: the count of helper logs left unread is report text, never a compared value."""
+    clock = {"now": world.now}
+    monkeypatch.setattr(probes, "_utcnow", lambda: clock["now"])
+    stamps = [world.now - timedelta(seconds=s) for s in (1000, 700, 400, 100)]
+    records = [
+        {
+            "type": "api-request",
+            "sessionId": SID_A,
+            "timestamp": s.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
+        }
+        for s in stamps
+    ]
+    records.insert(0, {**records[0], "type": "user", "uuid": "u1"})
+    raw = ("\n".join(json.dumps(r) for r in records) + "\n").encode("utf-8")
+    log = world.sweep_root.transcript(session_id=SID_A, raw=raw)
+    helpers = log.parent / log.stem / "subagents"
+    helpers.mkdir(parents=True)
+    old = (world.now - timedelta(minutes=30)).timestamp()
+
+    def add_helpers(count: int) -> None:
+        for i in range(count):
+            path = helpers / f"agent-{len(list(helpers.iterdir())):02d}.jsonl"
+            path.write_text(json.dumps(records[0]) + "\n", encoding="utf-8")
+            os.utime(path, (old, old))
+
+    def unread(scan: dict) -> list:
+        return [s["coverage"] for s in scan["sources"] if s["name"] == "helper logs"]
+
+    add_helpers(21)
+    one = tick(world, state_dir, world.now).payload["sweep"]
+    add_helpers(2)
+    clock["now"] = world.now + timedelta(seconds=120)
+    two = tick(world, state_dir, clock["now"]).payload["sweep"]
+
+    assert (unread(one), unread(two)) == (["1 not read"], ["3 not read"])
+    for scan in (one, two):
+        assert [r["detail"]["dimensions"]["retry"] for r in scan["rows"]] == ["hung"]
+    assert contract.fingerprint(one) == contract.fingerprint(two)
+    assert two["report_path"] == one["report_path"]
+    assert (
+        len(pairs(world)) == 2
+    )  # one report and its json: the second tick wrote no pair
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index a69a91a92..e8a2281ff 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -1918,7 +1918,14 @@ def test_ten_dimensions_are_sessions_columns_and_not_json_keys(ctx):
 # the additive key ``detail``, and four dimension keys may appear, only under
 # ``rows[].detail.dimensions``. Everything else in DIMENSION_KEYS stays out of the JSON.
 # Issue 1599 adds the fifth key ``progress``.
-DETAIL_DIMENSION_KEYS = {"lifecycle", "health", "result", "freshness", "progress"}
+DETAIL_DIMENSION_KEYS = {
+    "lifecycle",
+    "health",
+    "result",
+    "freshness",
+    "progress",
+    "retry",
+}
 
 
 def dimension_guard_violations(payload: dict) -> list[str]:
@@ -2138,6 +2145,7 @@ def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
             "result": "unknown",
             "freshness": "unknown",
             "progress": "unknown",
+            "retry": "none",
         },
         "summary": "working: liveness_verdict live",
         "recommendation": report.NEXT_INSPECTION["working"],
@@ -2166,6 +2174,7 @@ def test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue(ctx):
         "result": "unknown",
         "freshness": "unknown",
         "progress": "unknown",
+        "retry": "none",
     }
     assert detail["summary"] == "working: liveness_verdict live"
     # the recommendation does not depend on a worktree
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
index 45923f8e4..dece177e8 100644
--- a/tests/sweep/test_watch_contract.py
+++ b/tests/sweep/test_watch_contract.py
@@ -119,6 +119,7 @@ TYPES = {
     ),
     "rows[].detail.dimensions.result": _str_or_none,
     "rows[].detail.dimensions.progress": _str_or_none,
+    "rows[].detail.dimensions.retry": lambda v: v in ("none", "hung", "helper_hung"),
     "sources[].name": lambda v: isinstance(v, str),
     "sources[].unscanned": _str_or_none,
     "ask_coverage.complete": lambda v: isinstance(v, bool),

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:40:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
call codegraph only when index_state: fresh, never to widen scope
Q2b: Dependents outside the touched set, found by Grep (floor; graph rows about changed files are leads only). SessionRow (three new fields with defaults): built in classify.py (both sites updated) and in tests through keyword builders, no positional use found. UNREAD_NOTES moved from coord_watch/observation.py to sweep/classify.py and is still exported by observation.py as the same tuple; readers: tests/coord_watch/test_observation.py, tests/sweep/test_classify.py (not edited, pass). FINGERPRINT_FIELDS and Row.fields(): read by coord_watch/changes.py and pending.py through diff_fields and fold (not edited). rows[].detail.dimensions: src/superclaude/cli/observe/sweepfile.py reads named keys of it only and is not edited. WATCH_CONSUMED_FIELDS / QUIET_FINGERPRINT_FIELDS: read by sweep/module.py through contract.fingerprint (not edited). Fix pass after review r1-1: one sentence of the timing note changed, no code.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md
index fc8654fed..9107632d7 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md
@@ -28,5 +28,5 @@ and asserts the limit was not reached, all 30 logs came back, each with 20 helpe
 `helper logs` source row was written.
 
 Result on this host, 2026-12-25: passed; the test call took 0.11 seconds (`pytest --durations`).
-The fixture logs are two records each, so this measures the listing and opening of 630 files, not
+Each session log holds one record and each helper log two, so this measures the listing and opening of 630 files, not
 the reading of large logs; each helper log read is capped by the limits of Task 2.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T3.AC7 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md:31 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/sweep/test_api_retry.py:614 chk=n,y,n,n family=artifact-fixture-size fix=Replace "The fixture logs are two records each" with "Each session log holds one record and each helper log two" first=A1 origin=new: The timing note says every test log has two records. The test writes one record into each of the 30 session logs; only the 600 helper logs have two (`test_api_retry.py:86` and `:161`).
Saved-probe re-check hit locations (may be empty): 
31:Each session log holds one record and each helper log two, so this measures the listing and opening of 630 files, not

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
