e348dc9ab5a65d5fc6404ba622a8f7eb6c0b3ad6
Review one task for spec compliance.

Task brief: ## Task 4: Build the proof rule and the incident record as pure code

Covers: REQ-1264002

Depends on: Task 3

Add `src/superclaude/cli/unstick/proof.py` and `src/superclaude/cli/unstick/state.py`.

`proof.py` holds one pure function that takes the sweep's published rows of this scan, the stored record of the previous scan and the scan time, and returns for each marked row either `candidate` with its incident key or `report_only` or `not_candidate`, each with a named reason. It applies P1, P2, P3, P6, P7 and P8 from published fields only: `detail.dimensions.retry`, `waiting_kind`, `detail.dimensions.lifecycle` and the object `detail.request_loop` of Task 3. A missing field or a wrong type is a named reason, never a pass. A row listed in `ask_coverage.unknown_rows` or `ask_coverage.excluded_rows` of the sweep output is `not_candidate` with a reason of its own (M-09). `report_only` is the answer for a `helper_hung` row, a row with no terminal or more than one, and a kind of row that Task 3's artifact left without a source for a protected state. For P7 the rule is `helpers_complete` true and `helper_newest_write_at` null or not later than `first_request_at`. The age threshold of P2 is one constant, 1800, with a comment naming `./source.md` fact 2. For P8 an earlier attempt on the session is cleared only by a `last_reply_at` later than it (M-03). The incident key is the session id plus the first request time. Candidates are ordered: those with no failed fresh check on the previous tick first, then by oldest first request.

`state.py` holds the sender's own state file under the job's state folder (`ModuleContext.state_dir`, `src/superclaude/cli/engine/contract.py` line 60): the marked incidents of the previous scan with their `log_complete` value (for P3), one record per incident with its steps and its final outcome, the last attempt per session (for P8), and the incidents whose fresh check failed on the last tick. It writes atomically with `write_atomic` of `src/superclaude/cli/engine/state.py`, and offers "record this step before it is taken", "has this incident any recorded step" and "close this incident with an outcome". A state file that cannot be parsed is never overwritten: the load returns "damaged", the job sends nothing while the file exists and names the file in its output.

Add `tests/unstick/__init__.py`, `tests/unstick/test_proof.py` and `tests/unstick/test_state.py`. The rows in these tests are produced by the sweep's own row builder from fixture inputs (the helpers Task 3's tests use), not written by hand.

Acceptance criteria:
- `tests/unstick/test_proof.py` passes and holds, for each of P1, P2, P3, P6, P7 and P8, at least one case where only that clause fails and the reason is named: a `helper_hung` row (report only); a `none` row; a first request 1799 s old; a newest request 421 s old; a newest request dated after the scan; an incident not marked on the previous scan; a different first request time on the previous scan; `log_complete` false on this scan and on the previous one; a row waiting on a person; a row listed in `ask_coverage.unknown_rows` (M-09); a worker row waiting on a permission prompt; a worker row with lifecycle `settled` and one with `unknown`; a helper log written after the first request; `helpers_complete` false; an incident with a recorded step; a session with an earlier attempt and no real reply since (M-03); no terminal; two terminals; and each field of `detail.request_loop` missing or of the wrong type.
- One case shows a row that meets every clause is a candidate, for a worker row and for a row that is not a worker's and has one terminal record; one case shows a session with no terminal record is `report_only` and never a candidate.
- Each of the six protected states of P6 (waits on a person, permission prompt, open ask, settled, replaced, declared wait or sleep) has one named test case, here or in `tests/unstick/test_act.py` of Task 5 when Task 3's artifact shows that P4 or P5 is the clause that excludes it; `./artifacts/t4-protected-cases.md` lists the test name for each state and each kind of row.
- A case shows the order: an incident whose fresh check failed on the last tick comes after a newer incident that has none.
- `tests/unstick/test_state.py` passes and shows: a step recorded before a simulated crash is found again on the next load; a damaged file is reported as damaged, is byte-identical after two ticks and yields no candidate; marks stored on one tick are the "previous scan" of the next.


AC ids, in order of the bullets: T4.AC1, T4.AC2, T4.AC3, T4.AC4, T4.AC5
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


