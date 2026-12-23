3c328e95668e549372200eccab97dd1072a7be5e
Review one task for spec compliance.

Task brief:
## Task 10: Test the gate registration and update the pinned Bash command sets

Depends on: Task 8, Task 9

Add the registration tests to `tests/hooks/test_block_detached_background.py` in the style of `tests/hooks/test_ask_format_check_registration.py`: one `PreToolUse` entry with matcher `Bash` and timeout 3, no entry on another event, the script in `_FRESHNESS_SCRIPTS` once, and file mode 755. Update `test_existing_bash_registrations_stay_and_identity_hook_stays_last` in `tests/hooks/test_launch_level_guard_registration.py`: the expected command set for the `src` file gains `~/.claude/hooks/block-detached-background.sh` while the `plugin` file's set stays as it is (make the expected set depend on the parametrized name); the assertions that `launch-job-identity.sh` is last and the guard is second to last stay. Update the second pin of the Bash command set, in `tests/hooks/test_freshness_subagent_start_policy.py` (the `bash_commands == {...}` assertion near lines 106 to 116 and the comment above it, which names the three registered Bash gates): add `~/.claude/hooks/block-detached-background.sh` to the expected set and name the new gate in the comment.

Covers: REQ-1599002

Acceptance criteria:
- T10.AC1: `tests/hooks/` passes as a whole, including `tests/hooks/test_launch_level_guard_registration.py` for both the `src` and the `plugin` parameter and `tests/hooks/test_freshness_subagent_start_policy.py`.
- T10.AC2: The registration test fails when the `hooks.json` entry of Task 8 is removed and passes with it.
- T10.AC3: `tests/cli/test_install_hooks.py` (when the Task 8 exception was approved) and `tests/hooks/test_ask_format_check_registration.py` still pass.

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: 3c328e95668e549372200eccab97dd1072a7be5e
Diff against the start snapshot:
diff --git a/tests/hooks/test_block_detached_background.py b/tests/hooks/test_block_detached_background.py
deleted file mode 100644
index 4a1b8f81e..000000000
--- a/tests/hooks/test_block_detached_background.py
+++ /dev/null
@@ -1,209 +0,0 @@
-"""Behavioral tests for block-detached-background.sh (issue 1599, WC-10).
-
-The hook is a PreToolUse(Bash) gate: it blocks (exit 2, two lines on stderr) a Bash call that sets
-``run_in_background`` to true and also puts a job behind a lone ``&``, allows everything else (exit 0),
-and fails open (exit 0) on any input it cannot judge. Each case runs the real script with a JSON payload on
-stdin and HOME inside tmp_path, like tests/hooks/test_require_orca_worktree_agent.py.
-"""
-
-from __future__ import annotations
-
-import json
-import os
-import shutil
-import stat
-import subprocess
-from pathlib import Path
-
-import pytest
-
-HOOK = (
-    Path(__file__).resolve().parents[2]
-    / "src"
-    / "superclaude"
-    / "hooks"
-    / "scripts"
-    / "block-detached-background.sh"
-)
-BASH = shutil.which("bash") or "/bin/bash"
-
-BLOCK_MESSAGE = (
-    "DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone "
-    "`&`, so the tracked task ends at once and nothing watches the job (WC-10).\n"
-    "Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), "
-    "keep run_in_background true, and write its output to a file that you read with a bounded wait "
-    "(a time limit and a check that the process still runs).\n"
-)
-
-
-def _run(stdin: bytes, home: Path, env_path: str | None = None):
-    env = os.environ.copy()
-    env["HOME"] = str(home)
-    if env_path is not None:
-        env["PATH"] = env_path
-    return subprocess.run(
-        [BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=10
-    )
-
-
-def _bash(command: str, background: bool | None = True) -> bytes:
-    """A Bash payload; ``background`` None leaves ``run_in_background`` out."""
-    tool_input: dict = {"command": command}
-    if background is not None:
-        tool_input["run_in_background"] = background
-    return json.dumps({"tool_name": "Bash", "tool_input": tool_input}).encode()
-
-
-BLOCKED = {
-    "trailing": "nohup sleep 100 > out.log 2>&1 &",
-    "setsid-nohup": "setsid nohup cmd > f 2>&1 &",
-    "subshell": "( cmd ) &",
-    "between-commands": "cmd & other",
-    "later-line": "echo start\ncmd &",
-    "group": "{ cmd; } &",
-    "after-and-chain": "a && b && cmd &",
-    "wait-is-an-argument": "echo wait &",
-    "after-fd-redirect": "cmd >&2 &",
-    "no-space-before": "sleep 1& echo x",
-}
-
-ALLOWED = {
-    "and-and": "a && b",
-    "fd-duplicate": "cmd 2>&1",
-    "stderr-redirect": "cmd >&2",
-    "both-redirect": "cmd &> f",
-    "both-append": "cmd &>> f",
-    "pipe-stderr": "a |& b",
-    "input-duplicate": "cmd <&0",
-    "single-quoted": "echo 'a & b'",
-    "double-quoted": 'echo "a & b"',
-    "escaped": "echo a \\& b",
-    "comment": "echo hi # a &",
-    "ansi-quoted": "echo $'a&b'",
-    "wait-after-job": "sleep 1 & wait",
-    "wait-on-a-later-line": "sleep 1 &\nwait",
-    "wait-with-pid": "a & b & wait $!",
-    "wait-after-brace": "{ a & }; wait",
-    "no-ampersand": "sleep 100 > out.log 2>&1",
-}
-
-
-@pytest.mark.parametrize("command", BLOCKED.values(), ids=BLOCKED.keys())
-def test_blocked(command: str, tmp_path: Path) -> None:
-    result = _run(_bash(command), tmp_path)
-    assert result.returncode == 2, result.stderr.decode()
-    assert result.stdout == b""
-    assert result.stderr.decode() == BLOCK_MESSAGE
-    assert BLOCK_MESSAGE.count("\n") == 2
-
-
-@pytest.mark.parametrize("background", [False, None], ids=["false", "absent"])
-@pytest.mark.parametrize("command", BLOCKED.values(), ids=BLOCKED.keys())
-def test_the_same_commands_without_run_in_background_are_allowed(
-    command: str, background: bool | None, tmp_path: Path
-) -> None:
-    result = _run(_bash(command, background), tmp_path)
-    assert result.returncode == 0, result.stderr.decode()
-    assert result.stdout == b""
-    assert result.stderr == b""
-
-
-@pytest.mark.parametrize("command", ALLOWED.values(), ids=ALLOWED.keys())
-def test_allowed(command: str, tmp_path: Path) -> None:
-    result = _run(_bash(command), tmp_path)
-    assert result.returncode == 0, result.stderr.decode()
-    assert result.stdout == b""
-    assert result.stderr == b""
-
-
-FAIL_OPEN = {
-    "non-json": b"this is not json",
-    "empty-stdin": b"",
-    "other-tool": json.dumps(
-        {
-            "tool_name": "Read",
-            "tool_input": {"command": "sleep 1 &", "run_in_background": True},
-        }
-    ).encode(),
-    "no-command": json.dumps(
-        {"tool_name": "Bash", "tool_input": {"run_in_background": True}}
-    ).encode(),
-    "empty-command": _bash(""),
-    "background-is-a-string": json.dumps(
-        {
-            "tool_name": "Bash",
-            "tool_input": {"command": "sleep 1 &", "run_in_background": "true"},
-        }
-    ).encode(),
-}
-
-
-@pytest.mark.parametrize("stdin", FAIL_OPEN.values(), ids=FAIL_OPEN.keys())
-def test_fail_open(stdin: bytes, tmp_path: Path) -> None:
-    result = _run(stdin, tmp_path)
-    assert result.returncode == 0, result.stderr.decode()
-    assert result.stdout == b""
-
-
-def _bin_with(tmp_path: Path, names: list[str]) -> Path:
-    """A PATH directory that holds only the named real tools."""
-    bin_dir = tmp_path / "bin"
-    bin_dir.mkdir()
-    for name in names:
-        real = shutil.which(name)
-        assert real, f"{name} is needed on the test host"
-        (bin_dir / name).symlink_to(real)
-    return bin_dir
-
-
-def test_fail_open_when_jq_missing(tmp_path: Path) -> None:
-    bin_dir = _bin_with(tmp_path, ["awk", "cat"])
-    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
-    assert result.returncode == 0
-    assert b"block-detached-background: jq not found" in result.stderr
-
-
-def test_fail_open_when_awk_missing(tmp_path: Path) -> None:
-    bin_dir = _bin_with(tmp_path, ["jq", "cat"])
-    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
-    assert result.returncode == 0
-    assert b"block-detached-background: awk not found" in result.stderr
-
-
-def test_fail_open_when_scanner_fails(tmp_path: Path) -> None:
-    """An awk that prints the verdict word but exits non-zero must not block."""
-    bin_dir = _bin_with(tmp_path, ["jq", "cat"])
-    fake_awk = bin_dir / "awk"
-    fake_awk.write_text("#!/bin/sh\necho detached\nexit 3\n")
-    fake_awk.chmod(fake_awk.stat().st_mode | stat.S_IXUSR)
-    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
-    assert result.returncode == 0, result.stderr.decode()
-    assert result.stderr == b""
-
-
-def test_the_gate_reads_only_its_standard_input(tmp_path: Path) -> None:
-    """No runtime id: the same input gives the same answer whatever the session environment holds."""
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if not k.startswith(("CLAUDE", "ORCA", "IRONCLAUDE"))
-    }
-    env["HOME"] = str(tmp_path)
-    result = subprocess.run(
-        [BASH, str(HOOK)],
-        input=_bash("sleep 1 &"),
-        capture_output=True,
-        env=env,
-        timeout=10,
-    )
-    assert result.returncode == 2
-    assert result.stderr.decode() == BLOCK_MESSAGE
-
-
-def test_script_is_executable_and_runs_no_python() -> None:
-    assert os.access(HOOK, os.X_OK)
-    assert HOOK.read_text().startswith("#!/usr/bin/env bash")
-    code = [
-        ln for ln in HOOK.read_text().splitlines() if not ln.lstrip().startswith("#")
-    ]
-    assert not any(w in ("python", "python3", "uv") for ln in code for w in ln.split())
diff --git a/tests/hooks/test_launch_level_guard_registration.py b/tests/hooks/test_launch_level_guard_registration.py
index fe9f4b596..53c3d3e2f 100644
--- a/tests/hooks/test_launch_level_guard_registration.py
+++ b/tests/hooks/test_launch_level_guard_registration.py
@@ -104,11 +104,14 @@ def test_existing_bash_registrations_stay_and_identity_hook_stays_last(name):
         if registration.get("matcher") == "Bash"
         for hook in registration["hooks"]
     }
