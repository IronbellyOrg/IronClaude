8eec6626a7195721d4d96ed1dbd0b3f5e238af73
Review one task for spec compliance.

Task brief: ## Task 8: Rewrite delivered_within_limit as the two-witness pass rule

Depends on: Task 3, Task 6

Source section 3.2 (U1-R2, U1-R3, U1-R8, U1-R9). In `tests/paid/test_terminal_asks_real.py` rewrite `delivered_within_limit(suite, ask_time, ask_id, notes)` as the nine steps of source section 3.2: wait for the message; record the notes keys (`mailbox_seconds`, `relay_message_ids`, `unparsed_check_results`, `rejected_check_results`, `unacked_delivery` labelled "not observed in capture", `relay_first_appearance_replayed`); fail on no message with the ask id, "mailbox seconds none", the ledger row's `delivery` value and the unparsed count; fail "unverified evidence: a relay message has no id" when any message of `relay_messages(scan, ask_id)` has `message_id None`; require `0 <= seconds <= DELIVERY_LIMIT_S`; require exactly one distinct id; require the ledger row `delivery == "delivered"`, a non-empty `receipt` and no `duplicate_possible`; call `suite.print_relay(message)` once and only after both witnesses passed; run the later relay pass when `suite.stand_in` is true (same `receipt` and `delivered_at`, no `duplicate_possible`, exit code 0), else record `later_pass` "not exercised in C5". Keep `delivery_seconds` and `limit_seconds` as notes keys, as source section 3.2 says. Add the D2 claim text to the module docstring (contains "coordinator's mailbox" and "not that a person saw it"). Replace the test `test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail` and the other `delivered_within_limit` tests in `tests/paid/test_harness.py` (find them with `grep -n "delivered_within_limit" tests/paid/test_harness.py`). Dependents to keep working: C1, C2, C4, C5 and C6 test functions, which call it.

Acceptance criteria:
T8.AC1: Stub-suite tests: a message at 600 s passes; 600.x s, a negative time, a missing time and an unreadable transcript fail; a valid message with no assistant text passes; an assistant echo with no message fails; a ledger-only success and a message-only success fail; two distinct ids fail "relayed more than once"; a replay of one id counts once; a valid-id message plus an id-less one fails as unverified; a lone message with no id fails as unverified; the failure text holds the ledger row's `delivery` value.
T8.AC2: A stub `emit` is never called on any of the failure rows above (no message, bad time, two ids, id-less message, ledger not delivered, empty receipt, `duplicate_possible`), and is called exactly once on the passing row.
T8.AC3: A free stand-in fixture shows the later relay pass leaves the ledger row's `receipt` and `delivered_at` unchanged and sets no `duplicate_possible`; with `stand_in` false the notes hold `later_pass` "not exercised in C5".
T8.AC4: A free two-asks fixture for C6 (two asks with two distinct ids, each with its own time and ledger row) passes through the rule twice without reusing the first ask's message for the second ask.
T8.AC5: A docstring pin test checks the module docstring of `test_terminal_asks_real.py` holds "coordinator's mailbox" and "not that a person saw it".
T8.AC6: `notes["coordinator_tail"]` is no longer written and `TAIL_LINES` is no longer imported there.
T8.AC7: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 8eec6626a7195721d4d96ed1dbd0b3f5e238af73
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 733a3209f..d092d2697 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+import dataclasses
 import inspect
 import json
 import os
@@ -684,55 +685,6 @@ def stub_message(ask_id: str, seconds: int = 60) -> timing.CheckMessage:
     )
 
 