Start sha: e348dc9ab5a65d5fc6404ba622a8f7eb6c0b3ad6
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t4-protected-cases.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t4-protected-cases.md
new file mode 100644
index 0000000000..896200cde2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t4-protected-cases.md
@@ -0,0 +1,14 @@
+# Task 4: the test behind each protected state of P6
+
+Tests are in `tests/unstick/test_proof.py` unless named otherwise. "both" means the test runs for a worker row and for a row of unknown kind.
+
+| State | `worker` rows | `unknown` rows |
+|---|---|---|
+| Waits on a person | `test_p6_a_row_that_waits_on_a_person` (both) | same |
+| Permission prompt | `test_p6_a_worker_at_a_permission_prompt` | excluded by P5 at the acting step: Task 5, `tests/unstick/test_act.py`, the `permission-prompt.json` case |
+| Open ask | `test_p6_an_open_ask_cannot_be_ruled_out` (both) | same |
+| Settled attempt | `test_p6_a_worker_that_is_not_running` | a log row has no attempt; see the open limit below |
+| Replaced attempt | `test_p6_a_replaced_worker_attempt`, `test_p6_a_row_not_known_to_be_current` | `test_p6_a_row_not_known_to_be_current` |
+| Declared wait or sleep | `test_p6_a_declared_wait_or_sleep_ends_the_run` (both) | same |
+
+Open limit (Task 3): a worker session resumed in another terminal pane is a log row and can read as not replaced, also when its attempt is settled. No test or clause excludes it.
diff --git a/src/superclaude/cli/unstick/proof.py b/src/superclaude/cli/unstick/proof.py
new file mode 100644
index 0000000000..c4251d3098
--- /dev/null
+++ b/src/superclaude/cli/unstick/proof.py
@@ -0,0 +1,212 @@
+"""Which marked sessions are proven hung (issue 1264): a pure function over the sweep's output.
+
+It applies P1, P2, P3, P6, P7 and P8 of the proof rule from published fields only; P4 and P5 need a
+fresh read and belong to the acting step. A missing field or a wrong type is a named reason, never
+a pass.
+"""
+
+from __future__ import annotations
+
+from collections.abc import Mapping
+from dataclasses import dataclass
+from datetime import datetime
+
+from superclaude.cli.sweep.models import RETRY_HELPER_HUNG, RETRY_HUNG
+
+CANDIDATE = "candidate"
+REPORT_ONLY = "report_only"
+NOT_CANDIDATE = "not_candidate"
+
+# P2: the run's first request is at least this old (source.md fact 2) ...
+RUN_MIN_AGE_S = 1800
+# ... and its newest request at most this old, so the client is still retrying.
+NEWEST_REQUEST_MAX_AGE_S = 420
+
+KINDS = ("worker", "unknown")
+
+_NONE = type(None)
+# every field of ``detail.request_loop`` with the types it may hold
+_FIELDS: dict[str, tuple[type, ...]] = {
+    "session_id": (str,),
+    "log_path": (str,),
+    "terminals": (list,),
+    "kind": (str,),
+    "log_complete": (bool,),
+    "first_request_at": (str,),
+    "newest_request_at": (str,),
+    "last_reply_at": (str, _NONE),
+    "helper_newest_write_at": (str, _NONE),
+    "helpers_complete": (bool,),
+    "replaced": (bool, _NONE),
+}
+
+
+@dataclass(frozen=True)
+class Record:
+    """What earlier ticks left behind, as the proof reads it."""
+
+    marks: Mapping[str, bool]  # incident key -> log_complete on the previous scan
+    stepped: frozenset[str]  # incidents with a recorded step
+    attempts: Mapping[str, datetime]  # session id -> its last attempt
+    failed: frozenset[str]  # incidents whose fresh check failed on the last tick
+
+
+@dataclass(frozen=True)
+class Verdict:
+    row_id: str
+    verdict: str
+    reason: str
+    key: str | None = None  # the incident: session id plus the run's first request time
+    log_complete: bool = False
+    marked: bool = False  # retry is "hung" and the incident has a key
+    session_id: str | None = None
+    first_request_at: str | None = None
+
+
+def incident_key(session_id: str, first_request_at: str) -> str:
+    return f"{session_id}@{first_request_at}"
+
+
+def _time(value: object) -> datetime | None:
+    if not isinstance(value, str):
+        return None
+    try:
+        parsed = datetime.fromisoformat(value)
+    except ValueError:
+        return None
+    return parsed if parsed.tzinfo is not None else None
+
+
+def _judge(
+    row: Mapping, coverage: object, record: Record, now: datetime
+) -> tuple[str, str]:
+    detail = row.get("detail")
+    dimensions = detail.get("dimensions") if isinstance(detail, Mapping) else None
+    if not isinstance(dimensions, Mapping) or "retry" not in dimensions:
+        return NOT_CANDIDATE, "retry_missing"
+    retry = dimensions["retry"]
+    if retry == RETRY_HELPER_HUNG:  # P1: reported, never touched
+        return REPORT_ONLY, "helper_hung"
+    if retry != RETRY_HUNG:
+        return NOT_CANDIDATE, "not_marked"
+
+    loop = detail.get("request_loop")
+    if not isinstance(loop, Mapping):
+        return NOT_CANDIDATE, "request_loop_missing"
+    for name, types in _FIELDS.items():
+        if name not in loop:
+            return NOT_CANDIDATE, f"{name}_missing"
+        if type(loop[name]) not in types or loop[name] == "":
+            return NOT_CANDIDATE, f"{name}_wrong"
+    if not all(isinstance(t, str) and t for t in loop["terminals"]):
+        return NOT_CANDIDATE, "terminals_wrong"
+    times = {}
+    for name in ("first_request_at", "newest_request_at"):
+        times[name] = _time(loop[name])
+        if times[name] is None:
+            return NOT_CANDIDATE, f"{name}_wrong"
+    for name in ("last_reply_at", "helper_newest_write_at"):
+        times[name] = _time(loop[name])
+        if times[name] is None and loop[name] is not None:
+            return NOT_CANDIDATE, f"{name}_wrong"
+    first, newest = times["first_request_at"], times["newest_request_at"]
+
+    # P2
+    if (now - first).total_seconds() < RUN_MIN_AGE_S:
+        return NOT_CANDIDATE, "run_too_young"
+    if newest > now:
+        return NOT_CANDIDATE, "newest_request_after_scan"
+    if (now - newest).total_seconds() > NEWEST_REQUEST_MAX_AGE_S:
+        return NOT_CANDIDATE, "newest_request_too_old"
+
+    # P3
+    key = incident_key(loop["session_id"], loop["first_request_at"])
+    if not loop["log_complete"]:
+        return NOT_CANDIDATE, "log_incomplete"
+    if key not in record.marks:
+        return NOT_CANDIDATE, "not_marked_on_previous_scan"
+    if record.marks[key] is not True:
+        return NOT_CANDIDATE, "previous_log_incomplete"
+
+    # P6
+    if "waiting_kind" not in row:
+        return NOT_CANDIDATE, "waiting_kind_missing"
+    if row["waiting_kind"] is not None:
+        return NOT_CANDIDATE, "waits_on_a_person"
+    if not isinstance(coverage, Mapping):
+        return NOT_CANDIDATE, "ask_coverage_missing"
+    for name in ("unknown_rows", "excluded_rows"):
+        listed = coverage.get(name)
+        if not isinstance(listed, list):
+            return NOT_CANDIDATE, "ask_coverage_missing"
+        if row.get("row_id") in listed:
+            return NOT_CANDIDATE, f"ask_coverage_{name}"
+    kind = loop["kind"]
+    if kind not in KINDS:  # no source for a protected state of another kind
+        return REPORT_ONLY, "unknown_kind"
+    if kind == "worker" and dimensions.get("lifecycle") != "running":
+        return NOT_CANDIDATE, "lifecycle_not_running"
+    if loop["replaced"] is not False:
+        return NOT_CANDIDATE, "replaced" if loop["replaced"] else "replaced_unknown"
+
+    # P7
+    if not loop["helpers_complete"]:
+        return NOT_CANDIDATE, "helpers_incomplete"
+    helper = times["helper_newest_write_at"]
+    if helper is not None and helper > first:
+        return NOT_CANDIDATE, "helper_wrote"
+
+    # P8
+    if key in record.stepped:
+        return NOT_CANDIDATE, "incident_has_a_step"
+    attempt = record.attempts.get(loop["session_id"])
+    reply = times["last_reply_at"]
+    if attempt is not None and (reply is None or reply <= attempt):
+        return NOT_CANDIDATE, "no_reply_since_last_attempt"
+
+    # only a session with exactly one recorded terminal can be acted on
+    if len(loop["terminals"]) != 1:
+        return REPORT_ONLY, "no_terminal" if not loop["terminals"] else "many_terminals"
+    return CANDIDATE, "proven"
+
+
+def decide(output: Mapping, record: Record, now: datetime) -> tuple[Verdict, ...]:
+    """One verdict per row of the sweep's ``output``; candidates first, in the order to try them.
+
+    ``now`` is the scan time. A candidate whose fresh check did not fail on the last tick comes
+    first, then the oldest first request.
+    """
+    rows = output.get("rows")
+    verdicts = []
+    for row in rows if isinstance(rows, list) else ():
+        if not isinstance(row, Mapping):
+            continue
+        verdict, reason = _judge(row, output.get("ask_coverage"), record, now)
+        detail = row.get("detail")
+        detail = detail if isinstance(detail, Mapping) else {}
+        loop = detail.get("request_loop")
+        loop = loop if isinstance(loop, Mapping) else {}
+        sid, first = loop.get("session_id"), loop.get("first_request_at")
+        known = isinstance(sid, str) and bool(sid) and _time(first) is not None
+        dimensions = detail.get("dimensions")
+        verdicts.append(
+            Verdict(
+                row_id=str(row.get("row_id")),
+                verdict=verdict,
+                reason=reason,
+                key=incident_key(sid, first) if known else None,
+                log_complete=loop.get("log_complete") is True,
+                marked=known
+                and isinstance(dimensions, Mapping)
+                and dimensions.get("retry") == RETRY_HUNG,
+                session_id=sid if known else None,
+                first_request_at=first if known else None,
+            )
+        )
+
+    def order(v: Verdict) -> tuple:
+        if v.verdict != CANDIDATE:
+            return (1, False, 0.0)
+        return (0, v.key in record.failed, _time(v.first_request_at).timestamp())
+
+    return tuple(sorted(verdicts, key=order))
diff --git a/src/superclaude/cli/unstick/state.py b/src/superclaude/cli/unstick/state.py
new file mode 100644
index 0000000000..ae1a4351e4
--- /dev/null
+++ b/src/superclaude/cli/unstick/state.py
@@ -0,0 +1,135 @@
+"""The sender's own state file, under the job's state folder (issue 1264).
+
+A step is written before it is taken, so a crash never leaves a key unrecorded. A file that cannot
+be read as this state is never overwritten: the load says damaged and the job sends nothing.
+
+shortcut: incidents are kept for ever (a few lines each); prune when the file grows noticeably.
+"""
+
+from __future__ import annotations
+
+import json
+from collections.abc import Iterable
+from datetime import datetime
+from pathlib import Path
+
+from superclaude.cli.engine.state import write_atomic
+
+from .proof import Record, Verdict
+
+FILE_NAME = "unstick.json"
+_EMPTY = {"marks": {}, "incidents": {}, "attempts": {}, "failed": []}
+
+
+class Damaged(Exception):
+    """The state file exists and is not this state."""
+
+
+def _checked(data: object) -> dict:
+    if not isinstance(data, dict) or set(data) != set(_EMPTY):
+        raise ValueError("shape")
+    for name, empty in _EMPTY.items():
+        if type(data[name]) is not type(empty):
+            raise ValueError(name)
+    for incident in data["incidents"].values():
+        if not isinstance(incident["steps"], list) or "outcome" not in incident:
+            raise ValueError("incident")
+    for at in data["attempts"].values():
+        if datetime.fromisoformat(at).tzinfo is None:
+            raise ValueError("attempt time")
+    return data
+
+
+class SenderState:
+    def __init__(self, path: Path, data: dict | None) -> None:
+        self.path = path
+        self._data = data
+
+    @classmethod
+    def load(cls, state_dir: Path) -> SenderState:
+        path = Path(state_dir) / FILE_NAME
+        try:
+            text = path.read_text(encoding="utf-8")
+        except FileNotFoundError:
+            return cls(path, json.loads(json.dumps(_EMPTY)))
+        except (OSError, UnicodeError):
+            return cls(path, None)
+        try:
+            return cls(path, _checked(json.loads(text)))
+        except (ValueError, TypeError, KeyError):
+            return cls(path, None)
+
+    @property
+    def damaged(self) -> bool:
+        return self._data is None
+
+    def _state(self) -> dict:
+        if self._data is None:
+            raise Damaged(str(self.path))
+        return self._data
+
+    def _save(self) -> None:
+        write_atomic(self.path, self._state())
+
+    def record(self) -> Record:
+        data = self._state()
+        return Record(
+            marks=dict(data["marks"]),
+            stepped=frozenset(k for k, v in data["incidents"].items() if v["steps"]),
+            attempts={
+                sid: datetime.fromisoformat(at) for sid, at in data["attempts"].items()
+            },
+            failed=frozenset(data["failed"]),
+        )
+
+    def record_step(self, key: str, session_id: str, step: str, now: datetime) -> None:
+        """Write the step before it is taken; it also counts as this session's attempt."""
+        data = self._state()
+        incident = data["incidents"].setdefault(
+            key, {"session_id": session_id, "steps": [], "outcome": None}
+        )
+        incident["steps"].append({"step": step, "at": now.isoformat()})
+        data["attempts"][session_id] = now.isoformat()
+        self._save()
+
+    def has_step(self, key: str) -> bool:
+        return bool(self._state()["incidents"].get(key, {}).get("steps"))
+
+    def steps(self, key: str) -> list[str]:
+        incident = self._state()["incidents"].get(key, {})
+        return [s["step"] for s in incident.get("steps", ())]
+
+    def unfinished(self) -> tuple[str, ...]:
+        """Incidents with a recorded step and no final outcome."""
+        return tuple(
+            key
+            for key, value in self._state()["incidents"].items()
+            if value["steps"] and value["outcome"] is None
+        )
+
+    def outcome(self, key: str) -> str | None:
+        return self._state()["incidents"].get(key, {}).get("outcome")
+
+    def close(self, key: str, outcome: str) -> None:
+        data = self._state()
+        incident = data["incidents"].setdefault(
+            key, {"session_id": key.rpartition("@")[0], "steps": [], "outcome": None}
+        )
+        incident["outcome"] = outcome
+        self._save()
+
+    def store_scan(self, verdicts: Iterable[Verdict]) -> None:
+        """Keep this scan's marked incidents: they are the "previous scan" of the next tick."""
+        marks = {v.key: v.log_complete for v in verdicts if v.marked}
+        data = self._state()
+        if marks != data["marks"]:
+            data["marks"] = marks
+            self._save()
+
+    def set_failed(self, keys: Iterable[str]) -> None:
+        """The incidents whose fresh check failed on this tick."""
+        data = self._state()
+        failed = sorted(set(keys))
+        if failed != data["failed"]:
+            data["failed"] = failed
+            self._save()
diff --git a/tests/unstick/__init__.py b/tests/unstick/__init__.py
new file mode 100644
index 0000000000..e69de29bb2
diff --git a/tests/unstick/scans.py b/tests/unstick/scans.py
new file mode 100644
index 0000000000..c66bd5b56e
--- /dev/null
+++ b/tests/unstick/scans.py
@@ -0,0 +1,59 @@
+"""Sweep outputs for the sender's tests, built by the sweep's own row builder."""
+
+from __future__ import annotations
+
+from dataclasses import replace
+from datetime import timedelta
+
+from superclaude.cli.sweep import report
+from superclaude.cli.sweep.classify import classify_all
+from superclaude.cli.sweep.models import TabMapEntry
+from superclaude.cli.unstick import proof
+from tests.sweep.test_classify import HOUR, entry, make_ctx, pane_row, sweep_input
+from tests.sweep.test_request_loop_facts import T0, _record, _tail, request
+
+#: the newest request of the standard log is at 1900 s; the scan is 60 s later
+NOW = T0 + timedelta(seconds=1960)
+SID = "s1"
+
+
+def records(first: int = 100, last: int = 1900) -> list[dict]:
+    return [_record("user", 0), *(request(s) for s in range(first, last + 1, 300))]
+
+
+def log(rows: list[dict] | None = None, *, complete: bool = True, **changes):
+    tail = _tail(records() if rows is None else rows, complete)
+    return replace(tail, session_id=SID, **{"helpers_complete": True, **changes})
+
+
+def terminals(*handles: str) -> list[TabMapEntry]:
+    return [entry(SID, pane=f"p{n}", handle=h) for n, h in enumerate(handles)]
+
+
+def scan(tail=None, *, tab_map=None, now=NOW, **inputs) -> dict:
+    """The sweep's output for one log; a worker row when ``orca_rows`` is given."""
+    tail = log() if tail is None else tail
+    tab_map = terminals("term_1") if tab_map is None else tab_map
+    inp = sweep_input(now, transcripts=[tail], tab_map=tab_map, **inputs)
+    ctx = make_ctx(now, window=6 * HOUR)
+    return report.to_json(classify_all(inp, ctx), ctx, "")
+
+
+def worker_scan(tail=None, **kw) -> dict:
+    """The same log joined to a worker attempt through its terminal record."""
+    fields = {k: kw.pop(k) for k in ("agent_wait", "agent_wait_present") if k in kw}
+    attempt = replace(pane_row("D1", T0), outcome="in_progress", task_id="t1", **fields)
+    tab_map = [entry(SID, handle="term_1")]
+    return scan(tail, tab_map=tab_map, orca_rows=[attempt], **kw)
+
+
+def key_of(output: dict, row: int = 0) -> str:
+    loop = output["rows"][row]["detail"]["request_loop"]
+    return proof.incident_key(loop["session_id"], loop["first_request_at"])
+
+
+def seen(output: dict, **changes) -> proof.Record:
+    """The record of a previous tick that marked every row of ``output``."""
+    empty = proof.Record({}, frozenset(), {}, frozenset())
+    marks = {v.key: True for v in proof.decide(output, empty, NOW) if v.marked}
+    return replace(empty, **{"marks": marks, **changes})
diff --git a/tests/unstick/test_proof.py b/tests/unstick/test_proof.py
new file mode 100644
index 0000000000..6630d65e99
--- /dev/null
+++ b/tests/unstick/test_proof.py
@@ -0,0 +1,246 @@
+"""The proof rule over rows the sweep builds (issue 1264, P1, P2, P3, P6, P7, P8)."""
+
+from __future__ import annotations
+
+import copy
+from dataclasses import replace
+from datetime import timedelta
+
+import pytest
+
+from superclaude.cli.unstick import proof
+from tests.sweep.test_classify import entry, pane_row, path_b  # noqa: F401  (fixture)
+from tests.sweep.test_request_loop_facts import T0, _record, reply, request
+
+from .scans import (
+    NOW,
+    SID,
+    key_of,
+    log,
+    records,
+    scan,
+    seen,
+    terminals,
+    worker_scan,
+)
+
+pytestmark = pytest.mark.usefixtures("path_b")
+
+
+def judge(output: dict, record: proof.Record | None = None, now=NOW) -> tuple[str, str]:
+    record = seen(output) if record is None else record
+    (got,) = proof.decide(output, record, now)
+    return got.verdict, got.reason
+
+
+def no(reason: str) -> tuple[str, str]:
+    return proof.NOT_CANDIDATE, reason
+
+
+def test_a_row_that_meets_every_clause_is_a_candidate():
+    for output in (scan(), worker_scan()):
+        assert judge(output) == (proof.CANDIDATE, "proven")
+    assert worker_scan()["rows"][0]["detail"]["request_loop"]["kind"] == "worker"
+    assert scan()["rows"][0]["detail"]["request_loop"]["kind"] == "unknown"
+
+
+def test_p1_a_helper_only_loop_is_reported_only():
+    output = scan()
+    output["rows"][0]["detail"]["dimensions"]["retry"] = "helper_hung"
+    assert judge(output) == (proof.REPORT_ONLY, "helper_hung")
+
+
+def test_p1_an_unmarked_row_is_not_a_candidate():
+    output = scan(log([_record("user", 1900)]))
+    assert output["rows"][0]["detail"]["dimensions"]["retry"] == "none"
+    assert judge(output) == no("not_marked")
+
+
+@pytest.mark.parametrize(
+    ("first_age", "newest_age", "reason"),
+    [
+        (1799, 60, "run_too_young"),
+        (1860, 421, "newest_request_too_old"),
+        (1860, -1, "newest_request_after_scan"),
+    ],
+)
+def test_p2_the_age_of_the_run(first_age, newest_age, reason):
+    output = scan()
+    loop = output["rows"][0]["detail"]["request_loop"]
+    loop["first_request_at"] = (NOW - timedelta(seconds=first_age)).isoformat()
+    loop["newest_request_at"] = (NOW - timedelta(seconds=newest_age)).isoformat()
+    assert judge(output, seen(output)) == no(reason)
+
+
+def test_p2_the_age_limits_are_inclusive():
+    output = scan()
+    loop = output["rows"][0]["detail"]["request_loop"]
+    loop["first_request_at"] = (NOW - timedelta(seconds=1800)).isoformat()
+    loop["newest_request_at"] = (NOW - timedelta(seconds=420)).isoformat()
+    assert judge(output) == (proof.CANDIDATE, "proven")
+
+
+def test_p3_the_previous_scan_must_have_marked_the_same_incident():
+    output = scan()
+    nothing = seen(output, marks={})
+    assert judge(output, nothing) == no("not_marked_on_previous_scan")
+    other = scan(log(records(first=200)))
+    assert key_of(other) != key_of(output)
+    assert judge(output, seen(other)) == no("not_marked_on_previous_scan")
+
+
+def test_p3_both_scans_must_have_read_the_log_completely():
+    output = scan()
+    partial = seen(output, marks={key_of(output): False})
+    assert judge(output, partial) == no("previous_log_incomplete")
+    cut = scan(log(records()[1:], complete=False))
+    assert judge(cut, seen(cut)) == no("log_incomplete")
+
+
+@pytest.mark.parametrize("build", [scan, worker_scan])
+def test_p6_a_row_that_waits_on_a_person(build):
+    output = build()
+    output["rows"][0]["waiting_kind"] = "a"
+    assert judge(output, seen(build())) == no("waits_on_a_person")
+
+
+def test_p6_a_worker_at_a_permission_prompt():
+    output = worker_scan(
+        agent_wait={"since": "2026-11-08T11:00:00Z"}, agent_wait_present=True
+    )
+    row = output["rows"][0]
+    assert row["waiting_kind"] == "a"
+    # the sweep itself drops the mark of a waiting row ...
+    assert judge(output) == no("not_marked")
+    # ... and the proof still refuses it when the mark is there
+    row["detail"]["dimensions"]["retry"] = "hung"
+    assert judge(output, seen(worker_scan())) == no("waits_on_a_person")
+
+
+@pytest.mark.parametrize("build", [scan, worker_scan])
+@pytest.mark.parametrize("name", ["unknown_rows", "excluded_rows"])
+def test_p6_an_open_ask_cannot_be_ruled_out(name, build):
+    output = build()
+    output["ask_coverage"][name] = [output["rows"][0]["row_id"]]
+    assert judge(output) == no(f"ask_coverage_{name}")
+
+
+@pytest.mark.parametrize("lifecycle", ["settled", "unknown"])
+def test_p6_a_worker_that_is_not_running(lifecycle):
+    output = worker_scan()
+    output["rows"][0]["detail"]["dimensions"]["lifecycle"] = lifecycle
+    assert judge(output) == no("lifecycle_not_running")
+
+
+def test_p6_a_replaced_worker_attempt():
+    old = replace(pane_row("D1", T0, task_id="t1"), outcome="in_progress")
+    later = pane_row("D2", T0 + timedelta(seconds=1), task_id="t1", join="p9")
+    output = scan(orca_rows=[old, later], tab_map=[entry(SID, handle="term_1")])
+    output["rows"] = [r for r in output["rows"] if r["row_id"] == "orca:D1"]
+    assert output["rows"][0]["detail"]["request_loop"]["replaced"] is True
+    assert judge(output) == no("replaced")
+
+
+@pytest.mark.parametrize("build", [scan, worker_scan])
+def test_p6_a_row_not_known_to_be_current(build):
+    output = build()
+    output["rows"][0]["detail"]["request_loop"]["replaced"] = None
+    assert judge(output, seen(build())) == no("replaced_unknown")
+
+
+@pytest.mark.parametrize("build", [scan, worker_scan])
+def test_p6_a_declared_wait_or_sleep_ends_the_run(build):
+    """A wait is started by a tool call, an ``assistant`` record: the row is no longer marked."""
+    output = build(log([*records(), reply(1910)]))
+    assert judge(output) == no("not_marked")
+
+
+def test_p7_a_helper_that_wrote_since_the_run_began():
+    wrote = scan(log(helper_newest_ts=T0 + timedelta(seconds=101)))
+    assert judge(wrote) == no("helper_wrote")
+    before = scan(log(helper_newest_ts=T0 + timedelta(seconds=100)))
+    assert judge(before) == (proof.CANDIDATE, "proven")
+    failed = scan(log(helpers_complete=False))
+    assert judge(failed) == no("helpers_incomplete")
+
+
+def test_p8_an_incident_with_a_step_is_spent():
+    output = scan()
+    done = seen(output, stepped=frozenset({key_of(output)}))
+    assert judge(output, done) == no("incident_has_a_step")
+
+
+def test_p8_one_attempt_until_a_real_reply():
+    output = scan(log([reply(50), *records()[1:]]))
+    reply_at = T0 + timedelta(seconds=50)
+    before = seen(output, attempts={SID: reply_at - timedelta(seconds=1)})
+    assert judge(output, before) == (proof.CANDIDATE, "proven")
+    after = seen(output, attempts={SID: reply_at})
+    assert judge(output, after) == no("no_reply_since_last_attempt")
+    silent = scan()
+    assert judge(silent, seen(silent, attempts={SID: T0})) == no(
+        "no_reply_since_last_attempt"
+    )
+
+
+@pytest.mark.parametrize(
+    ("handles", "reason"),
+    [((), "no_terminal"), (("term_1", "term_2"), "many_terminals")],
+)
+def test_only_one_recorded_terminal_can_be_acted_on(handles, reason):
+    output = scan(tab_map=terminals(*handles))
+    assert judge(output) == (proof.REPORT_ONLY, reason)
+
+
+WRONG = {
+    "session_id": 1,
+    "log_path": None,
+    "terminals": "term_1",
+    "kind": None,
+    "log_complete": "yes",
+    "first_request_at": "soon",
+    "newest_request_at": "2026-11-08T11:31:40",
+    "last_reply_at": "never",
+    "helper_newest_write_at": 5,
+    "helpers_complete": 1,
+    "replaced": 0,
+}
+
+
+@pytest.mark.parametrize("name", list(WRONG))
+def test_a_missing_or_wrong_field_is_never_a_pass(name):
+    output = scan()
+    record = seen(output)
+    loop = output["rows"][0]["detail"]["request_loop"]
+    assert set(loop) == set(WRONG)
+    loop[name] = WRONG[name]
+    assert judge(output, record) == no(f"{name}_wrong")
+    del loop[name]
+    assert judge(output, record) == no(f"{name}_missing")
+
+
+def test_a_kind_with_no_source_for_a_state_is_reported_only():
+    output = scan()
+    output["rows"][0]["detail"]["request_loop"]["kind"] = "coordinator"
+    assert judge(output) == (proof.REPORT_ONLY, "unknown_kind")
+
+
+def test_a_failed_check_goes_behind_a_newer_incident():
+    older = scan()
+    newer = scan(log(records(first=130, last=1930)))
+    second = copy.deepcopy(newer["rows"][0])
+    second["row_id"] = "transcript:s2"
+    second["detail"]["request_loop"]["session_id"] = "s2"
+    both = {**older, "rows": [second, older["rows"][0]]}
+    record = seen(both)
+
+    def order(record) -> list[str]:
+        return [v.session_id for v in proof.decide(both, record, NOW)]
+
+    assert order(record) == [SID, "s2"]
+    assert order(replace(record, failed=frozenset({key_of(older)}))) == ["s2", SID]
+
+
+def test_an_output_without_rows_gives_nothing():
+    assert proof.decide({}, seen(scan()), NOW) == ()
+    assert request(0)["type"] == "api-request"
diff --git a/tests/unstick/test_state.py b/tests/unstick/test_state.py
new file mode 100644
index 0000000000..af240c4543
--- /dev/null
+++ b/tests/unstick/test_state.py
@@ -0,0 +1,58 @@
+"""The sender's state file (issue 1264)."""
+
+from __future__ import annotations
+
+import pytest
+
+from superclaude.cli.unstick import proof
+from superclaude.cli.unstick.state import FILE_NAME, Damaged, SenderState
+from tests.sweep.test_classify import path_b  # noqa: F401  (fixture, used by name)
+
+from .scans import NOW, SID, key_of, scan
+
+
+def test_a_step_is_on_disk_before_a_crash(tmp_path):
+    state = SenderState.load(tmp_path)
+    state.record_step("k", SID, "escape-1", NOW)
+    again = SenderState.load(tmp_path)
+    assert (again.has_step("k"), again.steps("k")) == (True, ["escape-1"])
+    assert again.unfinished() == ("k",)
+    assert again.record().attempts == {SID: NOW}
+    again.close("k", "resumed")
+    last = SenderState.load(tmp_path)
+    assert (last.unfinished(), last.outcome("k")) == ((), "resumed")
+    assert last.record().stepped == {"k"}
+
+
+@pytest.mark.parametrize(
+    "text",
+    ["{not json", "[]", '{"marks": {}}', b"\xff".decode("latin-1")],
+)
+def test_a_damaged_file_is_reported_and_never_overwritten(tmp_path, text):
+    path = tmp_path / FILE_NAME
+    path.write_text(text, encoding="latin-1")
+    before = path.read_bytes()
+    for _tick in range(2):
+        state = SenderState.load(tmp_path)
+        assert state.damaged
+        with pytest.raises(Damaged):
+            state.record()  # no record, so no candidate
+        with pytest.raises(Damaged):
+            state.record_step("k", SID, "escape-1", NOW)
+        with pytest.raises(Damaged):
+            state.store_scan(())
+    assert path.read_bytes() == before
+
+
+@pytest.mark.usefixtures("path_b")
+def test_the_marks_of_one_tick_are_the_previous_scan_of_the_next(tmp_path):
+    output = scan()
+    state = SenderState.load(tmp_path)
+    first = proof.decide(output, state.record(), NOW)
+    assert first[0].reason == "not_marked_on_previous_scan"
+    state.store_scan(first)
+    state.set_failed([key_of(output)])
+    record = SenderState.load(tmp_path).record()
+    assert record.marks == {key_of(output): True}
+    assert record.failed == {key_of(output)}
+    assert proof.decide(output, record, NOW)[0].verdict == proof.CANDIDATE

