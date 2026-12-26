67dde86c983e3deff980b7cb9cdd8135e6e9861d
Review one task for spec compliance.

Task brief: 
## Task 1: Use the exact session name for lookup, attach and kill

In `src/superclaude/cli/swarm/tmux.py`. Source: Section 1, "Job control (C-0470, C-0638)" and the acceptance check "with only `swarm-job10` alive, a lookup for `job1` finds nothing and a kill for `job1` kills nothing. With both alive, killing `job1` leaves only `swarm-job10`"; Section 2, "Job control", first bullet.

The fault: tmux matches a `-t` name by its start when no session has exactly that name, so `-t swarm-job1` reaches `swarm-job10`. A leading `=` asks tmux for the exact name.

- Add a private helper `_exact_target(job_id)` next to `session_name` (lines 108 to 121). It returns `"=" + session_name(job_id)`, so it keeps the character check of `session_name`. It is not added to `__all__`.
- Use it for the three `-t` arguments: `has_session` (line 128 sets `target`, used on line 130), `attach` (line 195) and `kill` (line 213).
- `session_name` is unchanged. `launch_detached` still names the new session with `-s` and the plain name (line 169). The messages that show a session name (`attach` line 192, `launch_detached` line 167, and `kill_cmd` in `commands.py`) keep the plain name.

Write the tests first.

