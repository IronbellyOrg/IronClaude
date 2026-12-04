31cbeeddc8de83fdd3905527ffe315a9616f6ffb
Review one task for spec compliance.

Task brief: ## Task 3: Record the real Orca answer shape and the open dispatch status as a fixture

Create `tests/hooks/fixtures/worker_stop/orca-worker-list.json` and `tests/hooks/fixtures/worker_stop/README.md`. Run the read-only call `orca orchestration worker-list --limit 100 --json` (add `--cursor <result.page.nextCursor>` for each next page until `result.page.hasMore` is false; the list holds several hundred rows) and collect the distinct values of `dispatchStatus` across all pages (also note `workerState` and `terminalState` pairs); the captured shape so far is: top level `ok`, `result`, `id`, `_meta`; `result` keys `counts`, `page`, `scope`, `warnings`, `workers`; each worker row `agentTerminalHandle`, `dispatchId`, `dispatchStatus`, `projection`, `resource`, `runId`, `taskId`, `terminalState`, `workerState`; `result.page` has `limit`, `total`, `hasMore`, `nextCursor`. The README records: the distinct `dispatchStatus` values seen and which of them mean the dispatch is still open (a live worker). If an open value does not appear in the list (no worker is running), the README says so and fixes the open value as `dispatched` (the status `dispatch-show` showed for a live worker, recorded in the requirements spec), marked UNVERIFIED for `worker-list`; if values such as `pending` or `assigned` appear, they are listed as open too, and anything that ends a dispatch (`completed`, `failed`) is closed. The fixture JSON is a small sanitized file in the same shape (3 rows: one open, one `completed`, one `failed`, plus a `page` object with `hasMore: true` and a fake cursor string), with every id replaced by a fixed fake of the same shape (`task_` and `ctx_` plus 12 lowercase hex digits, `term_` plus a fixed fake UUID), no path, name or free text from the real answer, and each row marked in the README as CAPTURED shape with synthetic values.

Acceptance criteria:
- T3.AC1: `jq -e '.result.workers | length == 3' tests/hooks/fixtures/worker_stop/orca-worker-list.json` succeeds, and the file holds only the fixed fake ids (`grep -E 'task_|ctx_|term_'` shows nothing but those).
- T3.AC2: The README lists the real distinct `dispatchStatus` values, names the open ones in one line, and states what could not be observed (for example no open row on the day of capture) as UNVERIFIED.
- T3.AC3: No file under `tests/hooks/fixtures/worker_stop/` holds `/home/coder`, a user name or an email (`grep -rEn '/home/coder|@[A-Za-z0-9.-]+\.[a-z]{2,}'` prints nothing).
Global constraints: 
- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.
Start sha: 31cbeeddc8de83fdd3905527ffe315a9616f6ffb
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-03T09:38:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the index holds no bash or markdown symbols). Diff follows.

