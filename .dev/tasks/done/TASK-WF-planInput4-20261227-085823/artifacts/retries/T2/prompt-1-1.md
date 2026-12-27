77fd47b7a018ffb6c8b3f011f010ee9ed1fb211e
Review one task for spec compliance.

Task brief: ## Task 2: Observe on the scripted gateway what Escape, the input box and the typed line really do

Covers: REQ-1264002

Depends on: Task 1

Source fact 3: after Escape the old request text was back in the input box and the resume line was appended to it. Nothing else about the keys is observed. Extend `tests/skills/api_retry_hang_harness.py` (the `silent` scenario, around the Escape step at line 645 and `type_line` at line 347) with one option, `--unstick-probe`, that after the busy state has ended sends the clearing key sequence and then the resume line, and that records in the scenario's result file each of these observations:

- O1, unsent text while busy: in a run of its own with no Escape (M-17), text is typed into the busy session without Enter; does a screen read then show it as unsent text (the `draft` value that `idle_prompt` in `src/superclaude/cli/asks/decide_worker.py` lines 222 to 245 reads), and is `draft` empty when nothing was typed. Save one untrimmed read of a box known to be empty and one of a box known to hold text, and write down as one rule what in a read proves the box empty (M-02).
- O2, box after Escape: the unsent text reported after the Escape (the old request text of fact 3), also after a slash command and after a large paste, and whether the comparison of Task 5's check B matches it; a form that does not match is stopped there and Task 9 names it as a limit (M-10).
- O3, clearing: after the clearing sequence, does `idle_prompt` return true (an empty, idle prompt), and with which sequence. The sequence is also sent to a box known to be empty and is allowed only if nothing else happens there (M-11). O2, O3 and O5 use a box shown to be empty before the Escape, once with a request of several lines and once with one large enough to count as a paste, and the sequence must empty the box in both (M-17).
- O4, typed line: the text of the `user` record the resume line produced, for text and Enter sent in one command and for text sent first and Enter after a pause (the harness types that way at lines 347 to 350). For the second way, also save a screen read taken after the text and before Enter, and record what its `draft` value shows for the resume line (F4 of coord-review2).
- O5, Escape form: the Escape is sent with the Orca form of Task 1 to the terminal named below (M-01).
- O6, call times: how long each terminal read and each send of this run took, in seconds, as measured by whoever ran them.
- O7, queued message: in a run of its own, a message is sent to the busy session so that it waits in the queue; record what Escape does with it (M-07).
- O8, Escape after a tool result: the gateway first answers with one tool call and never answers the request that carries its result; record every log record the Escape writes. If this cannot be observed, no record is excepted and Task 9 names that limit for the owner (M-08).
- O9, running program: whether a command of the terminal program names the program running in the terminal. When one does, check A also requires it to be the client, its form joins the list of Task 1 and Task 6 counts it; when none does, Task 9 names as a limit that a terminal record can name a session whose terminal now runs another program (M-16).

The harness's own pseudo-terminal has no handle in the terminal program, and its screen-reader mode never shows the box `idle_prompt` looks for. So with `--unstick-probe` the harness, run by the coordinator, starts the same throwaway client itself in a new terminal of the terminal program, against the same stand-in gateway, with the flags and environment rules of `Session` (line 277) but without `--ax-screen-reader`, records the terminal handle, and does every read, key and send of the probe on that handle (M-01).

Add unit tests for the option to `tests/skills/test_api_retry_hang_harness.py`. The run starts a real Claude Code program against the scripted gateway and calls no model; the launch guard refuses it in a worker session, so ask the coordinator to run the harness with the option into a new folder `tests/skills/fixtures/unstick_probe/`, with a `PROVENANCE.md` in the shape of `tests/skills/fixtures/api_retry_hang/PROVENANCE.md`.

Decide from the run and write it down. The sender is built only if all of these were observed: the screen read reports unsent text while the session is busy (O1), and the untrimmed reads of an empty and a filled box can be told apart (M-02); a clearing sequence that the terminal program can send leaves a prompt that `idle_prompt` accepts (O3), holds at most one Escape (R3-2) and did nothing else on an empty box (M-11); the two-step way of sending the line (text first, Enter after), the only one used because the one-command way took over 4 s (F1), gives a `user` record equal to the fixed resume line and nothing else (O4), and counts only when the read before its Enter showed exactly that line, compared as `typed_record` compares them; when that read could not be observed or does not match, the task ends blocked (F4 of coord-review2); the Orca Escape form ends the busy state (O5); when the Escape puts a request of several lines back into the box, the comparison of Task 5's check B matches it (O2, R3-3); no measured call of the forms the sender uses is over 4 s, `UNSTICK_CALL_TIMEOUT_S`, with the measured times recorded in `./artifacts/t2-observations.md` (O6, F1). The busy check must also have answered busy on a screen read of that terminal (M-01). If any one was not observed, or the coordinator cannot run the harness, the task ends blocked. Typing without a cleared box is never an outcome of this task. When the forms differ from Task 1's, edit `src/superclaude/cli/unstick/policy.py` and its test here.

