971e8a34d7e5e94e6ce72c90c1ac26a6d14152a5
Review one task for spec compliance.

Task brief: ## Task 7: Record every final outcome, show it in the sweep report and tell the coordinator once

Covers: REQ-1264002, REQ-1264005

Depends on: Task 6

Decision stated here, as `./source.md` correction 9 requires: the source's first wording asked for the report "through the sweep report and the existing wake". The existing wake covers worker rows only, so it cannot report a coordinator session or a session of unknown kind. This plan therefore reports each final outcome in two ways that cover every kind of session.

Record. Final outcomes are `resumed`, `interrupted_not_resumed`, `still_busy` (the limit of 2 Escapes was reached), `uncertain` and `refused`. A candidate whose check A failed gets the entry `not_sent` with the failed clause; it is not final (the incident can be a candidate again), it is written once per incident and per failed clause, it is shown in the sweep report like the others, and it gets one message per incident, for its first entry only. Each is written to the sender's state (Task 4) and, as one line of JSON per outcome, appended to `outcomes.jsonl` in the job's state folder: incident key, row id, kind, outcome, count of Escapes, whether the resume line was typed, step times. No log or screen text.

Sweep report. `src/superclaude/cli/sweep/report.py` gains a short list, "Recent recovery outcomes", after the place of the section "Sessions in a request loop" (`REQUEST_LOOP_HEADING`, line 687): every line of `outcomes.jsonl` of the same checkout's engine state written in the last 24 hours (each line holds its time), whether or not the session is still marked, also when no row is marked. The list says it can be up to 1800 s old, because a quiet tick reuses the last report (M-04). Reading that file sends nothing and adds no command to the sweep's list. A missing file is normal and gives no list and no line; an unreadable file gives one line that says the sender's record could not be read (M-18). Add to `REQUEST_LOOP_LIMITS` (line 699) the sentences: a session the sweep did not read completely is not helped; a session with no single recorded terminal is reported and never typed into; a helper-only loop is never acted on. The list is in neither `WATCH_CONSUMED_FIELDS` nor `QUIET_FINGERPRINT_FIELDS` (M-04).

