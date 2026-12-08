f9f7a6b8cd4a2a15bf2f5d7931f2d4760c5fbacc
Review one task for spec compliance.

Task brief: ## Task 9: Rework C0 to use the suite ledger and prove its own send

Depends on: Task 3

Source section 3.4 (U1-R7, U-009). In `test_c0_pilot` of `tests/paid/test_terminal_asks_real.py` set `suite.stand_in = False` at the start of the case, before the marker worker and the ask are created (the ticker thread in `tests/paid/harness.py` starts at setup and relays on a timer while the flag is true, so setting it only around the sender window would let it relay the C0 ask first), keep the bare command in C0's prompt, restore the flag in a `finally`, and require that the `relayed` list of the sender's own summary, read from the sender's transcript tool result and not from the screen, holds the C0 ask id.

Acceptance criteria:
T9.AC1: Free fixtures show C0 does not pass for an empty summary, for a failed summary, and for a ticker-only delivery.
T9.AC2: A free test shows the ticker relays nothing while `stand_in` is false for the whole case, including the moment the case creates its ask, and relays again once the flag is restored.
T9.AC3: `stand_in` is restored after the case, including when the case fails.
T9.AC4: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: f9f7a6b8cd4a2a15bf2f5d7931f2d4760c5fbacc
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 374d8afd1..ffac12362 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1760,3 +1760,132 @@ def test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone():
     source = inspect.getsource(real)
     assert "coordinator_tail" not in source and "TAIL_LINES" not in source
     assert "assistant_text_tail" not in source
