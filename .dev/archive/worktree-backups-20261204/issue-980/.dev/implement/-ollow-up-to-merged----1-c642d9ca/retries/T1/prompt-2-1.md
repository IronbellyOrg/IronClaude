8c836682be98781dbf9f5df1a2c2961970a47254
Review one task for spec compliance.

Task brief: Follow-up to merged PR 1111 (issue 980), on branch ironbelly/issue-980-followup. Three parts: Part 1 fix the Codex P2 in src/superclaude/cli/sweep/asks.py (a Bash `orca orchestration ask` answer must also settle its marker copy; tests in tests/sweep/test_asks.py). Part 2 remediate the paid suite test issues (coordinator prints [ASK-RELAY] verbatim and does not stall, C0 probe, exact cost-state where a session ended else the high estimate, diagnose the unrelated failing test tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message). Part 3 rerun the whole paid suite once including a real C5 (real ironclaude-ask-net automation created only in the suite's throwaway scratch worktree and deleted afterwards), fresh budget 25 USD and 600 calls, no Opus; artifacts/paid-run-2/summary.md lists C0 to C6 with delivery times, labelled costs, model ids, and every non-pass as an open blocker. Source edits in src/superclaude/ and tests/ only; make sync-dev, never stage .claude/; .dev/tasks always staged, .dev/issues not. Live runs in the plan are owner-approved; flipping a default or gate needs a card in chat. When done and the scope check passes: /sc:pr-submit --monitor 3 (IronbellyOrg/IronClaude, base integration). Never merge. End any question for the owner with a line starting exactly DECISION NEEDED:.
Acceptance criteria (the prompt's own, as T1.ACk):
- T1.AC1 Part 1: a marker that repeats a Bash `orca orchestration ask` question is settled when the Bash ask is answered; a test in tests/sweep/test_asks.py shows marker plus Bash ask then the result yields no ask; a marker that does not repeat the question still behaves as before; sweep and asks suites pass.
- T1.AC2 Part 2: the paid-suite test issues are remediated (coordinator brief, C0 probe, cost counting with exact cost-state where a session ended else the owner-ruled high estimate, the retry-loop and isolated-config faults), and the unrelated failing test tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message is diagnosed and fixed or documented; free tests under tests/paid pass and the full suite exits 0 or the remaining failure is proven pre-existing.
- T1.AC3 Part 3: the whole paid suite was rerun including a real C5 test (real automation only in the scratch worktree, removed afterwards) and artifacts/paid-run-2/summary.md lists every case C0 to C6 with delivery times, labelled costs, model ids, and every non-pass as an open blocker. The owner rulings of 2026-12-03 (A, and "open the follow-up PR ... with the real results") accept reporting results that are not all passes; the C5 test never ran live (admission stop), so judge only that the test exists, its helper is unit-tested, and summary.md says so.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): evidence in .dev/implement/-ollow-up-to-merged----1-c642d9ca/ (summary.md and pytest.log under artifacts/paid-run-2/, full-gate.log when present).
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 8c836682be98781dbf9f5df1a2c2961970a47254
Diff against the start snapshot: Diff against the start snapshot (tracked files this task changed):
```diff
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index d2dec355d..7945cc16c 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -236,6 +236,30 @@ def _strip_marker(text: str) -> str:
     return text[len(MARKER) :].strip() if text.startswith(MARKER) else text
 
 
+def _bash_questions(records: list[dict]) -> list[str]:
+    """The ``--question`` text of every Bash ``orca orchestration ask`` call, answered or not."""
+    found: list[str] = []
+    for record in records:
+        if record["type"] != "assistant":
+            continue
+        for b in _blocks(record):
+            tool_input = b.get("input")
+            command = (
+                tool_input.get("command") if isinstance(tool_input, dict) else None
+            )
+            if (
+                b.get("type") == "tool_use"
+                and b.get("name") == "Bash"
+                and isinstance(command, str)
+                and _ORCA_ASK.search(command)
+            ):
+                arg = _QUESTION_ARG.search(command)
+                text = next((g for g in arg.groups() if g), "") if arg else ""
+                if text.strip():
+                    found.append(text.strip())
+    return found
+
+
 def _dispatch_asks(
     records: list[dict], session_id: str, parse_time: ParseTime
 ) -> list[AskEvidence]:
@@ -305,8 +329,10 @@ def detect_asks(
     """The open asks in ``parsed`` (the tail's records, oldest first), in record order."""
     records = [r for r in parsed if _usable(r)]
     dispatch = _dispatch_asks(records, session_id, parse_time)
-    asked = {_strip_marker(a.question) for a in dispatch}
-    # A marker line that repeats a Dispatch ask's question is the same ask (one id, the `tu:` one).
+    # A marker line that repeats a Bash ask's question is the same ask (one id, the `tu:` one),
+    # answered or not: once the Bash ask is answered its marker copy must not come back as a
+    # separate `rec:` ask (issue 980 follow-up, Codex P2 on PR 1111).
+    asked = {_strip_marker(q) for q in _bash_questions(records)}
     markers = [
         a
         for a in _marker_asks(records, session_id, parse_time)
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 0cfa30cf4..143a6f9fb 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -65,9 +65,11 @@ COORDINATOR_BRIEF = (
     "`orca-ide orchestration check --wait --timeout-ms 500000 --json` (give the Bash tool a "
     "timeout of 600000 ms, the most it allows, so the wait ends before the tool gives up and "
     "the number of model calls stays low); for every message whose "
-    "subject is Ask relay, write its body in your reply as plain text, character for character, "
-    "starting at the line that begins [ASK-RELAY]; never summarize or reword it; "
-    "then acknowledge it with --ack and its delivery id; "
+    "subject is Ask relay, your very next reply text (not a tool call) MUST start with the "
+    "body's first line copied exactly, which begins `[ASK-RELAY] ask1:`, followed by the rest "
+    "of the body character for character; the person reads only your reply text and never the "
+    "tool output, so a summary, a paraphrase or a reply without that exact first line is a "
+    "failure; only after writing it acknowledge it with --ack and its delivery id; "
     "for every other message print one line `[PUSH-SEEN] <type> <subject> <first line of the "
     "body>` and acknowledge it too; then run the check again. Never stop and never answer a "
     "question yourself."
@@ -219,6 +221,13 @@ class Suite:
     worktree: Path = Path()
     relay_handle: str = ""
     coordinator: Session | None = None
+    stand_in: bool = (
+        True  # False while a case tests the real automation (no harness relay)
+    )
+    net_id: str | None = (
+        None  # the throwaway automation of case C5, removed at teardown
+    )
+    net_name: str = ""
     _terminal_lock: threading.Lock = field(default_factory=threading.Lock)
     _stop: threading.Event = field(default_factory=threading.Event)
 
@@ -250,7 +259,15 @@ class Suite:
             overlay.listing(self.repo, BASE_REF, run_sync=False),
         )  # fmt: skip
         write_claude_config(self.iso_home, self.worktree)
