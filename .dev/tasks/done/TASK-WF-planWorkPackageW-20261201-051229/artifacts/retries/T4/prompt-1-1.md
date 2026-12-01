617e80bde62e5ff3a126b67ae1e11337df92b582
Review one task for spec compliance.

Task brief: 
## Task 4: Test the script text, the filters, the fail-open envelope and the mode rules

Depends on: Task 2

Create `tests/hooks/test_worker_stop_guard.py`. Copy the technique of `tests/hooks/test_launch_level_guard.py` (lines 112 to 145 and 244 to 273): a local helper `_run` that runs the real script with `bash`, one JSON payload on stdin, `HOME` inside `tmp_path`, `CLAUDE_CONFIG_DIR` unset, and a `PATH` that holds only a private folder of symbolic links to the tools the script uses (look them up with `shutil.which`, assert each exists, and link `jq` only when the case wants it). Import nothing from the guard's test module. The case names below are the test names.

Cases: `test_script_is_executable_with_version_line_and_passes_bash_n`; `test_script_text_never_names_launch_level_or_orca_orchestration`; `test_no_handle_writes_nothing` (exit 0, empty stdout, `.claude/state` absent); `test_stop_hook_active_true_writes_nothing`; `test_agent_id_writes_nothing`; `test_file_off_beats_env_enforce_and_writes_nothing` (answer 6); a parametrized `test_mode_resolution` over file value, variable value, resulting `mode`, `mode_source` and `reason_code` read from the one logged row (cases: no file and no variable gives `log` and `default`; variable `enforce` gives `enforce`; file `enforce` gives `enforce`; variable `enforce` with file `log` gives `enforce` from `env`; file `bogus` gives `log` and `mode_invalid`; file `OFF` gives `log`; variable `bogus` gives `log` and `mode_invalid`; variable `off` writes nothing); `test_enforce_mode_never_blocks` (stdout empty, exit 0); `test_internal_failure_exits_zero_with_empty_stdout` (a copy of the script with one known line replaced by `exit 7`, as `_faulty_copy` does at line 248 of the guard's tests, and a run where `.claude/state` is a regular file); `test_malformed_stdin_logs_payload_malformed_and_allows`; `test_missing_stop_hook_active_logs_payload_malformed`; `test_no_jq_with_handle_logs_jq_missing_row`; `test_no_jq_without_handle_writes_nothing`.

Acceptance criteria (ids added by the orchestrator):
T4.AC1: `uv run pytest tests/hooks/test_worker_stop_guard.py -k "no_handle or file_off or mode_resolution or never_blocks or internal_failure or no_jq"` selects at least those tests and all pass.
T4.AC2: Every test that runs the script asserts exit code 0 and empty stdout.
T4.AC3: Removing the handle test from the script (a throwaway copy with that line deleted) makes `test_no_handle_writes_nothing` fail, and a throwaway copy that lets the variable beat a file `off` makes `test_file_off_beats_env_enforce_and_writes_nothing` fail; the reviewer can see both tests assert on the absence of `decisions.jsonl` and, for the no-handle case, of `.claude/state`.
T4.AC4: `uv run ruff check tests/hooks/test_worker_stop_guard.py` reports nothing.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 617e80bde62e5ff3a126b67ae1e11337df92b582
Diff against the start snapshot: 
diff --git a/tests/hooks/test_worker_stop_guard.py b/tests/hooks/test_worker_stop_guard.py
new file mode 100644
index 000000000..6d2cad20b
--- /dev/null
+++ b/tests/hooks/test_worker_stop_guard.py
@@ -0,0 +1,209 @@
+"""Tests for the worker Stop guard (issue 950, work package W1: log-only skeleton).
+
+The script is run for real with ``bash``, one JSON payload on stdin, ``HOME`` in
+``tmp_path`` and a ``PATH`` that holds only links to the tools it uses.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+HOOK = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
+)
+BASH = shutil.which("bash") or "bash"
+PAYLOAD = {
+    "session_id": "sess-1",
+    "stop_hook_active": False,
+    "hook_event_name": "Stop",
+}
+
+
+def _bin(tmp_path: Path, with_jq: bool = True) -> Path:
+    bindir = tmp_path / "bin"
+    bindir.mkdir(exist_ok=True)
+    for tool in ["cat", "stat", "mv", "mkdir"] + (["jq"] if with_jq else []):
+        found = shutil.which(tool)
+        assert found, tool
+        (bindir / tool).symlink_to(found)
+    return bindir
+
+
+def _state(tmp_path: Path) -> Path:
+    return tmp_path / "home" / ".claude" / "state" / "worker-stop"
+
+
+def _run(
+    tmp_path: Path,
+    payload=PAYLOAD,
+    *,
+    handle: str | None = "term_x",
+    var: str | None = None,
+    mode_file: str | None = None,
+    extra_env: dict[str, str] | None = None,
+    with_jq: bool = True,
+    script: Path = HOOK,
+):
+    home = tmp_path / "home"
+    home.mkdir(exist_ok=True)
+    if mode_file is not None:
+        _state(tmp_path).mkdir(parents=True, exist_ok=True)
+        (_state(tmp_path) / "mode").write_text(mode_file + "\n")
+    env = {
+        "HOME": str(home),
+        "PATH": str(
+            _bin(tmp_path, with_jq)
+            if not (tmp_path / "bin").exists()
+            else tmp_path / "bin"
+        ),
+    }
+    if handle is not None:
+        env["ORCA_TERMINAL_HANDLE"] = handle
+    if var is not None:
+        env["SUPERCLAUDE_WORKER_STOP_GUARD"] = var
+    env.update(extra_env or {})
+    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
+    done = subprocess.run(
+        [BASH, str(script)], input=stdin, capture_output=True, env=env, timeout=10
+    )
+    assert done.returncode == 0
+    assert done.stdout == b""
+    return done
+
+
+def _rows(tmp_path: Path) -> list[dict]:
+    log = _state(tmp_path) / "decisions.jsonl"
+    assert log.exists()
+    return [json.loads(line) for line in log.read_text().splitlines()]
+
+
+def _faulty_copy(tmp_path: Path, marker: str) -> Path:
+    """Copy of the script with one known line replaced by ``exit 7``."""
+    text = HOOK.read_text()
+    assert text.count(marker) == 1
+    copy = tmp_path / "guard-fault.sh"
+    copy.write_text(text.replace(marker, "exit 7"))
+    return copy
+
+
+# --- script text -----------------------------------------------------------
+
+
+def test_script_is_executable_with_version_line_and_passes_bash_n():
+    assert os.access(HOOK, os.X_OK)
+    lines = HOOK.read_text().splitlines()
+    assert lines[0] == "#!/bin/bash"
+    assert "# worker-stop-guard-version: 1" in lines[:10]
+    assert subprocess.run([BASH, "-n", str(HOOK)]).returncode == 0
+
+
+def test_script_text_never_names_launch_level_or_orca_orchestration():
+    text = HOOK.read_text()
+    assert "launch-level" not in text
+    assert "orca orchestration" not in text
+
+
+# --- filters: nothing is written ---------------------------------------------
+
+
+def test_no_handle_writes_nothing(tmp_path):
+    _run(tmp_path, handle=None)
+    assert not (tmp_path / "home" / ".claude" / "state").exists()
+
+
+def test_stop_hook_active_true_writes_nothing(tmp_path):
+    _run(tmp_path, {**PAYLOAD, "stop_hook_active": True})
+    assert not (_state(tmp_path) / "decisions.jsonl").exists()
+
+
+def test_agent_id_writes_nothing(tmp_path):
+    _run(tmp_path, {**PAYLOAD, "agent_id": "sub-1"})
+    assert not (_state(tmp_path) / "decisions.jsonl").exists()
+
+
+def test_file_off_beats_env_enforce_and_writes_nothing(tmp_path):
+    _run(tmp_path, var="enforce", mode_file="off")
+    assert not (_state(tmp_path) / "decisions.jsonl").exists()
+
+
+# --- mode resolution ---------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    ("file_value", "var", "mode", "source", "reason"),
+    [
+        (None, None, "log", "default", "ok"),
+        (None, "enforce", "enforce", "env", "ok"),
+        ("enforce", None, "enforce", "file", "ok"),
+        ("log", "enforce", "enforce", "env", "ok"),
+        ("bogus", None, "log", "file", "mode_invalid"),
+        ("OFF", None, "log", "file", "mode_invalid"),
+        (None, "bogus", "log", "env", "mode_invalid"),
+    ],
+)
+def test_mode_resolution(tmp_path, file_value, var, mode, source, reason):
+    _run(tmp_path, var=var, mode_file=file_value)
+    (row,) = _rows(tmp_path)
+    assert (row["mode"], row["mode_source"], row["reason_code"]) == (
+        mode,
+        source,
+        reason,
+    )
+    assert row["decision"] == "allow"
+
+
+def test_mode_resolution_variable_off_writes_nothing(tmp_path):
+    _run(tmp_path, var="off")
+    assert not (_state(tmp_path) / "decisions.jsonl").exists()
+
+
+def test_enforce_mode_never_blocks(tmp_path):
+    done = _run(tmp_path, var="enforce")
+    assert done.stdout == b""
+    assert _rows(tmp_path)[0]["decision"] == "allow"
+
+
+# --- fail-open envelope ------------------------------------------------------
+
+
+def test_internal_failure_exits_zero_with_empty_stdout(tmp_path):
+    copy = _faulty_copy(tmp_path, "WSG_INPUT=$(cat)")
+    _run(tmp_path, script=copy)
+    # a state folder that cannot be made: .claude/state is a regular file
+    other = tmp_path / "other"
+    other.mkdir()
+    (other / "home" / ".claude").mkdir(parents=True)
+    (other / "home" / ".claude" / "state").write_text("x")
+    _run(other)
+
+
+def test_malformed_stdin_logs_payload_malformed_and_allows(tmp_path):
+    _run(tmp_path, b"not json")
+    (row,) = _rows(tmp_path)
+    assert row["reason_code"] == "payload_malformed"
+    assert row["decision"] == "allow"
+
+
+def test_missing_stop_hook_active_logs_payload_malformed(tmp_path):
+    _run(tmp_path, {"session_id": "sess-1"})
+    (row,) = _rows(tmp_path)
+    assert row["reason_code"] == "payload_malformed"
+
+
+def test_no_jq_with_handle_logs_jq_missing_row(tmp_path):
+    _run(tmp_path, with_jq=False)
+    (row,) = _rows(tmp_path)
+    assert row["reason_code"] == "jq_missing"
+    assert row["decision"] == "allow"
+
+
+def test_no_jq_without_handle_writes_nothing(tmp_path):
+    _run(tmp_path, handle=None, with_jq=False)
+    assert not (tmp_path / "home" / ".claude" / "state").exists()

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Dependents not in the diff: none (a new test file; it reads src/superclaude/hooks/scripts/worker-stop-guard.sh). Run evidence, including the two throwaway-copy mutation runs (section 6), is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t4-run.log (the reviewer may read it). Every run of the script goes through the helper _run, which asserts exit 0 and empty stdout.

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
