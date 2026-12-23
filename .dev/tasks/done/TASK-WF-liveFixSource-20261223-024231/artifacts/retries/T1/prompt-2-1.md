67b2aa2925fad05ce99037dbbffac0dc785b1181
Review one task for spec compliance.

Task brief:
## Task 1: Add the live captures as fixtures and a test of the show call that fails first

Create three fixtures in `tests/sweep/fixtures/` from the captures in `.dev/issues/1599/live/` and list each one in `tests/sweep/fixtures/SOURCES.md` in that file's existing format:
- `live-worker-show-concise.json`: a byte copy of `worker-show-1099.json` (406 bytes, the concise reply of Orca 1.4.295: `result.{dispatchId, taskId, runId, state, stage, liveness, activity, lastActivity, terminal, terminalState, workspace}`).
- `live-worker-show-full.json`: a copy of `worker-show-1099-full.json` (the `--full` reply, nested `dispatch`, `worker`, `projection`, `terminal` objects). Read it for a secret first; its `terminal.preview` string holds terminal text, so replace that one value with `preview removed` and change nothing else.
- `live-worker-list-concise.json`: a copy of `worker-list.json` that keeps `ok`, `result.scope`, `result.warnings` and `result.nextCursor` as captured and only three `result.workers` rows: the row with `dispatchId` `ctx_ba5b603a7377` and the first two other rows in file order.

