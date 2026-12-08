a7b7a9cbcef8df929c86ff993667303c393e3d78
Review one task for spec compliance.

Task brief: ## Task 13: Rewire C5 count and add the C5 guards

Depends on: Task 2, Task 8

Source sections 3.2 and 3.5 (U1-R3, U1-R6). In `test_c5_real_automation_with_coordinator_busy` of `tests/paid/test_terminal_asks_real.py` replace `relay_count(...) == 1` by the distinct-id count, keep `stand_in` false so no `relay_pass` runs, and keep busy evidence saved in a `finally`. Existing busy evidence in `tests/paid/timing.py` is untouched.

Acceptance criteria:
T13.AC1: A free test makes `Suite.relay_pass` raise and drives the case's assertion path with `stand_in = False`, proving no harness pass runs; the test patches `time.sleep` and every helper that starts a model session or makes an Orca call, because the case body sleeps for minutes; a second free test feeds a transcript with a relay message and the ticker disabled and the reader finds it.
T13.AC2: The ported busy-verdict fixtures in `tests/paid/test_harness.py` stay green.
T13.AC3: A missing or open busy window, a missing receipt, an unknown time or no automation run is a failure in the case logic.
T13.AC4: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: a7b7a9cbcef8df929c86ff993667303c393e3d78
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 0d9e1754d..7fd9991b4 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -2093,3 +2093,174 @@ def test_c4_duplicate_check_counts_ids_not_deliveries_and_no_longer_uses_relay_c
     assert "relay_count" not in source and "push_seen" not in source
     assert "no_second_relay(" in source and "push_message(" in source
     assert 'notes["push_seconds"] <= 360' in source
