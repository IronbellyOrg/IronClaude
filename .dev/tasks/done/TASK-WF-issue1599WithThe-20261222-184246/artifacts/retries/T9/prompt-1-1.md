fa6fda3c942c21b874b508fd115b2d9d30133355
Review one task for spec compliance.

Task brief:
## Task 9: Test the gate script

Depends on: Task 7

Create `tests/hooks/test_block_detached_background.py` in the style of `tests/hooks/test_require_orca_worktree_agent.py` (the real script run with a JSON payload on standard input and `HOME` inside `tmp_path`; a `BLOCKED` and an `ALLOWED` table of commands; the exact message pinned).

Covers: REQ-1599002

Acceptance criteria:
- T9.AC1: Blocked cases (all with `run_in_background` true): a trailing `&`, `setsid nohup cmd > f 2>&1 &`, `( cmd ) &`, `cmd & other`, newline-separated `cmd &` on a later line, `{ cmd; } &`, a lone `&` after a `&&` chain, and `echo wait &`; each exits 2 with the exact two-line message.
- T9.AC2: Allowed cases: the same commands with `run_in_background` false or absent; `a && b`, `cmd 2>&1`, `cmd >&2`, `cmd &> f`, `a |& b`, quoted and escaped ampersands, a comment, `$'a&b'`, and `sleep 1 & wait`; each exits 0 with empty stderr.
- T9.AC3: Fail-open cases exit 0: input that is not JSON, empty input, a tool name other than Bash, no `command`, and a `PATH` with no `jq`.
- T9.AC4: The gate test fails when the script's lone-ampersand detection is disabled (recorded once in `./artifacts/t9-fails-without.md`) and passes with the script as written.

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