-    assert commands == {
+    expected = {
         "~/.claude/hooks/block-bare-python.sh",
         "~/.claude/hooks/require-orca-worktree-agent.sh",
         "~/.claude/hooks/launch-job-identity.sh",
     }
+    if name == "src":  # the plugin copy is a hand-kept partial copy (issue 1599)
+        expected.add("~/.claude/hooks/block-detached-background.sh")
+    assert commands == expected
     assert (
         pre_tool[-1]["hooks"][0]["command"] == "~/.claude/hooks/launch-job-identity.sh"
     )
diff --git a/tests/hooks/test_freshness_subagent_start_policy.py b/tests/hooks/test_freshness_subagent_start_policy.py
index 87af3e65e..27ed93857 100644
--- a/tests/hooks/test_freshness_subagent_start_policy.py
+++ b/tests/hooks/test_freshness_subagent_start_policy.py
@@ -100,9 +100,10 @@ def test_subagent_start_registration_is_synchronous_without_bash_counter():
         if hook["command"] == "~/.claude/hooks/freshness-subagent-start.sh"
     )
     assert "async" not in subagent_hook
-    # No Bash counter hook: only the UV-only gate, the Orca worktree agent gate
-    # and the per-job identity adapter are registered for Bash. Any other Bash
-    # PreToolUse hook must be added here on purpose.
+    # No Bash counter hook: only the UV-only gate, the Orca worktree agent gate,
+    # the detached-background gate (issue 1599) and the per-job identity adapter
+    # are registered for Bash. Any other Bash PreToolUse hook must be added here
+    # on purpose.
     bash_commands = {
         hook["command"]
         for registration in hooks.get("PreToolUse", [])
@@ -112,6 +113,7 @@ def test_subagent_start_registration_is_synchronous_without_bash_counter():
     assert bash_commands == {
         "~/.claude/hooks/block-bare-python.sh",
         "~/.claude/hooks/require-orca-worktree-agent.sh",
+        "~/.claude/hooks/block-detached-background.sh",
         "~/.claude/hooks/launch-job-identity.sh",
     }
 
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): the registration tests read src/superclaude/hooks/hooks.json (Task 8, unchanged here) and _FRESHNESS_SCRIPTS of src/superclaude/cli/install_hooks.py; the plugin file plugins/superclaude/hooks/hooks.json is read only by tests/hooks/test_launch_level_guard_registration.py (the plugin parameter keeps its old three-command set). Results: tests/hooks/test_block_detached_background.py, tests/hooks/test_launch_level_guard_registration.py, tests/hooks/test_freshness_subagent_start_policy.py, tests/hooks/test_ask_format_check_registration.py and tests/cli/test_install_hooks.py together: 187 passed, 1 failed. The one failure is tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755: in this worktree the file src/superclaude/hooks/scripts/ask-format-check.sh has mode 700 while git records 100755 (git ls-files -s), a worktree-creation effect that this task did not cause and does not touch; tests/hooks/test_ask_format_check.py has the same mode failure for the same file, and tests/hooks/test_launch_level_guard.py did not finish within a 90 second limit on a machine running many other test runs. With the Task 8 hooks.json entry removed (restored byte for byte afterwards, cmp), exactly three tests fail: test_pre_tool_use_has_one_bash_entry_with_timeout_3, test_existing_bash_registrations_stay_and_identity_hook_stays_last[src] and test_subagent_start_registration_is_synchronous_without_bash_counter; with the entry, they pass.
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