-def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail(
-    tmp_path,
-):
-    """C1 as it failed: the message reached the mailbox, the coordinator never printed the line."""
-    from tests.paid import test_terminal_asks_real as real
-
-    path = write_transcript(
-        tmp_path / "c.jsonl",
-        [
-            *check_records(300, "chk", check_text([relay_message()])),
-            assistant(at(301), "I read the message and summarised it for you.", "u1"),
-        ],
-    )
-
-    class Stub:  # the suite's two methods the check uses; the real wait would take 720 s
-        def wait_relay(self, ask_id):
-            return None
-
-        def coordinator_transcript(self):
-            return path
-
-    notes: dict = {}
-    with pytest.raises(AssertionError) as failed:
-        real.delivered_within_limit(Stub(), when(0), ASK, notes)
-    text = str(failed.value)
-    assert f"no [ASK-RELAY] line for {ASK}" in text
-    assert "mailbox arrival 300.0 s" in text  # the arrival is still recorded
-    assert "I read the message and summarised it for you." in text  # the tail
-    assert notes["coordinator_tail"] == [
-        "I read the message and summarised it for you."
-    ]
-    assert notes["mailbox_seconds"] == 300.0
-    # a printed line passes the first check: the pass rule is unchanged
-    ok = write_transcript(
-        tmp_path / "ok.jsonl", [assistant(at(60), f"[ASK-RELAY] {ASK}\nA or B?")]
-    )
-
-    class Printed(Stub):
-        def wait_relay(self, ask_id):
-            return stub_message(ask_id)
-
-        def coordinator_transcript(self):
-            return ok
-
-    done: dict = {}
-    real.delivered_within_limit(Printed(), when(0), ASK, done)
-    assert "coordinator_tail" not in done and done["delivery_seconds"] == 60
-
-
 # --- the check-result reader (issue 1142): fixtures cut from the shape of the attempt-3 transcript ---
 
 CHECK_COMMAND = "orca-ide orchestration check --wait --timeout-ms 500000 --json"
@@ -1532,3 +1484,273 @@ def test_case_c4_takes_the_rerun_captures_at_the_ask_and_at_the_end():
         assert source.count(call) == 1, call
     assert source.index('"at-ask"') < source.index("delivered_within_limit")
     assert source.index("delivered_within_limit") < source.index('"at-end"')
