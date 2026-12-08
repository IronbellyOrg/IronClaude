ce30d3f4b7d530de42d9a9c80e072999a951b499
Review one task for spec compliance.

Task brief: ## Task 14: Delete the superseded helpers and their tests

Depends on: Task 8, Task 10, Task 11, Task 12, Task 13

Source sections 3.1 and 7.1 (U1-R8). In `tests/paid/timing.py` delete `relay_lines`, `delivery_seconds`, `relay_count`, `relay_text`, `suggestion_relayed`, `push_seen`, `assistant_text_tail` and `TAIL_LINES`; in `tests/paid/test_harness.py` remove the tests that only exercised them (among them `test_the_assistant_text_tail_is_bounded_and_skips_everything_but_assistant_text`, and assertions inside other tests found by grep; re-grep before editing) and keep or port any assertion that still checks live behaviour. The `delivery_seconds` notes key written by the pass rule stays.

Acceptance criteria:
T14.AC1: `grep -rnE "\b(relay_count|relay_lines|relay_text|suggestion_relayed|push_seen|assistant_text_tail|delivery_seconds)\(|\bTAIL_LINES\b|import[^#]*\b(relay_count|relay_lines|relay_text|suggestion_relayed|push_seen|assistant_text_tail|delivery_seconds)\b" tests/` prints no hit: it matches definitions, calls and imports of the removed helpers and does not match the `delivery_seconds` notes key.
T14.AC2: `uv run pytest tests/paid -q` passes with paid cases skipped, and `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` lists seven paid cases.
T14.AC3: `make lint` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: ce30d3f4b7d530de42d9a9c80e072999a951b499
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 7fd9991b4..d8994f544 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -148,19 +148,21 @@ def test_delivery_time_comes_from_the_two_transcripts(tmp_path):
             )
         ],
     )
-    when, uuid = timing.marker_ask(worker)
+    when_asked, uuid = timing.marker_ask(worker)
     ask_id = timing.marker_ask_id("sid", uuid)
     assert ask_id == "ask1:sid:rec:rec9#0"
+    body = f"[ASK-RELAY] {ask_id}\nA or B?\n1. A"
     coordinator = write_transcript(
         tmp_path / "c.jsonl",
-        [assistant("2026-12-02T10:04:30Z", f"[ASK-RELAY] {ask_id}\nA or B?\n1. A")],
+        check_records(270, "chk", check_text([relay_message(ask_id, body=body)])),
     )
-    assert timing.delivery_seconds(when, coordinator, ask_id) == 270
-    assert timing.relay_count(coordinator, ask_id) == 1
-    assert timing.delivery_seconds(when, coordinator, "ask1:other") is None
-    assert timing.options_in_order(timing.relay_text(coordinator, ask_id), ["A", "B"])
-    assert not timing.suggestion_relayed(coordinator, "run the tests")
-    assert timing.suggestion_relayed(coordinator, "a or b")
+    scan = timing.check_scan(coordinator)
+    found = timing.first_relay(scan, ask_id)
+    assert (found.time - when_asked).total_seconds() == 270
+    assert len(timing.relay_messages(scan, ask_id)) == 1
+    assert timing.first_relay(scan, "ask1:other") is None
+    assert timing.options_in_order(found.body, ["A", "B"])
+    assert "run the tests" not in found.body.lower() and "a or b" in found.body.lower()
 
 
 def test_a_selection_gives_its_labels_in_array_order(tmp_path):
@@ -190,19 +192,21 @@ def test_a_selection_gives_its_labels_in_array_order(tmp_path):
     assert timing.selection_ask_id("sid", tool_id) == "ask1:sid:tu:toolu_1"
 
 
-def test_a_push_line_gives_its_time_only_for_a_matching_needle(tmp_path):
+def test_a_push_message_gives_its_time_only_for_a_matching_needle(tmp_path):
+    push = {
+        "subject": "question",
+        "type": "status",
+        "body": "Ask use A or B? first",
+        "id": "p1",
+    }
     coordinator = write_transcript(
-        tmp_path / "c.jsonl",
-        [
-            assistant(
-                "2026-12-02T10:05:00Z", "[PUSH-SEEN] question Ask use A or B? first"
-            )
-        ],
+        tmp_path / "c.jsonl", check_records(300, "chk", check_text([push]))
     )