Then add tests to `tests/sweep/test_probes_allowlist.py` next to the other show tests, built on its `patch_orca` fixture, its `_collect` and `classify_all` helpers and its `RUN1` constant (the ids inside the captures stay as captured). Test A: reply to the `worker-list` call for `RUN1` with the trimmed concise list without its `nextCursor`, to both `task-list` calls with no tasks, to `worker-show --dispatch ctx_ba5b603a7377 --json` with the concise capture, and to the same argv plus `--full` with the full capture; assert on the observation that `collect` returns for `ctx_ba5b603a7377`: `dispatch_started` is 2026-12-22 20:20:40 UTC, `dispatch_status` is `dispatched`, `liveness_verdict` is `live`, `outcome` is `in_progress` and `worktree_path` is `/home/coder/workspaces/worktrees/IronClaude/issue-1099` (if the project scope drops that row, re-path the `workspace` and `worktreeId` values to a folder under the test's sweep root and assert the re-pathed value), and that after `classify_all` the row's notes do not hold the note for an unobservable Dispatch window. Test B: a fake that answers the `--full` show argv with kind `call_failed` and has no answer for the old argv; assert the show's source row is `unscanned` with a reason, the sweep input is still usable (Orca stays available, no first-call "unavailable"), and the row has no dispatch window.

Run the new tests before Task 2 and record the failing test id and its failing assertion in `./artifacts/t1-fails-without.md`.

Acceptance criteria:
- T1.AC1: The three fixtures exist under `tests/sweep/fixtures/`, each is listed in `SOURCES.md`, and none holds a secret (the read for a secret is stated in `./artifacts/t1-fails-without.md`).
- T1.AC2: Test A exists and, run against the unchanged `src/superclaude/cli/sweep/probes.py`, fails on the assertion about `dispatch_started` (the concise reply carries no dispatch window); the failure is recorded in `./artifacts/t1-fails-without.md`.
- T1.AC3: Test B exists and passes both before and after Task 2 (it pins the failure path and is not a fails-first test; the artifact says so).
- T1.AC4: `uv run ruff check tests/sweep` and `uv run ruff format --check tests/sweep` pass.

Global constraints:

- The sweep stays read-only and keeps the one binary `orca-ide`; no allowlist template is added (the show template is replaced, so `probes.ALLOWED_ORCA` keeps its 12 entries).
- The worker session cannot call Orca (the launch-level guard refuses it): every Orca fact comes from the captures in `.dev/issues/1599/live/` and the existing fixtures; nothing in a test calls a real Orca.
- Out of scope: `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/harness.py`, `parse_worker_show`, the progress rules of issue 1599, any retry of the show call without `--full`.
- Nothing under `.claude/` is touched.

Start sha: 67b2aa2925fad05ce99037dbbffac0dc785b1181
Diff against the start snapshot:
diff --git a/tests/sweep/fixtures/live-worker-show-concise.json b/tests/sweep/fixtures/live-worker-show-concise.json
new file mode 100644
index 000000000..da694654a
--- /dev/null
+++ b/tests/sweep/fixtures/live-worker-show-concise.json
@@ -0,0 +1 @@
+{"ok":true,"result":{"dispatchId":"ctx_ba5b603a7377","taskId":"task_3333563ea01c","runId":"run_194a4f5c4a71","state":"ready","stage":"input_accepted","liveness":"live","activity":"working","lastActivity":"just now","terminal":"term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73","terminalState":"retained","workspace":"de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099"}}
diff --git a/tests/sweep/fixtures/live-worker-show-full.json b/tests/sweep/fixtures/live-worker-show-full.json
new file mode 100644
index 000000000..1c9a5417d
--- /dev/null
+++ b/tests/sweep/fixtures/live-worker-show-full.json
@@ -0,0 +1,218 @@
+{
+  "id": "b690fdd6-af9a-4bcf-89a2-f5364846dd48",
+  "ok": true,
+  "result": {
+    "dispatch": {
+      "id": "ctx_ba5b603a7377",
+      "runId": "run_194a4f5c4a71",
+      "taskId": "task_3333563ea01c",
+      "task_id": "task_3333563ea01c",
+      "contractVersion": 1,
+      "assigneeHandle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+      "assigneePaneKey": "aa17222f-fc37-4dc0-9b23-14694a4bbf27:bc19ede3-fde6-4192-a568-194643103d33",
+      "processIncarnation": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099@@5035447f:add1aede-fc42-4a02-a8e0-4a5b1fc1630c",
+      "capabilityRevokedAt": null,
+      "retryOfDispatchId": null,
+      "creatorDispatchId": null,
+      "followUpOf": null,
+      "hostScope": {
+        "kind": "local",
+        "hostId": "local"
+      },
+      "status": "dispatched",
+      "failureCount": 0,
+      "lastFailure": null,
+      "terminationReason": null,
+      "depth": 1,
+      "dispatchedAt": "2026-12-22 20:20:40",
+      "completedAt": null,
+      "createdAt": "2026-12-22 20:20:40",
+      "lastHeartbeatAt": null,
+      "progressNote": null,
+      "progressUpdatedAt": null
+    },
+    "worker": {
+      "dispatchId": "ctx_ba5b603a7377",
+      "runtimeEpoch": "e234012a-10a4-463c-90d1-fe49e1fe1e59",
+      "state": "ready",
+      "stage": "input_accepted",
+      "worktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+      "agentTerminalHandle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+      "setupState": "not_applicable",
+      "effects": [
+        {
+          "kind": "worktree",
+          "action": "reused",
+          "id": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099"
+        },
+        {
+          "kind": "setup",
+          "action": "not_applicable",
+          "state": "not_applicable"
+        },
+        {
+          "kind": "terminal",
+          "role": "agent",
+          "action": "created",
+          "id": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+          "surface": "background"
+        },
+        {
+          "kind": "dispatch_input",
+          "role": "agent",
+          "id": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+          "state": "accepted"
+        }
+      ],
+      "residualResources": [
+        {
+          "kind": "terminal",
+          "role": "agent",
+          "action": "created",
+          "id": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+          "surface": "background"
+        }
+      ],
+      "startOptions": {
+        "worktree": "path:/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+        "mode": {
+          "mode": "terminal",
+          "preferred": "terminal",
+          "reason": "user_default",
+          "detail": "Started a terminal agent worker, the default for new agent tabs in your settings."
+        },
+        "resolvedWorktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+        "name": null,
+        "repo": null,
+        "baseBranch": null,
+        "terminal": null,
+        "agent": "claude",
+        "launch": {
+          "requested": {
+            "agent": "claude",
+            "model": null,
+            "effort": null
+          },
+          "effective": {
+            "agent": "claude",
+            "model": null,
+            "effort": null
+          }
+        },
+        "timeoutMs": 60000,
+        "setup": "not_applicable",
+        "setupSource": "existing_worktree"
+      },
+      "lastError": null,
+      "createdAt": "2026-12-22 20:20:40",
+      "updatedAt": "2026-12-22T20:21:28.920Z"
+    },
+    "projection": {
+      "id": "ctx_ba5b603a7377",
+      "dispatchId": "ctx_ba5b603a7377",
+      "taskId": "task_3333563ea01c",
+      "runId": "run_194a4f5c4a71",
+      "role": "worker",
+      "parent": null,
+      "provider": {
+        "id": "claude",
+        "model": "claude-sonnet-5-5"
+      },
+      "host": {
+        "kind": "local",
+        "id": "local"
+      },
+      "workspace": {
+        "id": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+        "kind": "folder_or_worktree"
+      },
+      "stage": {
+        "worker": "ready",
+        "dispatch": "dispatched",
+        "detail": "input_accepted",
+        "activity": "working"
+      },
+      "outcome": "in_progress",
+      "liveness": {
+        "verdict": "live",
+        "observedAt": 1797992664478,
+        "source": "agent_status"
+      },
+      "evidence": {
+        "durable": true,
+        "liveStatus": "fresh",
+        "lastObservedAt": 1797992664478
+      },
+      "resource": {
+        "state": "owned",
+        "id": "wtr_0003f4c7a81f",
+        "ownerDispatchId": "ctx_ba5b603a7377",
+        "releaseState": "retained",
+        "terminalState": "retained"
+      },
+      "nextAction": {
+        "kind": "none",
+        "argv": []
+      },
+      "attention": {
+        "categories": [],
+        "requiresAction": false
+      }
+    },
+    "handedOnTo": null,
+    "terminalResource": {
+      "id": "wtr_0003f4c7a81f",
+      "ownershipState": "owned",
+      "releaseState": "retained",
+      "retainedReason": "user_requested",
+      "terminalHandle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+      "worktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+      "endpointId": "e234012a-10a4-463c-90d1-fe49e1fe1e59",
+      "endpointIncarnation": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099@@5035447f:add1aede-fc42-4a02-a8e0-4a5b1fc1630c",
+      "originDispatchId": "ctx_ba5b603a7377",
+      "ownerDispatchId": "ctx_ba5b603a7377",
+      "priorOwnerDispatchIds": [],
+      "releaseRequestedAt": null,
+      "releaseCompletedAt": null,
+      "releaseError": null,
+      "recoveryAttemptCount": 0,
+      "lastRecoveryAt": null,
+      "autoReleaseAt": null,
+      "archive": {
+        "source": null,
+        "status": null
+      }
+    },
+    "terminal": {
+      "handle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+      "ptyId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099@@5035447f",
+      "incarnationId": "add1aede-fc42-4a02-a8e0-4a5b1fc1630c",
+      "orphaned": false,
+      "worktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+      "worktreePath": "/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+      "branch": "refs/heads/ironbelly/issue-1099",
+      "tabId": "aa17222f-fc37-4dc0-9b23-14694a4bbf27",
+      "leafId": "bc19ede3-fde6-4192-a568-194643103d33",
+      "title": "worker-task_3333563ea01c",
+      "connected": true,
+      "writable": true,
+      "lastOutputAt": 1797992683288,
+      "preview": "preview removed",
+      "executionHostId": "local",
+      "agentIdentity": "claude",
+      "paneRuntimeId": -1,
+      "rendererGraphEpoch": 0,
+      "agentWait": null
+    },
+    "observation": {
+      "status": "live",
+      "exactWorker": true,
+      "agentWait": null
+    },
+    "autoReleaseAt": null,
+    "coordinatedFrom": null
+  },
+  "_meta": {
+    "runtimeId": "e234012a-10a4-463c-90d1-fe49e1fe1e59"
+  }
+}
diff --git a/tests/sweep/fixtures/live-worker-list-concise.json b/tests/sweep/fixtures/live-worker-list-concise.json
new file mode 100644
index 000000000..c8b38de2a
--- /dev/null
+++ b/tests/sweep/fixtures/live-worker-list-concise.json
@@ -0,0 +1,51 @@
+{
+  "ok": true,
+  "result": {
+    "workers": [
+      {
+        "dispatchId": "ctx_ba5b603a7377",
+        "taskId": "task_3333563ea01c",
+        "state": "ready",
+        "outcome": "in_progress",
+        "liveness": "live",
+        "agent": "claude/claude-sonnet-5-5",
+        "terminal": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
+        "terminalState": "retained",
+        "workspace": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
+        "host": "local"
+      },
+      {
+        "dispatchId": "ctx_3709c9676cf2",
+        "taskId": "task_56aaa3ac59e4",
+        "state": "failed",
+        "liveness": "exited",
+        "terminal": "term_4ffd2dbf-d192-4c17-b26c-76514a4f2e9e",
+        "terminalState": "released",
+        "workspace": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1639",
+        "host": "local",
+        "attention": [
+          "failure"
+        ]
+      },
+      {
+        "dispatchId": "ctx_a30f28c51a52",
+        "taskId": "task_10305451098d",
+        "state": "succeeded",
+        "liveness": "unverifiable",
+        "agent": "claude/claude-sonnet-5-5",
+        "terminal": "term_21a6c802-fac2-4e38-bb22-7de2847ca2ec",
+        "terminalState": "retained",
+        "workspace": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1220",
+        "host": "local"
+      }
+    ],
+    "scope": {
+      "run": "run_194a4f5c4a71",
+      "source": "flag"
+    },
+    "warnings": [
+      "Showing 100 of 128 Dispatches, newest first; more are on later pages. Follow page.nextCursor with --cursor."
+    ],
+    "nextCursor": "eyJ2ZXJzaW9uIjoyLCJzbmFwc2hvdCI6eyJkYXRhYmFzZUlkIjo5MDl9LCJhZnRlciI6eyJjcmVhdGVkQXQiOiIyMDI2LTEyLTIwIDIxOjQ3OjA4IiwiZGlzcGF0Y2hJZCI6ImN0eF8yZWJiNDk5OTc2YjUiLCJkYXRhYmFzZUlkIjo4MDZ9LCJpbnZlbnRvcnkiOnsidG90YWwiOjEyOCwiY291bnRzIjp7InJlbGVhc2VkIjoxNywicmV0YWluZWQiOjkyfSwicnVuSWQiOiJydW5fMTk0YTRmNWM0YTcxIn19"
+  }
+}
diff --git a/tests/sweep/fixtures/SOURCES.md b/tests/sweep/fixtures/SOURCES.md
index 94e97b77b..88e924e5a 100644
--- a/tests/sweep/fixtures/SOURCES.md
+++ b/tests/sweep/fixtures/SOURCES.md
@@ -24,6 +24,9 @@ All files here were copied from the step 1.0a read-only capture (item 7.16) and
 | `captured-worker-show-4.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_9a3728b21883 --json` | 0 | Same. |
 | `captured-worker-show-5.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_dad78c5c1332 --json` | 0 | Same. |
 | `captured-worker-show-running.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_6c922cf310da --json` (second Q24 read-only capture, 2026-11-16; a worker that was running: `dispatch.status` `dispatched`, `projection.outcome` `in_progress`, `projection.liveness.verdict` `live`, `agentWait` null on both `terminal` and `observation`) | 0 | Rules 1 to 3 and 5 (the `title` and `preview` text was already omitted in the source capture and reads `<text removed>`); the 7 UUIDs are numbered 55 to 61, after the highest number used above. Only a null `agentWait` was seen; a non-null value was never captured (UNVERIFIED). |