- `tests/swarm/test_kill_cmd.py`, recorded calls: with `shutil.which` patched to return a path and `swarm_tmux.subprocess.run` replaced by a recorder that returns exit 0, `swarm_tmux.kill("job1")` returns True and every recorded call that holds `-t` (the lookup and the kill) has the value `=swarm-job1`; `swarm_tmux.has_session("job1")` alone records `=swarm-job1` too. Fails today (the value is `swarm-job1`).
- `tests/swarm/test_kill_cmd.py`, real tmux (marked with the file's `requires_tmux`, lines 57 to 60, so it is skipped when tmux is missing): the test removes `TMUX` from the environment and points `TMUX_TMPDIR` at a new short folder made with `tempfile.mkdtemp` under the system temporary folder (a socket path has a length limit, so not `tmp_path`), and in its cleanup ends that private server and removes the folder. It starts `job10` with `swarm_tmux.launch_detached("job10", ["sleep", "60"])`. Then: `has_session("job1")` is False, `kill("job1")` returns False, and `list_swarm_sessions()` is still `["swarm-job10"]`. Then it starts `job1` the same way, calls `kill("job1")`, which returns True, and `list_swarm_sessions()` is `["swarm-job10"]`. Fails today at the first step (the lookup for `job1` finds `swarm-job10`).
- `tests/swarm/test_attach_cmd.py`, recorded calls: with the same two patches, `swarm_tmux.attach("job1")` records an `attach-session` call whose `-t` value is `=swarm-job1`. Fails today.
- `tests/swarm/test_attach_cmd.py`, attach inside tmux: with `TMUX` set in the environment and `shutil.which` patched to return a path (the real `is_tmux_available` runs), `swarm attach job-x` exits 2 and the error output holds "tmux is not available". Passes today and is its own case.

Acceptance criteria:
- [T1.AC1] The new tests fail before the change (`./artifacts/t1-fail.md`, which names the attach-inside-tmux case as passing and says whether the real-tmux case ran or was skipped) and pass after it (`./artifacts/t1-pass.md`, which says the same about the real-tmux case).
- [T1.AC2] After the change these files pass: `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_attach_cmd.py`, `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_non_claude_caller.py`, `tests/swarm/test_contract_surface.py`, `tests/swarm/test_tmux_fallback.py` (the callers of `has_session` and the other users of the tmux module).
- [T1.AC3] In `src/superclaude/cli/swarm/tmux.py` every `-t` argument comes from `_exact_target`, and the `-s` argument of `launch_detached` is still the plain name.
- [T1.AC4] A job id with a forbidden character is still refused with the same `ValueError` text by lookup, attach and kill (`test_kill_rejects_tmux_illegal_job_id` and `test_attach_rejects_tmux_illegal_job_id` pass unchanged).
- [T1.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/tmux.py:124

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: 67dde86c983e3deff980b7cb9cdd8135e6e9861d
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/tmux.py b/src/superclaude/cli/swarm/tmux.py
index c4fba7f85..de1bb7383 100644
--- a/src/superclaude/cli/swarm/tmux.py
+++ b/src/superclaude/cli/swarm/tmux.py
@@ -121,11 +121,20 @@ def session_name(job_id: str) -> str:
     return f"{SESSION_PREFIX}{job_id}"
 
 
+def _exact_target(job_id: str) -> str:
+    """Return the ``-t`` value that matches only ``swarm-<job_id>``.
+
+    Without the leading ``=`` tmux falls back to a match by the start of the
+    name, so ``swarm-job1`` would reach a live ``swarm-job10``.
+    """
+    return "=" + session_name(job_id)
+
+
 def has_session(job_id: str) -> bool:
     """Return True if a live tmux session named ``swarm-<job_id>`` exists."""
     if shutil.which("tmux") is None:
         return False
-    target = session_name(job_id)
+    target = _exact_target(job_id)
     result = subprocess.run(
         ["tmux", "has-session", "-t", target],
         check=False,
@@ -192,7 +201,7 @@ def attach(job_id: str) -> int:
             f"(looked for {session_name(job_id)!r})"
         )
     return subprocess.run(
-        ["tmux", "attach-session", "-t", session_name(job_id)],
+        ["tmux", "attach-session", "-t", _exact_target(job_id)],
         check=False,
     ).returncode
 
@@ -210,7 +219,7 @@ def kill(job_id: str) -> bool:
     if not has_session(job_id):
         return False
     subprocess.run(
-        ["tmux", "kill-session", "-t", session_name(job_id)],
+        ["tmux", "kill-session", "-t", _exact_target(job_id)],
         check=False,
     )
     return True
diff --git a/tests/swarm/test_attach_cmd.py b/tests/swarm/test_attach_cmd.py
index 347e8ec70..251d3b957 100644
--- a/tests/swarm/test_attach_cmd.py
+++ b/tests/swarm/test_attach_cmd.py
@@ -24,6 +24,7 @@ of ``cli/swarm/commands.py::attach_cmd``:
 from __future__ import annotations
 
 import shutil
+import subprocess
 
 import pytest
 from click.testing import CliRunner
@@ -210,3 +211,35 @@ def test_attach_live_tmux_missing_session_is_graceful(monkeypatch) -> None:
     result = runner.invoke(swarm_group, ["attach", job_id])
     assert result.exit_code == EXIT_OK, result.output
     assert "no live tmux session" in result.stderr
+
+
+# ---------------------------------------------------------------------------
+# Exact session name, and attach inside tmux (issue 1765).
+# ---------------------------------------------------------------------------
+
+
+def test_attach_passes_exact_session_name(monkeypatch) -> None:
+    """``attach`` gives tmux ``-t =swarm-<id>`` so only that session matches."""
+    calls: list[list[str]] = []
+
+    def _record(argv, **_kwargs):
+        calls.append(list(argv))
+        return subprocess.CompletedProcess(argv, 0, stdout="", stderr="")
+
+    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")
+    monkeypatch.setattr(swarm_tmux.subprocess, "run", _record)
+
+    assert swarm_tmux.attach("job1") == 0
+    attach_calls = [argv for argv in calls if argv[1] == "attach-session"]
+    assert len(attach_calls) == 1
+    assert attach_calls[0][attach_calls[0].index("-t") + 1] == "=swarm-job1"
+
+
+def test_attach_inside_tmux_exits_usage(monkeypatch) -> None:
+    """Typed inside tmux, attach still refuses (the real availability check runs)."""
+    monkeypatch.setenv("TMUX", "/tmp/tmux-0/default,1,0")
+    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")
+    runner = CliRunner()
+    result = runner.invoke(swarm_group, ["attach", "job-x"])
+    assert result.exit_code == EXIT_USAGE, result.output
+    assert "tmux is not available" in result.stderr
diff --git a/tests/swarm/test_kill_cmd.py b/tests/swarm/test_kill_cmd.py
index 6aeef729f..046e534d9 100644
--- a/tests/swarm/test_kill_cmd.py
+++ b/tests/swarm/test_kill_cmd.py
@@ -35,6 +35,8 @@ from __future__ import annotations
 
 import json
 import shutil
+import subprocess
+import tempfile
 from pathlib import Path
 
 import pytest
@@ -356,3 +358,63 @@ def test_kill_live_tmux_missing_session_is_graceful() -> None:
     result = runner.invoke(swarm_group, ["kill", job_id])
     assert result.exit_code == EXIT_OK, result.output
     assert "no live tmux session" in result.stderr
+
+
+# ---------------------------------------------------------------------------
+# Exact session name -- a job id that starts another job's id (issue 1765).
+# ---------------------------------------------------------------------------
+
+
+class _RunRecorder:
+    """Stand-in for ``subprocess.run``: records each argv and returns exit 0."""
+
+    def __init__(self) -> None:
+        self.calls: list[list[str]] = []
+
+    def __call__(self, argv, **_kwargs):
+        self.calls.append(list(argv))
+        return subprocess.CompletedProcess(argv, 0, stdout="", stderr="")
+
+
+def _target_values(calls: list[list[str]]) -> list[str]:
+    return [argv[argv.index("-t") + 1] for argv in calls if "-t" in argv]
+
+
+def test_kill_and_lookup_pass_exact_session_name(monkeypatch) -> None:
+    """Every ``-t`` value of lookup and kill is ``=swarm-<id>`` (exact match)."""
+    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")
+    recorder = _RunRecorder()
+    monkeypatch.setattr(swarm_tmux.subprocess, "run", recorder)
+
+    assert swarm_tmux.kill("job1") is True
+    assert [argv[1] for argv in recorder.calls] == ["has-session", "kill-session"]
+    assert _target_values(recorder.calls) == ["=swarm-job1", "=swarm-job1"]
+
+    recorder.calls.clear()
+    assert swarm_tmux.has_session("job1") is True
+    assert _target_values(recorder.calls) == ["=swarm-job1"]
+
+
+@requires_tmux
+def test_kill_real_tmux_leaves_job_with_longer_id_alone(monkeypatch) -> None:
+    """With only ``swarm-job10`` alive, ``job1`` finds and kills nothing.
+
+    Runs against a private tmux server: ``TMUX`` removed, ``TMUX_TMPDIR``
+    pointed at a short new folder (a socket path has a length limit, so not
+    ``tmp_path``). The server and the folder are removed at the end.
+    """
+    socket_dir = tempfile.mkdtemp(prefix="swk-")
+    monkeypatch.delenv("TMUX", raising=False)
+    monkeypatch.setenv("TMUX_TMPDIR", socket_dir)
+    try:
+        swarm_tmux.launch_detached("job10", ["sleep", "60"])
+        assert swarm_tmux.has_session("job1") is False
+        assert swarm_tmux.kill("job1") is False
+        assert swarm_tmux.list_swarm_sessions() == ["swarm-job10"]
+
+        swarm_tmux.launch_detached("job1", ["sleep", "60"])
+        assert swarm_tmux.kill("job1") is True
+        assert swarm_tmux.list_swarm_sessions() == ["swarm-job10"]
+    finally:
+        subprocess.run(["tmux", "kill-server"], check=False, capture_output=True)
+        shutil.rmtree(socket_dir, ignore_errors=True)

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t1-fail.md (36 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t1-fail.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_kill_cmd.py tests/swarm/test_attach_cmd.py -k 'exact_session_name or longer_id or attach_inside'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t1-fail-20261226T094642Z-a84bb4e3.log sha256=a84bb4e35b97b3a4c2230b893383d038e344b621d582d9332e29cde4d4c698bc bytes=2463 lines=36 redactions=0
@@ raw 2-23 sha256=2f1b1f5bac4be553f7be7ce7fb421c75ccfa0e9558ca9722d835f9bfa174b4f4
=================================== FAILURES ===================================
_________________ test_kill_and_lookup_pass_exact_session_name _________________
tests/swarm/test_kill_cmd.py:391: in test_kill_and_lookup_pass_exact_session_name
    assert _target_values(recorder.calls) == ["=swarm-job1", "=swarm-job1"]
E   AssertionError: assert ['swarm-job1', 'swarm-job1'] == ['=swarm-job1', '=swarm-job1']
E     
E     At index 0 diff: 'swarm-job1' != '=swarm-job1'
E     Use -v to get more diff
_____________ test_kill_real_tmux_leaves_job_with_longer_id_alone ______________
tests/swarm/test_kill_cmd.py:411: in test_kill_real_tmux_leaves_job_with_longer_id_alone
    assert swarm_tmux.has_session("job1") is False
E   AssertionError: assert True is False
E    +  where True = <function has_session at 0x7dff71576b60>('job1')
E    +    where <function has_session at 0x7dff71576b60> = swarm_tmux.has_session
____________________ test_attach_passes_exact_session_name _____________________
tests/swarm/test_attach_cmd.py:235: in test_attach_passes_exact_session_name
    assert attach_calls[0][attach_calls[0].index("-t") + 1] == "=swarm-job1"
E   AssertionError: assert 'swarm-job1' == '=swarm-job1'
E     
E     - =swarm-job1
E     ? -
E     + swarm-job1
@@ raw 31-36 sha256=a311ec4f0f1d860f3fdb777abb4757b4a360a7665b655fe85316d52bb3e9ad5b
=========================== short test summary info ============================
PASSED tests/swarm/test_attach_cmd.py::test_attach_inside_tmux_exits_usage
FAILED tests/swarm/test_kill_cmd.py::test_kill_and_lookup_pass_exact_session_name
FAILED tests/swarm/test_kill_cmd.py::test_kill_real_tmux_leaves_job_with_longer_id_alone
FAILED tests/swarm/test_attach_cmd.py::test_attach_passes_exact_session_name
3 failed, 1 passed, 27 deselected, 1 warning in 2.14s

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t1-pass.md (133 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t1-pass.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_kill_cmd.py tests/swarm/test_attach_cmd.py tests/swarm/test_tmux_detached.py tests/swarm/test_non_claude_caller.py tests/swarm/test_contract_surface.py tests/swarm/test_tmux_fallback.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=126 of=141 truncated=no
... (middle left out; read the file for all of it) ...
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[Bash]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[Tool]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[Glob]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[Grep]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[Skill]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[Task]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[WebFetch]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[WebSearch]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[NotebookEdit]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[TodoWrite]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[ExitPlanMode]
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_call_form_mutation[EnterPlanMode]
PASSED tests/swarm/test_contract_surface.py::test_audit_excludes_method_call_form
PASSED tests/swarm/test_contract_surface.py::test_audit_excludes_identifier_suffix_form
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_vendor_mutation_claude_ai
PASSED tests/swarm/test_contract_surface.py::test_audit_detects_vendor_mutation_anthropic
PASSED tests/swarm/test_contract_surface.py::test_audit_vendor_does_not_flag_unrelated_substrings
PASSED tests/swarm/test_contract_surface.py::test_detached_job_survives_caller_sigkill
PASSED tests/swarm/test_tmux_fallback.py::test_is_tmux_available_false_when_path_missing
PASSED tests/swarm/test_tmux_fallback.py::test_run_cmd_detached_exits_usage_when_tmux_missing
PASSED tests/swarm/test_tmux_fallback.py::test_run_cmd_inline_default_succeeds_without_tmux
PASSED tests/swarm/test_tmux_fallback.py::test_runbook_documents_tmux_optional_fallback
SKIPPED [1] tests/swarm/test_tmux_detached.py:117: this branch only fires when tmux is absent
SKIPPED [1] tests/swarm/test_tmux_detached.py:130: patched-tmux path covers monkeypatched absence
122 passed, 2 skipped, 1 warning in 22.12s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
