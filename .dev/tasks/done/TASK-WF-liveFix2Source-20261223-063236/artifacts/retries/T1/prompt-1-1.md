7a06cf4eebe1b66e117e5f9fe9d1012cfd5aab43
Review one task for spec compliance.

Task brief:
## Task 1: Build the fixture from the live rows and write the failing tests

Build `tests/sweep/fixtures/live-20261223/` and `tests/sweep/test_live_fixture.py`. The fields `parse_worker_show` (`src/superclaude/cli/sweep/probes.py`) reads come from the coordinator's `worker-show --json --full` replies in `.dev/issues/1599/live/rows/`, one file per Dispatch named in requirement R7 of `./source.md`. The replies are taken later than the saved sweep, so restore the sweep-time state from `.dev/issues/1599/live/sweep-20261223-053238.json`: `liveness.verdict`, `outcome` and dispatch `status` take the row's values, `agentWait` is null, and a row unsettled at sweep time loses any close time. Record times come from `.dev/issues/1599/live/session-times-20261223-053238.json`, which also holds the pane-moved and coordinator transcript rows. Scrub by the rules of `tests/sweep/fixtures/SOURCES.md` and add the fixture to its file table. The test writes small transcript files with those times, then runs the real parsing, transcript reading, join and `classify_all` with the saved `observed_at` and a collection end 46 seconds later. It makes no Orca call.