+| `live-worker-show-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json` (live capture of 2026-12-23 on Orca `1.4.295-aidev02.0e2feed56eb0`, kept in `.dev/issues/1599/live/worker-show-1099.json`; the concise reply: `result.{dispatchId, taskId, runId, state, stage, liveness, activity, lastActivity, terminal, terminalState, workspace}`, with `liveness` a string and `workspace` as `<id>::<path>`) | 0 | A byte copy of the capture. Not sanitized by rules 1 to 3: it keeps the capture machine's worktree path and UUIDs; read for secrets on 2026-12-23, none (ids, a path, state words). |
+| `live-worker-show-full.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json --full` (the same Dispatch, from `.dev/issues/1599/live/worker-show-1099-full.json`; the nested shape with `dispatch`, `worker`, `projection`, `terminal` and `observation`) | 0 | Only `result.terminal.preview` is replaced by `preview removed`; every other byte equals the capture. Same note on paths, UUIDs and the secret read as the concise show row. |
+| `live-worker-list-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-list --run run_194a4f5c4a71 --json` (live capture of 2026-12-23, `.dev/issues/1599/live/worker-list.json`; 100 rows of 128 Dispatches) | 0 | Cut to 3 rows (`ctx_ba5b603a7377`, then the first two other rows in file order); `ok`, `result.scope`, `result.warnings` and `result.nextCursor` are as captured. The real concise reply has no `result.page` object, which the hand-shaped `captured-worker-list-concise.json` has; both files are kept, because two tests read the hand-shaped one. Same note on paths, UUIDs and the secret read as the concise show row. |
 | `captured-task-list-ready.json` | 5 | `orca-ide orchestration task-list --ready --run run_a4723d345399 --json` | 0 | None. Empty `tasks` list. |
 | `captured-task-list.json` | 5 | `orca-ide orchestration task-list --run run_a4723d345399 --json` | 0 | Rule 5 (`spec` and long `result` text removed). 5 tasks. |
 | `captured-worktree-ps.json` | 6 | `orca-ide worktree ps --json` | 0 | Rules 5 and 6 (3 of 28 worktrees kept). |
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index a9c5d29e4..b60b5b335 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -34,7 +34,7 @@ from types import SimpleNamespace
 import pytest
 
 from superclaude.cli.sweep import probes, report