Start sha: fa6fda3c942c21b874b508fd115b2d9d30133355
Diff against the start snapshot:
diff --git a/tests/hooks/test_block_detached_background.py b/tests/hooks/test_block_detached_background.py
new file mode 100644
index 000000000..4a1b8f81e
--- /dev/null
+++ b/tests/hooks/test_block_detached_background.py
@@ -0,0 +1,209 @@
+"""Behavioral tests for block-detached-background.sh (issue 1599, WC-10).
+
+The hook is a PreToolUse(Bash) gate: it blocks (exit 2, two lines on stderr) a Bash call that sets
+``run_in_background`` to true and also puts a job behind a lone ``&``, allows everything else (exit 0),
+and fails open (exit 0) on any input it cannot judge. Each case runs the real script with a JSON payload on
+stdin and HOME inside tmp_path, like tests/hooks/test_require_orca_worktree_agent.py.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import shutil
+import stat
+import subprocess
+from pathlib import Path
+
+import pytest
+
+HOOK = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "hooks"
+    / "scripts"
+    / "block-detached-background.sh"
+)
+BASH = shutil.which("bash") or "/bin/bash"
+
+BLOCK_MESSAGE = (
+    "DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone "
+    "`&`, so the tracked task ends at once and nothing watches the job (WC-10).\n"
+    "Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), "
+    "keep run_in_background true, and write its output to a file that you read with a bounded wait "
+    "(a time limit and a check that the process still runs).\n"
+)
+
+
+def _run(stdin: bytes, home: Path, env_path: str | None = None):
+    env = os.environ.copy()
+    env["HOME"] = str(home)
+    if env_path is not None:
+        env["PATH"] = env_path
+    return subprocess.run(
+        [BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=10
+    )
+
+
+def _bash(command: str, background: bool | None = True) -> bytes:
+    """A Bash payload; ``background`` None leaves ``run_in_background`` out."""
+    tool_input: dict = {"command": command}
+    if background is not None:
+        tool_input["run_in_background"] = background
+    return json.dumps({"tool_name": "Bash", "tool_input": tool_input}).encode()
+
+
+BLOCKED = {
+    "trailing": "nohup sleep 100 > out.log 2>&1 &",
+    "setsid-nohup": "setsid nohup cmd > f 2>&1 &",
+    "subshell": "( cmd ) &",
+    "between-commands": "cmd & other",
+    "later-line": "echo start\ncmd &",
+    "group": "{ cmd; } &",
+    "after-and-chain": "a && b && cmd &",
+    "wait-is-an-argument": "echo wait &",
+    "after-fd-redirect": "cmd >&2 &",
+    "no-space-before": "sleep 1& echo x",
+}
+
+ALLOWED = {
+    "and-and": "a && b",
+    "fd-duplicate": "cmd 2>&1",
+    "stderr-redirect": "cmd >&2",
+    "both-redirect": "cmd &> f",
+    "both-append": "cmd &>> f",
+    "pipe-stderr": "a |& b",
+    "input-duplicate": "cmd <&0",
+    "single-quoted": "echo 'a & b'",
+    "double-quoted": 'echo "a & b"',
+    "escaped": "echo a \\& b",
+    "comment": "echo hi # a &",
+    "ansi-quoted": "echo $'a&b'",
+    "wait-after-job": "sleep 1 & wait",
+    "wait-on-a-later-line": "sleep 1 &\nwait",
+    "wait-with-pid": "a & b & wait $!",
+    "wait-after-brace": "{ a & }; wait",
+    "no-ampersand": "sleep 100 > out.log 2>&1",
+}
+
+
+@pytest.mark.parametrize("command", BLOCKED.values(), ids=BLOCKED.keys())
+def test_blocked(command: str, tmp_path: Path) -> None:
+    result = _run(_bash(command), tmp_path)
+    assert result.returncode == 2, result.stderr.decode()
+    assert result.stdout == b""
+    assert result.stderr.decode() == BLOCK_MESSAGE
+    assert BLOCK_MESSAGE.count("\n") == 2
+
+
+@pytest.mark.parametrize("background", [False, None], ids=["false", "absent"])
+@pytest.mark.parametrize("command", BLOCKED.values(), ids=BLOCKED.keys())
+def test_the_same_commands_without_run_in_background_are_allowed(
+    command: str, background: bool | None, tmp_path: Path
+) -> None:
+    result = _run(_bash(command, background), tmp_path)
+    assert result.returncode == 0, result.stderr.decode()
+    assert result.stdout == b""
+    assert result.stderr == b""
+
+
+@pytest.mark.parametrize("command", ALLOWED.values(), ids=ALLOWED.keys())
+def test_allowed(command: str, tmp_path: Path) -> None:
+    result = _run(_bash(command), tmp_path)
+    assert result.returncode == 0, result.stderr.decode()
+    assert result.stdout == b""
+    assert result.stderr == b""
+
+
+FAIL_OPEN = {
+    "non-json": b"this is not json",
+    "empty-stdin": b"",
+    "other-tool": json.dumps(
+        {
+            "tool_name": "Read",
+            "tool_input": {"command": "sleep 1 &", "run_in_background": True},
+        }
+    ).encode(),
+    "no-command": json.dumps(
+        {"tool_name": "Bash", "tool_input": {"run_in_background": True}}
+    ).encode(),
+    "empty-command": _bash(""),
+    "background-is-a-string": json.dumps(
+        {
+            "tool_name": "Bash",
+            "tool_input": {"command": "sleep 1 &", "run_in_background": "true"},
+        }
+    ).encode(),
+}
+
+
+@pytest.mark.parametrize("stdin", FAIL_OPEN.values(), ids=FAIL_OPEN.keys())
+def test_fail_open(stdin: bytes, tmp_path: Path) -> None:
+    result = _run(stdin, tmp_path)
+    assert result.returncode == 0, result.stderr.decode()
+    assert result.stdout == b""
+
+
+def _bin_with(tmp_path: Path, names: list[str]) -> Path:
+    """A PATH directory that holds only the named real tools."""
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    for name in names:
+        real = shutil.which(name)
+        assert real, f"{name} is needed on the test host"
+        (bin_dir / name).symlink_to(real)
+    return bin_dir
+
+
+def test_fail_open_when_jq_missing(tmp_path: Path) -> None:
+    bin_dir = _bin_with(tmp_path, ["awk", "cat"])
+    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
+    assert result.returncode == 0
+    assert b"block-detached-background: jq not found" in result.stderr
+
+
+def test_fail_open_when_awk_missing(tmp_path: Path) -> None:
+    bin_dir = _bin_with(tmp_path, ["jq", "cat"])
+    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
+    assert result.returncode == 0
+    assert b"block-detached-background: awk not found" in result.stderr
+
+
+def test_fail_open_when_scanner_fails(tmp_path: Path) -> None:
+    """An awk that prints the verdict word but exits non-zero must not block."""
+    bin_dir = _bin_with(tmp_path, ["jq", "cat"])
+    fake_awk = bin_dir / "awk"
+    fake_awk.write_text("#!/bin/sh\necho detached\nexit 3\n")
+    fake_awk.chmod(fake_awk.stat().st_mode | stat.S_IXUSR)
+    result = _run(_bash("sleep 1 &"), tmp_path, str(bin_dir))
+    assert result.returncode == 0, result.stderr.decode()
+    assert result.stderr == b""
+
+
+def test_the_gate_reads_only_its_standard_input(tmp_path: Path) -> None:
+    """No runtime id: the same input gives the same answer whatever the session environment holds."""
+    env = {
+        k: v
+        for k, v in os.environ.items()
+        if not k.startswith(("CLAUDE", "ORCA", "IRONCLAUDE"))
+    }
+    env["HOME"] = str(tmp_path)
+    result = subprocess.run(
+        [BASH, str(HOOK)],
+        input=_bash("sleep 1 &"),
+        capture_output=True,
+        env=env,
+        timeout=10,
+    )
+    assert result.returncode == 2
+    assert result.stderr.decode() == BLOCK_MESSAGE
+
+
+def test_script_is_executable_and_runs_no_python() -> None:
+    assert os.access(HOOK, os.X_OK)
+    assert HOOK.read_text().startswith("#!/usr/bin/env bash")
+    code = [
+        ln for ln in HOOK.read_text().splitlines() if not ln.lstrip().startswith("#")
+    ]
+    assert not any(w in ("python", "python3", "uv") for ln in code for w in ln.split())
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): the new test file runs the script src/superclaude/hooks/scripts/block-detached-background.sh (Task 7, unchanged in this task) and is modelled on tests/hooks/test_require_orca_worktree_agent.py; nothing imports it. Task 10 appends the registration tests to the same file. Result: 58 passed with the script as written; with the statement that sets the lone-ampersand flag removed from the scanner, 11 failed and 47 passed (the evidence file is /home/coder/workspaces/worktrees/IronClaude/issue-1599/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t9-fails-without.md); the script was restored byte for byte afterwards (cmp) and keeps mode 755.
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