--- new file src/superclaude/cli/unstick/proof.py ---
"""Which marked sessions are proven hung (issue 1264): a pure function over the sweep's output.

It applies P1, P2, P3, P6, P7 and P8 of the proof rule from published fields only; P4 and P5 need a
fresh read and belong to the acting step. A missing field or a wrong type is a named reason, never
a pass.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime

from superclaude.cli.sweep.models import RETRY_HELPER_HUNG, RETRY_HUNG

CANDIDATE = "candidate"
REPORT_ONLY = "report_only"
NOT_CANDIDATE = "not_candidate"

# P2: the run's first request is at least this old (source.md fact 2) ...
RUN_MIN_AGE_S = 1800
# ... and its newest request at most this old, so the client is still retrying.
NEWEST_REQUEST_MAX_AGE_S = 420

KINDS = ("worker", "unknown")

_NONE = type(None)
# every field of ``detail.request_loop`` with the types it may hold
_FIELDS: dict[str, tuple[type, ...]] = {
    "session_id": (str,),
    "log_path": (str,),
    "terminals": (list,),
    "kind": (str,),
    "log_complete": (bool,),
    "first_request_at": (str,),
    "newest_request_at": (str,),
    "last_reply_at": (str, _NONE),
    "helper_newest_write_at": (str, _NONE),
    "helpers_complete": (bool,),
    "replaced": (bool, _NONE),
}


@dataclass(frozen=True)
class Record:
    """What earlier ticks left behind, as the proof reads it."""

    marks: Mapping[str, bool]  # incident key -> log_complete on the previous scan
    stepped: frozenset[str]  # incidents with a recorded step
    attempts: Mapping[str, datetime]  # session id -> its last attempt
    failed: frozenset[str]  # incidents whose fresh check failed on the last tick


@dataclass(frozen=True)
class Verdict:
    row_id: str
    verdict: str
    reason: str
    key: str | None = None  # the incident: session id plus the run's first request time
    log_complete: bool = False
    marked: bool = False  # retry is "hung" and the incident has a key
    session_id: str | None = None
    first_request_at: str | None = None


def incident_key(session_id: str, first_request_at: str) -> str:
    return f"{session_id}@{first_request_at}"


def _time(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _judge(
    row: Mapping, coverage: object, record: Record, now: datetime
) -> tuple[str, str]:
    detail = row.get("detail")
    dimensions = detail.get("dimensions") if isinstance(detail, Mapping) else None
    if not isinstance(dimensions, Mapping) or "retry" not in dimensions:
        return NOT_CANDIDATE, "retry_missing"
    retry = dimensions["retry"]
    if retry == RETRY_HELPER_HUNG:  # P1: reported, never touched
        return REPORT_ONLY, "helper_hung"
    if retry != RETRY_HUNG:
        return NOT_CANDIDATE, "not_marked"

    loop = detail.get("request_loop")
    if not isinstance(loop, Mapping):
        return NOT_CANDIDATE, "request_loop_missing"
    for name, types in _FIELDS.items():
        if name not in loop:
            return NOT_CANDIDATE, f"{name}_missing"
        if type(loop[name]) not in types or loop[name] == "":
            return NOT_CANDIDATE, f"{name}_wrong"
    if not all(isinstance(t, str) and t for t in loop["terminals"]):
        return NOT_CANDIDATE, "terminals_wrong"
    times = {}
    for name in ("first_request_at", "newest_request_at"):
        times[name] = _time(loop[name])
        if times[name] is None:
            return NOT_CANDIDATE, f"{name}_wrong"
    for name in ("last_reply_at", "helper_newest_write_at"):
        times[name] = _time(loop[name])
        if times[name] is None and loop[name] is not None:
            return NOT_CANDIDATE, f"{name}_wrong"
    first, newest = times["first_request_at"], times["newest_request_at"]

    # P2
    if (now - first).total_seconds() < RUN_MIN_AGE_S:
        return NOT_CANDIDATE, "run_too_young"
    if newest > now:
        return NOT_CANDIDATE, "newest_request_after_scan"
    if (now - newest).total_seconds() > NEWEST_REQUEST_MAX_AGE_S:
        return NOT_CANDIDATE, "newest_request_too_old"

    # P3
    key = incident_key(loop["session_id"], loop["first_request_at"])
    if not loop["log_complete"]:
        return NOT_CANDIDATE, "log_incomplete"
    if key not in record.marks:
        return NOT_CANDIDATE, "not_marked_on_previous_scan"
    if record.marks[key] is not True:
        return NOT_CANDIDATE, "previous_log_incomplete"

    # P6
    if "waiting_kind" not in row:
        return NOT_CANDIDATE, "waiting_kind_missing"
    if row["waiting_kind"] is not None:
        return NOT_CANDIDATE, "waits_on_a_person"
    if not isinstance(coverage, Mapping):
        return NOT_CANDIDATE, "ask_coverage_missing"
    for name in ("unknown_rows", "excluded_rows"):
        listed = coverage.get(name)
        if not isinstance(listed, list):
            return NOT_CANDIDATE, "ask_coverage_missing"
        if row.get("row_id") in listed:
            return NOT_CANDIDATE, f"ask_coverage_{name}"
    kind = loop["kind"]
    if kind not in KINDS:  # no source for a protected state of another kind
        return REPORT_ONLY, "unknown_kind"
    if kind == "worker" and dimensions.get("lifecycle") != "running":
        return NOT_CANDIDATE, "lifecycle_not_running"
    if loop["replaced"] is not False:
        return NOT_CANDIDATE, "replaced" if loop["replaced"] else "replaced_unknown"

    # P7
    if not loop["helpers_complete"]:
        return NOT_CANDIDATE, "helpers_incomplete"
    helper = times["helper_newest_write_at"]
    if helper is not None and helper > first:
        return NOT_CANDIDATE, "helper_wrote"

    # P8
    if key in record.stepped:
        return NOT_CANDIDATE, "incident_has_a_step"
    attempt = record.attempts.get(loop["session_id"])
    reply = times["last_reply_at"]
    if attempt is not None and (reply is None or reply <= attempt):
        return NOT_CANDIDATE, "no_reply_since_last_attempt"

    # only a session with exactly one recorded terminal can be acted on
    if len(loop["terminals"]) != 1:
        return REPORT_ONLY, "no_terminal" if not loop["terminals"] else "many_terminals"
    return CANDIDATE, "proven"


def decide(output: Mapping, record: Record, now: datetime) -> tuple[Verdict, ...]:
    """One verdict per row of the sweep's ``output``; candidates first, in the order to try them.

    ``now`` is the scan time. A candidate whose fresh check did not fail on the last tick comes
    first, then the oldest first request.
    """
    rows = output.get("rows")
    verdicts = []
    for row in rows if isinstance(rows, list) else ():
        if not isinstance(row, Mapping):
            continue
        verdict, reason = _judge(row, output.get("ask_coverage"), record, now)
        detail = row.get("detail")
        detail = detail if isinstance(detail, Mapping) else {}
        loop = detail.get("request_loop")
        loop = loop if isinstance(loop, Mapping) else {}
        sid, first = loop.get("session_id"), loop.get("first_request_at")
        known = isinstance(sid, str) and bool(sid) and _time(first) is not None
        dimensions = detail.get("dimensions")
        verdicts.append(
            Verdict(
                row_id=str(row.get("row_id")),
                verdict=verdict,
                reason=reason,
                key=incident_key(sid, first) if known else None,
                log_complete=loop.get("log_complete") is True,
                marked=known
                and isinstance(dimensions, Mapping)
                and dimensions.get("retry") == RETRY_HUNG,
                session_id=sid if known else None,
                first_request_at=first if known else None,
            )
        )

    def order(v: Verdict) -> tuple:
        if v.verdict != CANDIDATE:
            return (1, False, 0.0)
        return (0, v.key in record.failed, _time(v.first_request_at).timestamp())

    return tuple(sorted(verdicts, key=order))

--- new file src/superclaude/cli/unstick/state.py ---
"""The sender's own state file, under the job's state folder (issue 1264).