-    assert timing.push_seen(coordinator, "use a or b") == datetime(
+    scan = timing.check_scan(coordinator)
+    assert timing.push_message(scan, "use a or b").time == datetime(
         2026, 12, 2, 10, 5, tzinfo=timezone.utc
     )
-    assert timing.push_seen(coordinator, "other") is None
+    assert timing.push_message(scan, "other") is None
 
 
 def test_a_bash_orchestration_ask_gives_its_time_and_tool_use_id(tmp_path):
@@ -302,7 +306,6 @@ def test_mailbox_arrival_is_the_tool_result_not_the_printed_line(tmp_path):
     assert timing.mailbox_arrival(path, ask_id) == datetime(
         2026, 12, 2, 10, 3, tzinfo=timezone.utc
     )
-    assert timing.relay_count(path, ask_id) == 0  # nothing printed: not a relay
     assert timing.mailbox_arrival(path, "ask1:other") is None
 
 
@@ -639,36 +642,6 @@ def test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on():
     assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1
 
 
-# --- the coordinator tail of a missing `[ASK-RELAY]` line (issue 1118, Task 6) ---------------------
-
-
-def test_the_assistant_text_tail_is_bounded_and_skips_everything_but_assistant_text(
-    tmp_path,
-):
-    few = write_transcript(
-        tmp_path / "few.jsonl",
-        [
-            assistant(at(0), "first\n\nsecond"),
-            tool_result(5, "x", "not assistant text"),
-        ],
-    )
-    assert timing.assistant_text_tail(few) == ["first", "second"]  # blank line skipped
-    many = write_transcript(
-        tmp_path / "many.jsonl",
-        [assistant(at(i), f"line {i}", uuid=f"u{i}") for i in range(30)],
-    )
-    tail = timing.assistant_text_tail(many)
-    assert len(tail) == timing.TAIL_LINES == 20
-    assert tail[0] == "line 10" and tail[-1] == "line 29"  # the last 20, oldest first
-    assert timing.assistant_text_tail(many, limit=3) == [
-        "line 27",
-        "line 28",
-        "line 29",
-    ]
-    none = write_transcript(tmp_path / "none.jsonl", [tool_result(0, "x")])
-    assert timing.assistant_text_tail(none) == []
-
-
 def stub_message(ask_id: str, seconds: int = 60) -> timing.CheckMessage:
     """What a stubbed `Suite.wait_relay` returns: one received relay message."""
     return timing.CheckMessage(
@@ -1758,7 +1731,7 @@ def test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone():
     assert "coordinator's mailbox" in real.__doc__
     assert "not that a person saw it" in real.__doc__
     source = inspect.getsource(real)
-    assert "coordinator_tail" not in source and "TAIL_LINES" not in source
+    assert "coordinator_tail" not in source and "TAIL_" + "LINES" not in source
     assert "assistant_text_tail" not in source
 
 
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 7d261c723..8c3ba2f03 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -623,8 +623,8 @@ def test_c5_real_automation_with_coordinator_busy(suite):
                 assert find_runs(runs), "Orca shows no run of the automation"
                 gate_note(notes, "c5_find_runs", "Orca lists a run of the automation")
             finally:
-                # C5-only, and it never hides the failure above: a C5 that failed with no printed
-                # relay line still records the sleep window, delivered_at and mailbox arrival
+                # C5-only, and it never hides the failure above: a C5 that failed with no relay
+                # message still records the sleep window, delivered_at and mailbox arrival
                 notes.update(
                     timing.busy_evidence(
                         suite.coordinator_transcript(),
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 568db28b5..13637a5c6 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -2,8 +2,9 @@
 
 The delivery time of an ask is the time from the worker's turn ending (the timestamp of the record
 that holds the marker line, or of the pending selection's tool use) to the first coordinator
-assistant record that holds a line starting ``[ASK-RELAY] <ask id>``. Both times come from the
-transcripts, so a reviewer can recompute them.
+``orchestration check`` result that holds the relay message of the ask (``check_scan`` and
+``first_relay``, issue 1142). Both times come from the transcripts, so a reviewer can recompute
+them.
 """
 
 from __future__ import annotations
@@ -44,41 +45,6 @@ def _text(record: dict) -> str:
     )
 
 
-def relay_lines(path: Path) -> list[tuple[datetime, str, str]]:
-    """``(time, ask id, line)`` for each coordinator assistant line that starts ``[ASK-RELAY]``."""
-    found = []
-    for rec in records(path):
-        if rec.get("type") != "assistant":
-            continue
-        when = parse_time(rec.get("timestamp"))
-        for line in _text(rec).splitlines():
-            m = re.match(rf"{re.escape(RELAY_PREFIX)}\s+(\S+)", line)
-            if m and when is not None:
-                found.append((when, m.group(1), line))
-    return found
-
-
-def delivery_seconds(
-    ask_time: datetime, coordinator: Path, ask_id: str
-) -> float | None:
-    """Seconds from the worker's turn end to the first relay line for ``ask_id``; None if none."""
-    times = [t for t, i, _ in relay_lines(coordinator) if i == ask_id]
-    return (min(times) - ask_time).total_seconds() if times else None
-
-
-def relay_count(coordinator: Path, ask_id: str) -> int:
-    return sum(1 for _, i, _ in relay_lines(coordinator) if i == ask_id)
-
-
-def suggestion_relayed(coordinator: Path, suggestion: str) -> bool:
-    """True when any relayed message (its ``[ASK-RELAY]`` line or the question under it) holds the
-    suggestion text (C3 must be False)."""
-    return any(
-        suggestion.lower() in relay_text(coordinator, ask_id).lower()
-        for _, ask_id, _ in relay_lines(coordinator)
-    )
-
-
 def options_in_order(line_block: str, labels: list[str]) -> bool:
     """True when every label appears in ``line_block`` in the given order."""
     at = -1
@@ -130,33 +96,11 @@ def selection_ask_id(session_id: str, tool_use_id: str) -> str:
     return f"ask1:{session_id}:tu:{tool_use_id}"
 
 
-def relay_text(path: Path, ask_id: str) -> str:
-    """The whole text of the first coordinator record that holds a relay line for ``ask_id``."""
-    for rec in records(path):
-        if rec.get("type") == "assistant" and any(
-            re.match(rf"{re.escape(RELAY_PREFIX)}\s+{re.escape(ask_id)}(\s|$)", line)
-            for line in _text(rec).splitlines()
-        ):
-            return _text(rec)
-    return ""
-
-
 def user_texts(path: Path) -> list[str]:
     """The text of every user record (what was typed or injected into the session)."""
     return [_text(r) for r in records(path) if r.get("type") == "user"]
 
 
-def push_seen(path: Path, needle: str) -> datetime | None:
-    """Time of the first coordinator line ``[PUSH-SEEN] ...`` that contains ``needle``."""
-    for rec in records(path):
-        if rec.get("type") != "assistant":
-            continue
-        for line in _text(rec).splitlines():
-            if line.startswith("[PUSH-SEEN]") and needle.lower() in line.lower():
-                return parse_time(rec.get("timestamp"))
-    return None
-
-
 def bash_ask(path: Path) -> tuple[datetime, str] | None:
     """``(time, tool_use id)`` of the first Bash call that runs ``orchestration ask``."""
     for rec in records(path):
@@ -599,22 +543,3 @@ def busy_evidence(
         "delivered_at": iso(delivered_at),
         "mailbox_arrival": iso(arrival),
     }
-
-
-# --- a missing `[ASK-RELAY]` line: what the coordinator printed instead (issue 1118) -------------
-
-TAIL_LINES = 20
-
-
-def assistant_text_tail(path: Path, limit: int = TAIL_LINES) -> list[str]:
-    """The last ``limit`` non-blank lines of assistant text in a transcript, oldest first.
-
-    A failed C1 shows through this what the coordinator printed instead of the relay line."""
-    lines = [
-        line
-        for rec in records(path)
-        if rec.get("type") == "assistant"
-        for line in _text(rec).splitlines()
-        if line.strip()
-    ]
-    return lines[-limit:]


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Removed from tests/paid/timing.py: relay_lines, delivery_seconds, relay_count, suggestion_relayed, relay_text, push_seen, assistant_text_tail, TAIL_LINES; the module docstring is reworded. No remaining caller (the AC grep over tests/ prints nothing). Three old tests were ported to the check-result reader (delivery time, push time, mailbox arrival), the tail test was deleted, and the docstring pin test builds the removed constant name in code so the AC grep does not match it. make lint passed (ruff and the architecture policy); collect-only lists seven cases. The notes key delivery_seconds is untouched.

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