diff --git a/tests/hooks/fixtures/worker_stop/orca-worker-list.json b/tests/hooks/fixtures/worker_stop/orca-worker-list.json
new file mode 100644
index 000000000..2ff944051
--- /dev/null
+++ b/tests/hooks/fixtures/worker_stop/orca-worker-list.json
@@ -0,0 +1,46 @@
+{
+  "ok": true,
+  "id": "req_fake",
+  "_meta": {},
+  "result": {
+    "counts": {"active": 1, "reclaimable": 0, "retained": 1, "released": 1},
+    "page": {"limit": 20, "total": 3, "hasMore": true, "nextCursor": "fake-cursor-page-2"},
+    "scope": {"source": "all"},
+    "warnings": null,
+    "workers": [
+      {
+        "agentTerminalHandle": "term_00000000-0000-4000-8000-000000000001",
+        "dispatchId": "ctx_bbbbbbbbbbbb",
+        "dispatchStatus": "dispatched",
+        "projection": {},
+        "resource": {},
+        "runId": "run_fake000001",
+        "taskId": "task_aaaaaaaaaaaa",
+        "terminalState": "active",
+        "workerState": "ready"
+      },
+      {
+        "agentTerminalHandle": "term_00000000-0000-4000-8000-000000000002",
+        "dispatchId": "ctx_dddddddddddd",
+        "dispatchStatus": "completed",
+        "projection": {},
+        "resource": {},
+        "runId": "run_fake000001",
+        "taskId": "task_cccccccccccc",
+        "terminalState": "released",
+        "workerState": "succeeded"
+      },
+      {
+        "agentTerminalHandle": "term_00000000-0000-4000-8000-000000000003",
+        "dispatchId": "ctx_ffffffffffff",
+        "dispatchStatus": "failed",
+        "projection": {},
+        "resource": {},
+        "runId": "run_fake000002",
+        "taskId": "task_eeeeeeeeeeee",
+        "terminalState": "retained",
+        "workerState": "failed"
+      }
+    ]
+  }
+}
diff --git a/tests/hooks/fixtures/worker_stop/README.md b/tests/hooks/fixtures/worker_stop/README.md
new file mode 100644
index 000000000..4cf3a968b
--- /dev/null
+++ b/tests/hooks/fixtures/worker_stop/README.md
@@ -0,0 +1,26 @@
+# worker_stop fixtures
+
+Fixtures for the worker Stop guard (issue 950), `tests/hooks/test_worker_stop_guard_identity.py`.
+
+## orca-worker-list.json
+
+Origin: the SHAPE is CAPTURED from a real read-only call, `orca orchestration worker-list --limit 100 --json`, paged with `--cursor` until `result.page.hasMore` was false, on 2026-12-03 (8 pages, 769 rows). Every VALUE in the file is synthetic: ids are fixed fakes of the real shape, `projection` and `resource` are empty objects (the guard never reads them), and no path, name or free text from the real answer is kept.
+
+Shape the guard reads: top level `ok` (boolean); `result.workers` (array, newest first per `worker-list --help`); each row has `agentTerminalHandle` (`term_` plus a UUID), `dispatchId` (`ctx_` plus 12 lowercase hex), `taskId` (`task_` plus 12 lowercase hex), `dispatchStatus`; `result.page` has `limit`, `total`, `hasMore` (boolean) and `nextCursor` (opaque string, passed back as `--cursor`).
+
+Fixture rows: row 1 is open (`dispatched`, `ready`, `active`); row 2 is closed (`completed`, `succeeded`, `released`); row 3 is closed (`failed`, `failed`, `retained`).
+
+## Observed status values (2026-12-03, 769 rows)
+
+| dispatchStatus | workerState | terminalState | rows |
+|---|---|---|---|
+| dispatched | ready | active | 1 |
+| completed | succeeded | released / reclaimable / retained | 451 / 73 / 131 |
+| completed | unsupervised | retained | 4 |
+| failed | failed | released / reclaimable / retained | 62 / 3 / 18 |
+| failed | stopped | released / retained | 3 / 16 |
+| failed | abandoned | released / retained | 1 / 6 |
+
+Open dispatch: `dispatchStatus` equal to `dispatched` (OBSERVED: the one live row on the day of capture, and it was the first row of the first page, so it is also consistent with "newest first"). Closed: `completed` and `failed`. No other value was seen. A status that appears later and is not `dispatched` is treated as not open by the guard (UNVERIFIED which other states exist, for example a dispatch that has not started yet).
+
+Other facts, all OBSERVED on the same day: 769 of 769 `taskId` values match `^task_[0-9a-f]{12}$` and 769 of 769 `dispatchId` values match `^ctx_[0-9a-f]{12}$`; every handle matches `^term_[0-9a-f-]{36}$`; 9 handles own more than one row, so the guard must let the newest row for a handle decide. The order claim "newest first" comes from `worker-list --help`; row timestamps were not available to confirm it independently (UNVERIFIED beyond the help text and the position of the open row).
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
