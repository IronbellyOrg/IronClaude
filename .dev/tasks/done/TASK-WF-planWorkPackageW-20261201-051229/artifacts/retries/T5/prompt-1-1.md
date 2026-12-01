ea2206e0955bdecc735218d25d20d63ea483a87e
Review one task for spec compliance.

Task brief: 
## Task 5: Test the log row, its privacy limits, rotation and the write guards

Depends on: Task 4

In `tests/hooks/test_worker_stop_guard.py` add the log tests, named as follows: `test_row_has_every_field_and_decision_allow_with_unknown_signals`; `test_payload_keys_are_names_only_and_values_never_logged` (payload with `transcript_path` and `last_assistant_message` marker strings; neither appears in the log file); `test_env_names_logged_values_never` (variables `ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_HOOK_TOKEN` set to a marker, `CLAUDE_CODE_SESSION_ID`, `CLAUDE_CODE_FOO` set to a marker: the four names appear in `env_orca` and `env_claude_code`, no marker appears); `test_orca_on_path_yes_and_no_without_running_orca` (a fake executable `orca` in the private `PATH` that would create a marker file when run: `orca_on_path` is `yes` and the marker file never appears); `test_invalid_session_id_is_logged_as_null`; `test_two_stops_write_two_rows`; `test_elapsed_ms_is_a_non_negative_integer_or_null`; `test_state_folder_0700_and_log_0600`; `test_log_rotates_at_one_mebibyte_and_keeps_one_prior_file` (a pre-seeded log of 1048576 bytes, then a second pre-seeded prior file that is replaced); `test_symlinked_log_file_is_not_written` and `test_symlinked_state_folder_is_not_written` (a victim file stays unchanged, exit 0); `test_hook_never_writes_the_mode_file`; `test_hook_never_touches_launch_level_state` (a sentinel under `.claude/state/launch-level/` stays unchanged).

Acceptance criteria (ids added by the orchestrator):
T5.AC1: `uv run pytest tests/hooks/test_worker_stop_guard.py` passes with all tests of Tasks 4 and 5.
T5.AC2: Each privacy test searches the whole log text for its marker strings and also asserts the corresponding names are present, so a test that finds nothing because the row is empty fails.
T5.AC3: The rotation test asserts the prior file holds the old rows and the new log holds exactly one row.
T5.AC4: `uv run ruff check tests/hooks/test_worker_stop_guard.py` and `uv run ruff format --check tests/hooks/test_worker_stop_guard.py` report nothing.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: ea2206e0955bdecc735218d25d20d63ea483a87e
Diff against the start snapshot: 
diff --git a/tests/hooks/test_worker_stop_guard.py b/tests/hooks/test_worker_stop_guard.py
index 6d2cad20b..32ba7ea1e 100644
--- a/tests/hooks/test_worker_stop_guard.py
+++ b/tests/hooks/test_worker_stop_guard.py
@@ -207,3 +207,176 @@ def test_no_jq_with_handle_logs_jq_missing_row(tmp_path):
 def test_no_jq_without_handle_writes_nothing(tmp_path):
     _run(tmp_path, handle=None, with_jq=False)
     assert not (tmp_path / "home" / ".claude" / "state").exists()