Acceptance criteria:
- T1.AC1: If any of the ten reply files is missing, the task stops and reports blocked; no reply is written by hand.
- T1.AC2: The fixture holds no task text, message text, account name or real home path.
- T1.AC3: Both tests assert a literal expected class and progress for every one of the twelve rows, none left out.
- T1.AC4: First test: `working` and `advancing` for every row whose Dispatch is unsettled, or has a close time more than 60 seconds before its last reply, and for the two transcript rows. A row meeting neither is asserted as `could not determine` and `unknown`, and listed with both times in `./artifacts/t1-rows.md`.
- T1.AC5: Second test, every reply one hour earlier: `live but silent` and `quiet` exactly for an Orca row that is unsettled and `live`, or settled with its last reply more than 60 seconds after the close and that reply inside the window (F-02), or settled, `live` and without a contract. Every other row, both transcript rows included, is `could not determine` and `unknown`.
- T1.AC6: Both tests fail on the base commit on class or progress, not on a missing file or import; the failing output is saved to `./artifacts/t1-red.log`.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: 7a06cf4eebe1b66e117e5f9fe9d1012cfd5aab43
Diff against the start snapshot:
diff --git a/tests/sweep/test_live_fixture.py b/tests/sweep/test_live_fixture.py
new file mode 100644
index 000000000..7928fda2d
--- /dev/null
+++ b/tests/sweep/test_live_fixture.py
@@ -0,0 +1,126 @@
+"""The rows of the live sweep of 2026-12-23T05:32:38Z (issue 1599), run through the real code.
+
+Worker records are parsed by ``parse_worker_show``, transcripts are written and read back, the join and
+``classify_all`` are the real ones. No Orca call. ``fixtures/SOURCES.md`` says where the values come from.
+"""
+
+from __future__ import annotations
+
+import json
+from datetime import datetime, timedelta
+from pathlib import Path
+
+from superclaude.cli.sweep import probes
+from superclaude.cli.sweep.classify import classify_all
+from superclaude.cli.sweep.models import (
+    SourceCoverage,
+    SweepContext,
+    SweepInput,
+    TabMapEntry,
+)
+
+FIXTURE = Path(__file__).parent / "fixtures" / "live-20261223"
+RUN = "run_live"
+WINDOW = timedelta(hours=6)
+SILENT = ("live but silent", "quiet")
+WORKING = ("working", "advancing")
+UNKNOWN = ("could not determine", "unknown")
+
+# Dispatch ids of the fixture. ``ctx_fbc54b16e216`` was unsettled, the other nine were settled.
+DISPATCHES = (
+    "ctx_1a34e02ad310",
+    "ctx_5030c27893af",
+    "ctx_619c7b4324b1",
+    "ctx_85a9c198ade7",
+    "ctx_932c0a5c01b3",
+    "ctx_addfe297e8ef",
+    "ctx_ba5b603a7377",
+    "ctx_d13c6c957047",
+    "ctx_eb2b6f03ca61",
+    "ctx_fbc54b16e216",
+)
+# The two sessions with no Orca row.
+LOOSE = ("coordinator", "pane-moved")
+
+
+def _stamp(when: datetime) -> str:
+    return when.isoformat().replace("+00:00", "Z")
+
+
+def _rows(folder: Path, shift: timedelta = timedelta()) -> dict[str, tuple[str, str]]:
+    """``{row name: (class, progress)}`` for the fixture, every reply moved by ``-shift``."""
+    shows = json.loads((FIXTURE / "worker-shows.json").read_text())
+    times = json.loads((FIXTURE / "record-times.json").read_text())
+    observed = datetime.fromisoformat(times["observed_at"].replace("Z", "+00:00"))
+    observations = [probes.parse_worker_show(RUN, None, show) for show in shows]
+    by_dispatch = {o.dispatch: o for o in observations}
+
+    project = folder / "-home-user-workspaces"
+    project.mkdir(parents=True, exist_ok=True)
+    tails, tab_map, names = [], [], {}
+    for entry in times["seconds_relative_to_observed_at"]:
+        sid = entry["session"]
+        first = observed + timedelta(seconds=entry["first_record_s"])
+        reply = observed + timedelta(seconds=entry["last_assistant_s"]) - shift
+        last = observed + timedelta(seconds=entry["last_record_s"]) - shift
+        records = [("user", first), ("assistant", reply)]
+        if last > reply:
+            records.append(("system", last))
+        path = project / f"{sid}.jsonl"
+        path.write_text(
+            "".join(
+                json.dumps({"type": kind, "sessionId": sid, "timestamp": _stamp(at)})
+                + "\n"
+                for kind, at in records
+            )
+        )
+        tails.append(probes.read_transcript_tail(path))
+        orca = by_dispatch.get(entry["row"])
+        if orca is None:
+            names[f"transcript:{sid}"] = entry["row"]
+            continue
+        names[f"orca:{orca.dispatch}"] = orca.dispatch
+        tab_map.append(
+            TabMapEntry(
+                file_name=orca.pane_key.replace(":", "+"),
+                session_id=sid,
+                launch_dir="/home/user/workspaces",
+                terminal_handle=orca.session_join,
+            )
+        )
+
+    inp = SweepInput(
+        orca_rows=tuple(observations),
+        contracts=(),
+        transcripts=tuple(tails),
+        tab_map=tuple(tab_map),
+        worktrees=(),
+        sources=(
+            SourceCoverage(f"orca worker-list {RUN}", "read", None, None),
+            SourceCoverage("ccsession orca-tabs", "read", None, None),
+        ),
+        orca_available=True,
+        orca_binary="orca",
+        orca_version=None,
+        truncated=False,
+        collected_start=observed,
+        collected_end=observed + timedelta(seconds=46),
+    )
+    ctx = SweepContext(observed, WINDOW, observed - WINDOW, folder, (RUN,))
+    result = classify_all(inp, ctx)
+    return {
+        names[c.row.row_id]: (c.classification.class_name, c.row.progress)
+        for c in result.rows
+    }
+
+
+def test_every_replying_session_of_the_live_sweep_is_working(tmp_path):
+    got = _rows(tmp_path)
+    assert got == {name: WORKING for name in DISPATCHES + LOOSE}
+
+
+def test_the_same_sessions_silent_for_an_hour_are_reported(tmp_path):
+    got = _rows(tmp_path, shift=timedelta(hours=1))
+    expected = {name: SILENT for name in DISPATCHES}
+    expected.update({name: UNKNOWN for name in LOOSE})
+    assert got == expected
diff --git a/tests/sweep/fixtures/SOURCES.md b/tests/sweep/fixtures/SOURCES.md
index 88e924e5a..56898be60 100644
--- a/tests/sweep/fixtures/SOURCES.md
+++ b/tests/sweep/fixtures/SOURCES.md
@@ -40,6 +40,13 @@ All files here were copied from the step 1.0a read-only capture (item 7.16) and
 | `captured-tab-map-4.json` | 13 | same folder (worker `ctx_9a3728b21883`, file `00000000-0000-4000-8000-000000000027+00000000-0000-4000-8000-000000000028`) | n/a | Same wrapper. |
 | `captured-tab-map-5.json` | 13 | same folder (worker `ctx_dad78c5c1332`, file `00000000-0000-4000-8000-000000000031+00000000-0000-4000-8000-000000000032`) | n/a | Same wrapper. |
 