+
+
+# --- the C5 guards (issue 1142, Task 13) ----------------------------------------------------------
+
+
+class HarnessRelayRan(Exception):
+    """Raised by the stub `relay_pass`: C5 must never relay through the harness."""
+
+
+class C5Suite:
+    """A Suite stand-in that lets the real C5 body run: no model session, no Orca call, no sleep."""
+
+    def __init__(self, tmp_path, records, row, runs=None):
+        self.work = tmp_path
+        self.path = write_transcript(tmp_path / "coord.jsonl", records)
+        asks = {ASK: dict(row, ask_id=ASK)} if row is not None else {}
+        (tmp_path / "asks.json").write_text(json.dumps({"version": 1, "asks": asks}))
+        self.halted, self.notes, self.stand_in = "", {}, True
+        self.net_id, self.net_name = "auto_1", "paid-net"
+        self.coordinator = harness.Session(
+            "coordinator", "sonnet", "sid", "h", self.path
+        )
+        self.orca = self
+        self.runs = {"runs": [{"id": "run_1"}]} if runs is None else runs
+        self.budget = type("Budget", (), {"case_failed": lambda self: None})()
+        self.saved, self.waits, self.shown = {}, 0, []
+
+    def check_budget(self, case=None):
+        pass
+
+    def save(self, case, data):
+        self.saved[case] = dict(data)
+
+    def call(self, *args):
+        return self.runs if args[:2] == ("automations", "runs") else {}
+
+    def install_real_net(self):
+        return self.net_id
+
+    def start_worker(self, name, prompt, model=None):
+        return harness.Session(name, "haiku", "wsid", "wh")
+
+    def wait_for(self, probe, timeout_s, every=10.0):
+        # the first wait is the busy step: the transcript holds its final state, so answer "open"
+        self.waits += 1
+        return probe() or ("open" if self.waits == 1 else None)
+
+    def coordinator_transcript(self):
+        return self.path
+
+    def wait_relay(self, ask_id):
+        return timing.first_relay(timing.check_scan(self.path), ask_id)
+
+    def print_relay(self, message, emit=print, notes=None):
+        self.shown.append(message.body)
+
+    def relay_pass(self):
+        raise HarnessRelayRan("the harness ran a relay pass in C5")
+
+    def adopt_automation_sessions(self):
+        return []
+
+    def remove_net(self):
+        return True
+
+
+def c5_records(tmp_path, window="closed", second_id=None):
+    sleep = timing.busy_command(str(tmp_path / "c5-busy-release"))
+    records = []
+    if window != "missing":
+        records.append(bash_use(0, "sl", sleep))
+    if window == "closed":
+        records.append(tool_result(540, "sl"))
+    records += check_records(541, "chk", check_text([relay_message()]))
+    if second_id:
+        records += check_records(
+            560, "chk2", check_text([relay_message(msg_id=second_id)], delivery="d2")
+        )
+    return records
+
+
+C5_ROW = {
+    "delivery": "delivered",
+    "receipt": "rcpt_1",
+    "delivered_at": at(100),
+    "resolution": "pending",
+}
+
+
+def drive_c5(tmp_path, monkeypatch, records, row, runs=None):
+    from tests.paid import test_terminal_asks_real as real
+
+    monkeypatch.setattr(real.time, "sleep", lambda seconds: None)
+    monkeypatch.setattr(
+        real,
+        "marker_worker",
+        lambda suite, name, notes, worker=None: (worker, when(0), ASK),
+    )
+    suite = C5Suite(tmp_path, records, row, runs)
+    real.test_c5_real_automation_with_coordinator_busy(suite)
+    return suite
+
+
+def test_c5_passes_with_a_busy_coordinator_and_the_harness_relays_nothing(
+    tmp_path, monkeypatch
+):
+    suite = drive_c5(tmp_path, monkeypatch, c5_records(tmp_path), C5_ROW)
+    notes = suite.saved["C5"]
+    assert suite.stand_in is True  # restored after the case
+    assert (
+        notes["busy_verdict"]["busy"] is True
+        and notes["later_pass"] == "not exercised in C5"
+    )
+    assert notes["relay_message_ids"] == ["msg_1"] and len(suite.shown) == 1
+    assert notes["busy_sleep_open"] is False and notes["automation_removed"] is True
+    assert notes["first_time_gates"]["c5_find_runs"]
+
+
+@pytest.mark.parametrize(
+    "variant, match",
+    [
+        ("open window", "undecided: the busy step has no tool result yet"),
+        ("missing window", "undecided: the coordinator transcript holds no busy step"),
+        ("missing receipt", "does not show a clean delivery"),
+        ("unknown time", "did not send the ask"),
+        ("no run", "Orca shows no run of the automation"),
+        ("second id", "relayed more than once"),
+    ],
+)
+def test_c5_fails_for_an_open_or_missing_window_receipt_time_run_or_second_relay(
+    tmp_path, monkeypatch, variant, match
+):
+    records = c5_records(tmp_path)
+    row, runs = C5_ROW, None
+    if variant == "open window":
+        records = c5_records(tmp_path, window="open")
+    elif variant == "missing window":
+        records = c5_records(tmp_path, window="missing")
+    elif variant == "missing receipt":
+        row = dict(C5_ROW, receipt="")
+    elif variant == "unknown time":
+        row = {k: v for k, v in C5_ROW.items() if k != "delivered_at"}
+    elif variant == "no run":
+        runs = {"runs": []}
+    elif variant == "second id":
+        records = c5_records(tmp_path, second_id="msg_2")
+    # a HarnessRelayRan error here would mean the harness relayed: it is not an AssertionError
+    with pytest.raises(AssertionError, match=match):
+        drive_c5(tmp_path, monkeypatch, records, row, runs)
+
+
+def test_c5_with_the_ticker_off_finds_the_relay_message_without_any_harness_pass(
+    tmp_path, monkeypatch
+):
+    import threading
+    import time as real_time
+
+    path = check_file(tmp_path, (541, "chk", check_text([relay_message()])))
+    suite = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
+    suite.stand_in = False
+    ran = []
+    suite.relay_pass = lambda: ran.append(1) or (0, "")
+    monkeypatch.setattr(harness, "RELAY_EVERY_S", 0.01)
+    ticker = threading.Thread(target=suite._ticker, daemon=True)
+    ticker.start()
+    real_time.sleep(0.15)
+    suite._stop.set()
+    ticker.join(timeout=2)
+    assert ran == []  # not one harness pass with the flag off
+    found = timing.first_relay(timing.check_scan(path), ASK)
+    assert found is not None and found.time == when(541)
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 421dda5da..7d261c723 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -614,9 +614,10 @@ def test_c5_real_automation_with_coordinator_busy(suite):
                 time.sleep(
                     90
                 )  # the coordinator wakes meanwhile: it must not relay a second time
-                assert (
-                    timing.relay_count(suite.coordinator_transcript(), ask_id) == 1
-                ), "a second relay after the coordinator woke"
+                scan = timing.check_scan(suite.coordinator_transcript())
+                assert len(timing.distinct_relay_ids(scan, ask_id)) == 1, (
+                    "a second relay after the coordinator woke"
+                )
                 runs = suite.orca.call("automations", "runs", suite.net_id)
                 notes["automation_runs"] = runs
                 assert find_runs(runs), "Orca shows no run of the automation"


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Only C5 (test_c5_real_automation_with_coordinator_busy) changed in tests/paid/test_terminal_asks_real.py: the relay_count assertion became the distinct-id count. timing.relay_count is now unused by the paid cases (still defined and tested until Task 14). Busy-evidence code in tests/paid/timing.py is untouched. The new free tests drive the real C5 body through a C5Suite stand-in (no model session, no Orca call; time.sleep and marker_worker are patched; relay_pass raises a HarnessRelayRan error that is not an AssertionError, so a harness pass would break the test). Its wait_for answers 'open' to the first wait (the busy-step wait) because the stand-in transcript holds the final state.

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
