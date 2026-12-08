daf952b3cc8916485bd017c1a2bf9880f062827d
Review one task for spec compliance.

Task brief: ## Task 6: Return the message from wait_relay, add print_relay and relay_pass_summary

Depends on: Task 2

Source section 3.2 (U1-R2, U1-R5, DD-5). In `tests/paid/harness.py` change `Suite.wait_relay(ask_id)` to return `CheckMessage | None` by polling `first_relay(check_scan(self.coordinator_transcript()), ask_id)` through `wait_for` for `DELIVERY_LIMIT_S + GRACE_S`; add `Suite.print_relay(message, emit=print)`, which writes `message.body` to `emit` once, stores it as `notes["relay_message"]` (case-level notes: in C6 the second ask overwrites it, while `relay-messages.txt` keeps both bodies), and appends it with the ask id and time to `relay-messages.txt` in the evidence folder; add `Suite.relay_pass_summary() -> dict | None`, which parses the JSON summary printed by `asks relay --send` (keys `scan`, `relayed`, `failed`, `skipped`) from the screen text with all line breaks removed, taking the last summary on the screen (the relay shell also holds the summaries of earlier passes and the ticker shares that shell). Dependents of `wait_relay`: `delivered_within_limit` and the tests in `tests/paid/test_harness.py` that stub `wait_relay` (find them with `grep -n "wait_relay" tests/paid/test_harness.py`, among them `test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail`), whose stubs must return a message or `None` instead of `True`.

Acceptance criteria:
T6.AC1: A free test shows `print_relay` calls the injected `emit` once with the body and appends one line to `relay-messages.txt`; a second call for another ask appends a second line and leaves both bodies in the file.
T6.AC2: A free test shows `relay_pass_summary` parses a summary wrapped across several screen lines, returns the last of two summaries on one screen, and returns `None` for an unparseable screen.
T6.AC3: `wait_relay` returns the earliest relay message for a fixture transcript and `None` when none exists.
T6.AC4: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: daf952b3cc8916485bd017c1a2bf9880f062827d
Diff against the start snapshot: 
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 9dd4b5496..539f540fd 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -181,6 +181,30 @@ def paid_test_title(run_id: str | None, name: str) -> str:
     return f"paid-test:{run_id or 'pending'}:{name}"
 
 
+_SUMMARY_START = re.compile(r'\{\s*"scan"')
+
+
+def parse_relay_summary(text: str) -> dict | None:
+    """The last JSON summary of ``asks relay --send`` (keys ``scan``, ``relayed``, ``failed``,
+    ``skipped``) in terminal text, or ``None``.
+
+    The terminal wraps long lines, so every line break is removed before parsing. The relay shell
+    also holds the summaries of earlier passes, so the last parseable one wins."""
+    flat = re.sub(r"[\r\n]+", "", text)
+    decoder = json.JSONDecoder()
+    found: dict | None = None
+    for start in _SUMMARY_START.finditer(flat):
+        try:
+            value, _ = decoder.raw_decode(flat, start.start())
+        except ValueError:
+            continue
+        if isinstance(value, dict) and all(
+            key in value for key in ("scan", "relayed", "failed", "skipped")
+        ):
+            found = value
+    return found
+
+
 def claude_command(prefix: str, model: str, session_id: str, prompt: str) -> str:
     """One shell line that starts an interactive Claude session with its first prompt."""
     one_line = " ".join(prompt.split())
@@ -538,14 +562,44 @@ class Suite:
         assert self.coordinator is not None
         return self.coordinator.transcript or self.transcript(self.coordinator)
 