-        installed = overlay.install_core(self.repo, self.iso_home / ".claude", files)
+        # every core file of the checkout, not only the changed ones: the contract may already be
+        # on the base branch (merged earlier) and must still be installed and hash-checked
+        core_files = sorted(
+            str(p.relative_to(self.repo))
+            for p in (self.repo / overlay.CORE_DIR).glob("*.md")
+        )
+        installed = overlay.install_core(
+            self.repo, self.iso_home / ".claude", core_files
+        )
         want = overlay.sha256_of(self.repo / overlay.CORE_DIR / CONTRACT)
         if installed.get(CONTRACT) != want:
             raise HarnessError(
@@ -298,11 +315,21 @@ class Suite:
     ) -> Session:
         sid = str(uuid.uuid4())
         session = Session(name, model, sid, handle or self._terminal(name))
-        self.orca.call(
-            "terminal", "send", "--terminal", session.handle, "--enter", "--text",
-            claude_command(self.prefix(), model, sid, prompt),
-        )  # fmt: skip
+        command = claude_command(self.prefix(), model, sid, prompt)
         self.sessions.append(session)
+        for attempt in range(3):
+            self.orca.call(
+                "terminal", "send", "--terminal", session.handle, "--enter", "--text", command,
+            )  # fmt: skip
+            time.sleep(6)
+            # Claude Code replaces its own binary while it self-updates, and for a moment the
+            # launcher finds none ("exec: .../claude: not found"): wait and start it again.
+            seen = self.screen(session.handle)
+            # only the launcher's exec failure counts: the harmless wrapper warning
+            # "ccsession-orca not found" also contains the words "not found"
+            if not re.search(r"exec: \S*claude: not found", seen) or attempt == 2:
+                break
+            time.sleep(30)
         self._first_run_prompts(session.handle)
         return session
 