+## Live rows of 2026-12-23 (`live-20261223/`, issue 1599)
+
+| File | Source | Holds | Rules |
+|---|---|---|---|
+| `worker-shows.json` | `orca orchestration worker-show --dispatch <id> --json --full` for the ten Dispatches whose sessions were writing at the sweep of 2026-12-23T05:32:38Z, captured by the coordinator at about 06:43Z | only the fields `parse_worker_show` reads | rules 1 to 3 (fake UUIDs from number 200). The replies are later than the sweep, so `liveness.verdict`, `outcome` and `dispatch.status` hold the values of that sweep's report, `agentWait` is null and the one then-unsettled Dispatch has no close time |
+| `record-times.json` | the transcripts of those ten sessions and of two sessions with no Orca row (the coordinator's own and one whose pane had moved on) | times only, in seconds relative to the sweep's `observed_at`; no record text | session ids are fake UUIDs |
+
 ## Notes
 
 - Items 1 and 13 of the capture are plain text, not JSON. Each is stored as a small JSON wrapper that holds the captured text unchanged, so every fixture here is a `captured-*.json` file (21 files, one of them hand-shaped) and the folder also holds `ask-format-coverage.jsonl`, the synthetic transcripts below and this file. A first version stored them as `.txt` and plain tab-map files; the item 7.20 check on this folder allows only `captured-*.json` and `SOURCES.md`, so they were converted (logged in `### Phase 7 Findings`).
diff --git a/tests/sweep/fixtures/live-20261223/record-times.json b/tests/sweep/fixtures/live-20261223/record-times.json
new file mode 100644
index 000000000..09a513122
--- /dev/null
+++ b/tests/sweep/fixtures/live-20261223/record-times.json
@@ -0,0 +1,89 @@
+{
+ "observed_at": "2026-12-23T05:32:38Z",
+ "seconds_relative_to_observed_at": [
+  {
+   "row": "ctx_619c7b4324b1",
+   "session": "00000000-0000-4000-8000-000000000204",
+   "first_record_s": -37917.5,
+   "last_record_s": 45.6,
+   "last_assistant_s": 45.5
+  },
+  {
+   "row": "ctx_ba5b603a7377",
+   "session": "00000000-0000-4000-8000-000000000208",
+   "first_record_s": -33068.6,
+   "last_record_s": -25.0,
+   "last_assistant_s": -25.2
+  },
+  {
+   "row": "ctx_fbc54b16e216",
+   "session": "00000000-0000-4000-8000-000000000212",
+   "first_record_s": -32444.8,
+   "last_record_s": 18.5,
+   "last_assistant_s": 17.8
+  },
+  {
+   "row": "ctx_932c0a5c01b3",
+   "session": "00000000-0000-4000-8000-000000000216",
+   "first_record_s": -40995.0,
+   "last_record_s": -286.7,
+   "last_assistant_s": -287.9
+  },
+  {
+   "row": "ctx_85a9c198ade7",
+   "session": "00000000-0000-4000-8000-000000000220",
+   "first_record_s": -38831.5,
+   "last_record_s": -146.4,
+   "last_assistant_s": -146.6
+  },
+  {
+   "row": "coordinator",
+   "session": "00000000-0000-4000-8000-000000000221",
+   "first_record_s": -201301.4,
+   "last_record_s": -323.9,
+   "last_assistant_s": -324.2
+  },
+  {
+   "row": "ctx_addfe297e8ef",
+   "session": "00000000-0000-4000-8000-000000000225",
+   "first_record_s": -35419.4,
+   "last_record_s": -8.3,
+   "last_assistant_s": -8.5
+  },
+  {
+   "row": "ctx_d13c6c957047",
+   "session": "00000000-0000-4000-8000-000000000229",
+   "first_record_s": -40381.0,
+   "last_record_s": -33.8,
+   "last_assistant_s": -34.4
+  },
+  {
+   "row": "ctx_5030c27893af",
+   "session": "00000000-0000-4000-8000-000000000233",
+   "first_record_s": -125668.9,
+   "last_record_s": -14.4,
+   "last_assistant_s": -14.6
+  },
+  {
+   "row": "ctx_eb2b6f03ca61",
+   "session": "00000000-0000-4000-8000-000000000237",
+   "first_record_s": -33665.6,
+   "last_record_s": -210.3,
+   "last_assistant_s": -210.5
+  },
+  {
+   "row": "pane-moved",
+   "session": "00000000-0000-4000-8000-000000000238",
+   "first_record_s": -17838.0,
+   "last_record_s": -11.8,
+   "last_assistant_s": -12.3
+  },
+  {
+   "row": "ctx_1a34e02ad310",
+   "session": "00000000-0000-4000-8000-000000000242",
+   "first_record_s": -84633.5,
+   "last_record_s": 40.7,
+   "last_assistant_s": 40.4
+  }
+ ]
+}
diff --git a/tests/sweep/fixtures/live-20261223/worker-shows.json b/tests/sweep/fixtures/live-20261223/worker-shows.json
new file mode 100644
index 000000000..df365ac0c
--- /dev/null
+++ b/tests/sweep/fixtures/live-20261223/worker-shows.json
@@ -0,0 +1,322 @@
+[
+ {
+  "dispatch": {
+   "id": "ctx_619c7b4324b1",
+   "dispatchedAt": "2026-12-22 18:59:43",
+   "completedAt": "2026-12-22T19:16:47.604Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000200",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000201:00000000-0000-4000-8000-000000000202",
+   "status": "completed"
+  },
+  "projection": {
+   "outcome": "succeeded",
+   "liveness": {
+    "verdict": "live"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1104"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1104"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_ba5b603a7377",
+   "dispatchedAt": "2026-12-22 20:20:40",
+   "completedAt": "2026-12-23T03:22:16.256Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000205",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000206:00000000-0000-4000-8000-000000000207",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "exited"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1099"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1099"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_fbc54b16e216",
+   "dispatchedAt": "2026-12-22 20:30:56",
+   "completedAt": null,
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000209",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000210:00000000-0000-4000-8000-000000000211",
+   "status": "dispatched"
+  },
+  "projection": {
+   "outcome": "in_progress",
+   "liveness": {
+    "verdict": "live"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1402"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1402"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_932c0a5c01b3",
+   "dispatchedAt": "2026-12-22 18:08:38",
+   "completedAt": "2026-12-22T18:48:28.116Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000213",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000214:00000000-0000-4000-8000-000000000215",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "unverifiable"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1599"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1599"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_85a9c198ade7",
+   "dispatchedAt": "2026-12-22 18:44:40",
+   "completedAt": "2026-12-22T19:18:13.750Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000217",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000218:00000000-0000-4000-8000-000000000219",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "unverifiable"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1332"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1332"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_addfe297e8ef",
+   "dispatchedAt": "2026-12-22 19:41:29",
+   "completedAt": "2026-12-22T19:44:38.630Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000222",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000223:00000000-0000-4000-8000-000000000224",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "live"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1582"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1582"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_d13c6c957047",
+   "dispatchedAt": "2026-12-22 18:18:51",
+   "completedAt": "2026-12-22T19:45:20.294Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000226",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000227:00000000-0000-4000-8000-000000000228",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "live"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1591"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1591"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_5030c27893af",
+   "dispatchedAt": "2026-12-21 18:37:24",
+   "completedAt": "2026-12-22T02:06:15.308Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000230",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000231:00000000-0000-4000-8000-000000000232",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "exited"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1347-2"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1347-2"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_eb2b6f03ca61",
+   "dispatchedAt": "2026-12-22 20:10:44",
+   "completedAt": "2026-12-23T01:40:44.548Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000234",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000235:00000000-0000-4000-8000-000000000236",
+   "status": "failed"
+  },
+  "projection": {
+   "outcome": "failed",
+   "liveness": {
+    "verdict": "exited"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1456"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1456"
+  }
+ },
+ {
+  "dispatch": {
+   "id": "ctx_1a34e02ad310",
+   "dispatchedAt": "2026-12-22 06:01:18",
+   "completedAt": "2026-12-22T10:57:04.557Z",
+   "assigneeHandle": "term_00000000-0000-4000-8000-000000000239",
+   "assigneePaneKey": "00000000-0000-4000-8000-000000000240:00000000-0000-4000-8000-000000000241",
+   "status": "completed"
+  },
+  "projection": {
+   "outcome": "succeeded",
+   "liveness": {
+    "verdict": "unverifiable"
+   },
+   "resource": {
+    "terminalState": "retained"
+   },
+   "nextAction": {
+    "kind": "none"
+   }
+  },
+  "observation": {
+   "agentWait": null
+  },
+  "terminal": {
+   "agentWait": null,
+   "worktreePath": "/home/user/workspaces/worktrees/IronClaude/issue-1420"
+  },
+  "worker": {
+   "worktreeId": "00000000-0000-4000-8000-000000000203::/home/user/workspaces/worktrees/IronClaude/issue-1420"
+  }
+ }
+]

Codegraph context
index_state=error access=none checked_at=2026-12-23T06:43:00Z projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1599 worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor.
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