+
+
+# --- the log row -------------------------------------------------------------
+
+FIELDS = {
+    "version",
+    "time",
+    "session_id",
+    "payload_session_id",
+    "task_id",
+    "dispatch_id",
+    "mode",
+    "mode_source",
+    "mode_file_mtime",
+    "signals",
+    "decision",
+    "reason_code",
+    "blocks",
+    "elapsed_ms",
+    "orca_exit",
+    "ask_message_id",
+    "env_session_id",
+    "hook_event_name",
+    "payload_keys",
+    "orca_on_path",
+    "env_orca",
+    "env_claude_code",
+}
+
+
+def test_row_has_every_field_and_decision_allow_with_unknown_signals(tmp_path):
+    _run(tmp_path)
+    (row,) = _rows(tmp_path)
+    assert set(row) == FIELDS
+    assert row["version"] == 1
+    assert row["decision"] == "allow"
+    assert row["session_id"] == "sess-1"
+    assert row["hook_event_name"] == "Stop"
+    assert row["signals"] == dict.fromkeys(
+        ["identity", "settled", "fenced", "pending_ask", "interrupt"], "unknown"
+    )
+    assert row["payload_keys"] == ["hook_event_name", "session_id", "stop_hook_active"]
+
+
+def test_payload_keys_are_names_only_and_values_never_logged(tmp_path):
+    payload = {
+        **PAYLOAD,
+        "transcript_path": "MARK-TRANSCRIPT",
+        "last_assistant_message": "MARK-LASTMSG",
+    }
+    _run(tmp_path, payload)
+    text = (_state(tmp_path) / "decisions.jsonl").read_text()
+    (row,) = _rows(tmp_path)
+    assert {"transcript_path", "last_assistant_message"} <= set(row["payload_keys"])
+    assert "MARK-TRANSCRIPT" not in text
+    assert "MARK-LASTMSG" not in text
+
+
+def test_env_names_logged_values_never(tmp_path):
+    _run(
+        tmp_path,
+        handle="MARK-HANDLE",
+        extra_env={
+            "ORCA_AGENT_HOOK_TOKEN": "MARK-TOKEN",
+            "CLAUDE_CODE_SESSION_ID": "csess-9",
+            "CLAUDE_CODE_FOO": "MARK-FOO",
+        },
+    )
+    text = (_state(tmp_path) / "decisions.jsonl").read_text()
+    (row,) = _rows(tmp_path)
+    assert row["env_orca"] == ["ORCA_AGENT_HOOK_TOKEN", "ORCA_TERMINAL_HANDLE"]
+    assert row["env_claude_code"] == ["CLAUDE_CODE_FOO", "CLAUDE_CODE_SESSION_ID"]
+    assert row["env_session_id"] == "csess-9"
+    for marker in ("MARK-HANDLE", "MARK-TOKEN", "MARK-FOO"):
+        assert marker not in text
+
+
+def test_orca_on_path_yes_and_no_without_running_orca(tmp_path):
+    (tmp_path / "no").mkdir()
+    (tmp_path / "yes").mkdir()
+    _run(tmp_path / "no")
+    assert _rows(tmp_path / "no")[0]["orca_on_path"] == "no"
+    bindir = _bin(tmp_path / "yes")
+    marker = tmp_path / "orca-ran"
+    fake = bindir / "orca"
+    fake.write_text(f"#!/bin/sh\ntouch {marker}\n")
+    fake.chmod(0o755)
+    _run(tmp_path / "yes")
+    assert _rows(tmp_path / "yes")[0]["orca_on_path"] == "yes"
+    assert not marker.exists()
+
+
+def test_invalid_session_id_is_logged_as_null(tmp_path):
+    _run(tmp_path, {**PAYLOAD, "session_id": "bad id!"})
+    (row,) = _rows(tmp_path)
+    assert row["session_id"] is None
+    assert row["payload_session_id"] is None
+
+
+def test_two_stops_write_two_rows(tmp_path):
+    _run(tmp_path)
+    _run(tmp_path)
+    assert len(_rows(tmp_path)) == 2
+
+
+def test_elapsed_ms_is_a_non_negative_integer_or_null(tmp_path):
+    _run(tmp_path)
+    (row,) = _rows(tmp_path)
+    value = row["elapsed_ms"]
+    assert value is None or (isinstance(value, int) and value >= 0)
+
+
+def test_state_folder_0700_and_log_0600(tmp_path):
+    _run(tmp_path)
+    assert (_state(tmp_path).stat().st_mode & 0o777) == 0o700
+    assert ((_state(tmp_path) / "decisions.jsonl").stat().st_mode & 0o777) == 0o600
+
+
+# --- rotation and write guards ------------------------------------------------
+
+
+def test_log_rotates_at_one_mebibyte_and_keeps_one_prior_file(tmp_path):
+    state = _state(tmp_path)
+    state.mkdir(parents=True)
+    head = '{"old":"'
+    tail = '"}\n'
+    old = head + "a" * (1048576 - len(head) - len(tail)) + tail
+    assert len(old) == 1048576
+    (state / "decisions.jsonl").write_text(old)
+    (state / "decisions.jsonl.1").write_text("stale\n")
+    _run(tmp_path)
+    assert (state / "decisions.jsonl.1").read_text() == old
+    assert len(_rows(tmp_path)) == 1
+
+
+def test_symlinked_log_file_is_not_written(tmp_path):
+    state = _state(tmp_path)
+    state.mkdir(parents=True)
+    victim = tmp_path / "victim.txt"
+    victim.write_text("keep\n")
+    (state / "decisions.jsonl").symlink_to(victim)
+    _run(tmp_path)
+    assert victim.read_text() == "keep\n"
+
+
+def test_symlinked_state_folder_is_not_written(tmp_path):
+    state = _state(tmp_path)
+    state.parent.mkdir(parents=True)
+    victim_dir = tmp_path / "victim-dir"
+    victim_dir.mkdir()
+    state.symlink_to(victim_dir)
+    _run(tmp_path)
+    assert list(victim_dir.iterdir()) == []
+
+
+def test_hook_never_writes_the_mode_file(tmp_path):
+    _run(tmp_path, mode_file="bogus")
+    mode = _state(tmp_path) / "mode"
+    before = (mode.read_bytes(), mode.stat().st_mtime_ns)
+    _run(tmp_path)
+    assert (mode.read_bytes(), mode.stat().st_mtime_ns) == before
+    assert mode.read_text() == "bogus\n"
+
+
+def test_hook_never_touches_launch_level_state(tmp_path):
+    sentinel = tmp_path / "home" / ".claude" / "state" / "launch-level" / "sentinel"
+    sentinel.parent.mkdir(parents=True)
+    sentinel.write_text("keep\n")
+    before = sentinel.stat().st_mtime_ns
+    _run(tmp_path)
+    assert sentinel.read_text() == "keep\n"
+    assert sentinel.stat().st_mtime_ns == before
+    assert sorted(p.name for p in sentinel.parent.iterdir()) == ["sentinel"]

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Dependents not in the diff: none (new test file reading src/superclaude/hooks/scripts/worker-stop-guard.sh). The diff below is against the start of Task 5 and covers the whole file as it stood. Run evidence is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t5-run.log (the reviewer may read it).

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