A step is written before it is taken, so a crash never leaves a key unrecorded. A file that cannot
be read as this state is never overwritten: the load says damaged and the job sends nothing.

shortcut: incidents are kept for ever (a few lines each); prune when the file grows noticeably.
"""

from __future__ import annotations

import json
from collections.abc import Iterable
from datetime import datetime
from pathlib import Path

from superclaude.cli.engine.state import write_atomic

from .proof import Record, Verdict

FILE_NAME = "unstick.json"
_EMPTY = {"marks": {}, "incidents": {}, "attempts": {}, "failed": []}


class Damaged(Exception):
    """The state file exists and is not this state."""


def _checked(data: object) -> dict:
    if not isinstance(data, dict) or set(data) != set(_EMPTY):
        raise ValueError("shape")
    for name, empty in _EMPTY.items():
        if type(data[name]) is not type(empty):
            raise ValueError(name)
    for incident in data["incidents"].values():
        if not isinstance(incident["steps"], list) or "outcome" not in incident:
            raise ValueError("incident")
    for at in data["attempts"].values():
        if datetime.fromisoformat(at).tzinfo is None:
            raise ValueError("attempt time")
    return data


class SenderState:
    def __init__(self, path: Path, data: dict | None) -> None:
        self.path = path
        self._data = data

    @classmethod
    def load(cls, state_dir: Path) -> SenderState:
        path = Path(state_dir) / FILE_NAME
        try:
            text = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return cls(path, json.loads(json.dumps(_EMPTY)))
        except (OSError, UnicodeError):
            return cls(path, None)
        try:
            return cls(path, _checked(json.loads(text)))
        except (ValueError, TypeError, KeyError):
            return cls(path, None)

    @property
    def damaged(self) -> bool:
        return self._data is None

    def _state(self) -> dict:
        if self._data is None:
            raise Damaged(str(self.path))
        return self._data

    def _save(self) -> None:
        write_atomic(self.path, self._state())

    def record(self) -> Record:
        data = self._state()
        return Record(
            marks=dict(data["marks"]),
            stepped=frozenset(k for k, v in data["incidents"].items() if v["steps"]),
            attempts={
                sid: datetime.fromisoformat(at) for sid, at in data["attempts"].items()
            },
            failed=frozenset(data["failed"]),
        )

    def record_step(self, key: str, session_id: str, step: str, now: datetime) -> None:
        """Write the step before it is taken; it also counts as this session's attempt."""
        data = self._state()
        incident = data["incidents"].setdefault(
            key, {"session_id": session_id, "steps": [], "outcome": None}
        )
        incident["steps"].append({"step": step, "at": now.isoformat()})
        data["attempts"][session_id] = now.isoformat()
        self._save()

    def has_step(self, key: str) -> bool:
        return bool(self._state()["incidents"].get(key, {}).get("steps"))

    def steps(self, key: str) -> list[str]:
        incident = self._state()["incidents"].get(key, {})
        return [s["step"] for s in incident.get("steps", ())]

    def unfinished(self) -> tuple[str, ...]:
        """Incidents with a recorded step and no final outcome."""
        return tuple(
            key
            for key, value in self._state()["incidents"].items()
            if value["steps"] and value["outcome"] is None
        )

    def outcome(self, key: str) -> str | None:
        return self._state()["incidents"].get(key, {}).get("outcome")

    def close(self, key: str, outcome: str) -> None:
        data = self._state()
        incident = data["incidents"].setdefault(
            key, {"session_id": key.rpartition("@")[0], "steps": [], "outcome": None}
        )
        incident["outcome"] = outcome
        self._save()

    def store_scan(self, verdicts: Iterable[Verdict]) -> None:
        """Keep this scan's marked incidents: they are the "previous scan" of the next tick."""
        marks = {v.key: v.log_complete for v in verdicts if v.marked}
        data = self._state()
        if marks != data["marks"]:
            data["marks"] = marks
            self._save()

    def set_failed(self, keys: Iterable[str]) -> None:
        """The incidents whose fresh check failed on this tick."""
        data = self._state()
        failed = sorted(set(keys))
        if failed != data["failed"]:
            data["failed"] = failed
            self._save()