-from superclaude.cli.sweep.classify import classify_all
+from superclaude.cli.sweep.classify import NOTE_WINDOW_NOT_OBSERVABLE, classify_all
 from superclaude.cli.sweep.models import WC4_KEYS, SourceCoverage, SweepContext
 
 REPO = Path(__file__).resolve().parents[2]
@@ -1101,6 +1101,83 @@ def test_a_middle_worker_show_failure_leaves_the_sweep_going(
     )
 
 
+# --- Issue 1599: the live Orca 1.4.295 replies (captures of 2026-12-23) ----------------------
+
+LIVE_DISPATCH = "ctx_ba5b603a7377"
+LIVE_WORKTREE = "/home/coder/workspaces/worktrees/IronClaude/issue-1099"
+
+
+def _live(name: str) -> dict:
+    """A ``live-*.json`` capture with its worktree path moved under this test's worker folder."""
+    text = (FIXTURES / name).read_text("utf-8")
+    return json.loads(text.replace(LIVE_WORKTREE, str(_FIXTURE_W[0] / "issue-1099")))
+
+
+def _stock_live(orca, show_replies: dict[tuple[str, ...], dict | None]) -> None:
+    """The concise worker-list capture (one page), no tasks, and the given ``worker-show`` replies.
+
+    A value of None answers that argv with a failed call.
+    """
+    listing = _live("live-worker-list-concise.json")["result"]
+    listing.pop("nextCursor")  # one page: this test reads the show call, not the paging
+    orca.respond(wl(RUN1), listing)
+    orca.respond(tl_ready(RUN1), {"tasks": []})
+    orca.respond(tl_all(RUN1), {"tasks": []})
+    for argv, reply in show_replies.items():
+        if reply is None:
+            orca.respond(argv, kind="call_failed", reason="orca call failed (exit 1)")
+        else:
+            orca.respond(argv, reply)
+    _stock_ps(orca)
+
+
+def test_the_running_worker_is_read_from_the_full_show_reply_of_orca_1_4_295(
+    sweep_root, patch_orca, patch_git, clock
+):
+    # Orca answers a plain worker-show with a concise record the sweep cannot read, and the
+    # nested record only with --full (issue 1599 live check of 2026-12-23).
+    _stock_live(
+        patch_orca,
+        {
+            ws(LIVE_DISPATCH): _live("live-worker-show-concise.json")["result"],
+            (*ws(LIVE_DISPATCH), "--full"): _live("live-worker-show-full.json")[
+                "result"
+            ],
+        },
+    )
+
+    inp = _collect(sweep_root, clock)
+
+    obs = {o.dispatch: o for o in inp.orca_rows}[LIVE_DISPATCH]
+    assert obs.dispatch_started == datetime(2026, 12, 22, 20, 20, 40, tzinfo=UTC)
+    assert obs.dispatch_status == "dispatched"
+    assert obs.liveness_verdict == "live"
+    assert obs.outcome == "in_progress"
+    assert obs.worktree_path == str(_FIXTURE_W[0] / "issue-1099")
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
+    row = next(c for c in result.rows if c.row.id == LIVE_DISPATCH)
+    assert row.row.lifecycle == "running"
+    assert NOTE_WINDOW_NOT_OBSERVABLE not in row.classification.notes
+
+
+def test_a_refused_full_flag_leaves_the_rows_unscanned_and_the_sweep_going(
+    sweep_root, patch_orca, patch_git, clock
+):
+    # An Orca that refuses --full: the show reply is a failed call and nothing else answers it.
+    _stock_live(patch_orca, {(*ws(LIVE_DISPATCH), "--full"): None})
+
+    inp = _collect(sweep_root, clock)
+
+    rows = {s.name: s for s in inp.sources}
+    show = rows[f"orca worker-show {LIVE_DISPATCH}"]
+    assert show.coverage == "unscanned"
+    assert show.unscanned  # a reason is recorded
+    assert inp.orca_available is True  # a failed show is never an unavailable Orca
+    assert PS in [c["args"] for c in patch_orca.calls]  # the later reads still ran
+    obs = {o.dispatch: o for o in inp.orca_rows}[LIVE_DISPATCH]
+    assert obs.dispatch_started is None  # could not determine
+
+
 # ===========================================================================================
 # FR-020, NFR-007: Budget
 # ===========================================================================================
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md
new file mode 100644
index 000000000..61e3605b6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md
@@ -0,0 +1,14 @@
+# Task 1: the new tests before Task 2 (source unchanged)
+
+Run on the working tree where `src/superclaude/cli/sweep/probes.py` still builds the show argv without `--full`.
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_probes_allowlist.py -k "full_show_reply or refused_full_flag" -p no:cacheprovider -q`
+
+Result: `1 failed, 1 passed, 519 deselected`.
+
+- Test A, `tests/sweep/test_probes_allowlist.py::test_the_running_worker_is_read_from_the_full_show_reply_of_orca_1_4_295`, FAILS at the `dispatch_started` assertion (`tests/sweep/test_probes_allowlist.py:1152`): `assert None == datetime.datetime(2026, 12, 22, 20, 20, 40, tzinfo=datetime.timezone.utc)`. The fake Orca answers the old show argv with the concise capture, which carries no dispatch window, so the observation of `ctx_ba5b603a7377` has `dispatch_started=None`.
+- Test B, `tests/sweep/test_probes_allowlist.py::test_a_refused_full_flag_leaves_the_rows_unscanned_and_the_sweep_going`, PASSES before the change. It is not a fails-first test: it pins the failure path (a failed show leaves the row unscanned with a reason, Orca stays available, the later reads still run) and must also pass after Task 2.
+
+## Secret read of the fixtures
+
+The three fixtures `tests/sweep/fixtures/live-worker-show-concise.json`, `live-worker-show-full.json` and `live-worker-list-concise.json` were read on 2026-12-23. A case-insensitive search for `token`, `secret`, `password`, `passwd`, `api key`, `bearer`, `authorization`, `sk-`, `ghp_`, `gho_`, `xox`, `-----BEGIN` and `AKIA` found nothing. Every string value longer than 60 characters of the full show was listed and read: they are ids, worktree paths (`/home/coder/workspaces/worktrees/IronClaude/issue-1099`) and one startup sentence. `result.terminal.preview` of the full show (terminal text) was replaced by `preview removed`. The fixtures keep the capture machine's worktree path and UUIDs, as their `SOURCES.md` rows say.
Codegraph context: index_state: fresh; checked_at: 2026-12-23T03:12:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599.
Call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none. This task changes no function, class or signature; it adds fixtures and two tests.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md
deleted file mode 100644
index 61e3605b6..000000000
--- a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md
+++ /dev/null
@@ -1,14 +0,0 @@
-# Task 1: the new tests before Task 2 (source unchanged)
-
-Run on the working tree where `src/superclaude/cli/sweep/probes.py` still builds the show argv without `--full`.
-
-Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_probes_allowlist.py -k "full_show_reply or refused_full_flag" -p no:cacheprovider -q`
-
-Result: `1 failed, 1 passed, 519 deselected`.
-
-- Test A, `tests/sweep/test_probes_allowlist.py::test_the_running_worker_is_read_from_the_full_show_reply_of_orca_1_4_295`, FAILS at the `dispatch_started` assertion (`tests/sweep/test_probes_allowlist.py:1152`): `assert None == datetime.datetime(2026, 12, 22, 20, 20, 40, tzinfo=datetime.timezone.utc)`. The fake Orca answers the old show argv with the concise capture, which carries no dispatch window, so the observation of `ctx_ba5b603a7377` has `dispatch_started=None`.
-- Test B, `tests/sweep/test_probes_allowlist.py::test_a_refused_full_flag_leaves_the_rows_unscanned_and_the_sweep_going`, PASSES before the change. It is not a fails-first test: it pins the failure path (a failed show leaves the row unscanned with a reason, Orca stays available, the later reads still run) and must also pass after Task 2.
-
-## Secret read of the fixtures
-
-The three fixtures `tests/sweep/fixtures/live-worker-show-concise.json`, `live-worker-show-full.json` and `live-worker-list-concise.json` were read on 2026-12-23. A case-insensitive search for `token`, `secret`, `password`, `passwd`, `api key`, `bearer`, `authorization`, `sk-`, `ghp_`, `gho_`, `xox`, `-----BEGIN` and `AKIA` found nothing. Every string value longer than 60 characters of the full show was listed and read: they are ids, worktree paths (`/home/coder/workspaces/worktrees/IronClaude/issue-1099`) and one startup sentence. `result.terminal.preview` of the full show (terminal text) was replaced by `preview removed`. The fixtures keep the capture machine's worktree path and UUIDs, as their `SOURCES.md` rows say.
diff --git a/tests/sweep/fixtures/SOURCES.md b/tests/sweep/fixtures/SOURCES.md
index b840a878f..88e924e5a 100644
--- a/tests/sweep/fixtures/SOURCES.md
+++ b/tests/sweep/fixtures/SOURCES.md
@@ -25,7 +25,7 @@ All files here were copied from the step 1.0a read-only capture (item 7.16) and
 | `captured-worker-show-5.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_dad78c5c1332 --json` | 0 | Same. |
 | `captured-worker-show-running.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_6c922cf310da --json` (second Q24 read-only capture, 2026-11-16; a worker that was running: `dispatch.status` `dispatched`, `projection.outcome` `in_progress`, `projection.liveness.verdict` `live`, `agentWait` null on both `terminal` and `observation`) | 0 | Rules 1 to 3 and 5 (the `title` and `preview` text was already omitted in the source capture and reads `<text removed>`); the 7 UUIDs are numbered 55 to 61, after the highest number used above. Only a null `agentWait` was seen; a non-null value was never captured (UNVERIFIED). |
 | `live-worker-show-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json` (live capture of 2026-12-23 on Orca `1.4.295-aidev02.0e2feed56eb0`, kept in `.dev/issues/1599/live/worker-show-1099.json`; the concise reply: `result.{dispatchId, taskId, runId, state, stage, liveness, activity, lastActivity, terminal, terminalState, workspace}`, with `liveness` a string and `workspace` as `<id>::<path>`) | 0 | A byte copy of the capture. Not sanitized by rules 1 to 3: it keeps the capture machine's worktree path and UUIDs; read for secrets on 2026-12-23, none (ids, a path, state words). |