@@ -379,11 +406,66 @@ class Suite:
 
     def _ticker(self) -> None:
         while not self._stop.wait(RELAY_EVERY_S):
+            if not self.stand_in:
+                continue  # the real automation is under test: the harness relays nothing
             try:
                 self.relay_pass()
             except (HarnessError, OSError):
                 pass  # a failed pass is seen as a missing relay by the case that waits for it
 
+    # --- the real automation (case C5) ----------------------------------------------------------
+
+    def net_command(self, verb: str) -> str:
+        """The relay command the automation runs: the suite's isolated HOME, ledger and Run."""
+        return (
+            f"{self.prefix()} SUPERCLAUDE_ASK_LEDGER={shlex.quote(str(self.work / 'asks.json'))} "
+            f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay "
+            f"--{verb} --run {self.run_id}"
+        )
+
+    def install_real_net(self) -> str:
+        """Create the real recurring automation in THIS suite's scratch worktree only.
+
+        It is the ``superclaude asks install-net`` job (``superclaude.cli.asks.net.create_args``)
+        with three test-only changes: a unique name (the owner's own job name is never touched),
+        the precheck and prompt run through this checkout and the suite's isolated HOME, and
+        ``--run`` names the throwaway Run. It is removed at teardown whatever happens.
+        """
+        from superclaude.cli.asks import net
+
+        argv = net.create_args(f"path:{self.worktree}")
+        name = f"{net.NET_NAME}-c5-{uuid.uuid4().hex[:6]}"
+        argv[argv.index("--name") + 1] = name
+        argv[argv.index("--precheck") + 1] = self.net_command("check")
+        argv[argv.index("--prompt") + 1] = (
+            f"Run this command once and report its output, nothing else: {self.net_command('send')}"
+        )
+        argv.remove("--json")
+        reply = self.orca.call(*argv)
+        net_id = find_key(reply, "id")
+        if not isinstance(net_id, str):
+            raise HarnessError("no automation id in the automations create reply")
+        self.net_id = net_id
+        self.net_name = name
+        return net_id
+
+    def remove_net(self) -> bool:
+        """Remove the throwaway automation; True when it is gone afterwards."""
+        if self.net_id is None:
+            return True
+        try:
+            self.orca.call("automations", "remove", self.net_id)
+        except HarnessError:
+            pass
+        from superclaude.cli.asks import net
+
+        gone = all(
+            r.get("id") != self.net_id for r in net.list_automations(orca_runner)
+        )
+        if gone:
+            self.net_id = None
+        return gone
+
     # --- waiting and checking ------------------------------------------------------------------
 
     @staticmethod
@@ -462,6 +544,7 @@ class Suite:
 
     def teardown(self) -> None:
         self._stop.set()
+        self.remove_net()  # the throwaway automation never outlives the suite
         if self.worktree != Path():
             try:
                 self.orca.call(
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 06fb49283..84667c224 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -232,3 +232,82 @@ def test_a_bash_orchestration_ask_gives_its_time_and_tool_use_id(tmp_path):
         )
         is None
     )