Acceptance criteria:
- `tests/skills/test_api_retry_hang_harness.py` passes, including a test that the option sends the clearing sequence only after the busy state has ended and never in the `error` or `slow` scenario.
- `./artifacts/t2-observations.md` gives O1 to O9 (M-07) with the capture file and line behind each (for O8, "not observed" with what was tried is a valid entry, R3-1; for O4, also the read taken before Enter and its `draft`, or that it could not be observed, F4 of coord-review2), the client version, who ran the harness, and the fixed sequence in one sentence; or it names the observation that failed and says the task ended blocked.
- No capture file under `tests/skills/fixtures/api_retry_hang/` changes (`git diff --stat` over that folder prints nothing), and no new capture file has more than 1000 lines or holds a credential or a home folder path (the two greps of `.dev/tasks/done/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md`, rerun on the new folder, recorded in the artifact).
- Start state: none, reads no runtime id at start: tests/skills/api_retry_hang_harness.py:697


AC ids, in order of the bullets: T2.AC1, T2.AC2, T2.AC3, T2.AC4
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


Start sha: 77fd47b7a018ffb6c8b3f011f010ee9ed1fb211e
Diff against the start snapshot: diff --git a/src/superclaude/cli/unstick/policy.py b/src/superclaude/cli/unstick/policy.py
deleted file mode 100644
index d1d946446d..0000000000
--- a/src/superclaude/cli/unstick/policy.py
+++ /dev/null
@@ -1,74 +0,0 @@
-"""The argv the sender may run (issue 1264): one screen read, three sends and the report.
-
-The Escape and clearing forms are written from the terminal program's help (a send without
-``--enter`` passes control bytes through). The typed text is one literal line, never a pattern.
-"""
-
-from __future__ import annotations
-
-import functools
-
-from superclaude.cli.asks.policy import TERMINAL_HANDLE_RE, Runner, checked_runner
-from superclaude.cli.engine import orca
-from superclaude.cli.engine.allowlist import Policy
-from superclaude.cli.sweep.ledger import RUN_ID_RE
-
-UNSTICK_CALL_TIMEOUT_S = 4
-UNSTICK_FROM = "unstick"
-ESCAPE = "\x1b"
-CLEAR_LINE = "\x15"  # Ctrl+U
-RESUME_LINE = (
-    "[coordinator automatic recovery] Your model request got no answer and was interrupted by a "
-    "fixed rule, not by a person. Continue the task you were doing from the first unfinished step; "
-    "check any uncertain tool effect before repeating it."
-)
-
-_HANDLE = {"<handle>": TERMINAL_HANDLE_RE}
-_SEND = ("terminal", "send", "--terminal", "<handle>", "--text")
-
-UNSTICK_READ_SCREEN = Policy(
-    (("terminal", "read", "--terminal", "<handle>", "--screen", "--json"),), _HANDLE
-)
-UNSTICK_ESCAPE = Policy(((*_SEND, ESCAPE, "--json"),), _HANDLE)
-UNSTICK_CLEAR = Policy(((*_SEND, CLEAR_LINE, "--json"),), _HANDLE)
-UNSTICK_RESUME = Policy(((*_SEND, RESUME_LINE, "--enter", "--json"),), _HANDLE)
-UNSTICK_REPORT = Policy(
-    (
-        (
-            *("orchestration", "send", "--to", "<to>", "--type", "status"),
-            *("--subject", "<subject>", "--body", "<body>", "--payload", "<payload>"),
-            *("--from", UNSTICK_FROM, "--json"),
-        ),
-    ),
-    {
-        "<to>": f"run:{RUN_ID_RE}",
-        "<subject>": r".*",
-        "<body>": r".*",
-        "<payload>": r".*",
-    },
-)
-
-_PARTS = (
-    UNSTICK_READ_SCREEN,
-    UNSTICK_ESCAPE,
-    UNSTICK_CLEAR,
-    UNSTICK_RESUME,
-    UNSTICK_REPORT,
-)
-# The whole allowlist of the job; each runner below checks against its own, narrower policy.
-UNSTICK_ORCA = Policy(
-    tuple(t for p in _PARTS for t in p.templates),
-    {k: v for p in _PARTS for k, v in p.placeholders.items()},
-)
-
-
-def _runner() -> Runner:
-    # looked up at call time, so a test that patches ``orca.orca_runner`` lands
-    return functools.partial(orca.orca_runner, timeout=UNSTICK_CALL_TIMEOUT_S)
-
-
-read_screen_runner = checked_runner(UNSTICK_READ_SCREEN, _runner)
-escape_runner = checked_runner(UNSTICK_ESCAPE, _runner)
-clear_runner = checked_runner(UNSTICK_CLEAR, _runner)
-resume_runner = checked_runner(UNSTICK_RESUME, _runner)
-report_runner = checked_runner(UNSTICK_REPORT, _runner)
diff --git a/tests/engine/test_allowlist_unstick.py b/tests/engine/test_allowlist_unstick.py
deleted file mode 100644
index fbfaaab399..0000000000
--- a/tests/engine/test_allowlist_unstick.py
+++ /dev/null
@@ -1,124 +0,0 @@
-"""The sender's argv (issue 1264): a screen read, Escape, clearing, the one resume line, the report.
-
-Also the optional ``timeout`` of the shared runner the sender's short calls use.
-"""
-
-from __future__ import annotations
-
-import subprocess
-
-import pytest
-
-from superclaude.cli.engine import orca
-from superclaude.cli.engine.allowlist import ArgvRejected, check
-from superclaude.cli.unstick import policy
-
-HANDLE = "term_01234567-89ab-cdef-0123-456789abcdef"
-RUN = "run_0123456789ab"
-SEND = ["terminal", "send", "--terminal", HANDLE, "--text"]
-READ = ["terminal", "read", "--terminal", HANDLE, "--screen", "--json"]
-ESCAPE = [*SEND, "\x1b", "--json"]
-CLEAR = [*SEND, "\x15", "--json"]
-RESUME = [*SEND, policy.RESUME_LINE, "--enter", "--json"]
-REPORT = [
-    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
-    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", "unstick"),
-    "--json",
-]
-FORMS = [
-    (policy.read_screen_runner, READ),
-    (policy.escape_runner, ESCAPE),
-    (policy.clear_runner, CLEAR),
-    (policy.resume_runner, RESUME),
-    (policy.report_runner, REPORT),
-]
-
-
-@pytest.fixture
-def started(monkeypatch):
-    calls: list[tuple[list[str], float]] = []
-
-    def fake(args, *, timeout=None):
-        calls.append((args, timeout))
-        return 0, "{}"
-
-    monkeypatch.setattr(orca, "orca_runner", fake)
-    return calls
-
-
-@pytest.mark.parametrize(("runner", "argv"), FORMS)
-def test_each_listed_form_runs_with_the_short_limit(started, runner, argv):
-    check(policy.UNSTICK_ORCA, argv)
-    runner(argv)
-    assert started == [(argv, 4)]
-
-
-@pytest.mark.parametrize(
-    "text",
-    [
-        "hello",
-        policy.RESUME_LINE + " and delete it",
-        policy.RESUME_LINE[:-1],
-        "[coordinator automatic recovery] do something else",
-        "\x1b\x1b",
-        "\r",
-    ],
-)
-def test_no_other_text_is_typed(started, text):
-    for runner, argv in (
-        (policy.resume_runner, [*SEND, text, "--enter", "--json"]),
-        (policy.escape_runner, [*SEND, text, "--json"]),
-    ):
-        with pytest.raises(ArgvRejected):
-            check(policy.UNSTICK_ORCA, argv)
-        with pytest.raises(ArgvRejected):
-            runner(argv)
-    assert started == []
-
-
-@pytest.mark.parametrize("handle", ["", "term_1", "all", "--terminal", HANDLE + "x"])
-def test_a_handle_that_is_no_terminal_handle_is_rejected(started, handle):
-    for runner, argv in FORMS[:4]:
-        with pytest.raises(ArgvRejected):
-            runner([handle if a == HANDLE else a for a in argv])
-    assert started == []
-
-
-@pytest.mark.parametrize(
-    "argv",
-    [
-        [*SEND, "\x1b", "--enter", "--json"],
-        [*SEND, policy.RESUME_LINE, "--json"],
-        [*SEND, "\x1b", "--interrupt", "--json"],
-        ["terminal", "close", "--terminal", HANDLE, "--json"],
-        ["terminal", "read", "--terminal", HANDLE, "--json"],
-        ["orchestration", "run-current"],
-        [],
-    ],
-)
-def test_no_other_command_is_accepted(argv):
-    with pytest.raises(ArgvRejected):
-        check(policy.UNSTICK_ORCA, argv)
-
-
-def test_each_runner_takes_only_its_own_form(started):
-    for runner, own in FORMS:
-        for _, other in FORMS:
-            if other != own:
-                with pytest.raises(ArgvRejected):
-                    runner(other)
-    assert started == []
-
-
-@pytest.mark.parametrize(("given", "used"), [({}, 30), ({"timeout": 4}, 4)])
-def test_the_shared_runner_passes_its_time_limit(monkeypatch, given, used):
-    seen = {}
-
-    def fake_run(argv, **kwargs):
-        seen.update(kwargs)
-        return subprocess.CompletedProcess(argv, 0, stdout="")
-
-    monkeypatch.setattr(orca, "orca_binary_path", lambda env=None: "/bin/true")
-    monkeypatch.setattr(orca.subprocess, "run", fake_run)
-    orca.orca_runner(["x"], **given)
-    assert seen["timeout"] == used
diff --git a/tests/skills/api_retry_hang_harness.py b/tests/skills/api_retry_hang_harness.py
index 4c2366b2e5..463c3cc387 100644
--- a/tests/skills/api_retry_hang_harness.py
+++ b/tests/skills/api_retry_hang_harness.py
@@ -16,7 +16,9 @@ import fcntl
 import json
 import os
 import pty