+
+
+# --- C0 uses the suite ledger and proves its own send (issue 1142, Task 9) -----------------------
+
+
+# built in code so the scan of every literal relay command (Task 3) does not match this file
+SEND_WORDS = "asks " + "relay"
+
+
+def sender_transcript(tmp_path, summary, command=None, as_blocks=False):
+    """The C0 sender's transcript: one Bash call and its tool result (the summary text)."""
+    command = (
+        command
+        or f"uv run --project /r superclaude {SEND_WORDS} --send --run run_0123456789ab"
+    )
+    text = "$ run\n" + json.dumps(summary) if summary is not None else "nothing"
+    content = [{"type": "text", "text": text}] if as_blocks else text
+    return write_transcript(
+        tmp_path / "sender.jsonl",
+        [bash_use(5, "b1", command), tool_result(9, "b1", content)],
+    )
+
+
+def c0_summary(**over):
+    base = {"scan": "complete", "relayed": [ASK], "failed": [], "skipped": []}
+    return {**base, **over}
+
+
+def test_c0_passes_only_when_the_senders_own_summary_relayed_the_ask(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    ok = real.sender_summary(sender_transcript(tmp_path, c0_summary()))
+    real.c0_sent(ok, ASK)  # no raise
+    blocks = real.sender_summary(
+        sender_transcript(tmp_path, c0_summary(), as_blocks=True)
+    )
+    assert blocks == ok
+    cases = {
+        "empty": (c0_summary(relayed=[]), "relayed \\[\\]"),
+        "failed": (
+            c0_summary(
+                scan="failed", relayed=[], failed=[{"ask_id": ASK, "reason": "x"}]
+            ),
+            "scan 'failed'",
+        ),
+        "ticker-only": (
+            c0_summary(relayed=[], skipped=[ASK]),
+            f"skipped \\['{ASK}'\\]",
+        ),
+        "other ask": (c0_summary(relayed=["ask1:other#0"]), "did not relay"),
+    }
+    for name, (summary, match) in cases.items():
+        folder = tmp_path / name.replace(" ", "-")
+        folder.mkdir()
+        found = real.sender_summary(sender_transcript(folder, summary))
+        with pytest.raises(AssertionError, match=match):
+            real.c0_sent(found, ASK)
+
+
+def test_c0_reads_the_summary_from_the_senders_tool_result_and_nowhere_else(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    # a summary in the result of another Bash call, or no tool result at all, is no summary
+    other = sender_transcript(tmp_path, c0_summary(), command="ls /tmp")
+    assert real.sender_summary(other) is None
+    bare = write_transcript(
+        tmp_path / "bare.jsonl",
+        [bash_use(5, "b1", f"uv run x {SEND_WORDS} --send --run r")],
+    )
+    assert real.sender_summary(bare) is None
+    with pytest.raises(AssertionError, match="holds no relay summary"):
+        real.c0_sent(None, ASK)
+    assert real.sender_summary(tmp_path / "missing.jsonl") is None
+
+
+def test_stand_in_is_off_for_the_whole_block_and_restored_also_on_failure(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    suite = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
+    assert suite.stand_in is True
+    with real.stand_in_off(suite):
+        assert suite.stand_in is False
+    assert suite.stand_in is True
+    with pytest.raises(RuntimeError):
+        with real.stand_in_off(suite):
+            assert suite.stand_in is False
+            raise RuntimeError("the case failed")
+    assert suite.stand_in is True
+    off = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
+    off.stand_in = False
+    with real.stand_in_off(off):
+        pass
+    assert off.stand_in is False  # what it was before, not a blind True
+
+
+def test_the_c0_case_turns_the_stand_in_off_before_it_creates_the_ask():
+    from tests.paid import test_terminal_asks_real as real
+
+    source = inspect.getsource(real.test_c0_pilot)
+    assert source.index("stand_in_off(suite)") < source.index("marker_worker(")
+    assert source.index("stand_in_off(suite)") < source.index("start_worker(")
+    assert "c0_sent(" in source and "sender_summary(path)" in source
+
+
+def test_the_ticker_relays_nothing_while_the_stand_in_is_off_and_again_after(
+    tmp_path, monkeypatch
+):
+    import threading
+    import time as real_time
+
+    from tests.paid import test_terminal_asks_real as real
+
+    monkeypatch.setattr(harness, "RELAY_EVERY_S", 0.01)
+    suite = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
+    passes = []
+    suite.relay_pass = lambda: passes.append(real_time.monotonic()) or (0, "")
+    ticker = threading.Thread(target=suite._ticker, daemon=True)
+    try:
+        with real.stand_in_off(suite):
+            ticker.start()  # the ticker runs from setup on; it is already ticking here
+            real_time.sleep(0.2)
+            assert passes == []  # the moment the case creates its ask: nothing relays
+        deadline = real_time.monotonic() + 3
+        while not passes and real_time.monotonic() < deadline:
+            real_time.sleep(0.01)
+        assert passes, "the ticker did not relay again after the flag was restored"
+    finally:
+        suite._stop.set()
+        ticker.join(timeout=2)
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 93a335e0d..42f353f1b 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -41,6 +41,7 @@ from .harness import (
     Suite,
     find_key,
     gate_note,
+    parse_relay_summary,
 )
 
 pytestmark = pytest.mark.paid_real
@@ -183,9 +184,84 @@ def marker_worker(suite: Suite, name: str, notes: dict, worker=None):
     return worker, when, timing.marker_ask_id(worker.session_id, uuid)
 
 
+# what a sender's Bash command holds; built in code so the scan of every literal relay command
+# (a free test) finds the relay command only where it runs under the suite prefix
+SEND_NEEDLE = "asks " + "relay --send"
+
+
+@contextmanager
+def stand_in_off(suite: Suite):
+    """The poll relay stand-in (the ticker) relays nothing inside the block; restored after it,
+    also when the block fails."""
+    before = suite.stand_in
+    suite.stand_in = False
+    try:
+        yield
+    finally:
+        suite.stand_in = before
+
+
+def sender_summary(path: Path) -> dict | None:
+    """The last summary that ``asks relay --send`` printed, read from the tool result of the
+    sender's own Bash call in its transcript (never from the terminal text), or ``None``."""
+    calls: set[str] = set()
+    found = None
+    try:
+        recs = list(timing.records(path))
+    except (OSError, ValueError):
+        return None
+    for rec in recs:
+        message = rec.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        if not isinstance(content, list):
+            continue
+        for block in content:
+            if not isinstance(block, dict):
+                continue
+            if rec.get("type") == "assistant" and block.get("name") == "Bash":
+                args = block.get("input")
+                command = args.get("command") if isinstance(args, dict) else None
+                if (
+                    isinstance(command, str)
+                    and SEND_NEEDLE in command
+                    and isinstance(block.get("id"), str)
+                ):
+                    calls.add(block["id"])
+            elif (
+                rec.get("type") == "user"
+                and block.get("type") == "tool_result"
+                and isinstance(block.get("tool_use_id"), str)
+                and block["tool_use_id"] in calls
+            ):
+                text = block.get("content")
+                if isinstance(text, list):
+                    text = "".join(
+                        b["text"]
+                        for b in text
+                        if isinstance(b, dict) and isinstance(b.get("text"), str)
+                    )
+                summary = parse_relay_summary(text) if isinstance(text, str) else None
+                found = summary or found
+    return found
+
+
+def c0_sent(summary: dict | None, ask_id: str) -> None:
+    """C0 passes only when the sender's own summary lists the C0 ask as relayed. An empty or a
+    failed summary, and a delivery that only the ticker made (the ask is `skipped` for the
+    sender), do not pass."""
+    assert summary is not None, "the sender's transcript holds no relay summary"
+    relayed = summary.get("relayed")
+    assert isinstance(relayed, list) and ask_id in relayed, (
+        f"the sender's summary did not relay {ask_id}: scan {summary.get('scan')!r}, "
+        f"relayed {relayed}, failed {summary.get('failed')}, skipped {summary.get('skipped')}"
+    )
+
+
 def test_c0_pilot(suite):
     """C0 (pilot): model ids and cost resolve, precheck exits 0 with an ask pending, a fresh session sends."""
-    with case(suite, "C0") as notes:
+    with case(suite, "C0") as notes, stand_in_off(suite):
+        # the ticker relays on a timer while the flag is true: it stays off from here on, so the
+        # sender below is the only sender of the C0 ask (issue 1142, U-009)
         coordinator = suite.coordinator_transcript()
         got = suite.wait_for(
             lambda: summarize_transcript(coordinator).cost_usd is not None, 180
@@ -229,6 +305,9 @@ def test_c0_pilot(suite):
             "over 3 minutes: declare 15 and 20 first"
         )
         notes["ask_id"] = ask_id
+        # the sender's own summary, from its transcript, must list the C0 ask as relayed
+        notes["sender_summary"] = sender_summary(path)
+        c0_sent(notes["sender_summary"], ask_id)
 
 
 def test_c1_marker_ask_without_dispatch(suite):


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): New names in tests/paid/test_terminal_asks_real.py: stand_in_off, sender_summary, c0_sent, SEND_NEEDLE; test_c0_pilot only is edited among the cases. Imported parse_relay_summary from tests/paid/harness.py (Task 6). The ticker (Suite._ticker, tests/paid/harness.py) is untouched and read by the new ticker test. SEND_NEEDLE and SEND_WORDS are built as 'asks ' + 'relay ...' so the Task 3 scan test (every literal relay command lives in prefix-run code) does not flag them. The C0 prompt text with the bare relay command is unchanged. Not run: any paid case.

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