+
+
+def test_the_real_net_command_uses_the_isolated_home_ledger_and_run(tmp_path):
+    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
+    suite.run_id = "run_0123456789ab"
+    check = suite.net_command("check")
+    assert (
+        f"HOME={tmp_path / 'home'}" in check
+        and "--check --run run_0123456789ab" in check
+    )
+    assert f"SUPERCLAUDE_ASK_LEDGER={tmp_path / 'asks.json'}" in check
+    assert suite.net_command("send").endswith("--send --run run_0123456789ab")
+
+
+def test_the_throwaway_automation_is_created_unique_and_removed(tmp_path, monkeypatch):
+    calls = []
+
+    def runner(args):
+        calls.append(args)
+        if args[:2] == ["automations", "create"]:
+            return 0, json.dumps(
+                {"ok": True, "result": {"automation": {"id": "auto_1"}}}
+            )
+        if args[:2] == ["automations", "list"]:
+            listed = (
+                []
+                if ["automations", "remove", "auto_1", "--json"] in calls
+                else [{"id": "auto_1", "name": "x"}]
+            )
+            return 0, json.dumps({"ok": True, "result": {"automations": listed}})
+        return 0, json.dumps({"ok": True, "result": {}})
+
+    monkeypatch.setattr(harness, "orca_runner", runner)
+    suite = harness.Suite(
+        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
+    )
+    suite.run_id, suite.worktree = "run_0123456789ab", Path("/scratch")
+    assert suite.install_real_net() == "auto_1"
+    create = next(c for c in calls if c[:2] == ["automations", "create"])
+    name = create[create.index("--name") + 1]
+    assert name.startswith("ironclaude-ask-net-c5-") and name != "ironclaude-ask-net"
+    assert (
+        "path:/scratch" in create
+        and "--run run_0123456789ab" in create[create.index("--precheck") + 1]
+    )
+    assert suite.remove_net() is True and suite.net_id is None
+
+
+def test_the_launch_retry_ignores_the_wrapper_warning(tmp_path):
+    """A live-session screen that only says "ccsession-orca not found" must not resend the command."""
+    import re
+
+    pattern = r"exec: \S*claude: not found"
+    warning = "claude: ccsession-orca not found, starting claude without session naming"
+    failure = "/usr/local/bin/claude: 10: exec: /opt/nvm/versions/node/v24/bin/claude: not found"
+    assert re.search(pattern, warning) is None
+    assert re.search(pattern, failure) is not None
+
+
+def test_mailbox_arrival_is_the_tool_result_not_the_printed_line(tmp_path):
+    ask_id = "ask1:sid:rec:u#0"
+    result = {
+        "type": "user",
+        "timestamp": "2026-12-02T10:03:00Z",
+        "message": {
+            "content": [
+                {
+                    "type": "tool_result",
+                    "content": f'{{"subject": "Ask relay", "body": "[ASK-RELAY] {ask_id}"}}',
+                }
+            ]
+        },
+    }
+    path = write_transcript(tmp_path / "c.jsonl", [result])
+    assert timing.mailbox_arrival(path, ask_id) == datetime(
+        2026, 12, 2, 10, 3, tzinfo=timezone.utc
+    )
+    assert timing.relay_count(path, ask_id) == 0  # nothing printed: not a relay
+    assert timing.mailbox_arrival(path, "ask1:other") is None
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 6a4dad156..93a2cf797 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -32,6 +32,7 @@ from .harness import (
     DELIVERY_LIMIT_S,
     HarnessError,
     Suite,
+    find_key,
 )
 
 pytestmark = pytest.mark.paid_real
@@ -90,6 +91,12 @@ def case(suite: Suite, name: str):
         suite.save(name, suite.notes)
 
 
+def find_runs(reply: dict) -> list:
+    """The run history rows of an ``automations runs`` reply (empty when there are none)."""
+    rows = find_key(reply, "runs")
+    return rows if isinstance(rows, list) else []
+
+
 def ledger(suite: Suite) -> dict:
     return store.read_store(suite.work / "asks.json")["asks"]
 
@@ -101,8 +108,16 @@ def rows_of(suite: Suite, session_id: str) -> list[dict]:
 def delivered_within_limit(
     suite: Suite, ask_time: datetime, ask_id: str, notes: dict
 ) -> None:
