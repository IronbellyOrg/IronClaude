d74364eb3409e1acf911c65857d476bc733e0e1d
Review one task for spec compliance.

Task brief: ## Task 6: Add the identity tests

Depends on: Task 5

Create `tests/hooks/test_worker_stop_guard_identity.py`. Reuse the pattern of the helpers in `tests/hooks/test_worker_stop_guard.py` (`_run`, `_rows`, `_state`; import them or copy the pattern; the `_bin` helper there links only `cat`, `stat`, `mkdir`, `rm` and `jq`, so write a variant that also links `timeout` and `head` and writes a fake `orca` script that appends its arguments to a log file and prints canned output chosen by an environment variable), and load `tests/hooks/fixtures/worker_stop/orca-worker-list.json`. Cases, each asserting exit 0 and empty stdout: the open row for the handle gives identity yes with the fixture ids and `identity_reason` `open_dispatch`; a closed (`completed`) row and a `failed` row give `row_not_open`; a handle with no row gives `no_row`; an open row belonging to another handle is ignored; the newest row decides (an open older row behind a closed newer row of the same handle gives `row_not_open`, a closed older row behind an open newer row gives yes); the handle found on page 2 (the fake returns `hasMore: true` and a cursor first, and the test asserts the second call carried `--cursor`) and the 3-page limit (a fourth page is never requested, result `no_row`); `orca` missing, `timeout` missing and `head` missing each give `tool_missing` with no call; exit non-zero, garbage output, `ok: false`, `result.workers` missing and a row with a bad `taskId` or `dispatchId` give `orca_exit_nonzero` or `orca_json_bad` as in Task 5; a fake that sleeps 30 s gives `orca_timeout` and the whole run ends within 5 s, and so does a fake that ignores TERM (`trap '' TERM` then `sleep 30`), with `orca_exit` 137 (WSG-03); mode `off`, no handle, `stop_hook_active` true and an `agent_id` make no call; no `jq` makes no call; the same open-row case in mode `enforce` still prints nothing and writes `decision` `allow`; every call the fake saw has exactly the arguments `orchestration worker-list --limit 20 --json` (plus `--cursor <c>` on later pages) and no other verb; a payload whose `transcript_path` names a file holding a dispatch preamble changes nothing (identity comes from the Orca answer only, R-3); the script text holds no `transcript_path`; `orca_exit` is set on every row where the fake was called and `null` where it was not; the existing `reason_code` stays `ok` for an `ok` payload whatever the resolver found, and stays `payload_malformed` for a malformed payload.

Acceptance criteria:
- T6.AC1: `uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q` passes, and every case above exists as a test (the executor lists the test names against the cases in `./artifacts/test-case-map.md`).
- T6.AC2: The tests need no network and no real Orca (the fake `orca` is the only `orca` on `PATH`).
Global constraints: 
- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.
Start sha: d74364eb3409e1acf911c65857d476bc733e0e1d
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-03T09:38:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the index holds no bash or markdown symbols). Diff follows.