-| `live-worker-show-full.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json --full` (the same Dispatch, from `.dev/issues/1599/live/worker-show-1099-full.json`; the nested shape with `dispatch`, `worker`, `projection`, `terminal` and `observation`) | 0 | Only `result.terminal.preview` is replaced by `preview removed`; the file is re-indented by `jq`. Same note on paths, UUIDs and the secret read as the concise show row. |
+| `live-worker-show-full.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json --full` (the same Dispatch, from `.dev/issues/1599/live/worker-show-1099-full.json`; the nested shape with `dispatch`, `worker`, `projection`, `terminal` and `observation`) | 0 | Only `result.terminal.preview` is replaced by `preview removed`; every other byte equals the capture. Same note on paths, UUIDs and the secret read as the concise show row. |
 | `live-worker-list-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-list --run run_194a4f5c4a71 --json` (live capture of 2026-12-23, `.dev/issues/1599/live/worker-list.json`; 100 rows of 128 Dispatches) | 0 | Cut to 3 rows (`ctx_ba5b603a7377`, then the first two other rows in file order); `ok`, `result.scope`, `result.warnings` and `result.nextCursor` are as captured. The real concise reply has no `result.page` object, which the hand-shaped `captured-worker-list-concise.json` has; both files are kept, because two tests read the hand-shaped one. Same note on paths, UUIDs and the secret read as the concise show row. |
 | `captured-task-list-ready.json` | 5 | `orca-ide orchestration task-list --ready --run run_a4723d345399 --json` | 0 | None. Empty `tasks` list. |
 | `captured-task-list.json` | 5 | `orca-ide orchestration task-list --run run_a4723d345399 --json` | 0 | Rule 5 (`spec` and long `result` text removed). 5 tasks. |