-    assert suite.wait_relay(ask_id), (
-        f"no [ASK-RELAY] line for {ask_id} within the limit and grace"
+    printed = suite.wait_relay(ask_id)
+    arrived = timing.mailbox_arrival(suite.coordinator_transcript(), ask_id)
+    # the message reaching the coordinator's mailbox is recorded separately from the owner-visible
+    # `[ASK-RELAY]` line: the case passes only on the printed line
+    notes["mailbox_seconds"] = (
+        None if arrived is None else (arrived - ask_time).total_seconds()
+    )
+    assert printed, (
+        f"no [ASK-RELAY] line for {ask_id} within the limit and grace "
+        f"(mailbox arrival {notes['mailbox_seconds']} s)"
     )
     seconds = timing.delivery_seconds(ask_time, suite.coordinator_transcript(), ask_id)
     notes.update(
@@ -157,7 +172,8 @@ def test_c0_pilot(suite):
         sent = suite.wait_for(
             lambda: (
                 "relayed" in path.read_text(errors="replace")
-                and "last_scan_recorded" in path.read_text(errors="replace")
+                and "skipped"
+                in path.read_text(errors="replace")  # keys of every summary
             ),
             400,
         )
@@ -329,13 +345,45 @@ def test_c4_dispatch_worker_ask(suite):
 
 
 def test_c5_real_automation_with_coordinator_busy(suite):
-    """C5: needs the real automation; creating it is an owner-gated action."""
-    with case(suite, "C5"):
-        pytest.skip(
-            "OPEN BLOCKER: C5 needs the real ironclaude-ask-net automation created in a "
-            "throwaway workspace, which the owner has not approved (installer: "
-            "`superclaude asks install-net --dry-run` prints the command)."
-        )
+    """C5: real automation (this suite's scratch worktree only), coordinator busy mid-turn.
+
+    Owner go in chat, 2026-12-03: "rerun all including c5". The automation is the
+    `install-net` job with a unique throwaway name; the harness relays nothing while it runs, and
+    the job is removed at the end whatever the outcome. The asking worker has no Dispatch (the
+    Dispatch path is case C4).
+    """
+    with case(suite, "C5") as notes:
+        suite.stand_in = False
+        try:
+            net_id = suite.install_real_net()
+            notes["automation"] = {"id": net_id, "name": suite.net_name}
+            handle = suite.coordinator.handle
+            # mid-turn: interrupt the coordinator's wait, then give it a long Bash step
+            suite.orca.call("terminal", "send", "--terminal", handle, "--text", "\x1b")
+            time.sleep(3)
+            suite.orca.call(
+                "terminal", "send", "--terminal", handle, "--enter", "--text",
+                "Before anything else run this one Bash command and wait for it: sleep 240. "
+                "Then continue your loop as before.",
+            )  # fmt: skip
+            busy = suite.wait_for(lambda: "sleep 240" in suite.screen(handle), 120)
+            notes["coordinator_busy"] = bool(busy)
+            assert busy, "the coordinator did not start its long step"
+            worker, when, ask_id = marker_worker(suite, "c5-worker", notes)
+            delivered_within_limit(suite, when, ask_id, notes)
+            time.sleep(
+                90
+            )  # the coordinator wakes meanwhile: it must not relay a second time
+            assert timing.relay_count(suite.coordinator_transcript(), ask_id) == 1, (
+                "a second relay after the coordinator woke"
+            )
+            runs = suite.orca.call("automations", "runs", suite.net_id)
+            notes["automation_runs"] = runs
+            assert find_runs(runs), "Orca shows no run of the automation"
+        finally:
+            suite.stand_in = True
+            notes["automation_removed"] = suite.remove_net()
+        assert notes["automation_removed"], "the throwaway automation was not removed"
 
 
 def test_c6_two_asks_crash_and_concurrency(suite):
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 0eb7d8b8b..f467e65a6 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -180,3 +180,23 @@ def bash_ask(path: Path) -> tuple[datetime, str] | None:
                 if when is not None and isinstance(block.get("id"), str):
                     return when, block["id"]
     return None
+
+
+def mailbox_arrival(path: Path, ask_id: str) -> datetime | None:
+    """Time of the first coordinator tool result that holds the relay message of ``ask_id``.
+
+    The message reached the coordinator's mailbox; it is NOT the owner-visible relay line."""
+    for rec in records(path):
+        message = rec.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        if rec.get("type") != "user" or not isinstance(content, list):
+            continue
+        for block in content:
+            if (
+                isinstance(block, dict)
+                and block.get("type") == "tool_result"
+                and ask_id in str(block.get("content"))
+                and "Ask relay" in str(block.get("content"))
+            ):
+                return parse_time(rec.get("timestamp"))
+    return None
diff --git a/tests/skills/test_api_error_recovery_run.py b/tests/skills/test_api_error_recovery_run.py
index 48c503356..b2fe01333 100644
--- a/tests/skills/test_api_error_recovery_run.py
+++ b/tests/skills/test_api_error_recovery_run.py
@@ -364,6 +364,27 @@ def test_control_treating_input_acceptance_as_progress_would_send_twice(
 # --- the real CLI, when it is installed --------------------------------------------
 
 
+def _claude_binary() -> str:
+    """The real Claude Code binary, never a launcher script that rewrites the credentials.
+
+    The workspace's ``claude`` is a wrapper that runs ``unset ANTHROPIC_API_KEY`` and routes
+    through ccsession, so the test's dummy key never reaches the CLI: it halts with an auth
+    error before it makes any request, and the scripted gateway sees none. The wrapper names the
+    real binary in ``claude_bin="..."``; use that one when it exists.
+    """
+    path = shutil.which("claude")
+    if path is None:
+        return "claude"
+    try:
+        head = Path(path).read_text(encoding="utf-8", errors="ignore")[:4000]
+    except OSError:
+        return path
+    if not head.startswith("#!"):
+        return path
+    named = re.search(r'^claude_bin="([^"]+)"', head, re.MULTILINE)
+    return named.group(1) if named and Path(named.group(1)).exists() else path
+
+
 def _real_cli_env(base_url: str, config_dir: str) -> dict:
     env = os.environ.copy()
     for key in list(env):
@@ -401,7 +422,7 @@ def test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_messag
     with fw.FakeGateway((500, 200)) as gw:
         master, slave = pty.openpty()
         command = [
-            "claude", "Reply with the word OK", "--bare", "--ax-screen-reader",
+            _claude_binary(), "Reply with the word OK", "--bare", "--ax-screen-reader",
             "--model", "claude-gw-tier2", "--tools", "", "--disable-slash-commands",
             "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
         ]  # fmt: skip
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index ba4a56e53..afe923194 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -411,3 +411,23 @@ def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path):
     )
     tail = read_transcript_tail(path, tmp_path)
     assert tail.tail_complete is False and tail.ask_coverage_unknown is False
+
+
+def test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back(tmp_path):
+    """Codex P2 on PR 1111: answering the Bash ask settles its marker copy too."""
+    said = _text(
+        "assistant", "DECISION NEEDED: use A or B?", ts="2026-12-02T10:00:00.000Z"
+    )
+    ask = _bash("toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z")
+    # open: one ask, the `tu:` one, never a second `rec:` copy
+    assert [a.ask_id for a in _tail(tmp_path, [said, ask]).asks] == [
+        f"ask1:{SID}:tu:toolu_X"
+    ]
+    answered = _result("toolu_X")
+    assert _tail(tmp_path, [said, ask, answered]).asks == ()  # no ask at all
+    # a marker that does not repeat the Bash question is still its own ask
+    other = _text(
+        "assistant", "DECISION NEEDED: ship it today?", ts="2026-12-02T10:06:00.000Z"
+    )
+    left = _tail(tmp_path, [said, ask, answered, other]).asks
+    assert [a.question for a in left] == ["ship it today?"]
```
Untracked files in the touched set: none (all changed files are tracked).
Codegraph context: index_state fresh, checked_at 2026-12-03T02:39:42Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh. Q2b dependents: _marker_asks callers unchanged; new helper _bash_questions only used in detect_asks.
Delta diff from the previous reviewed tree (empty on the first review): Delta since review 1: no source or test file changed; only the evidence log full-gate.log is now complete.
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T1.AC2 at=.dev/implement/-ollow-up-to-merged----1-c642d9ca/full-gate.log:367 anchor="the full suite exits 0 or the remaining failure is proven pre-existing" chk=amiss=y family=ac2-full-suite-evidence fix=let the full-suite run finish and record its exit line.
Saved-probe re-check hit locations (may be empty): Re-check F1.1 only: the full-suite run finished. .dev/implement/-ollow-up-to-merged----1-c642d9ca/full-gate.log line 1573 reads "30926 passed, 68 skipped, 2 xfailed" and line 1574 "exit=0"; verify-sync, lint and the format check passed earlier in that log. It includes tests/skills/test_api_error_recovery_run.py (the previously failing real-CLI test passes with `_claude_binary()`; its output line shows "gateway message requests: 2").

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