+
+
+# --- the two-witness pass rule (issue 1142, Task 8) ----------------------------------------------
+
+GOOD_ROW = {
+    "delivery": "delivered",
+    "receipt": "rcpt_1",
+    "delivered_at": "2026-12-02T10:00:10Z",
+    "resolution": "pending",
+}
+
+
+class PassSuite:
+    """The parts of a Suite the pass rule uses: a real transcript file and a real ledger file."""
+
+    def __init__(
+        self, tmp_path, records, rows=None, stand_in=True, on_pass=None, exit_code=0
+    ):
+        self.work = tmp_path / "work"
+        self.work.mkdir(exist_ok=True)
+        self.path = write_transcript(tmp_path / "coord.jsonl", records)
+        asks = {ask: dict(row, ask_id=ask) for ask, row in (rows or {}).items()}
+        (self.work / "asks.json").write_text(json.dumps({"version": 1, "asks": asks}))
+        self.stand_in = stand_in
+        self.on_pass, self.exit_code = on_pass, exit_code
+        self.shown, self.passes = [], 0
+
+    def wait_relay(
+        self, ask_id
+    ):  # the real wait would take 720 s: one look at the transcript
+        return timing.first_relay(timing.check_scan(self.path), ask_id)
+
+    def coordinator_transcript(self):
+        return self.path
+
+    def print_relay(self, message, emit=print, notes=None):
+        self.shown.append(message.body)
+        if notes is not None:
+            notes["relay_message"] = message.body
+
+    def relay_pass(self):
+        self.passes += 1
+        if self.on_pass:
+            self.on_pass(self)
+        return self.exit_code, ""
+
+    def set_row(self, ask_id, **fields):
+        path = self.work / "asks.json"
+        data = json.loads(path.read_text())
+        data["asks"][ask_id].update(fields)
+        path.write_text(json.dumps(data))
+
+
+def relay_records(*messages, delivery="delivery_1"):
+    """`(seconds, relay_message dicts)` pairs as one check call each."""
+    records = []
+    for index, (seconds, body_messages) in enumerate(messages):
+        text = check_text(body_messages, delivery=f"{delivery}_{index}")
+        records += check_records(seconds, f"t{index}", text)
+    return records
+
+
+def sub(tmp_path, name):
+    folder = tmp_path / name
+    folder.mkdir()
+    return folder
+
+
+def one_message(seconds=60, msg_id="msg_1"):
+    return relay_records((seconds, [relay_message(msg_id=msg_id)]))
+
+
+def run_rule(tmp_path, records, rows, ask_time=None, **fields):
+    from tests.paid import test_terminal_asks_real as real
+
+    suite = PassSuite(tmp_path, records, rows, **fields)
+    notes: dict = {}
+    real.delivered_within_limit(suite, ask_time or when(0), ASK, notes)
+    return suite, notes
+
+
+def fails(tmp_path, records, rows, match, ask_time=None, **fields):
+    from tests.paid import test_terminal_asks_real as real
+
+    suite = PassSuite(tmp_path, records, rows, **fields)
+    notes: dict = {}
+    with pytest.raises(AssertionError, match=match) as failed:
+        real.delivered_within_limit(suite, ask_time or when(0), ASK, notes)
+    assert suite.shown == [], "a failed row must show no relay body"
+    return str(failed.value), notes
+
+
+def test_a_message_at_the_limit_with_its_ledger_row_passes_and_is_shown_once(tmp_path):
+    suite, notes = run_rule(tmp_path, one_message(600), {ASK: GOOD_ROW})
+    assert len(suite.shown) == 1 and suite.shown[0].startswith(f"[ASK-RELAY] {ASK}")
+    assert notes["delivery_seconds"] == 600 and notes["limit_seconds"] == 600
+    assert notes["mailbox_seconds"] == 600 and notes["relay_message_ids"] == ["msg_1"]
+    assert notes["unparsed_check_results"] == 0 and notes["rejected_check_results"] == 0
+    assert notes["unacked_delivery"] == ["delivery_1_0"]
+    assert notes["unacked_delivery_label"] == "not observed in capture"
+    assert notes["relay_first_appearance_replayed"] is False
+    assert notes["relay_message"] == suite.shown[0] and notes["later_pass"] == "checked"
+
+
+def test_a_message_over_the_limit_or_before_the_ask_fails(tmp_path):
+    over = timedelta(milliseconds=500)  # 600.5 s
+    fails(
+        tmp_path, one_message(600), {ASK: GOOD_ROW}, "arrived 600.5 s", when(0) - over
+    )
+    fails(tmp_path, one_message(60), {ASK: GOOD_ROW}, "arrived -60.0 s", when(120))
+
+
+def test_a_message_with_no_time_and_an_unreadable_transcript_fail(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    suite = PassSuite(tmp_path, one_message(60), {ASK: GOOD_ROW})
+    suite.wait_relay = lambda ask_id: dataclasses.replace(
+        timing.first_relay(timing.check_scan(suite.path), ask_id), time=None
+    )
+    with pytest.raises(AssertionError, match="arrived None s"):
+        real.delivered_within_limit(suite, when(0), ASK, {})
+    assert suite.shown == []
+    gone = PassSuite(sub(tmp_path, "gone"), [], {ASK: GOOD_ROW})
+    gone.path = tmp_path / "does-not-exist.jsonl"
+    notes: dict = {}
+    with pytest.raises(AssertionError, match="no relay message") as failed:
+        real.delivered_within_limit(gone, when(0), ASK, notes)
+    text = str(failed.value)
+    assert "mailbox seconds none" in text and "'delivered'" in text
+    assert "1 unparsed check results" in text and notes["mailbox_seconds"] is None
+    assert gone.shown == []
+
+
+def test_a_valid_message_passes_with_no_assistant_text_and_an_echo_alone_fails(
+    tmp_path,
+):
+    suite, _ = run_rule(tmp_path, one_message(60), {ASK: GOOD_ROW})
+    assert len(suite.shown) == 1  # the transcript holds no assistant text at all
+    echo = [assistant(at(60), f"[ASK-RELAY] {ASK}\nA or B?", "u1")]
+    _, notes = fails(sub(tmp_path, "echo"), echo, {ASK: GOOD_ROW}, "no relay message")
+    assert notes["mailbox_seconds"] is None
+
+
+def test_one_witness_is_never_enough_and_the_text_names_the_ledger_delivery(tmp_path):
+    only_row = dict(GOOD_ROW, delivery="uncertain")
+    text, _ = fails(
+        tmp_path, [], {ASK: only_row}, "no relay message"
+    )  # ledger, no message
+    assert "'uncertain'" in text
+    bad_rows = {
+        "no row": ({}, "{}"),
+        "not delivered": ({ASK: dict(GOOD_ROW, delivery="open")}, "'delivery': 'open'"),
+        "empty receipt": ({ASK: dict(GOOD_ROW, receipt="")}, "'receipt': ''"),
+        "duplicate possible": (
+            {ASK: dict(GOOD_ROW, duplicate_possible=True)},
+            "'duplicate_possible': True",
+        ),
+    }
+    for name, (rows, shown_text) in bad_rows.items():
+        folder = sub(tmp_path, name.replace(" ", "-"))
+        text, _ = fails(folder, one_message(60), rows, "does not show a clean delivery")
+        assert shown_text in text, name
+
+
+def test_two_distinct_ids_fail_and_a_replay_of_one_id_counts_once(tmp_path):
+    two = relay_records(
+        (60, [relay_message(msg_id="m1")]), (120, [relay_message(msg_id="m2")])
+    )
+    text, notes = fails(tmp_path, two, {ASK: GOOD_ROW}, "relayed more than once")
+    assert notes["relay_message_ids"] == ["m1", "m2"]
+    replay = relay_records(
+        (60, [relay_message(msg_id="m1")]), (180, [relay_message(msg_id="m1")])
+    )
+    suite, notes = run_rule(sub(tmp_path, "replay"), replay, {ASK: GOOD_ROW})
+    assert len(suite.shown) == 1 and notes["relay_message_ids"] == ["m1"]
+    assert notes["delivery_seconds"] == 60  # the earliest delivery is the one measured
+
+
+def test_a_relay_message_without_an_id_is_unverified_alone_or_beside_a_valid_one(
+    tmp_path,
+):
+    lone = relay_records((60, [relay_message(msg_id=None)]))
+    fails(
+        tmp_path,
+        lone,
+        {ASK: GOOD_ROW},
+        "unverified evidence: a relay message has no id",
+    )
+    mixed = relay_records(
+        (60, [relay_message(msg_id="m1")]), (120, [relay_message(msg_id=None)])
+    )
+    fails(
+        sub(tmp_path, "mixed"),
+        mixed,
+        {ASK: GOOD_ROW},
+        "unverified evidence: a relay message has no id",
+    )
+
+
+def test_the_later_pass_leaves_the_row_alone_in_the_stand_in_case(tmp_path):
+    suite, notes = run_rule(tmp_path, one_message(60), {ASK: GOOD_ROW})
+    assert suite.passes == 1 and notes["later_pass"] == "checked"
+    skipped, notes = run_rule(
+        sub(tmp_path, "c5"), one_message(60), {ASK: GOOD_ROW}, stand_in=False
+    )
+    assert skipped.passes == 0 and notes["later_pass"] == "not exercised in C5"
+    assert len(skipped.shown) == 1
+
+
+@pytest.mark.parametrize(
+    "change, exit_code, match",
+    [
+        ({"receipt": "rcpt_2"}, 0, "changed the receipt"),
+        (
+            {"delivered_at": "2026-12-02T10:09:00Z"},
+            0,
+            "changed the receipt or the delivery",
+        ),
+        ({"duplicate_possible": True}, 0, "sent a duplicate"),
+        ({}, 1, "exited 1"),
+    ],
+    ids=["receipt", "delivered_at", "duplicate", "exit-code"],
+)
+def test_a_later_pass_that_changes_the_row_or_fails_fails_the_case(
+    tmp_path, change, exit_code, match
+):
+    from tests.paid import test_terminal_asks_real as real
+
+    suite = PassSuite(
+        tmp_path,
+        one_message(60),
+        {ASK: GOOD_ROW},
+        on_pass=lambda s: s.set_row(ASK, **change),
+        exit_code=exit_code,
+    )
+    with pytest.raises(AssertionError, match=match):
+        real.delivered_within_limit(suite, when(0), ASK, {})
+
+
+def test_two_asks_in_one_case_each_keep_their_own_message_time_and_row(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    second = "ask1:sid:rec:u2#0"
+    records = relay_records(
+        (60, [relay_message(ASK, msg_id="m1")]),
+        (200, [relay_message(second, msg_id="m2")]),
+    )
+    suite = PassSuite(tmp_path, records, {ASK: GOOD_ROW, second: GOOD_ROW})
+    notes: dict = {}
+    real.delivered_within_limit(suite, when(0), ASK, notes.setdefault(ASK, {}))
+    real.delivered_within_limit(suite, when(100), second, notes.setdefault(second, {}))
+    assert (
+        notes[ASK]["delivery_seconds"] == 60
+        and notes[second]["delivery_seconds"] == 100
+    )
+    assert notes[ASK]["relay_message_ids"] == ["m1"]
+    assert notes[second]["relay_message_ids"] == ["m2"]
+    assert notes[ASK]["relay_message"].startswith(f"[ASK-RELAY] {ASK}")
+    assert notes[second]["relay_message"].startswith(f"[ASK-RELAY] {second}")
+    assert len(suite.shown) == 2 and suite.shown[0] != suite.shown[1]
+
+
+def test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone():
+    from tests.paid import test_terminal_asks_real as real
+
+    assert "coordinator's mailbox" in real.__doc__
+    assert "not that a person saw it" in real.__doc__
+    source = inspect.getsource(real)
+    assert "coordinator_tail" not in source and "TAIL_LINES" not in source
+    assert "assistant_text_tail" not in source
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 8e2486f1d..93a335e0d 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -1,5 +1,12 @@
 """The real paid suite for terminal asks (issue 980). Seven cases: pilot C0, then C1 to C6.
 
+What a pass proves (issue 1142): the suite proves that the real relay path delivers the exact
+ask body, first line ``[ASK-RELAY] <ask id>``, once to the Run coordinator's mailbox within 10
+minutes of the ask, and that the harness prints the received body. It proves arrival in the
+coordinator's mailbox, not that a person saw it. That step is the coordinator's per-type rule
+(``WORKER-CONTRACT.md:131``), and a mailbox alone is not an owner-visible relay
+(``WORKER-CONTRACT.md:141``). This suite does not test that leg.
+
 Every test carries ``paid_real``: without BOTH ``--paid-run`` and ``IRONCLAUDE_PAID_RUN=1`` pytest
 skips it, and a dry ``--collect-only`` lists all seven whatever the switches are. A paid run starts
 real Claude sessions through Orca (see ``harness.py``) and stops at the first harness error, any
@@ -109,33 +116,62 @@ def rows_of(suite: Suite, session_id: str) -> list[dict]:
 def delivered_within_limit(
     suite: Suite, ask_time: datetime, ask_id: str, notes: dict
 ) -> None:
-    printed = suite.wait_relay(ask_id)
-    arrived = timing.mailbox_arrival(suite.coordinator_transcript(), ask_id)
-    # the message reaching the coordinator's mailbox is recorded separately from the owner-visible
-    # `[ASK-RELAY]` line: the case passes only on the printed line
+    """The two-witness pass rule: the relay message the coordinator received and the ledger row.
+
+    A message without its row fails, and so does a row without its message. The body is shown
+    (``suite.print_relay``) only after both witnesses passed."""
+    message = suite.wait_relay(ask_id)
+    scan = timing.check_scan(suite.coordinator_transcript())
+    sent = timing.relay_messages(scan, ask_id)
+    ids = timing.distinct_relay_ids(scan, ask_id)
+    row = ledger(suite).get(ask_id) or {}
+    arrived = getattr(message, "time", None)
     notes["mailbox_seconds"] = (
-        None if arrived is None else (arrived - ask_time).total_seconds()
+        (arrived - ask_time).total_seconds() if isinstance(arrived, datetime) else None
+    )
+    notes["relay_message_ids"] = sorted(ids)
+    notes["unparsed_check_results"] = scan.unparsed_results
+    notes["rejected_check_results"] = scan.rejected_results
+    notes["unacked_delivery"] = list(timing.unacked_deliveries(scan))
+    notes["unacked_delivery_label"] = "not observed in capture"
+    notes["relay_first_appearance_replayed"] = getattr(message, "replayed", None)
+    assert message is not None, (
+        f"no relay message for {ask_id} in the coordinator's mailbox within the limit and "
+        f"grace: mailbox seconds none; ledger delivery {row.get('delivery')!r}; "
+        f"{scan.unparsed_results} unparsed check results"
+    )
+    assert all(m.message_id for m in sent), (
+        "unverified evidence: a relay message has no id"
     )
-    tail = [] if printed else timing.assistant_text_tail(suite.coordinator_transcript())
-    if not printed:
-        # what the coordinator printed instead of the relay line (issue 1118); the pass rule is
-        # unchanged and the wait is still the full limit plus grace
-        notes["coordinator_tail"] = tail
-    assert printed, (
-        f"no [ASK-RELAY] line for {ask_id} within the limit and grace "
-        f"(mailbox arrival {notes['mailbox_seconds']} s); the coordinator's last "
-        f"{len(tail)} text lines: " + (" | ".join(tail) if tail else "(none)")
+    seconds = (
+        (arrived - ask_time).total_seconds() if isinstance(arrived, datetime) else None
     )
-    seconds = timing.delivery_seconds(ask_time, suite.coordinator_transcript(), ask_id)
     notes.update(
         ask_id=ask_id, delivery_seconds=seconds, limit_seconds=DELIVERY_LIMIT_S
     )
-    assert seconds is not None and seconds <= DELIVERY_LIMIT_S, (
-        f"delivered after {seconds} s"
+    assert seconds is not None and 0 <= seconds <= DELIVERY_LIMIT_S, (
+        f"the relay message arrived {seconds} s after the ask (limit {DELIVERY_LIMIT_S} s); "
+        f"ledger delivery {row.get('delivery')!r}"
     )
-    assert timing.relay_count(suite.coordinator_transcript(), ask_id) == 1, (
-        "relayed more than once"
+    assert len(ids) == 1, f"relayed more than once: {sorted(ids)}"
+    assert (
+        row.get("delivery") == "delivered"
+        and row.get("receipt")
+        and not row.get("duplicate_possible")
+    ), f"the ledger row does not show a clean delivery: {row}"
+    suite.print_relay(message, notes=notes)
+    if not suite.stand_in:
+        notes["later_pass"] = "not exercised in C5"
+        return
+    before = (row.get("receipt"), row.get("delivered_at"))
+    code, _ = suite.relay_pass()
+    assert code == 0, f"the later relay pass exited {code}"
+    after = ledger(suite).get(ask_id) or {}
+    assert (after.get("receipt"), after.get("delivered_at")) == before, (
+        "a later relay pass changed the receipt or the delivery time"
     )
+    assert not after.get("duplicate_possible"), "a later relay pass sent a duplicate"
+    notes["later_pass"] = "checked"
 
 
 def marker_worker(suite: Suite, name: str, notes: dict, worker=None):


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): delivered_within_limit callers: C1, C2, C4, C5, C6 test functions in tests/paid/test_terminal_asks_real.py (signature unchanged). The rule calls Suite.wait_relay and Suite.print_relay (Task 6), Suite.relay_pass and Suite.stand_in. Not yet changed (later tasks): C2 still reads timing.relay_text, C4 push_seen/relay_count, C5 relay_count, C3 suggestion_relayed. timing.assistant_text_tail and TAIL_LINES still exist in timing.py (Task 14 removes them); the paid module no longer imports or uses them. The old test test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail was replaced by the PassSuite tests; the stub_message helper is still used by the print_relay tests. Reading choices: 'a missing time' is tested by a stub wait_relay returning a message whose time is None; the ledger-delivery value is put in the text of each ledger and timing failure. print_relay is called as suite.print_relay(message, notes=notes) so notes['relay_message'] is set.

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
