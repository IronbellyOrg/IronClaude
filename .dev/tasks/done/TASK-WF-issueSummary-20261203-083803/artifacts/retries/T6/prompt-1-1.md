d0c1c04b3825d9406a3863d7e8026c3b42928af2
Review one task for spec compliance.

Task brief: Task T6 (Task 6). Section of the plan:

## Task 6: Show the coordinator's reply when the `[ASK-RELAY]` line is missing

Depends on: Task 5

In `tests/paid/test_terminal_asks_real.py`, `delivered_within_limit` (about lines 108-121) already fails when `suite.wait_relay` finds no printed line and records the mailbox arrival separately. Add to its failure message, and to `notes`, the last assistant text lines of the coordinator transcript (a bounded tail of 20 lines through the existing `timing.records` and `timing._text` readers, held in a small helper in `tests/paid/timing.py`), so a failed C1 shows what the coordinator printed instead of the relay line. The pass rule does not change: the case passes only on the printed line, and the wait is still the full 720 s (`wait_relay`); only the failure message is richer.

Add a unit test in `tests/paid/test_harness.py` for the tail helper (fewer lines than the bound, more lines than the bound, no assistant text).

Acceptance criteria:
T6.AC1: `uv run pytest tests/paid/test_harness.py -v` passes with the three tail cases.
T6.AC2: A transcript with a mailbox arrival and no printed `[ASK-RELAY]` line still fails `delivered_within_limit`; the test shows the failure text holds the tail.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: d0c1c04b3825d9406a3863d7e8026c3b42928af2
Diff against the start snapshot: diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 8b591bc44..350512816 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -629,3 +629,82 @@ def test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on():
     assert brief.index("very first characters") < brief.index("--ack")
     # the suite launches the coordinator with this constant, unchanged
     assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1
+
+
+# --- the coordinator tail of a missing `[ASK-RELAY]` line (issue 1118, Task 6) ---------------------
+
+
+def test_the_assistant_text_tail_is_bounded_and_skips_everything_but_assistant_text(
+    tmp_path,
+):
+    few = write_transcript(
+        tmp_path / "few.jsonl",
+        [
+            assistant(at(0), "first\n\nsecond"),
+            tool_result(5, "x", "not assistant text"),
+        ],
+    )
+    assert timing.assistant_text_tail(few) == ["first", "second"]  # blank line skipped
+    many = write_transcript(
+        tmp_path / "many.jsonl",
+        [assistant(at(i), f"line {i}", uuid=f"u{i}") for i in range(30)],
+    )
+    tail = timing.assistant_text_tail(many)
+    assert len(tail) == timing.TAIL_LINES == 20
+    assert tail[0] == "line 10" and tail[-1] == "line 29"  # the last 20, oldest first
+    assert timing.assistant_text_tail(many, limit=3) == [
+        "line 27",
+        "line 28",
+        "line 29",
+    ]
+    none = write_transcript(tmp_path / "none.jsonl", [tool_result(0, "x")])
+    assert timing.assistant_text_tail(none) == []
+
+
+def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail(
+    tmp_path,
+):
+    """C1 as it failed: the message reached the mailbox, the coordinator never printed the line."""
+    from tests.paid import test_terminal_asks_real as real
+
+    path = write_transcript(
+        tmp_path / "c.jsonl",
+        [
+            tool_result(300, "chk", f"Ask relay {ASK}"),
+            assistant(at(301), "I read the message and summarised it for you.", "u1"),
+        ],
+    )
+
+    class Stub:  # the suite's two methods the check uses; the real wait would take 720 s
+        def wait_relay(self, ask_id):
+            return False
+
+        def coordinator_transcript(self):
+            return path
+
+    notes: dict = {}
+    with pytest.raises(AssertionError) as failed:
+        real.delivered_within_limit(Stub(), when(0), ASK, notes)
+    text = str(failed.value)
+    assert f"no [ASK-RELAY] line for {ASK}" in text
+    assert "mailbox arrival 300.0 s" in text  # the arrival is still recorded
+    assert "I read the message and summarised it for you." in text  # the tail
+    assert notes["coordinator_tail"] == [
+        "I read the message and summarised it for you."
+    ]
+    assert notes["mailbox_seconds"] == 300.0
+    # a printed line passes the first check: the pass rule is unchanged
+    ok = write_transcript(
+        tmp_path / "ok.jsonl", [assistant(at(60), f"[ASK-RELAY] {ASK}\nA or B?")]
+    )
+
+    class Printed(Stub):
+        def wait_relay(self, ask_id):
+            return True
+
+        def coordinator_transcript(self):
+            return ok
+
+    done: dict = {}
+    real.delivered_within_limit(Printed(), when(0), ASK, done)
+    assert "coordinator_tail" not in done and done["delivery_seconds"] == 60
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 1bfef19b8..b93a5c426 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -115,9 +115,15 @@ def delivered_within_limit(
     notes["mailbox_seconds"] = (
         None if arrived is None else (arrived - ask_time).total_seconds()
     )
+    tail = [] if printed else timing.assistant_text_tail(suite.coordinator_transcript())
+    if not printed:
+        # what the coordinator printed instead of the relay line (issue 1118); the pass rule is
+        # unchanged and the wait is still the full limit plus grace
+        notes["coordinator_tail"] = tail
     assert printed, (
         f"no [ASK-RELAY] line for {ask_id} within the limit and grace "
-        f"(mailbox arrival {notes['mailbox_seconds']} s)"
+        f"(mailbox arrival {notes['mailbox_seconds']} s); the coordinator's last "
+        f"{len(tail)} text lines: " + (" | ".join(tail) if tail else "(none)")
     )
     seconds = timing.delivery_seconds(ask_time, suite.coordinator_transcript(), ask_id)
     notes.update(
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index a61acfe02..0d63fa813 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -366,3 +366,22 @@ def busy_evidence(
         "delivered_at": iso(delivered_at),
         "mailbox_arrival": iso(arrival),
     }
+
+
+# --- a missing `[ASK-RELAY]` line: what the coordinator printed instead (issue 1118) -------------
+
+TAIL_LINES = 20
+
+
+def assistant_text_tail(path: Path, limit: int = TAIL_LINES) -> list[str]:
+    """The last ``limit`` non-blank lines of assistant text in a transcript, oldest first.
+
+    A failed C1 shows through this what the coordinator printed instead of the relay line."""
+    lines = [
+        line
+        for rec in records(path)
+        if rec.get("type") == "assistant"
+        for line in _text(rec).splitlines()
+        if line.strip()
+    ]
+    return lines[-limit:]

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor, `\bdelivered_within_limit\b` over the repo): the cases C1 to C5 and C6 in tests/paid/test_terminal_asks_real.py call `delivered_within_limit(suite, when, ask_id, notes)` with the same four arguments as before (the file is in the diff, but only the failure branch of the function changed); no other file names it except the new test in tests/paid/test_harness.py. The new helper `assistant_text_tail` is used only by that function and by the new tests.

Task-owned evidence file that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t6-harness.log (pytest of tests/paid/test_harness.py). Read it yourself; it is task output, not a verdict.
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