diff --git a/tests/sweep/fixtures/live-worker-list-concise.json b/tests/sweep/fixtures/live-worker-list-concise.json
deleted file mode 100644
index c8b38de2a..000000000
--- a/tests/sweep/fixtures/live-worker-list-concise.json
+++ /dev/null
@@ -1,51 +0,0 @@
-{
-  "ok": true,
-  "result": {
-    "workers": [
-      {
-        "dispatchId": "ctx_ba5b603a7377",
-        "taskId": "task_3333563ea01c",
-        "state": "ready",
-        "outcome": "in_progress",
-        "liveness": "live",
-        "agent": "claude/claude-sonnet-5-5",
-        "terminal": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-        "terminalState": "retained",
-        "workspace": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-        "host": "local"
-      },
-      {
-        "dispatchId": "ctx_3709c9676cf2",
-        "taskId": "task_56aaa3ac59e4",
-        "state": "failed",
-        "liveness": "exited",
-        "terminal": "term_4ffd2dbf-d192-4c17-b26c-76514a4f2e9e",
-        "terminalState": "released",
-        "workspace": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1639",
-        "host": "local",
-        "attention": [
-          "failure"
-        ]
-      },
-      {
-        "dispatchId": "ctx_a30f28c51a52",
-        "taskId": "task_10305451098d",
-        "state": "succeeded",
-        "liveness": "unverifiable",
-        "agent": "claude/claude-sonnet-5-5",
-        "terminal": "term_21a6c802-fac2-4e38-bb22-7de2847ca2ec",
-        "terminalState": "retained",
-        "workspace": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1220",
-        "host": "local"
-      }
-    ],
-    "scope": {
-      "run": "run_194a4f5c4a71",
-      "source": "flag"
-    },
-    "warnings": [
-      "Showing 100 of 128 Dispatches, newest first; more are on later pages. Follow page.nextCursor with --cursor."
-    ],
-    "nextCursor": "eyJ2ZXJzaW9uIjoyLCJzbmFwc2hvdCI6eyJkYXRhYmFzZUlkIjo5MDl9LCJhZnRlciI6eyJjcmVhdGVkQXQiOiIyMDI2LTEyLTIwIDIxOjQ3OjA4IiwiZGlzcGF0Y2hJZCI6ImN0eF8yZWJiNDk5OTc2YjUiLCJkYXRhYmFzZUlkIjo4MDZ9LCJpbnZlbnRvcnkiOnsidG90YWwiOjEyOCwiY291bnRzIjp7InJlbGVhc2VkIjoxNywicmV0YWluZWQiOjkyfSwicnVuSWQiOiJydW5fMTk0YTRmNWM0YTcxIn19"
-  }
-}
diff --git a/tests/sweep/fixtures/live-worker-show-concise.json b/tests/sweep/fixtures/live-worker-show-concise.json
deleted file mode 100644
index da694654a..000000000
--- a/tests/sweep/fixtures/live-worker-show-concise.json
+++ /dev/null
@@ -1 +0,0 @@
-{"ok":true,"result":{"dispatchId":"ctx_ba5b603a7377","taskId":"task_3333563ea01c","runId":"run_194a4f5c4a71","state":"ready","stage":"input_accepted","liveness":"live","activity":"working","lastActivity":"just now","terminal":"term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73","terminalState":"retained","workspace":"de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099"}}
diff --git a/tests/sweep/fixtures/live-worker-show-full.json b/tests/sweep/fixtures/live-worker-show-full.json
deleted file mode 100644
index 1c9a5417d..000000000
--- a/tests/sweep/fixtures/live-worker-show-full.json
+++ /dev/null
@@ -1,218 +0,0 @@
-{
-  "id": "b690fdd6-af9a-4bcf-89a2-f5364846dd48",
-  "ok": true,
-  "result": {
-    "dispatch": {
-      "id": "ctx_ba5b603a7377",
-      "runId": "run_194a4f5c4a71",
-      "taskId": "task_3333563ea01c",
-      "task_id": "task_3333563ea01c",
-      "contractVersion": 1,
-      "assigneeHandle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-      "assigneePaneKey": "aa17222f-fc37-4dc0-9b23-14694a4bbf27:bc19ede3-fde6-4192-a568-194643103d33",
-      "processIncarnation": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099@@5035447f:add1aede-fc42-4a02-a8e0-4a5b1fc1630c",
-      "capabilityRevokedAt": null,
-      "retryOfDispatchId": null,
-      "creatorDispatchId": null,
-      "followUpOf": null,
-      "hostScope": {
-        "kind": "local",
-        "hostId": "local"
-      },
-      "status": "dispatched",
-      "failureCount": 0,
-      "lastFailure": null,
-      "terminationReason": null,
-      "depth": 1,
-      "dispatchedAt": "2026-12-22 20:20:40",
-      "completedAt": null,
-      "createdAt": "2026-12-22 20:20:40",
-      "lastHeartbeatAt": null,
-      "progressNote": null,
-      "progressUpdatedAt": null
-    },
-    "worker": {
-      "dispatchId": "ctx_ba5b603a7377",
-      "runtimeEpoch": "e234012a-10a4-463c-90d1-fe49e1fe1e59",
-      "state": "ready",
-      "stage": "input_accepted",
-      "worktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-      "agentTerminalHandle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-      "setupState": "not_applicable",
-      "effects": [
-        {
-          "kind": "worktree",
-          "action": "reused",
-          "id": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099"
-        },
-        {
-          "kind": "setup",
-          "action": "not_applicable",
-          "state": "not_applicable"
-        },
-        {
-          "kind": "terminal",
-          "role": "agent",
-          "action": "created",
-          "id": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-          "surface": "background"
-        },
-        {
-          "kind": "dispatch_input",
-          "role": "agent",
-          "id": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-          "state": "accepted"
-        }
-      ],
-      "residualResources": [
-        {
-          "kind": "terminal",
-          "role": "agent",
-          "action": "created",
-          "id": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-          "surface": "background"
-        }
-      ],
-      "startOptions": {
-        "worktree": "path:/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-        "mode": {
-          "mode": "terminal",
-          "preferred": "terminal",
-          "reason": "user_default",
-          "detail": "Started a terminal agent worker, the default for new agent tabs in your settings."
-        },
-        "resolvedWorktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-        "name": null,
-        "repo": null,
-        "baseBranch": null,
-        "terminal": null,
-        "agent": "claude",
-        "launch": {
-          "requested": {
-            "agent": "claude",
-            "model": null,
-            "effort": null
-          },
-          "effective": {
-            "agent": "claude",
-            "model": null,
-            "effort": null
-          }
-        },
-        "timeoutMs": 60000,
-        "setup": "not_applicable",
-        "setupSource": "existing_worktree"
-      },
-      "lastError": null,
-      "createdAt": "2026-12-22 20:20:40",
-      "updatedAt": "2026-12-22T20:21:28.920Z"
-    },
-    "projection": {
-      "id": "ctx_ba5b603a7377",
-      "dispatchId": "ctx_ba5b603a7377",
-      "taskId": "task_3333563ea01c",
-      "runId": "run_194a4f5c4a71",
-      "role": "worker",
-      "parent": null,
-      "provider": {
-        "id": "claude",
-        "model": "claude-sonnet-5-5"
-      },
-      "host": {
-        "kind": "local",
-        "id": "local"
-      },
-      "workspace": {
-        "id": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-        "kind": "folder_or_worktree"
-      },
-      "stage": {
-        "worker": "ready",
-        "dispatch": "dispatched",
-        "detail": "input_accepted",
-        "activity": "working"
-      },
-      "outcome": "in_progress",
-      "liveness": {
-        "verdict": "live",
-        "observedAt": 1797992664478,
-        "source": "agent_status"
-      },
-      "evidence": {
-        "durable": true,
-        "liveStatus": "fresh",
-        "lastObservedAt": 1797992664478
-      },
-      "resource": {
-        "state": "owned",
-        "id": "wtr_0003f4c7a81f",
-        "ownerDispatchId": "ctx_ba5b603a7377",
-        "releaseState": "retained",
-        "terminalState": "retained"
-      },
-      "nextAction": {
-        "kind": "none",
-        "argv": []
-      },
-      "attention": {
-        "categories": [],
-        "requiresAction": false
-      }
-    },
-    "handedOnTo": null,
-    "terminalResource": {
-      "id": "wtr_0003f4c7a81f",
-      "ownershipState": "owned",
-      "releaseState": "retained",
-      "retainedReason": "user_requested",
-      "terminalHandle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-      "worktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-      "endpointId": "e234012a-10a4-463c-90d1-fe49e1fe1e59",
-      "endpointIncarnation": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099@@5035447f:add1aede-fc42-4a02-a8e0-4a5b1fc1630c",
-      "originDispatchId": "ctx_ba5b603a7377",
-      "ownerDispatchId": "ctx_ba5b603a7377",
-      "priorOwnerDispatchIds": [],
-      "releaseRequestedAt": null,
-      "releaseCompletedAt": null,
-      "releaseError": null,
-      "recoveryAttemptCount": 0,
-      "lastRecoveryAt": null,
-      "autoReleaseAt": null,
-      "archive": {
-        "source": null,
-        "status": null
-      }
-    },
-    "terminal": {
-      "handle": "term_f3206d04-08ef-43ad-a1c5-ac23fbf1fc73",
-      "ptyId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099@@5035447f",
-      "incarnationId": "add1aede-fc42-4a02-a8e0-4a5b1fc1630c",
-      "orphaned": false,
-      "worktreeId": "de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-      "worktreePath": "/home/coder/workspaces/worktrees/IronClaude/issue-1099",
-      "branch": "refs/heads/ironbelly/issue-1099",
-      "tabId": "aa17222f-fc37-4dc0-9b23-14694a4bbf27",
-      "leafId": "bc19ede3-fde6-4192-a568-194643103d33",
-      "title": "worker-task_3333563ea01c",
-      "connected": true,
-      "writable": true,
-      "lastOutputAt": 1797992683288,
-      "preview": "preview removed",
-      "executionHostId": "local",
-      "agentIdentity": "claude",
-      "paneRuntimeId": -1,
-      "rendererGraphEpoch": 0,
-      "agentWait": null
-    },
-    "observation": {
-      "status": "live",
-      "exactWorker": true,
-      "agentWait": null
-    },
-    "autoReleaseAt": null,
-    "coordinatedFrom": null
-  },
-  "_meta": {
-    "runtimeId": "e234012a-10a4-463c-90d1-fe49e1fe1e59"
-  }
-}
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=T1.AC1 at=tests/sweep/fixtures/SOURCES.md:27 anchor=.dev/issues/1599/live/worker-show-1099-full.json:1-5 chk=amiss:n,false:y,harm:n,constraint:n family=sources-md-claim fix=Replace "the file is re-indented by `jq`" with a statement that only `result.terminal.preview` differs from the capture first=A1 origin=new: false-claim: the SOURCES.md row says the full show fixture "is re-indented by `jq`", but the capture was already indented identically (lines 1-5 of the capture) and the fixture differs from it only in the `preview` value, so the claim is false.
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