Message. After an incident reaches a final outcome, the job sends, at the place in the tick that Task 6 fixes, one status message to the coordinator Run of the checkout with the Task 1 report form, found with `find_coordinator_run` (`src/superclaude/cli/coord_watch/target.py` line 66; reuse it and its read commands, adding those read forms to the sender's list and its allowlist test). `find_coordinator_run` gains two optional parameters, its runner and its per-call limit, whose defaults leave its present callers unchanged; the sender passes its `checked_runner` and `UNSTICK_CALL_TIMEOUT_S`. An `unreadable` result keeps the message owed (M-05). The subject starts with `[UNSTICK]`; the body names the row id, the kind, the outcome, the count of Escapes and whether the resume line was typed. The message is recorded before it is sent and is sent once: an unknown send result is not retried. When no coordinator Run is found, the outcome stays in the record and in the sweep report, and nothing is sent. `report_only` rows (Task 4) get no message from the sender: the sweep report section already lists them. With the switch off the job sends no message, and an entry written while it is off never owes one (M-19).

Acceptance criteria:
- `tests/unstick/test_module.py` passes with added cases: one record line and one message per final outcome and none on later ticks; `still_busy` after two Escapes is reported and no key is sent on any later tick, also when the row stays marked for 10 more scans; an unknown result of the message send is not retried; no Run found sends nothing and keeps the record.
- It shows an unreadable Run lookup keeps the message owed, and a lookup that keeps failing does not stop the acting step (M-05).
- A test asserts that the record line, subject, body and payload built from a row whose log and screen hold marker text contain none of that text.
- Tests under `tests/sweep/` show: the list shows the outcomes of the last 24 hours, for marked and unmarked sessions; an action on one tick and a cleared mark on the next still shows the outcome, with and without a coordinator Run (M-04); with no file the report equals today's apart from the new sentences of the limits, and an unreadable file gives the one line (M-18); the new sentences are in the printed limits; the quiet-tick fingerprint does not change when an outcome line is appended.
- It shows: with the switch on, a candidate whose check A fails on 5 ticks in a row for the same clause gives one `not_sent` record line and one message; a second, different failed clause gives a second line and no second message. With the switch off the same failing check writes its record and sends no message and no key (M-19).
- `tests/engine/test_allowlist_unstick.py` passes with the added read forms and still rejects every other command; `tests/engine/test_allowlist_sweep.py` passes unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/registry.py:13


AC ids, in order of the bullets: T7.AC1, T7.AC2, T7.AC3, T7.AC4, T7.AC5, T7.AC6, T7.AC7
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


Start sha: 971e8a34d7e5e94e6ce72c90c1ac26a6d14152a5
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/target.py b/src/superclaude/cli/coord_watch/target.py
index 059ea66ecb..78bcb3db4e 100644
--- a/src/superclaude/cli/coord_watch/target.py
+++ b/src/superclaude/cli/coord_watch/target.py
@@ -36,9 +36,9 @@ def _unreadable(cause: str) -> Discovery:
     return Discovery("unreadable", message=cause)
 
 
-def _no_time(ctx: ModuleContext) -> bool:
+def _no_time(ctx: ModuleContext, per_call_s: float | None = None) -> bool:
     """True when less time is left than the Orca call that follows needs (it cannot be cut short)."""
-    wanted = orca.ORCA_TIMEOUT_SECONDS
+    wanted = orca.ORCA_TIMEOUT_SECONDS if per_call_s is None else per_call_s
     return call_timeout(ctx, wanted) < wanted
 
 
@@ -63,17 +63,27 @@ def _origin_name(ctx: ModuleContext) -> tuple[str | None, str]:
     return repo_name_from_origin(proc.stdout)
 
 
-def find_coordinator_run(ctx: ModuleContext) -> Discovery:
-    """The coordinator Run of this checkout: ``found`` with its id, or why none was chosen."""
-    if _no_time(ctx):
+def find_coordinator_run(
+    ctx: ModuleContext, runner=None, per_call_s: float | None = None
+) -> Discovery:
+    """The coordinator Run of this checkout: ``found`` with its id, or why none was chosen.
+
+    ``runner`` and ``per_call_s`` are for a caller with its own checked runner and time limit
+    (issue 1264); without them the watcher's runner and the 30 s of the Orca call apply.
+    """
+    if _no_time(ctx, per_call_s):
         return _unreadable(NO_TIME)
     name, cause = _origin_name(ctx)
     if name is None:
         return _unreadable(cause)
-    if _no_time(ctx):  # the git read took time: the Orca read must still fit
+    if _no_time(
+        ctx, per_call_s
+    ):  # the git read took time: the Orca read must still fit
         return _unreadable(NO_TIME)
     try:
-        rows = orca.read_run_list(read_runner, ready=lambda: not _no_time(ctx))
+        rows = orca.read_run_list(
+            runner or read_runner, ready=lambda: not _no_time(ctx, per_call_s)
+        )
     except ArgvRejected:
         raise  # a bug in this file, not a lookup failure
     except FileNotFoundError:
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index f3458873a9..26b0228e23 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -49,6 +49,7 @@ import unicodedata
 from datetime import datetime
 
 from superclaude import __version__
+from superclaude.cli.engine.state import engine_dir, root_key
 from superclaude.contracts import progress as progress_contract
 
 from .models import (
@@ -736,8 +737,70 @@ REQUEST_LOOP_LIMITS = (
     "A worker row that is still hung and turns live but silent after 45 minutes without a reply "
     "wakes once more.",
     "Rows in these cases still appear in this section.",
+    "A session the sweep did not read completely is not helped by the recovery job.",
+    "A session with no single recorded terminal is reported and never typed into.",
+    "A loop that is only in a helper log is never acted on.",
 )
 
+RECOVERY_HEADING = "### Recent recovery outcomes ({n})"
+RECOVERY_LINE = (
+    "What the unstick job recorded in the last 24 hours. This list can be up to 1800 seconds "
+    "old, because a quiet tick reuses the last report."
+)
+RECOVERY_UNREAD = "The recovery job's record could not be read."
+RECOVERY_WINDOW_S = 24 * 3600
+RECOVERY_READ_CAP = 1024 * 1024  # the newest entries; a day of them is far smaller
+
+
+def _recovery_outcomes(ctx: SweepContext) -> list[str]:
+    """The unstick job's entries of the last 24 hours for this checkout (issue 1264).
+
+    Read only. No file is normal and prints nothing.
+    """
+    path = engine_dir(root_key(ctx.root)) / "unstick" / "outcomes.jsonl"
+    try:
+        with open(path, "rb") as handle:
+            size = handle.seek(0, 2)
+            handle.seek(max(0, size - RECOVERY_READ_CAP))
+            lines = handle.read().decode("utf-8", "replace").splitlines()
+    except FileNotFoundError:
+        return []
+    except OSError:
+        return ["", RECOVERY_UNREAD]
+    if size > RECOVERY_READ_CAP:
+        lines = lines[1:]
+    body, unread = [], False
+    for line in lines:
+        try:
+            entry = json.loads(line)
+            at = datetime.fromisoformat(entry["at"])
+            age = (ctx.now - at).total_seconds()
+            cells = (
+                sanitize(entry["at"]),
+                sanitize(str(entry["row_id"])),
+                sanitize(str(entry["kind"])),
+                sanitize(
+                    f"{entry['outcome']} ({entry['clause']})"
+                    if entry.get("clause")
+                    else str(entry["outcome"])
+                ),
+                str(int(entry["escapes"])),
+                "yes" if entry["typed"] else "no",
+            )
+        except (ValueError, TypeError, KeyError):
+            unread = True
+            continue
+        if age <= RECOVERY_WINDOW_S:
+            body.append(cells)
+    out = []
+    if body:
+        headers = ("Time", "ID", "Kind", "Outcome", "Escapes", "Line typed")
+        out += ["", RECOVERY_HEADING.format(n=len(body)), "", RECOVERY_LINE, ""]
+        out.append(_table(headers, body))
+    if unread:
+        out += ["", RECOVERY_UNREAD]
+    return out
+
 
 def _run_text(run: RequestRun, now: datetime) -> str:
     first = _age_text(int((now - run.first_ts).total_seconds()))
@@ -786,7 +849,8 @@ def _request_loops(result: SweepResult, ctx: SweepContext) -> list[str]:
 
 
 def _sessions(result: SweepResult, ctx: SweepContext) -> str:
-    return "\n".join([_sessions_table(result, ctx), *_request_loops(result, ctx)])
+    parts = [_sessions_table(result, ctx), *_request_loops(result, ctx)]
+    return "\n".join([*parts, *_recovery_outcomes(ctx)])
 
 
 def _sessions_table(result: SweepResult, ctx: SweepContext) -> str:
diff --git a/src/superclaude/cli/unstick/module.py b/src/superclaude/cli/unstick/module.py
index 3d147eb8eb..a2d74d02a0 100644
--- a/src/superclaude/cli/unstick/module.py
+++ b/src/superclaude/cli/unstick/module.py
@@ -19,6 +19,7 @@ from datetime import datetime, timezone
 from pathlib import Path
 from typing import Any
 
+from superclaude.cli.coord_watch.policy import WATCH_READ_GIT
 from superclaude.cli.engine.allowlist import check
 from superclaude.cli.engine.contract import (
     Allowlist,
@@ -30,8 +31,8 @@ from superclaude.cli.engine.contract import (
 from superclaude.cli.sweep import probes
 from superclaude.cli.sweep.scope import project_scope
 
-from . import proof
-from .act import INTERRUPTED, Deps, Target, act
+from . import proof, record
+from .act import INTERRUPTED, NOT_SENT, WOULD_ACT, Deps, Target, act
 from .policy import UNSTICK_ORCA
 from .state import SenderState
 
@@ -97,8 +98,22 @@ class UnstickModule:
         state = SenderState.load(ctx.state_dir)
         if state.damaged:  # never overwritten, and nothing is sent while it is there
             return _done("state_damaged", "state_damaged", file=str(state.path))
+        sending = may_send(ctx.root)
         for key in state.unfinished():  # no continuation: report it, send nothing
             state.close(key, INTERRUPTED)
+            record.note(state, key, INTERRUPTED, self.now(), owe=sending)
+        done = self._act(result, state, ctx, sending)
+        if sending:  # after the keys, so message work never stops them (M-05)
+            record.send_owed(ctx, state)
+        return done
+
+    def _act(
+        self,
+        result: Mapping | None,
+        state: SenderState,
+        ctx: ModuleContext,
+        sending: bool,
+    ) -> ModuleOutput:
         if result is None:
             state.store_scan(
                 ()
@@ -109,6 +124,11 @@ class UnstickModule:
         first = next((v for v in verdicts if v.verdict == proof.CANDIDATE), None)
         if first is None:
             return _done("no_candidate")
+        row = next(r for r in result["rows"] if r.get("row_id") == first.row_id)
+        state.incident(first.key).update(
+            row_id=first.row_id, kind=row["detail"]["request_loop"]["kind"]
+        )
+        state.save()
         deps = Deps(
             now=self.now,
             sleep=self.sleep,
@@ -119,11 +139,19 @@ class UnstickModule:
             _target(result, first),
             state,
             deps,
-            send_enabled=may_send(ctx.root),
+            send_enabled=sending,
             step_budget_s=UNSTICK_STEP_BUDGET_S,
         )
         if acted is None:
             return _done("no_time", row_id=first.row_id)
+        record.note(
+            state,
+            first.key,
+            acted.outcome,
+            self.now(),
+            clause=acted.clause if acted.outcome in (NOT_SENT, WOULD_ACT) else None,
+            owe=sending,
+        )
         return _done(acted.outcome, row_id=first.row_id, clause=acted.clause)
 
 
@@ -143,8 +171,10 @@ SPEC = ModuleSpec(
     # 100 (sweep) + 45 (asks) + 60 (coord_watch) + 65 + 30 overhead = 300 s of the 300 s tick
     timeout_s=UNSTICK_STEP_BUDGET_S + UNSTICK_MARGIN_S,
     allowlist=Allowlist(
-        orca=UNSTICK_ORCA.templates,
+        orca=UNSTICK_ORCA.templates,  # the keys, the reads, the Run list and the report
+        git=WATCH_READ_GIT.templates,  # the origin read of the Run lookup
         check_orca=functools.partial(check, UNSTICK_ORCA),
+        check_git=functools.partial(check, WATCH_READ_GIT),
     ),
     needs=("sweep",),
 )
diff --git a/src/superclaude/cli/unstick/policy.py b/src/superclaude/cli/unstick/policy.py
index 43f9d6dcc7..7839889586 100644
--- a/src/superclaude/cli/unstick/policy.py
+++ b/src/superclaude/cli/unstick/policy.py
@@ -11,7 +11,7 @@ import functools
 
 from superclaude.cli.asks.policy import TERMINAL_HANDLE_RE, Runner, checked_runner
 from superclaude.cli.engine import orca
-from superclaude.cli.engine.allowlist import Policy
+from superclaude.cli.engine.allowlist import RUN_LIST, Policy
 from superclaude.cli.sweep.ledger import RUN_ID_RE
 
 UNSTICK_CALL_TIMEOUT_S = 4
@@ -66,6 +66,7 @@ _PARTS = (
     UNSTICK_TYPE,
     UNSTICK_ENTER,
     UNSTICK_REPORT,
+    RUN_LIST,  # the lookup of the coordinator Run, read only
 )
 # The whole allowlist of the job; each runner below checks against its own, narrower policy.
 UNSTICK_ORCA = Policy(
@@ -86,3 +87,4 @@ clear_runner = checked_runner(UNSTICK_CLEAR, _runner)
 type_runner = checked_runner(UNSTICK_TYPE, _runner)
 enter_runner = checked_runner(UNSTICK_ENTER, _runner)
 report_runner = checked_runner(UNSTICK_REPORT, _runner)
+run_list_runner = checked_runner(RUN_LIST, _runner)
diff --git a/src/superclaude/cli/unstick/record.py b/src/superclaude/cli/unstick/record.py
new file mode 100644
index 0000000000..a8b4ff246a
--- /dev/null
+++ b/src/superclaude/cli/unstick/record.py
@@ -0,0 +1,108 @@
+"""What the sender did, written down once and told to the coordinator once (issue 1264).
+
+Every final outcome, the first failed check per clause and a would-act of a switched-off job get one
+line in ``outcomes.jsonl`` of the job's state folder; the sweep report lists them. A message is owed
+only for an entry written while the switch was on: one for a final outcome and one for the first
+failed check of an incident. It is taken off the list before it is sent and never sent again. No
+entry, subject, body or payload holds log or screen text: every value is an id, a time, a count or
+one of this package's fixed words.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+from datetime import datetime
+
+from superclaude.cli.coord_watch.target import find_coordinator_run
+from superclaude.cli.engine.contract import ModuleContext, remaining_s
+
+from . import policy
+from .act import NOT_SENT, WOULD_ACT
+from .state import SenderState
+
+FILE_NAME = "outcomes.jsonl"  # ``sweep/report.py`` reads it under the same name
+PREFIX = "[UNSTICK]"
+
+
+def note(
+    state: SenderState,
+    key: str,
+    outcome: str,
+    now: datetime,
+    *,
+    clause: str | None = None,
+    owe: bool,
+) -> bool:
+    """Write the entry of ``outcome`` unless the incident already has it. True when written."""
+    final = outcome not in (NOT_SENT, WOULD_ACT)
+    mark = outcome if final else f"{outcome}:{clause}"
+    incident = state.incident(key)
+    if mark in incident["noted"]:
+        return False
+    steps = incident["steps"]
+    names = [s["step"] for s in steps]
+    entry = {
+        "at": now.isoformat(),
+        "incident": key,
+        "row_id": incident.get("row_id"),
+        "kind": incident.get("kind"),
+        "outcome": outcome,
+        "clause": clause,
+        "escapes": sum(1 for n in names if n.startswith("escape")),
+        "typed": "resume" in names,
+        "steps": steps,
+    }
+    with open(state.path.parent / FILE_NAME, "a", encoding="utf-8") as handle:
+        handle.write(json.dumps(entry, sort_keys=True) + "\n")
+    incident["noted"].append(mark)
+    told = any(m.startswith(f"{NOT_SENT}:") for m in incident["noted"][:-1])
+    if owe and outcome != WOULD_ACT and not (outcome == NOT_SENT and told):
+        incident["owed"].append(entry)
+    state.save()
+    return True
+
+
+def message(entry: dict) -> tuple[str, str, str]:
+    """Subject, body and payload of one entry."""
+    fields = ("row_id", "kind", "outcome", "clause", "escapes", "typed")
+    facts = {name: entry.get(name) for name in fields}
+    typed = "was typed" if facts["typed"] else "was not typed"
+    reason = f", failed check {facts['clause']}" if facts["clause"] else ""
+    subject = f"{PREFIX} {facts['outcome']} {facts['row_id']}"
+    body = (
+        f"{PREFIX} Session {facts['row_id']} (kind {facts['kind']}): outcome "
+        f"{facts['outcome']}{reason}. Escapes sent: {facts['escapes']}. The resume line {typed}."
+    )
+    return subject, body, json.dumps(facts, sort_keys=True, separators=(",", ":"))
+
+
+def send_owed(ctx: ModuleContext, state: SenderState) -> None:
+    """Send what is still owed, with the time left. With no Run found it stays in the record."""
+    owed = state.owed()
+    if not owed:
+        return
+    found = find_coordinator_run(
+        ctx, policy.run_list_runner, policy.UNSTICK_CALL_TIMEOUT_S
+    )
+    if found.kind == "unreadable":
+        return  # still owed: a later tick asks again
+    for key, entry in owed:
+        if found.kind == "found" and remaining_s(ctx) < policy.UNSTICK_CALL_TIMEOUT_S:
+            return
+        state.incident(key)["owed"].remove(entry)
+        state.save()  # before the send: an unknown result is never sent again
+        if found.kind != "found":
+            continue
+        subject, body, payload = message(entry)
+        argv = [
+            *("orchestration", "send", "--to", f"run:{found.run_id}"),
+            *("--type", "status", "--subject", subject, "--body", body),
+            *("--payload", payload, "--from", policy.UNSTICK_FROM, "--json"),
+        ]
+        try:
+            policy.report_runner(argv)
+        except subprocess.SubprocessError:
+            pass
+        except FileNotFoundError:
+            pass  # no terminal program: nothing left to retry
diff --git a/src/superclaude/cli/unstick/state.py b/src/superclaude/cli/unstick/state.py
index a84ce42afa..22870ffe1b 100644
--- a/src/superclaude/cli/unstick/state.py
+++ b/src/superclaude/cli/unstick/state.py
@@ -36,6 +36,9 @@ def _checked(data: object) -> dict:
             raise ValueError("incident")
         if not all(isinstance(s["step"], str) for s in incident["steps"]):
             raise ValueError("step")
+        for name in ("noted", "owed"):
+            if not isinstance(incident.get(name, []), list):
+                raise ValueError(name)
     if not all(isinstance(v, bool) for v in data["marks"].values()):
         raise ValueError("mark")
     if not all(isinstance(k, str) for k in data["failed"]):
@@ -98,6 +101,27 @@ class SenderState:
         data["attempts"][session_id] = now.isoformat()
         self._save()
 
+    def incident(self, key: str) -> dict:
+        """The incident's entry, made when missing; ``save`` writes it."""
+        incident = self._state()["incidents"].setdefault(
+            key,
+            {"session_id": key.rpartition("@")[0], "steps": [], "outcome": None},
+        )
+        incident.setdefault("noted", [])
+        incident.setdefault("owed", [])
+        return incident
+
+    def save(self) -> None:
+        self._save()
+
+    def owed(self) -> list[tuple[str, dict]]:
+        """Every message still owed, with the incident it belongs to."""
+        return [
+            (key, entry)
+            for key, value in self._state()["incidents"].items()
+            for entry in value.get("owed", ())
+        ]
+
     def has_step(self, key: str) -> bool:
         return bool(self._state()["incidents"].get(key, {}).get("steps"))
 
diff --git a/tests/engine/test_registry_modules.py b/tests/engine/test_registry_modules.py
index a7453bf461..b37b0eca98 100644
--- a/tests/engine/test_registry_modules.py
+++ b/tests/engine/test_registry_modules.py
@@ -84,7 +84,8 @@ def test_the_unstick_spec_values():
     )
     assert spec.timeout_s <= 65
     assert spec.allowlist.orca == UNSTICK_ORCA.templates
-    assert (spec.allowlist.git, spec.allowlist.gh) == ((), ())
+    assert spec.allowlist.git == WATCH_READ_GIT.templates  # the Run lookup's origin read
+    assert spec.allowlist.gh == ()
 
 
 def test_the_watcher_loads_its_module_object_by_the_name_of_its_spec():
diff --git a/tests/sweep/test_recovery_outcomes.py b/tests/sweep/test_recovery_outcomes.py
new file mode 100644
index 0000000000..bbd1aee204
--- /dev/null
+++ b/tests/sweep/test_recovery_outcomes.py
@@ -0,0 +1,80 @@
+"""The report's list of recovery outcomes, read from the sender's record (issue 1264)."""
+
+from __future__ import annotations
+
+import json
+from datetime import timedelta
+
+import pytest
+
+from superclaude.cli.engine.state import engine_dir, root_key
+from superclaude.cli.sweep import contract, report
+from superclaude.cli.sweep.classify import classify_all
+from superclaude.cli.unstick import record
+
+from .test_classify import at, make_ctx, sweep_input
+
+NOW = at(12)
+
+
+@pytest.fixture
+def outcomes(tmp_path, monkeypatch):
+    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path))
+    folder = engine_dir(root_key(make_ctx(NOW).root)) / "unstick"
+    folder.mkdir(parents=True)
+    return folder / record.FILE_NAME
+
+
+def entry(hours_ago: float, row_id: str, **changes) -> str:
+    fields = {
+        "at": (NOW - timedelta(hours=hours_ago)).isoformat(),
+        "row_id": row_id,
+        "kind": "unknown",
+        "outcome": "resumed",
+        "clause": None,
+        "escapes": 1,
+        "typed": True,
+    }
+    return json.dumps({**fields, **changes}) + "\n"
+
+
+def rendered() -> str:
+    ctx = make_ctx(NOW)
+    return report._sessions(classify_all(sweep_input(NOW), ctx), ctx)
+
+
+def test_the_last_24_hours_are_listed_also_with_no_marked_row(outcomes):
+    outcomes.write_text(
+        entry(25, "transcript:old")
+        + entry(23, "transcript:s1")
+        + entry(1, "orca:D1", outcome="not_sent", clause="box_not_empty", typed=False)
+    )
+    text = rendered()
+    assert report.RECOVERY_HEADING.format(n=2) in text
+    assert "1800 seconds" in text
+    assert "transcript:s1" in text and "not_sent (box_not_empty)" in text
+    assert "transcript:old" not in text
+
+
+def test_no_file_prints_nothing_and_a_bad_one_prints_one_line(outcomes):
+    plain = rendered()
+    assert "recovery" not in plain.lower()
+    outcomes.write_text("{half\n")
+    assert rendered() == plain + "\n\n" + report.RECOVERY_UNREAD
+    outcomes.unlink()
+    outcomes.mkdir()
+    assert rendered() == plain + "\n\n" + report.RECOVERY_UNREAD
+
+
+def test_the_new_limits_are_printed_and_the_list_is_in_no_watched_value(outcomes):
+    for words in (
+        "did not read completely",
+        "no single recorded terminal",
+        "only in a helper log",
+    ):
+        assert any(words in line for line in report.REQUEST_LOOP_LIMITS)
+    ctx = make_ctx(NOW)
+    result = classify_all(sweep_input(NOW), ctx)
+    before = contract.fingerprint(report.to_json(result, ctx, ""))
+    outcomes.write_text(entry(1, "transcript:s1"))
+    assert contract.fingerprint(report.to_json(result, ctx, "")) == before
diff --git a/tests/unstick/test_module.py b/tests/unstick/test_module.py
index 647f816ceb..840a58694c 100644
--- a/tests/unstick/test_module.py
+++ b/tests/unstick/test_module.py
@@ -3,6 +3,8 @@
 from __future__ import annotations
 
 import copy
+import json
+import subprocess
 import time
 from dataclasses import replace
 from datetime import timedelta
@@ -10,13 +12,16 @@ from pathlib import Path
 
 import pytest
 
+from superclaude.cli.coord_watch import target
 from superclaude.cli.engine import orca
 from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
 from superclaude.cli.unstick import module as unstick
+from superclaude.cli.unstick import record
 from superclaude.cli.unstick.state import FILE_NAME, SenderState
+from tests.sweep.test_request_loop_facts import _record
 
 from .scans import NOW, log, scan, terminals
-from .test_act import HANDLE, KEY, KEYS, SID, Terminal
+from .test_act import BUSY, HANDLE, IDLE, KEY, KEYS, REQUEST, SID, Terminal
 
 
 def checkout(folder: Path) -> Path:
@@ -228,3 +233,174 @@ def test_a_tick_without_a_scan_forgets_the_marks(lab):
     lab.tick()
     lab.tick(None)
     assert outcome(lab.tick()) == "no_candidate"
+
+
+RUN = "run_0123456789ab"
+MARKER = "secret marker words"
+
+
+class Coordinator:
+    """The Run list, the origin read and the report send, in front of the fake terminal."""
+
+    def __init__(self, lab: Lab, monkeypatch) -> None:
+        self.term = lab.term
+        self.runs = [{"id": RUN, "objective": "COORD-main"}]
+        self.lookup: object = None  # a raised error or a reply instead of the Run list
+        self.reply: object = (0, '{"ok": true}')
+        self.messages: list[dict] = []
+        monkeypatch.setattr(orca, "orca_runner", self)
+
+        def git(argv, **kw):
+            url = "https://github.com/IronbellyOrg/main.git\n"
+            return subprocess.CompletedProcess(argv, 0, url, "")
+
+        monkeypatch.setattr(target.subprocess, "run", git)
+
+    def __call__(self, args: list[str], **kw) -> tuple[int, str]:
+        if args[:2] == ["orchestration", "run-list"]:
+            if isinstance(self.lookup, BaseException):
+                raise self.lookup
+            reply = {"ok": True, "result": {"runs": self.runs}}
+            return self.lookup or (0, json.dumps(reply))
+        if args[:2] == ["orchestration", "send"]:
+            self.messages.append(dict(zip(args[2::2], args[3::2])))
+            if isinstance(self.reply, BaseException):
+                raise self.reply
+            return self.reply
+        return self.term(args, **kw)
+
+
+@pytest.fixture
+def mail(lab, monkeypatch) -> Coordinator:
+    return Coordinator(lab, monkeypatch)
+
+
+def entries(lab: Lab) -> list[dict]:
+    path = lab.state_dir / record.FILE_NAME
+    if not path.exists():
+        return []
+    return [json.loads(line) for line in path.read_text().splitlines()]
+
+
+def ticks(lab: Lab, count: int) -> None:
+    for _ in range(count):
+        lab.tick()
+
+
+def test_one_line_and_one_message_per_outcome_and_none_later(lab, mail):
+    lab.switch()
+    ticks(lab, 4)
+    (entry,) = entries(lab)
+    assert (entry["outcome"], entry["escapes"], entry["typed"]) == ("resumed", 1, True)
+    assert (entry["row_id"], entry["kind"], entry["incident"]) == (
+        lab.output["rows"][0]["row_id"],
+        "unknown",
+        KEY,
+    )
+    assert [s["step"] for s in entry["steps"]] == [
+        "escape-1",
+        "clear",
+        "resume",
+        "enter",
+    ]
+    (sent,) = mail.messages
+    assert sent["--to"] == f"run:{RUN}"
+    assert sent["--subject"].startswith("[UNSTICK] resumed ")
+
+
+def test_still_busy_is_reported_and_no_key_is_ever_sent_again(lab, mail):
+    lab.term.after["escape"] = lambda: setattr(lab.term, "screen", BUSY)
+    lab.switch()
+    ticks(lab, 12)
+    assert lab.term.sent == ["escape", "escape"]
+    assert [e["outcome"] for e in entries(lab)] == ["still_busy"]
+    assert len(mail.messages) == 1
+
+
+@pytest.mark.parametrize(
+    "reply", [subprocess.TimeoutExpired("x", 4), (0, "nonsense"), (1, '{"ok": false}')]
+)
+def test_a_message_is_sent_once_whatever_comes_back(lab, mail, reply):
+    mail.reply = reply
+    lab.switch()
+    ticks(lab, 5)
+    assert len(mail.messages) == 1
+
+
+def test_no_run_sends_nothing_and_keeps_the_record(lab, mail):
+    mail.runs = []
+    lab.switch()
+    ticks(lab, 3)
+    assert mail.messages == [] and len(entries(lab)) == 1
+    mail.runs = [{"id": RUN, "objective": "COORD-main"}]
+    ticks(lab, 2)
+    assert mail.messages == []  # it stayed in the record and the report only
+
+
+def test_an_unreadable_lookup_keeps_the_message_owed_and_never_stops_the_keys(
+    lab, mail
+):
+    mail.lookup = (1, "no")
+    lab.switch()
+    ticks(lab, 2)
+    assert lab.term.sent == KEYS and mail.messages == []
+    ticks(lab, 3)
+    mail.lookup = None
+    ticks(lab, 2)
+    assert len(mail.messages) == 1
+
+
+def test_one_line_per_failed_check_and_one_message_per_incident(lab, mail):
+    lab.term.screen = {**lab.term.screen, "draft": MARKER}
+    lab.switch()
+    ticks(lab, 6)
+    assert [(e["outcome"], e["clause"]) for e in entries(lab)] == [
+        ("not_sent", "box_not_empty")
+    ]
+    lab.term.identity = "bash"
+    ticks(lab, 3)
+    assert [e["clause"] for e in entries(lab)] == [
+        "box_not_empty",
+        "program_not_the_client",
+    ]
+    assert len(mail.messages) == 1
+    assert lab.term.sent == []
+
+
+def test_with_the_switch_off_the_record_is_written_and_nothing_is_ever_owed(lab, mail):
+    lab.term.screen = {**lab.term.screen, "draft": "x"}
+    ticks(lab, 4)
+    assert [e["outcome"] for e in entries(lab)] == ["not_sent"]
+    lab.switch()
+    ticks(lab, 2)
+    assert mail.messages == [] and lab.term.sent == []
+
+
+def test_a_would_act_is_recorded_once_and_never_messaged(lab, mail):
+    ticks(lab, 4)
+    assert [e["outcome"] for e in entries(lab)] == ["would_act"]
+    assert mail.messages == []
+
+
+def test_an_incident_closed_after_a_crash_is_reported(lab, mail):
+    lab.switch()
+    lab.state().record_step(KEY, SID, "escape-1", NOW)
+    ticks(lab, 2)
+    (entry,) = entries(lab)
+    assert (entry["outcome"], entry["typed"]) == ("interrupted_not_resumed", False)
+    assert len(mail.messages) == 1 and lab.term.sent == []
+
+
+def test_no_log_or_screen_text_reaches_the_record_or_the_message(lab, mail):
+    lab.term.add(_record("system", 1905, content=MARKER))
+    lab.term.screen = {**BUSY, "tail": [MARKER, *BUSY["tail"]]}
+    lab.term.after["escape"] = lambda: setattr(
+        lab.term, "screen", {**IDLE, "draft": MARKER}
+    )
+    lab.switch()
+    lab.tick()
+    got = lab.tick()
+    written = (lab.state_dir / record.FILE_NAME).read_text()
+    everything = written + json.dumps(mail.messages) + json.dumps(got.payload)
+    assert "interrupted_not_resumed" in everything
+    assert MARKER not in everything and REQUEST not in everything

--- new file src/superclaude/cli/unstick/record.py ---
"""What the sender did, written down once and told to the coordinator once (issue 1264).

Every final outcome, the first failed check per clause and a would-act of a switched-off job get one
line in ``outcomes.jsonl`` of the job's state folder; the sweep report lists them. A message is owed
only for an entry written while the switch was on: one for a final outcome and one for the first
failed check of an incident. It is taken off the list before it is sent and never sent again. No
entry, subject, body or payload holds log or screen text: every value is an id, a time, a count or
one of this package's fixed words.
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime

from superclaude.cli.coord_watch.target import find_coordinator_run
from superclaude.cli.engine.contract import ModuleContext, remaining_s

from . import policy
from .act import NOT_SENT, WOULD_ACT
from .state import SenderState

FILE_NAME = "outcomes.jsonl"  # ``sweep/report.py`` reads it under the same name
PREFIX = "[UNSTICK]"


def note(
    state: SenderState,
    key: str,
    outcome: str,
    now: datetime,
    *,
    clause: str | None = None,
    owe: bool,
) -> bool:
    """Write the entry of ``outcome`` unless the incident already has it. True when written."""
    final = outcome not in (NOT_SENT, WOULD_ACT)
    mark = outcome if final else f"{outcome}:{clause}"
    incident = state.incident(key)
    if mark in incident["noted"]:
        return False
    steps = incident["steps"]
    names = [s["step"] for s in steps]
    entry = {
        "at": now.isoformat(),
        "incident": key,
        "row_id": incident.get("row_id"),
        "kind": incident.get("kind"),
        "outcome": outcome,
        "clause": clause,
        "escapes": sum(1 for n in names if n.startswith("escape")),
        "typed": "resume" in names,
        "steps": steps,
    }
    with open(state.path.parent / FILE_NAME, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True) + "\n")
    incident["noted"].append(mark)
    told = any(m.startswith(f"{NOT_SENT}:") for m in incident["noted"][:-1])
    if owe and outcome != WOULD_ACT and not (outcome == NOT_SENT and told):
        incident["owed"].append(entry)
    state.save()
    return True


def message(entry: dict) -> tuple[str, str, str]:
    """Subject, body and payload of one entry."""
    fields = ("row_id", "kind", "outcome", "clause", "escapes", "typed")
    facts = {name: entry.get(name) for name in fields}
    typed = "was typed" if facts["typed"] else "was not typed"
    reason = f", failed check {facts['clause']}" if facts["clause"] else ""
    subject = f"{PREFIX} {facts['outcome']} {facts['row_id']}"
    body = (
        f"{PREFIX} Session {facts['row_id']} (kind {facts['kind']}): outcome "
        f"{facts['outcome']}{reason}. Escapes sent: {facts['escapes']}. The resume line {typed}."
    )
    return subject, body, json.dumps(facts, sort_keys=True, separators=(",", ":"))


def send_owed(ctx: ModuleContext, state: SenderState) -> None:
    """Send what is still owed, with the time left. With no Run found it stays in the record."""
    owed = state.owed()
    if not owed:
        return
    found = find_coordinator_run(
        ctx, policy.run_list_runner, policy.UNSTICK_CALL_TIMEOUT_S
    )
    if found.kind == "unreadable":
        return  # still owed: a later tick asks again
    for key, entry in owed:
        if found.kind == "found" and remaining_s(ctx) < policy.UNSTICK_CALL_TIMEOUT_S:
            return
        state.incident(key)["owed"].remove(entry)
        state.save()  # before the send: an unknown result is never sent again
        if found.kind != "found":
            continue
        subject, body, payload = message(entry)
        argv = [
            *("orchestration", "send", "--to", f"run:{found.run_id}"),
            *("--type", "status", "--subject", subject, "--body", body),
            *("--payload", payload, "--from", policy.UNSTICK_FROM, "--json"),
        ]
        try:
            policy.report_runner(argv)
        except subprocess.SubprocessError:
            pass
        except FileNotFoundError:
            pass  # no terminal program: nothing left to retry

--- new file tests/sweep/test_recovery_outcomes.py ---
"""The report's list of recovery outcomes, read from the sender's record (issue 1264)."""

from __future__ import annotations

import json
from datetime import timedelta

import pytest

from superclaude.cli.engine.state import engine_dir, root_key
from superclaude.cli.sweep import contract, report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.unstick import record

from .test_classify import at, make_ctx, sweep_input

NOW = at(12)


@pytest.fixture
def outcomes(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path))
    folder = engine_dir(root_key(make_ctx(NOW).root)) / "unstick"
    folder.mkdir(parents=True)
    return folder / record.FILE_NAME


def entry(hours_ago: float, row_id: str, **changes) -> str:
    fields = {
        "at": (NOW - timedelta(hours=hours_ago)).isoformat(),
        "row_id": row_id,
        "kind": "unknown",
        "outcome": "resumed",
        "clause": None,
        "escapes": 1,
        "typed": True,
    }
    return json.dumps({**fields, **changes}) + "\n"


def rendered() -> str:
    ctx = make_ctx(NOW)
    return report._sessions(classify_all(sweep_input(NOW), ctx), ctx)


def test_the_last_24_hours_are_listed_also_with_no_marked_row(outcomes):
    outcomes.write_text(
        entry(25, "transcript:old")
        + entry(23, "transcript:s1")
        + entry(1, "orca:D1", outcome="not_sent", clause="box_not_empty", typed=False)
    )
    text = rendered()
    assert report.RECOVERY_HEADING.format(n=2) in text
    assert "1800 seconds" in text
    assert "transcript:s1" in text and "not_sent (box_not_empty)" in text
    assert "transcript:old" not in text


def test_no_file_prints_nothing_and_a_bad_one_prints_one_line(outcomes):
    plain = rendered()
    assert "recovery" not in plain.lower()
    outcomes.write_text("{half\n")
    assert rendered() == plain + "\n\n" + report.RECOVERY_UNREAD
    outcomes.unlink()
    outcomes.mkdir()
    assert rendered() == plain + "\n\n" + report.RECOVERY_UNREAD


def test_the_new_limits_are_printed_and_the_list_is_in_no_watched_value(outcomes):
    for words in (
        "did not read completely",
        "no single recorded terminal",
        "only in a helper log",
    ):
        assert any(words in line for line in report.REQUEST_LOOP_LIMITS)
    ctx = make_ctx(NOW)
    result = classify_all(sweep_input(NOW), ctx)
    before = contract.fingerprint(report.to_json(result, ctx, ""))
    outcomes.write_text(entry(1, "transcript:s1"))
    assert contract.fingerprint(report.to_json(result, ctx, "")) == before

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