+import re
 import select
+import shlex
 import shutil
 import signal
 import socket
@@ -31,6 +33,16 @@ from datetime import datetime, timezone
 from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
 from pathlib import Path
 
+from superclaude.cli.asks.decide_worker import (
+    _FOOTER,
+    idle_prompt,
+    prompt_text,
+    unwrap_paste,
+)
+from superclaude.cli.asks.policy import TERMINAL_HANDLE_RE
+from superclaude.cli.engine.orca import orca_binary_path
+from superclaude.cli.unstick.policy import RESUME_LINE
+
 BEHAVIOURS = ("error", "silent", "answer", "tool_request", "slow")
 DUMMY_KEY = "sk-ant-harness-dummy-not-a-real-credential"
 STATUS_MARK = b"(shift+tab to cycle)"  # in the client's status line
@@ -43,6 +55,8 @@ TOOL_CALLS = {
         "Bash",
         {"command": "mkdir harness-permission-probe", "description": "Create a folder"},
     ),
+    # runs without a permission prompt, so the client sends its result at once (issue 1264, O8)
+    "list": ("Bash", {"command": "ls", "description": "List files"}),
     "question": (
         "AskUserQuestion",
         {
@@ -117,7 +131,7 @@ class _Handler(BaseHTTPRequestHandler):
         if self.path.split("?")[0] != "/v1/messages":
             self._json(200, {"input_tokens": 1})
             return
-        behaviour, word = gateway.behaviour()
+        behaviour, word = gateway.behaviour(bool(request.get("tools")))
         gateway.requests.append({"at": time.time(), "behaviour": behaviour})
         model = request.get("model") or "harness-model"
         if behaviour == "error":
@@ -252,13 +266,19 @@ class Gateway:
         self.port = self._server.server_address[1]
         self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
 
-    def behaviour(self) -> tuple[str, str | None]:
+    def behaviour(self, has_tools: bool = True) -> tuple[str, str | None]:
         words = self.control.read_text().split()
         if not words or words[0] not in BEHAVIOURS:
             raise ValueError(f"control file holds no known behaviour: {words!r}")
         word = words[1] if len(words) > 1 else None
         if words[0] == "tool_request" and word is not None and word not in TOOL_CALLS:
             raise ValueError(f"unknown tool word: {word!r}")
+        if (
+            word == "list"
+        ):  # one tool call, then never answer the request with its result
+            if not has_tools:  # a side request of the client must not use up that call
+                return "answer", None
+            self.control.write_text("silent")
         return words[0], word
 
     def start(self) -> Gateway:
@@ -271,6 +291,39 @@ class Gateway:
         self._server.server_close()
 
 
+STRIPPED_PREFIXES = ("CCSESSION", "ANTHROPIC", "CLAUDE", "LITELLM")
+
+
+def client_env(port: int, config_dir: Path) -> dict[str, str]:
+    """The variables set for a throwaway client; inherited ones are stripped by the caller."""
+    return {
+        "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{port}",
+        "ANTHROPIC_API_KEY": DUMMY_KEY,
+        "CLAUDE_CONFIG_DIR": str(config_dir),
+        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
+        "DISABLE_AUTOUPDATER": "1",
+        "NO_PROXY": "127.0.0.1,localhost",
+        "TERM": "xterm-256color",
+    }
+
+
+def write_client_config(config_dir: Path, workdir: Path) -> None:
+    """Skip the first-run dialogs of a fresh config folder."""
+    (config_dir / ".claude.json").write_text(
+        json.dumps(
+            {
+                "hasCompletedOnboarding": True,
+                "theme": "dark",
+                "customApiKeyResponses": {
+                    "approved": [DUMMY_KEY[-20:]],
+                    "rejected": [],
+                },
+                "projects": {str(workdir): {"hasTrustDialogAccepted": True}},
+            }
+        )
+    )
+
+
 class Session:
     """One interactive Claude Code process in a pseudo-terminal owned by the harness."""
 
@@ -281,33 +334,10 @@ class Session:
         env = {
             key: value
             for key, value in os.environ.items()
-            if not key.upper().startswith(
-                ("CCSESSION", "ANTHROPIC", "CLAUDE", "LITELLM")
-            )
+            if not key.upper().startswith(STRIPPED_PREFIXES)
         }
-        env.update(
-            ANTHROPIC_BASE_URL=f"http://127.0.0.1:{port}",
-            ANTHROPIC_API_KEY=DUMMY_KEY,
-            CLAUDE_CONFIG_DIR=str(config_dir),
-            CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1",
-            DISABLE_AUTOUPDATER="1",
-            NO_PROXY="127.0.0.1,localhost",
-            TERM="xterm-256color",
-        )
-        # Skip the first-run dialogs of a fresh config folder.
-        (config_dir / ".claude.json").write_text(
-            json.dumps(
-                {
-                    "hasCompletedOnboarding": True,
-                    "theme": "dark",
-                    "customApiKeyResponses": {
-                        "approved": [DUMMY_KEY[-20:]],
-                        "rejected": [],
-                    },
-                    "projects": {str(workdir): {"hasTrustDialogAccepted": True}},
-                }
-            )
-        )
+        env.update(client_env(port, config_dir))
+        write_client_config(config_dir, workdir)
         self._master, slave = pty.openpty()
         fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 120, 0, 0))
         self.process = subprocess.Popen(
@@ -694,8 +724,319 @@ def run_scenario(name: str, out: Path, args: argparse.Namespace) -> dict:
         shutil.rmtree(scratch, ignore_errors=True)
 
 
+# --unstick-probe (issue 1264, the sender): what Escape, the input box and a typed line really do.
+# It starts its own throwaway client in a terminal of the terminal program, because the sender reads
+# and types through that program, and it never reads or types into a terminal it did not create.
+
+SETTLE_S = 2.0
+PROBE_RUNS = ("typed", "queued", "lines", "paste", "slash", "two-step", "tool")
+# Tried in this order until one leaves an empty, idle prompt; none holds more than one Escape.
+CLEARING = (("ctrl-u-x50", "\x15" * 50), ("escape", "\x1b"))
+PROMPTS = {
+    "typed": "Reply with the single word OK.",
+    "queued": "Reply with the single word OK.",
+    "lines": "First line of the request.\nSecond line.\nReply with the single word OK.",
+    "paste": "".join(f"Pasted line {n} of a long request.\n" for n in range(60)),
+    "slash": "/init",  # a command of the client itself that puts a request to the model
+    "two-step": "Reply with the single word OK.",
+    "tool": "List the files in this folder.",
+}
+
+
+def screen_busy(tail: object) -> bool | None:
+    """From the last screen line that is not empty only; None when it is no status line."""
+    lines = tail.splitlines() if isinstance(tail, str) else list(tail or [])
+    lines = [str(line).rstrip() for line in lines if str(line).strip()]
+    if not lines or not _FOOTER.match(lines[-1]):
+        return None
+    return "esc to interrupt" in lines[-1]
+
+
+def _same_text(a: str, b: str) -> bool:
+    return " ".join(unwrap_paste(a).split()) == " ".join(b.split())
+
+
+def _terminal_cli(args: list[str]) -> tuple[int, str]:
+    program = orca_binary_path()
+    if program is None:
+        raise FileNotFoundError("the terminal program was not found")
+    done = subprocess.run(
+        [program, *args], capture_output=True, text=True, timeout=60, check=False
+    )
+    return done.returncode, done.stdout
+
+
+def _created_handle(reply: dict) -> str | None:
+    """The handle of the terminal the create reply names, and no other string of the reply."""
+    result = reply.get("result") if reply.get("ok") else None
+    if not isinstance(result, dict):
+        return None
+    terminal = result.get("terminal")
+    handle = (terminal if isinstance(terminal, dict) else result).get("handle")
+    if isinstance(handle, str) and re.fullmatch(TERMINAL_HANDLE_RE, handle):
+        return handle
+    return None
+
+
+class ProbeTerminal:
+    """One terminal this harness created, with the time of every call on it (O6)."""
+
+    def __init__(self, command: str, run=_terminal_cli) -> None:
+        self.calls: list[dict] = []
+        self._run = run
+        reply = self.call(
+            "create", ["terminal", "create", "--command", command, "--json"]
+        )
+        handle = _created_handle(reply)
+        if handle is None:
+            raise RuntimeError(f"no terminal handle in the create reply: {reply}")
+        self.handle = handle
+
+    def call(self, name: str, args: list[str]) -> dict:
+        started = time.monotonic()
+        code, output = self._run(args)
+        seconds = round(time.monotonic() - started, 3)
+        self.calls.append({"call": name, "seconds": seconds, "exit": code})
+        try:
+            reply = json.loads(output)
+        except ValueError:
+            reply = {"unparsed": output}
+        return reply
+
+    def read(self) -> dict:
+        args = ["terminal", "read", "--terminal", self.handle, "--screen", "--json"]
+        return self.call("read", args).get("result", {}).get("terminal", {})
+
+    def send(self, text: str | None, enter: bool = False) -> None:
+        args = ["terminal", "send", "--terminal", self.handle]
+        args += [] if text is None else ["--text", text]
+        args += ["--enter"] if enter else []
+        self.call("send", [*args, "--json"])
+
+    def show(self) -> dict:
+        return self.call(
+            "show", ["terminal", "show", "--terminal", self.handle, "--json"]
+        )
+
+    def close(self) -> None:
+        args = ["terminal", "close", "--terminal", self.handle, "--tab", "--json"]
+        self.call("close", args)
+
+
+def escape_and_clear(term, records, save, settle: float = SETTLE_S) -> dict:
+    """Escape once, then the clearing forms, only when the screen shows no busy state (O2, O3, O5)."""
+    before = records()
+    request = next((prompt_text(r) for r in reversed(before) if prompt_text(r)), "")
+    term.send("\x1b")
+    time.sleep(settle)
+    screen = term.read()
+    save("after-escape", screen)
+    busy = screen_busy(screen.get("tail"))
+    draft = screen.get("draft") or ""
+    out = {
+        "busy_after_escape": busy,
+        "record_kinds_gained_by_escape": sorted(
+            {_kind(r) for r in records()[len(before) :]}
+        ),
+        "draft_after_escape": draft,
+        "draft_matches_request": bool(draft) and _same_text(draft, request),
+        "cleared_with": None,
+        "empty_box_unchanged": None,
+    }
+    if busy is not False:
+        return out
+    for name, keys in CLEARING:
+        term.send(keys)
+        time.sleep(settle)
+        screen = term.read()
+        save(f"after-{name}", screen)
+        if screen_busy(screen.get("tail")):
+            break
+        if idle_prompt(screen):
+            out["cleared_with"] = name
+            count = len(records())
+            term.send(keys)  # the same keys on the empty box must do nothing
+            time.sleep(settle)
+            again = term.read()
+            save(f"empty-{name}", again)
+            out["empty_box_unchanged"] = idle_prompt(again) and len(records()) == count
+            break
+    return out
+
+
+def type_resume(term, records, save, two_step: bool, settle: float = SETTLE_S) -> dict:
+    """Type the fixed line, in one command or with Enter apart, and see what was recorded (O4)."""
+    before = len(records())
+    out: dict = {"two_step": two_step}
+    if two_step:
+        term.send(RESUME_LINE)
+        time.sleep(settle)
+        screen = term.read()
+        save("before-enter", screen)
+        draft = screen.get("draft") or ""
+        out["draft_before_enter"] = draft
+        out["draft_shows_the_line"] = _same_text(draft, RESUME_LINE)
+        term.send(None, enter=True)
+    else:
+        term.send(RESUME_LINE, enter=True)
+    time.sleep(settle * 3)
+    texts = [prompt_text(r) for r in records()[before:] if prompt_text(r)]
+    out["user_record_texts"] = texts
+    out["record_equals_line"] = len(texts) == 1 and _same_text(texts[0], RESUME_LINE)
+    return out
+
+
+def _wait(condition, cap_s: float) -> bool:
+    deadline = time.time() + cap_s
+    while time.time() < deadline:
+        if condition():
+            return True
+        time.sleep(0.5)
+    return False
+
+
+def _launcher(claude: str, port: int, workdir: Path, config_dir: Path, sid: str) -> str:
+    """The shell lines that start the client with the variable rules of ``Session``."""
+    names = [p for prefix in STRIPPED_PREFIXES for p in (prefix, prefix.lower())]
+    lines = ["unset " + " ".join(f'"${{!{name}@}}"' for name in names)]
+    lines += [
+        f"export {key}={shlex.quote(value)}"
+        for key, value in client_env(port, config_dir).items()
+    ]
+    lines.append(f"cd {shlex.quote(str(workdir))}")
+    lines.append(f"exec {shlex.quote(claude)} --bare --session-id {sid}")
+    return "\n".join(lines) + "\n"
+
+
+def run_probe(name: str, out: Path, args: argparse.Namespace) -> dict:
+    scratch = Path(tempfile.mkdtemp(prefix=f"unstick-probe-{name}-"))
+    workdir, config_dir = scratch / "work", scratch / "config"
+    workdir.mkdir()
+    config_dir.mkdir()
+    write_client_config(config_dir, workdir)
+    control = scratch / "control"
+    control.write_text("tool_request list" if name == "tool" else "silent")
+    gateway = Gateway(control).start()
+    sid = str(uuid.uuid4())
+    script = scratch / "start.sh"
+    script.write_text(_launcher(args.claude, gateway.port, workdir, config_dir, sid))
+    result: dict = {"run": name}
+    term = None
+
+    def records() -> list[dict]:
+        out_records = []
+        for path in (config_dir / "projects").glob(f"*/{sid}.jsonl"):
+            for line in path.read_text(errors="replace").splitlines():
+                try:
+                    record = json.loads(line)
+                except ValueError:
+                    continue
+                if isinstance(record, dict):
+                    out_records.append(record)
+        return out_records
+
+    def save(label: str, value: object) -> None:
+        text = json.dumps(value, indent=1).replace(str(Path.home()), "~")
+        (out / f"probe-{name}-{label}.json").write_text(text + "\n")
+
+    def busy() -> bool:
+        return screen_busy(term.read().get("tail")) is True
+
+    try:
+        term = ProbeTerminal(f"bash {shlex.quote(str(script))}")
+        result["prompt_seen"] = _wait(lambda: idle_prompt(term.read()), 90)
+        save("empty-box", term.read())
+        if not result["prompt_seen"]:
+            return result
+        term.send(PROMPTS[name], enter=True)
+
+        def hung() -> bool:  # the request that is never answered has been sent
+            if name == "tool" and "tool_result" not in json.dumps(records()):
+                return False
+            return bool(gateway.requests) and busy()
+
+        result["busy_seen"] = _wait(hung, 120)
+        screen = term.read()
+        save("busy", screen)
+        result["draft_while_busy_untouched"] = screen.get("draft") or ""
+        if not result["busy_seen"]:
+            return result
+        if name == "typed":
+            save("show", term.show())  # O9: does it name the running program
+            term.send("typed while busy")
+            time.sleep(SETTLE_S)
+            screen = term.read()
+            save("busy-typed", screen)
+            result["draft_with_typed_text"] = screen.get("draft") or ""
+        elif name in ("queued", "tool"):
+            if name == "queued":
+                term.send("queued while busy", enter=True)
+                time.sleep(SETTLE_S)
+                save("queued", term.read())
+            before = len(records())
+            term.send("\x1b")
+            time.sleep(SETTLE_S * 2)
+            screen = term.read()
+            save("after-escape", screen)
+            result["busy_after_escape"] = screen_busy(screen.get("tail"))
+            result["draft_after_escape"] = screen.get("draft") or ""
+            result["records_gained_by_escape"] = [_kind(r) for r in records()[before:]]
+        else:
+            result.update(escape_and_clear(term, records, save))
+            if result["cleared_with"]:  # never type into a box not shown empty
+                control.write_text("answer")
+                result["typed"] = type_resume(term, records, save, name == "two-step")
+        return result
+    finally:
+        if term is not None:
+            term.close()
+            result["handle"] = term.handle
+            result["calls"] = term.calls
+        gateway.stop()
+        for path in (config_dir / "projects").glob(f"*/{sid}.jsonl"):
+            text = path.read_text(errors="replace").replace(str(Path.home()), "~")
+            (out / f"probe-{name}.jsonl").write_text(text)
+        shutil.rmtree(scratch, ignore_errors=True)
+
+
+def probe_main(args: argparse.Namespace, version: str) -> int:
+    runs = []
+    for name in PROBE_RUNS:
+        try:
+            runs.append(run_probe(name, args.out, args))
+        except Exception as error:  # one failed run must not hide the others
+            runs.append({"run": name, "failed": repr(error)})
+        print(f"{name}: done", flush=True)
+    timed: list[dict] = []
+    calls = [("run-list", ["orchestration", "run-list", "--json", "--limit", "100"])]
+    if args.report_run:  # one message of the sender's report form, to time it (R3-6)
+        report = ["orchestration", "send", "--to", f"run:{args.report_run}"]
+        report += ["--type", "status", "--subject", "[UNSTICK] timing probe"]
+        report += ["--body", "Timing probe of the sender report; nothing happened."]
+        calls.append(("report-send", [*report, "--from", "unstick", "--json"]))
+    for label, call in calls:
+        started = time.monotonic()
+        code, _ = _terminal_cli(call)
+        seconds = round(time.monotonic() - started, 3)
+        timed.append({"call": label, "seconds": seconds, "exit": code})
+    summary = {
+        "cli_version": version,
+        "date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
+        "runs": runs,
+        "other_calls": timed,
+    }
+    text = json.dumps(summary, indent=1).replace(str(Path.home()), "~")
+    (args.out / "probe-result.json").write_text(text + "\n")
+    print(text)
+    return 1 if any("failed" in run for run in runs) else 0
+
+
 def main() -> int:
     parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("--unstick-probe", action="store_true")
+    parser.add_argument(
+        "--report-run", help="with --unstick-probe: time one report send"
+    )
     parser.add_argument("--out", type=Path, required=True)
     parser.add_argument("--scenarios", default="error,silent,slow")
     parser.add_argument(
@@ -719,6 +1060,8 @@ def main() -> int:
     names = [name for name in args.scenarios.split(",") if name]
     if any(name not in ("error", "silent", "slow") for name in names):
         parser.error("scenarios are error, silent and slow")
+    if args.unstick_probe and args.scenarios not in ("error,silent,slow", "silent"):
+        parser.error("--unstick-probe probes the silent hang only")
     resolved = shutil.which(args.claude)
     if resolved is None:
         parser.error(f"program not found: {args.claude}")
@@ -735,6 +1078,8 @@ def main() -> int:
     version = subprocess.run(
         [args.claude, "--version"], capture_output=True, text=True, check=False
     ).stdout.strip()
+    if args.unstick_probe:
+        return probe_main(args, version)
     results: dict[str, dict] = {}
 
     def work(name: str) -> None:
diff --git a/tests/skills/test_api_retry_hang_harness.py b/tests/skills/test_api_retry_hang_harness.py
index 82e574890e..ef68c9065f 100644
--- a/tests/skills/test_api_retry_hang_harness.py
+++ b/tests/skills/test_api_retry_hang_harness.py
@@ -14,11 +14,15 @@ import pytest
 from tests.skills.api_retry_hang_harness import (
     TOOL_CALLS,
     Gateway,
+    ProbeTerminal,
     Session,
     describe_hang,
+    escape_and_clear,
     longest_gap_without_turn_record,
     main,
+    screen_busy,
     terminal_busy,
+    type_resume,
 )
 
 CAPTURES = Path(__file__).parent / "fixtures" / "api_retry_hang"
@@ -191,3 +195,97 @@ def test_wait_quiet_counts_from_the_call_not_from_old_output():
     started = time.time()
     assert session.wait_quiet(0.4, 5.0) is True
     assert time.time() - started >= 0.4
+
+
+class FakeTerminal:
+    """Screens in order (the last one repeats); ``sent`` is every send with the reads before it."""
+
+    def __init__(self, *screens):
+        self.screens = list(screens)
+        self.reads = 0
+        self.sent = []
+
+    def read(self):
+        self.reads += 1
+        return self.screens[0] if len(self.screens) == 1 else self.screens.pop(0)
+
+    def send(self, text, enter=False):
+        self.sent.append((text, enter, self.reads))
+
+
+RULE = "─" * 40
+BUSY = {
+    "tail": [
+        "✻ Working…",
+        "  ⏵⏵ accept edits on (shift+tab to cycle) · esc to interrupt",
+    ]
+}
+IDLE = {"tail": [RULE, "❯", RULE, "  ⏵⏵ accept edits on (shift+tab to cycle)"]}
+
+
+def test_screen_busy_reads_the_last_line_that_is_not_empty():
+    assert screen_busy(BUSY["tail"]) is True
+    assert screen_busy(IDLE["tail"] + [""]) is False
+    assert screen_busy(BUSY["tail"] + ["user@host:~$"]) is None
+    assert screen_busy([]) is None
+
+
+def test_no_clearing_key_is_sent_while_the_screen_is_busy():
+    term = FakeTerminal(BUSY)
+    out = escape_and_clear(term, list, lambda *a: None, settle=0)
+    assert [sent for sent, _, _ in term.sent] == ["\x1b"]
+    assert out["busy_after_escape"] is True and out["cleared_with"] is None
+
+
+def test_the_clearing_keys_follow_a_screen_that_shows_the_busy_state_ended():
+    term = FakeTerminal(IDLE)
+    out = escape_and_clear(term, list, lambda *a: None, settle=0)
+    assert [(sent, reads) for sent, _, reads in term.sent] == [
+        ("\x1b", 0),
+        ("\x15" * 50, 1),
+        ("\x15" * 50, 2),
+    ]
+    assert out["cleared_with"] == "ctrl-u-x50" and out["empty_box_unchanged"] is True
+
+
+def test_with_enter_apart_the_screen_is_read_between_the_line_and_enter():
+    term = FakeTerminal({"draft": "something else"})
+    out = type_resume(term, list, lambda *a: None, two_step=True, settle=0)
+    assert [(enter, reads) for _, enter, reads in term.sent] == [(False, 0), (True, 1)]
+    assert out["draft_shows_the_line"] is False and out["record_equals_line"] is False
+
+
+@pytest.mark.parametrize("scenarios", ["error", "slow", "silent,slow"])
+def test_the_probe_refuses_the_error_and_slow_scenarios(
+    tmp_path, monkeypatch, capsys, scenarios
+):
+    argv = ["harness", "--out", str(tmp_path), "--unstick-probe"]
+    monkeypatch.setattr("sys.argv", [*argv, "--scenarios", scenarios])
+    with pytest.raises(SystemExit):
+        main()
+    assert "silent hang only" in capsys.readouterr().err
+
+
+def test_a_probe_terminal_takes_its_handle_from_the_create_reply_only():
+    handle = "term_01234567-89ab-cdef-0123-456789abcdef"
+    replies = {"create": {"ok": True, "result": {"terminal": {"handle": handle}}}}
+    seen = []
+
+    def run(args):
+        seen.append(args)
+        return 0, json.dumps(replies.get(args[1], {}))
+
+    term = ProbeTerminal("bash x", run=run)
+    term.send("\x1b")
+    assert term.handle == handle
+    assert seen[1] == [
+        "terminal",
+        "send",
+        "--terminal",
+        handle,
+        "--text",
+        "\x1b",
+        "--json",
+    ]
+    with pytest.raises(RuntimeError):
+        ProbeTerminal("bash x", run=lambda args: (1, "no"))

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