--- new file tests/unstick/__init__.py ---

--- new file tests/unstick/scans.py ---
"""Sweep outputs for the sender's tests, built by the sweep's own row builder."""

from __future__ import annotations

from dataclasses import replace
from datetime import timedelta

from superclaude.cli.sweep import report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import TabMapEntry
from superclaude.cli.unstick import proof
from tests.sweep.test_classify import HOUR, entry, make_ctx, pane_row, sweep_input
from tests.sweep.test_request_loop_facts import T0, _record, _tail, request

#: the newest request of the standard log is at 1900 s; the scan is 60 s later
NOW = T0 + timedelta(seconds=1960)
SID = "s1"


def records(first: int = 100, last: int = 1900) -> list[dict]:
    return [_record("user", 0), *(request(s) for s in range(first, last + 1, 300))]


def log(rows: list[dict] | None = None, *, complete: bool = True, **changes):
    tail = _tail(records() if rows is None else rows, complete)
    return replace(tail, session_id=SID, **{"helpers_complete": True, **changes})


def terminals(*handles: str) -> list[TabMapEntry]:
    return [entry(SID, pane=f"p{n}", handle=h) for n, h in enumerate(handles)]


def scan(tail=None, *, tab_map=None, now=NOW, **inputs) -> dict:
    """The sweep's output for one log; a worker row when ``orca_rows`` is given."""
    tail = log() if tail is None else tail
    tab_map = terminals("term_1") if tab_map is None else tab_map
    inp = sweep_input(now, transcripts=[tail], tab_map=tab_map, **inputs)
    ctx = make_ctx(now, window=6 * HOUR)
    return report.to_json(classify_all(inp, ctx), ctx, "")


