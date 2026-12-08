53084c34ef6686d3309089f6eedc318239860b2b
Review one task for spec compliance.

Task brief: ## Task 10: Rewire C2 to read the parsed message

Depends on: Task 8

Source section 3.2 (U1-R5). In `test_c2_selection_ask` of `tests/paid/test_terminal_asks_real.py` take the option order check from `message.body` of the first relay instead of the printed reply; `options_in_order` in `tests/paid/timing.py` stays unchanged.

Acceptance criteria:
T10.AC1: A free two-message fixture checks that option order is read from the first relay message body and none of the second ask's labels leak in.
T10.AC2: `uv run pytest tests/paid -q` passes and `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` still lists the case.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 53084c34ef6686d3309089f6eedc318239860b2b
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index ffac12362..ba1755961 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1889,3 +1889,50 @@ def test_the_ticker_relays_nothing_while_the_stand_in_is_off_and_again_after(
     finally:
         suite._stop.set()
         ticker.join(timeout=2)
+
+
+# --- C2 reads the option order from the first relay message (issue 1142, Task 10) ----------------
+
+
+def test_c2_reads_the_option_order_from_the_first_relay_message_body_only(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    other = "ask1:sid:rec:u2#0"
+    labels = ["Red", "Green", "Blue"]
+
+    def body(ask, text):
+        return relay_message(
+            ask, msg_id=f"m-{ask[-4:]}", body=f"[ASK-RELAY] {ask}\n{text}"
+        )
+
+    path = check_file(
+        tmp_path,
+        # the first ask's message misses `Blue`; the second ask's message holds all three labels
+        (60, "t1", check_text([body(ASK, "1. Red 2. Green")])),
+        (
+            120,
+            "t2",
+            check_text([body(other, "1. Red 2. Green 3. Blue")], delivery="d2"),
+        ),
+    )
+    assert real.relay_options_in_order(path, other, labels) is True
+    assert (
+        real.relay_options_in_order(path, ASK, labels) is False
+    )  # no leak from `other`
+    assert real.relay_options_in_order(path, ASK, labels[:2]) is True
+    reverse = check_file(
+        tmp_path,
+        (60, "t1", check_text([body(ASK, "Blue Green Red")])),
+        (90, "t2", check_text([body(ASK, "Red Green Blue")], delivery="d2")),
+        name="r.jsonl",
+    )
+    # the FIRST relay message decides, a later one with another order does not
+    assert real.relay_options_in_order(reverse, ASK, labels) is False
+    assert real.relay_options_in_order(reverse, "ask1:missing#0", labels) is False
+
+
+def test_c2_no_longer_reads_the_reply_text():
+    from tests.paid import test_terminal_asks_real as real
+
+    source = inspect.getsource(real.test_c2_selection_ask)
+    assert "relay_options_in_order(" in source and "relay_text" not in source
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 42f353f1b..672f582b2 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -357,6 +357,13 @@ def test_c1_marker_ask_without_dispatch(suite):
         )
 
 
+def relay_options_in_order(path: Path, ask_id: str, labels: list[str]) -> bool:
+    """True when the labels stand in order in the body of the FIRST relay message of ``ask_id``
+    (the received message, never another ask's text)."""
+    message = timing.first_relay(timing.check_scan(path), ask_id)
+    return message is not None and timing.options_in_order(message.body, labels)
+
+
 def test_c2_selection_ask(suite):
     """C2: one `tu:` row, the three labels in array order, still pending after delivery."""
     with case(suite, "C2") as notes:
@@ -368,9 +375,8 @@ def test_c2_selection_ask(suite):
         ask_id = timing.selection_ask_id(worker.session_id, tool_use_id)
         assert labels == ["Red", "Green", "Blue"], f"unexpected labels {labels}"
         delivered_within_limit(suite, when, ask_id, notes)
-        block = timing.relay_text(suite.coordinator_transcript(), ask_id)
-        assert timing.options_in_order(block, labels), (
-            "labels out of order in the relayed text"
+        assert relay_options_in_order(suite.coordinator_transcript(), ask_id, labels), (
+            "labels out of order in the relayed message body"
         )
         rows = rows_of(suite, worker.session_id)
         assert len(rows) == 1 and rows[0]["resolution"] == "pending", rows


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): New name relay_options_in_order in tests/paid/test_terminal_asks_real.py, used by test_c2_selection_ask only. timing.options_in_order and timing.relay_text are unchanged; relay_text is still defined in timing.py and used by timing.suggestion_relayed (C3, Task 11 removes that use) and tests. collect-only output lists all seven cases (checked).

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