-    def wait_relay(self, ask_id: str) -> bool:
-        """Wait for the first ``[ASK-RELAY] <ask_id>`` line, up to the limit plus the grace time."""
-        return bool(
-            self.wait_for(
-                lambda: timing.relay_count(self.coordinator_transcript(), ask_id),
-                DELIVERY_LIMIT_S + GRACE_S,
-            )
+    def wait_relay(self, ask_id: str) -> timing.CheckMessage | None:
+        """Wait for the relay message of ``ask_id`` in the coordinator's ``orchestration check``
+        results, up to the limit plus the grace time; the earliest message, or ``None``."""
+        found = self.wait_for(
+            lambda: timing.first_relay(
+                timing.check_scan(self.coordinator_transcript()), ask_id
+            ),
+            DELIVERY_LIMIT_S + GRACE_S,
         )
+        return found if isinstance(found, timing.CheckMessage) else None
+
+    def print_relay(
+        self,
+        message: timing.CheckMessage,
+        emit: Callable[[str], object] = print,
+        notes: dict | None = None,
+    ) -> None:
+        """Print the received relay body once and keep it.
+
+        The body goes to ``emit`` exactly as received, into ``notes["relay_message"]`` (case
+        notes: a second ask in the same case overwrites it) and, with its ask id and time, as one
+        JSON line of ``relay-messages.txt`` in the evidence folder (which keeps every body)."""
+        emit(message.body)
+        if notes is not None:
+            notes["relay_message"] = message.body
+        first = message.body.split("\n", 1)[0]
+        ask_id = first.removeprefix(timing.RELAY_PREFIX).strip()
+        self.evidence.mkdir(parents=True, exist_ok=True)
+        line = json.dumps(
+            {"ask_id": ask_id, "time": message.time.isoformat(), "body": message.body},
+            ensure_ascii=False,
+        )
+        with (self.evidence / "relay-messages.txt").open("a", encoding="utf-8") as out:
+            out.write(line + "\n")
+
+    def relay_pass_summary(self) -> dict | None:
+        """The last summary of ``asks relay --send`` on the relay shell's text, or ``None``."""
+        return parse_relay_summary(self.screen(self.relay_handle))
 
     def check_budget(self, case: str | None = None) -> None:
         """Re-read every transcript, enforce the caps and the no-Opus rule, update the totals."""
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index eaad19ee1..7a1cb8ad4 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -668,6 +668,22 @@ def test_the_assistant_text_tail_is_bounded_and_skips_everything_but_assistant_t
     assert timing.assistant_text_tail(none) == []
 
 
+def stub_message(ask_id: str, seconds: int = 60) -> timing.CheckMessage:
+    """What a stubbed `Suite.wait_relay` returns: one received relay message."""
+    return timing.CheckMessage(
+        time=when(seconds),
+        tool_use_id="t1",
+        delivery_id="delivery_1",
+        acknowledged=None,
+        message_id="msg_1",
+        subject="Ask relay",
+        type="status",
+        body=f"{timing.RELAY_PREFIX} {ask_id}\nKind: marker\n\nA or B?",
+        replayed=False,
+        run_id="run_1",
+    )
+
+
 def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail(
     tmp_path,
 ):
@@ -684,7 +700,7 @@ def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail
 
     class Stub:  # the suite's two methods the check uses; the real wait would take 720 s
         def wait_relay(self, ask_id):
-            return False
+            return None
 
         def coordinator_transcript(self):
             return path
@@ -707,7 +723,7 @@ def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail
 
     class Printed(Stub):
         def wait_relay(self, ask_id):
-            return True
+            return stub_message(ask_id)
 
         def coordinator_transcript(self):
             return ok
@@ -1220,3 +1236,88 @@ def test_suite_terminal_passes_the_built_title_and_the_coordinator_is_pending(tm
     # the coordinator terminal is created before `run-create`, the relay terminal after it
     assert setup.index('_terminal("coordinator")') < setup.index("run-create")
     assert setup.index("run-create") < setup.index('_terminal("relay")')
+
+
+# --- wait_relay, print_relay and relay_pass_summary (issue 1142, Task 6) -------------------------
+
+
+def suite_with_transcript(tmp_path, path=None, **fields):
+    suite = harness.Suite(
+        repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", **fields
+    )
+    if path is not None:
+        suite.coordinator = harness.Session("coordinator", "sonnet", "sid", "h", path)
+    return suite
+
+
+def test_wait_relay_returns_the_earliest_relay_message_or_none(tmp_path, monkeypatch):
+    monkeypatch.setattr(harness, "DELIVERY_LIMIT_S", 0)  # one probe, no 720 s wait
+    monkeypatch.setattr(harness, "GRACE_S", 0)
+    monkeypatch.setattr(harness.time, "sleep", lambda s: None)
+    path = check_file(
+        tmp_path,
+        (200, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),
+        (60, "t1", check_text([relay_message(msg_id="m1")])),
+    )
+    got = suite_with_transcript(tmp_path, path).wait_relay(ASK)
+    assert got is not None and got.message_id == "m1" and got.time == when(60)
+    other = suite_with_transcript(tmp_path, path).wait_relay("ask1:other#0")
+    assert other is None
+    empty = write_transcript(tmp_path / "empty.jsonl", [])
+    assert suite_with_transcript(tmp_path, empty).wait_relay(ASK) is None
+
+
+def test_print_relay_emits_the_body_once_and_appends_one_line_per_call(tmp_path):
+    suite = suite_with_transcript(tmp_path)
+    shown, notes = [], {}
+    first = stub_message(ASK, 60)
+    suite.print_relay(first, emit=shown.append, notes=notes)
+    assert shown == [first.body] and notes["relay_message"] == first.body
+    log = tmp_path / "ev" / "relay-messages.txt"
+    assert len(log.read_text().splitlines()) == 1
+    other_ask = "ask1:sid:rec:u2#0"
+    second = stub_message(other_ask, 120)
+    suite.print_relay(second, emit=shown.append, notes=notes)
+    rows = [json.loads(line) for line in log.read_text().splitlines()]
+    assert [r["ask_id"] for r in rows] == [ASK, other_ask]
+    assert [r["body"] for r in rows] == [first.body, second.body]
+    assert rows[1]["time"] == when(120).isoformat()
+    assert notes["relay_message"] == second.body  # the case notes keep the last one
+    assert len(shown) == 2
+
+
+SUMMARY = {"scan": "complete", "relayed": ["ask1:a#0"], "failed": [], "skipped": []}
+
+
+def test_parse_relay_summary_joins_wrapped_lines_and_takes_the_last_summary():
+    text = json.dumps(SUMMARY)
+    wrapped = "\n".join(text[i : i + 17] for i in range(0, len(text), 17))
+    assert harness.parse_relay_summary(f"$ run\n{wrapped}\n$ ") == SUMMARY
+    older = {"scan": "coverage-unknown", "relayed": [], "failed": [], "skipped": []}
+    both = f"{json.dumps(older)}\n$ again\n{wrapped}\n$"
+    assert harness.parse_relay_summary(both) == SUMMARY
+    assert (
+        harness.parse_relay_summary(f"{wrapped}\n$ again\n{json.dumps(older)}") == older
+    )
+
+
+def test_parse_relay_summary_is_none_for_text_that_holds_no_summary():
+    assert harness.parse_relay_summary("") is None
+    assert harness.parse_relay_summary("$ ls\nfile.txt\n") is None
+    assert harness.parse_relay_summary('{"scan": "complete", "relayed": [') is None
+    assert harness.parse_relay_summary('{"scan": "complete"}') is None  # keys missing
+
+
+def test_relay_pass_summary_reads_the_relay_shell_text(tmp_path, monkeypatch):
+    suite = suite_with_transcript(tmp_path)
+    suite.relay_handle = "term_relay"
+    seen = []
+
+    def shell_text(self, handle):
+        seen.append(handle)
+        return "$ x\n" + json.dumps(SUMMARY)
+
+    monkeypatch.setattr(harness.Suite, "screen", shell_text)
+    assert suite.relay_pass_summary() == SUMMARY and seen == ["term_relay"]
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, h: "nothing")
+    assert suite.relay_pass_summary() is None


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Dependents of wait_relay: delivered_within_limit (tests/paid/test_terminal_asks_real.py:111) still assigns the result to a name it only tests for truth, so a CheckMessage or None works until Task 8 rewrites it; the two test stubs in tests/paid/test_harness.py were changed from True/False to a CheckMessage/None. print_relay gained an optional notes keyword (the brief's signature print_relay(message, emit=print) still works) because the brief says it stores notes['relay_message'] and has no other way to reach the case notes; each relay-messages.txt line is one JSON object (ask_id, time, body) so one call is exactly one line and the multi-line body stays lossless.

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