def worker_scan(tail=None, **kw) -> dict:
    """The same log joined to a worker attempt through its terminal record."""
    fields = {k: kw.pop(k) for k in ("agent_wait", "agent_wait_present") if k in kw}
    attempt = replace(pane_row("D1", T0), outcome="in_progress", task_id="t1", **fields)
    tab_map = [entry(SID, handle="term_1")]
    return scan(tail, tab_map=tab_map, orca_rows=[attempt], **kw)


def key_of(output: dict, row: int = 0) -> str:
    loop = output["rows"][row]["detail"]["request_loop"]
    return proof.incident_key(loop["session_id"], loop["first_request_at"])


def seen(output: dict, **changes) -> proof.Record:
    """The record of a previous tick that marked every row of ``output``."""
    empty = proof.Record({}, frozenset(), {}, frozenset())
    marks = {v.key: True for v in proof.decide(output, empty, NOW) if v.marked}
    return replace(empty, **{"marks": marks, **changes})

--- new file tests/unstick/test_proof.py ---
"""The proof rule over rows the sweep builds (issue 1264, P1, P2, P3, P6, P7, P8)."""

from __future__ import annotations

import copy
from dataclasses import replace
from datetime import timedelta

import pytest

from superclaude.cli.unstick import proof
from tests.sweep.test_classify import entry, pane_row, path_b  # noqa: F401  (fixture)
from tests.sweep.test_request_loop_facts import T0, _record, reply, request