diff --git a/tests/hooks/test_worker_stop_guard_identity.py b/tests/hooks/test_worker_stop_guard_identity.py
new file mode 100644
index 000000000..db6b76c8b
--- /dev/null
+++ b/tests/hooks/test_worker_stop_guard_identity.py
@@ -0,0 +1,342 @@
+"""Tests for the worker Stop guard's one-source identity (issue 950, R-1 to R-4).
+
+The script is run for real with ``bash``. ``PATH`` holds only links to the tools it
+needs plus a fake ``orca`` (a small Python script that logs its arguments and plays
+one canned behaviour), so no network and no real Orca is involved.
+"""
+
+from __future__ import annotations
+
+import copy
+import json
+import shutil
+import subprocess
+import sys
+import time
+from pathlib import Path
+
+import pytest
+
+HOOK = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
+)
+FIXTURE = json.loads(
+    (Path(__file__).parent / "fixtures/worker_stop/orca-worker-list.json").read_text()
+)
+BASH = shutil.which("bash") or "bash"
+OPEN = "term_00000000-0000-4000-8000-000000000001"
+DONE = "term_00000000-0000-4000-8000-000000000002"
+FAILED = "term_00000000-0000-4000-8000-000000000003"
+NOBODY = "term_00000000-0000-4000-8000-0000000000ff"
+PAYLOAD = {"session_id": "sess-1", "stop_hook_active": False, "hook_event_name": "Stop"}
+ARGS_FIRST = ["orchestration", "worker-list", "--limit", "20", "--json"]
+ALL_TOOLS = ["cat", "stat", "mkdir", "rm", "jq", "timeout", "head"]
+
+FAKE = """#!{python}
+import json, os, signal, sys, time
+cfg = json.load(open(os.environ["FAKE_CFG"]))
+with open(os.environ["FAKE_LOG"], "a") as log:
+    log.write(json.dumps(sys.argv[1:]) + "\\n")
+n = sum(1 for _ in open(os.environ["FAKE_LOG"]))
+mode = cfg["mode"]
+if mode == "pages":
+    pages = cfg["pages"]
+    print(json.dumps(pages[min(n, len(pages)) - 1]))
+elif mode == "exit":
+    sys.exit(cfg["code"])
+elif mode == "garbage":
+    print("this is not json")
+elif mode == "sleep":
+    time.sleep(30)
+elif mode == "sleep_ignore_term":
+    signal.signal(signal.SIGTERM, signal.SIG_IGN)
+    time.sleep(30)
+"""
+
+
+def _worker(
+    handle, status="dispatched", task="task_aaaaaaaaaaaa", disp="ctx_bbbbbbbbbbbb"
+):
+    row = copy.deepcopy(FIXTURE["result"]["workers"][0])
+    row.update(
+        agentTerminalHandle=handle, dispatchStatus=status, taskId=task, dispatchId=disp
+    )
+    return row
+
+
+def _page(workers, more=False, cursor=None):
+    page = copy.deepcopy(FIXTURE)
+    page["result"]["workers"] = workers
+    page["result"]["page"].update(hasMore=more, nextCursor=cursor)
+    return page
+
+
+def _run(
+    tmp_path: Path,
+    cfg=None,
+    *,
+    handle: str | None = OPEN,
+    payload=PAYLOAD,
+    tools=ALL_TOOLS,
+    orca: bool = True,
+    mode_file: str | None = None,
+    var: str | None = None,
+):
+    home = tmp_path / "home"
+    home.mkdir(parents=True, exist_ok=True)
+    bindir = tmp_path / "bin"
+    bindir.mkdir(exist_ok=True)
+    for tool in tools:
+        found = shutil.which(tool)
+        assert found, tool
+        (bindir / tool).symlink_to(found)
+    log = tmp_path / "orca.log"
+    if orca:
+        fake = bindir / "orca"
+        fake.write_text(FAKE.format(python=sys.executable))
+        fake.chmod(0o755)
+    cfgfile = tmp_path / "cfg.json"
+    cfgfile.write_text(json.dumps(cfg or {"mode": "pages", "pages": [FIXTURE]}))
+    state = home / ".claude" / "state" / "worker-stop"
+    if mode_file is not None:
+        state.mkdir(parents=True, exist_ok=True)
+        (state / "mode").write_text(mode_file + "\n")
+    env = {
+        "HOME": str(home),
+        "PATH": str(bindir),
+        "FAKE_CFG": str(cfgfile),
+        "FAKE_LOG": str(log),
+    }
+    if handle is not None:
+        env["ORCA_TERMINAL_HANDLE"] = handle
+    if var is not None:
+        env["SUPERCLAUDE_WORKER_STOP_GUARD"] = var
+    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
+    start = time.monotonic()
+    done = subprocess.run(
+        [BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=20
+    )
+    seconds = time.monotonic() - start
+    assert done.returncode == 0
+    assert done.stdout == b""
+    calls = (
+        [json.loads(line) for line in log.read_text().splitlines()]
+        if log.exists()
+        else []
+    )
+    rows_file = state / "decisions.jsonl"
+    rows = (
+        [json.loads(line) for line in rows_file.read_text().splitlines()]
+        if rows_file.exists()
+        else []
+    )
+    return rows, calls, seconds
+
+
+def _one(tmp_path, cfg=None, **kw):
+    rows, calls, seconds = _run(tmp_path, cfg, **kw)
+    assert len(rows) == 1
+    return rows[0], calls, seconds
+
+
+def _pages(*pages):
+    return {"mode": "pages", "pages": list(pages)}
+
+
+# --- the worker decision ----------------------------------------------------
+
+
+def test_open_row_for_the_handle_is_a_worker(tmp_path):
+    row, calls, _ = _one(tmp_path)
+    assert row["signals"]["identity"] == "yes"
+    assert (row["task_id"], row["dispatch_id"]) == (
+        "task_aaaaaaaaaaaa",
+        "ctx_bbbbbbbbbbbb",
+    )
+    assert row["identity_reason"] == "open_dispatch"
+    assert row["orca_exit"] == 0
+    assert row["reason_code"] == "ok" and row["decision"] == "allow"
+    assert calls == [ARGS_FIRST]
+
+
+@pytest.mark.parametrize("handle", [DONE, FAILED])
+def test_closed_row_is_not_a_worker(tmp_path, handle):
+    row, _, _ = _one(tmp_path, handle=handle)
+    assert row["signals"]["identity"] == "unknown"
+    assert (row["task_id"], row["dispatch_id"]) == (None, None)
+    assert row["identity_reason"] == "row_not_open"
+    assert row["reason_code"] == "ok"
+
+
+def test_handle_with_no_row_is_unknown_and_other_open_rows_are_ignored(tmp_path):
+    row, calls, _ = _one(
+        tmp_path, _pages(_page(FIXTURE["result"]["workers"])), handle=NOBODY
+    )
+    assert row["signals"]["identity"] == "unknown"
+    assert row["identity_reason"] == "no_row"
+    assert len(calls) == 1
+
+
+def test_the_newest_row_for_a_handle_decides(tmp_path):
+    closed_then_open = _page([_worker(OPEN, "completed"), _worker(OPEN, "dispatched")])
+    open_then_closed = _page([_worker(OPEN, "dispatched"), _worker(OPEN, "completed")])
+    row, _, _ = _one(tmp_path / "a", _pages(closed_then_open))
+    assert (row["signals"]["identity"], row["identity_reason"]) == (
+        "unknown",
+        "row_not_open",
+    )
+    row, _, _ = _one(tmp_path / "b", _pages(open_then_closed))
+    assert (row["signals"]["identity"], row["identity_reason"]) == (
+        "yes",
+        "open_dispatch",
+    )
+
+
+def test_handle_found_on_page_two_carries_the_cursor(tmp_path):
+    page1 = _page([_worker(DONE, "completed")], more=True, cursor="c2")
+    page2 = _page([_worker(OPEN)])
+    row, calls, _ = _one(tmp_path, _pages(page1, page2))
+    assert row["signals"]["identity"] == "yes"
+    assert calls == [ARGS_FIRST, ARGS_FIRST + ["--cursor", "c2"]]
+
+
+def test_a_fourth_page_is_never_requested(tmp_path):
+    pages = [
+        _page([_worker(DONE, "completed")], more=True, cursor=f"c{i}") for i in range(6)
+    ]
+    row, calls, _ = _one(tmp_path, _pages(*pages))
+    assert row["identity_reason"] == "no_row"
+    assert len(calls) == 3
+
+
+# --- uncertainty means unknown and allow ------------------------------------
+
+
+@pytest.mark.parametrize("missing", ["orca", "timeout", "head"])
+def test_a_missing_tool_makes_no_call(tmp_path, missing):
+    tools = [t for t in ALL_TOOLS if t != missing]
+    row, calls, _ = _one(tmp_path, tools=tools, orca=missing != "orca")
+    assert row["identity_reason"] == "tool_missing"
+    assert row["signals"]["identity"] == "unknown"
+    assert row["orca_exit"] is None
+    assert calls == []
+
+
+def test_orca_exit_status_is_logged(tmp_path):
+    row, _, _ = _one(tmp_path, {"mode": "exit", "code": 3})
+    assert (row["identity_reason"], row["orca_exit"]) == ("orca_exit_nonzero", 3)
+    assert row["signals"]["identity"] == "unknown"
+
+
+def test_garbage_output_is_not_accepted(tmp_path):
+    row, _, _ = _one(tmp_path, {"mode": "garbage"})
+    assert (row["identity_reason"], row["orca_exit"]) == ("orca_json_bad", 0)
+
+
+def test_ok_false_and_missing_workers_are_not_accepted(tmp_path):
+    bad_ok = dict(FIXTURE, ok=False)
+    no_workers = {"ok": True, "result": {"page": {"hasMore": False}}}
+    for name, page in (("a", bad_ok), ("b", no_workers)):
+        row, _, _ = _one(tmp_path / name, _pages(page))
+        assert row["identity_reason"] == "orca_json_bad"
+
+
+@pytest.mark.parametrize(
+    "task, disp",
+    [
+        ("task_xyz", "ctx_bbbbbbbbbbbb"),
+        ("task_aaaaaaaaaaaa", "ctx_BBBBBBBBBBBB"),
+        ("", ""),
+    ],
+)
+def test_a_matching_row_with_a_bad_id_is_not_accepted(tmp_path, task, disp):
+    page = _page([_worker(OPEN, "dispatched", task, disp)])
+    row, _, _ = _one(tmp_path, _pages(page))
+    assert row["identity_reason"] == "orca_json_bad"
+    assert (row["task_id"], row["dispatch_id"]) == (None, None)
+
+
+def test_a_slow_orca_ends_inside_five_seconds(tmp_path):
+    row, _, seconds = _one(tmp_path, {"mode": "sleep"})
+    assert (row["identity_reason"], row["orca_exit"]) == ("orca_timeout", 124)
+    assert seconds < 5
+
+
+def test_an_orca_that_ignores_term_is_killed_inside_five_seconds(tmp_path):
+    row, _, seconds = _one(tmp_path, {"mode": "sleep_ignore_term"})
+    assert (row["identity_reason"], row["orca_exit"]) == ("orca_timeout", 137)
+    assert seconds < 5
+
+
+# --- cases that make no Orca call -------------------------------------------
+
+
+def test_no_handle_writes_nothing_and_calls_nothing(tmp_path):
+    rows, calls, _ = _run(tmp_path, handle=None)
+    assert rows == [] and calls == []
+
+
+def test_mode_off_stop_hook_active_and_agent_id_call_nothing(tmp_path):
+    rows, calls, _ = _run(tmp_path / "off", mode_file="off")
+    assert rows == [] and calls == []
+    rows, calls, _ = _run(
+        tmp_path / "active", payload=dict(PAYLOAD, stop_hook_active=True)
+    )
+    assert rows == [] and calls == []
+    rows, calls, _ = _run(tmp_path / "agent", payload=dict(PAYLOAD, agent_id="sub-1"))
+    assert rows == [] and calls == []
+
+
+def test_without_jq_nothing_is_called(tmp_path):
+    tools = [t for t in ALL_TOOLS if t != "jq"]
+    rows, calls, _ = _run(tmp_path, tools=tools)
+    assert len(rows) == 1 and rows[0]["reason_code"] == "jq_missing"
+    assert calls == []
+
+
+def test_a_malformed_payload_keeps_its_w1_reason_and_calls_nothing(tmp_path):
+    row, calls, _ = _one(tmp_path, payload=b"not json")
+    assert row["reason_code"] == "payload_malformed"
+    assert row["identity_reason"] == "not_checked"
+    assert calls == []
+
+
+# --- log-only, no transcript -------------------------------------------------
+
+
+def test_enforce_mode_still_prints_nothing_and_allows(tmp_path):
+    row, _, _ = _one(tmp_path, var="enforce")
+    assert row["mode"] == "enforce"
+    assert row["signals"]["identity"] == "yes"
+    assert row["decision"] == "allow" and row["blocks"] is None
+
+
+def test_a_transcript_with_a_preamble_changes_nothing(tmp_path):
+    transcript = tmp_path / "t.jsonl"
+    transcript.write_text(
+        json.dumps(
+            {
+                "type": "user",
+                "message": {
+                    "role": "user",
+                    "content": (
+                        "Your task ID is: task_aaaaaaaaaaaa --dispatch-id ctx_bbbbbbbbbbbb"
+                    ),
+                },
+            }
+        )
+        + "\n"
+    )
+    payload = dict(PAYLOAD, transcript_path=str(transcript))
+    row, calls, _ = _one(tmp_path, handle=NOBODY, payload=payload)
+    assert row["signals"]["identity"] == "unknown"
+    assert (row["task_id"], row["dispatch_id"]) == (None, None)
+    assert row["identity_reason"] == "no_row"
+    assert all(call[:2] == ["orchestration", "worker-list"] for call in calls)
+
+
+def test_script_text_has_no_transcript_reading():
+    text = HOOK.read_text()
+    assert "transcript_path" not in text
+    assert "launch-level" not in text
diff --git a/.dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-093325/artifacts/test-case-map.md b/.dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-093325/artifacts/test-case-map.md
new file mode 100644
index 000000000..b976b5d3c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-093325/artifacts/test-case-map.md
@@ -0,0 +1,29 @@
+# Task 6 case map (plan case to test in tests/hooks/test_worker_stop_guard_identity.py)
+
+| Plan case | Test |
+|---|---|
+| open row gives identity yes with the fixture ids, identity_reason open_dispatch | test_open_row_for_the_handle_is_a_worker |
+| a completed row and a failed row give row_not_open | test_closed_row_is_not_a_worker (two handles) |
+| a handle with no row gives no_row; an open row of another handle is ignored | test_handle_with_no_row_is_unknown_and_other_open_rows_are_ignored |
+| the newest row decides (both orders) | test_the_newest_row_for_a_handle_decides |
+| handle found on page 2, second call carries --cursor | test_handle_found_on_page_two_carries_the_cursor |
+| a fourth page is never requested, result no_row | test_a_fourth_page_is_never_requested |
+| orca, timeout and head missing each give tool_missing with no call | test_a_missing_tool_makes_no_call (three tools) |
+| exit non-zero gives orca_exit_nonzero with orca_exit 3 | test_orca_exit_status_is_logged |
+| garbage output gives orca_json_bad | test_garbage_output_is_not_accepted |
+| ok false and result.workers missing give orca_json_bad | test_ok_false_and_missing_workers_are_not_accepted |
+| a bad taskId or dispatchId gives orca_json_bad | test_a_matching_row_with_a_bad_id_is_not_accepted |
+| a sleeper gives orca_timeout (124) inside 5 s | test_a_slow_orca_ends_inside_five_seconds |
+| a fake that ignores TERM gives orca_timeout (137) inside 5 s | test_an_orca_that_ignores_term_is_killed_inside_five_seconds |
+| no handle makes no call and writes nothing | test_no_handle_writes_nothing_and_calls_nothing |
+| mode off, stop_hook_active true and agent_id make no call | test_mode_off_stop_hook_active_and_agent_id_call_nothing |
+| no jq makes no call | test_without_jq_nothing_is_called |
+| a malformed payload keeps reason_code payload_malformed and makes no call | test_a_malformed_payload_keeps_its_w1_reason_and_calls_nothing |
+| enforce mode prints nothing and allows | test_enforce_mode_still_prints_nothing_and_allows |
+| a transcript holding a preamble changes nothing (R-3) | test_a_transcript_with_a_preamble_changes_nothing |
+| the script text holds no transcript_path | test_script_text_has_no_transcript_reading |
+| every call has exactly the worker-list arguments (plus --cursor on later pages) | calls asserted in test_open_row_for_the_handle_is_a_worker, test_handle_found_on_page_two_carries_the_cursor and the `call[:2]` check in the transcript test |
+| orca_exit set where a call ran and null where none | tool_missing test (None), exit, garbage, timeout tests (3, 0, 124, 137) |
+| reason_code stays ok for an ok payload | open, closed and no_row tests |
+
+Note: the verb allow-check on the script text (only worker-list after `orca orchestration`) is in the W1 text test that Task 7 rewrites.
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