from .scans import (
    NOW,
    SID,
    key_of,
    log,
    records,
    scan,
    seen,
    terminals,
    worker_scan,
)

pytestmark = pytest.mark.usefixtures("path_b")


def judge(output: dict, record: proof.Record | None = None, now=NOW) -> tuple[str, str]:
    record = seen(output) if record is None else record
    (got,) = proof.decide(output, record, now)
    return got.verdict, got.reason


def no(reason: str) -> tuple[str, str]:
    return proof.NOT_CANDIDATE, reason


def test_a_row_that_meets_every_clause_is_a_candidate():
    for output in (scan(), worker_scan()):
        assert judge(output) == (proof.CANDIDATE, "proven")
    assert worker_scan()["rows"][0]["detail"]["request_loop"]["kind"] == "worker"
    assert scan()["rows"][0]["detail"]["request_loop"]["kind"] == "unknown"


def test_p1_a_helper_only_loop_is_reported_only():
    output = scan()
    output["rows"][0]["detail"]["dimensions"]["retry"] = "helper_hung"
    assert judge(output) == (proof.REPORT_ONLY, "helper_hung")


def test_p1_an_unmarked_row_is_not_a_candidate():
    output = scan(log([_record("user", 1900)]))
    assert output["rows"][0]["detail"]["dimensions"]["retry"] == "none"
    assert judge(output) == no("not_marked")


@pytest.mark.parametrize(
    ("first_age", "newest_age", "reason"),
    [
        (1799, 60, "run_too_young"),
        (1860, 421, "newest_request_too_old"),
        (1860, -1, "newest_request_after_scan"),
    ],
)
def test_p2_the_age_of_the_run(first_age, newest_age, reason):
    output = scan()
    loop = output["rows"][0]["detail"]["request_loop"]
    loop["first_request_at"] = (NOW - timedelta(seconds=first_age)).isoformat()
    loop["newest_request_at"] = (NOW - timedelta(seconds=newest_age)).isoformat()
    assert judge(output, seen(output)) == no(reason)


def test_p2_the_age_limits_are_inclusive():
    output = scan()
    loop = output["rows"][0]["detail"]["request_loop"]
    loop["first_request_at"] = (NOW - timedelta(seconds=1800)).isoformat()
    loop["newest_request_at"] = (NOW - timedelta(seconds=420)).isoformat()
    assert judge(output) == (proof.CANDIDATE, "proven")


def test_p3_the_previous_scan_must_have_marked_the_same_incident():
    output = scan()
    nothing = seen(output, marks={})
    assert judge(output, nothing) == no("not_marked_on_previous_scan")
    other = scan(log(records(first=200)))
    assert key_of(other) != key_of(output)
    assert judge(output, seen(other)) == no("not_marked_on_previous_scan")


def test_p3_both_scans_must_have_read_the_log_completely():
    output = scan()
    partial = seen(output, marks={key_of(output): False})
    assert judge(output, partial) == no("previous_log_incomplete")
    cut = scan(log(records()[1:], complete=False))
    assert judge(cut, seen(cut)) == no("log_incomplete")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_row_that_waits_on_a_person(build):
    output = build()
    output["rows"][0]["waiting_kind"] = "a"
    assert judge(output, seen(build())) == no("waits_on_a_person")


def test_p6_a_worker_at_a_permission_prompt():
    output = worker_scan(
        agent_wait={"since": "2026-11-08T11:00:00Z"}, agent_wait_present=True
    )
    row = output["rows"][0]
    assert row["waiting_kind"] == "a"
    # the sweep itself drops the mark of a waiting row ...
    assert judge(output) == no("not_marked")
    # ... and the proof still refuses it when the mark is there
    row["detail"]["dimensions"]["retry"] = "hung"
    assert judge(output, seen(worker_scan())) == no("waits_on_a_person")


@pytest.mark.parametrize("build", [scan, worker_scan])
@pytest.mark.parametrize("name", ["unknown_rows", "excluded_rows"])
def test_p6_an_open_ask_cannot_be_ruled_out(name, build):
    output = build()
    output["ask_coverage"][name] = [output["rows"][0]["row_id"]]
    assert judge(output) == no(f"ask_coverage_{name}")


@pytest.mark.parametrize("lifecycle", ["settled", "unknown"])
def test_p6_a_worker_that_is_not_running(lifecycle):
    output = worker_scan()
    output["rows"][0]["detail"]["dimensions"]["lifecycle"] = lifecycle
    assert judge(output) == no("lifecycle_not_running")


def test_p6_a_replaced_worker_attempt():
    old = replace(pane_row("D1", T0, task_id="t1"), outcome="in_progress")
    later = pane_row("D2", T0 + timedelta(seconds=1), task_id="t1", join="p9")
    output = scan(orca_rows=[old, later], tab_map=[entry(SID, handle="term_1")])
    output["rows"] = [r for r in output["rows"] if r["row_id"] == "orca:D1"]
    assert output["rows"][0]["detail"]["request_loop"]["replaced"] is True
    assert judge(output) == no("replaced")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_row_not_known_to_be_current(build):
    output = build()
    output["rows"][0]["detail"]["request_loop"]["replaced"] = None
    assert judge(output, seen(build())) == no("replaced_unknown")


@pytest.mark.parametrize("build", [scan, worker_scan])
def test_p6_a_declared_wait_or_sleep_ends_the_run(build):
    """A wait is started by a tool call, an ``assistant`` record: the row is no longer marked."""
    output = build(log([*records(), reply(1910)]))
    assert judge(output) == no("not_marked")


def test_p7_a_helper_that_wrote_since_the_run_began():
    wrote = scan(log(helper_newest_ts=T0 + timedelta(seconds=101)))
    assert judge(wrote) == no("helper_wrote")
    before = scan(log(helper_newest_ts=T0 + timedelta(seconds=100)))
    assert judge(before) == (proof.CANDIDATE, "proven")
    failed = scan(log(helpers_complete=False))
    assert judge(failed) == no("helpers_incomplete")


def test_p8_an_incident_with_a_step_is_spent():
    output = scan()
    done = seen(output, stepped=frozenset({key_of(output)}))
    assert judge(output, done) == no("incident_has_a_step")


def test_p8_one_attempt_until_a_real_reply():
    output = scan(log([reply(50), *records()[1:]]))
    reply_at = T0 + timedelta(seconds=50)
    before = seen(output, attempts={SID: reply_at - timedelta(seconds=1)})
    assert judge(output, before) == (proof.CANDIDATE, "proven")
    after = seen(output, attempts={SID: reply_at})
    assert judge(output, after) == no("no_reply_since_last_attempt")
    silent = scan()
    assert judge(silent, seen(silent, attempts={SID: T0})) == no(
        "no_reply_since_last_attempt"
    )


@pytest.mark.parametrize(
    ("handles", "reason"),
    [((), "no_terminal"), (("term_1", "term_2"), "many_terminals")],
)
def test_only_one_recorded_terminal_can_be_acted_on(handles, reason):
    output = scan(tab_map=terminals(*handles))
    assert judge(output) == (proof.REPORT_ONLY, reason)


WRONG = {
    "session_id": 1,
    "log_path": None,
    "terminals": "term_1",
    "kind": None,
    "log_complete": "yes",
    "first_request_at": "soon",
    "newest_request_at": "2026-11-08T11:31:40",
    "last_reply_at": "never",
    "helper_newest_write_at": 5,
    "helpers_complete": 1,
    "replaced": 0,
}


@pytest.mark.parametrize("name", list(WRONG))
def test_a_missing_or_wrong_field_is_never_a_pass(name):
    output = scan()
    record = seen(output)
    loop = output["rows"][0]["detail"]["request_loop"]
    assert set(loop) == set(WRONG)
    loop[name] = WRONG[name]
    assert judge(output, record) == no(f"{name}_wrong")
    del loop[name]
    assert judge(output, record) == no(f"{name}_missing")


def test_a_kind_with_no_source_for_a_state_is_reported_only():
    output = scan()
    output["rows"][0]["detail"]["request_loop"]["kind"] = "coordinator"
    assert judge(output) == (proof.REPORT_ONLY, "unknown_kind")


def test_a_failed_check_goes_behind_a_newer_incident():
    older = scan()
    newer = scan(log(records(first=130, last=1930)))
    second = copy.deepcopy(newer["rows"][0])
    second["row_id"] = "transcript:s2"
    second["detail"]["request_loop"]["session_id"] = "s2"
    both = {**older, "rows": [second, older["rows"][0]]}
    record = seen(both)

    def order(record) -> list[str]:
        return [v.session_id for v in proof.decide(both, record, NOW)]

    assert order(record) == [SID, "s2"]
    assert order(replace(record, failed=frozenset({key_of(older)}))) == ["s2", SID]


def test_an_output_without_rows_gives_nothing():
    assert proof.decide({}, seen(scan()), NOW) == ()
    assert request(0)["type"] == "api-request"

--- new file tests/unstick/test_state.py ---
"""The sender's state file (issue 1264)."""

from __future__ import annotations

import pytest

from superclaude.cli.unstick import proof
from superclaude.cli.unstick.state import FILE_NAME, Damaged, SenderState
from tests.sweep.test_classify import path_b  # noqa: F401  (fixture, used by name)

from .scans import NOW, SID, key_of, scan


def test_a_step_is_on_disk_before_a_crash(tmp_path):
    state = SenderState.load(tmp_path)
    state.record_step("k", SID, "escape-1", NOW)
    again = SenderState.load(tmp_path)
    assert (again.has_step("k"), again.steps("k")) == (True, ["escape-1"])
    assert again.unfinished() == ("k",)
    assert again.record().attempts == {SID: NOW}
    again.close("k", "resumed")
    last = SenderState.load(tmp_path)
    assert (last.unfinished(), last.outcome("k")) == ((), "resumed")
    assert last.record().stepped == {"k"}


@pytest.mark.parametrize(
    "text",
    ["{not json", "[]", '{"marks": {}}', b"\xff".decode("latin-1")],
)
def test_a_damaged_file_is_reported_and_never_overwritten(tmp_path, text):
    path = tmp_path / FILE_NAME
    path.write_text(text, encoding="latin-1")
    before = path.read_bytes()
    for _tick in range(2):
        state = SenderState.load(tmp_path)
        assert state.damaged
        with pytest.raises(Damaged):
            state.record()  # no record, so no candidate
        with pytest.raises(Damaged):
            state.record_step("k", SID, "escape-1", NOW)
        with pytest.raises(Damaged):
            state.store_scan(())
    assert path.read_bytes() == before


@pytest.mark.usefixtures("path_b")
def test_the_marks_of_one_tick_are_the_previous_scan_of_the_next(tmp_path):
    output = scan()
    state = SenderState.load(tmp_path)
    first = proof.decide(output, state.record(), NOW)
    assert first[0].reason == "not_marked_on_previous_scan"
    state.store_scan(first)
    state.set_failed([key_of(output)])
    record = SenderState.load(tmp_path).record()
    assert record.marks == {key_of(output): True}
    assert record.failed == {key_of(output)}
    assert proof.decide(output, record, NOW)[0].verdict == proof.CANDIDATE

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t4-protected-cases.md ---
# Task 4: the test behind each protected state of P6

Tests are in `tests/unstick/test_proof.py` unless named otherwise. "both" means the test runs for a worker row and for a row of unknown kind.

| State | `worker` rows | `unknown` rows |
|---|---|---|
| Waits on a person | `test_p6_a_row_that_waits_on_a_person` (both) | same |
| Permission prompt | `test_p6_a_worker_at_a_permission_prompt` | excluded by P5 at the acting step: Task 5, `tests/unstick/test_act.py`, the `permission-prompt.json` case |
| Open ask | `test_p6_an_open_ask_cannot_be_ruled_out` (both) | same |
| Settled attempt | `test_p6_a_worker_that_is_not_running` | a log row has no attempt; see the open limit below |
| Replaced attempt | `test_p6_a_replaced_worker_attempt`, `test_p6_a_row_not_known_to_be_current` | `test_p6_a_row_not_known_to_be_current` |
| Declared wait or sleep | `test_p6_a_declared_wait_or_sleep_ends_the_run` (both) | same |

Open limit (Task 3): a worker session resumed in another terminal pane is a log row and can read as not replaced, also when its attempt is settled. No test or clause excludes it.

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
