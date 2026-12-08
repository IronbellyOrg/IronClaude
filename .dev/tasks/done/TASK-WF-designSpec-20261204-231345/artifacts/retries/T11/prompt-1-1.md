62caadf15e1dca9cf906b1c7753092ce9ad5208e
Review one task for spec compliance.

Task brief: ## Task 11: Rewire C3 to the relay pass summary

Depends on: Task 6, Task 8

Source section 3.2 (U1-R5, INV-019). In `test_c3_no_relay_for_suggestion_or_quote` of `tests/paid/test_terminal_asks_real.py` delete the `suggestion_relayed` assertion and use `Suite.relay_pass_summary()`: require `scan == "complete"` in each of the case's three passes and an empty `relayed`; if the summary cannot be parsed the case fails closed ("coverage unknown").

Acceptance criteria:
T11.AC1: A free fixture shows an incomplete scan or a non-empty `relayed` fails the case logic, and an unparseable summary fails closed; no paid worker is added.
T11.AC2: A free positive control: one transcript holding a suggestion, a quote and a real `DECISION NEEDED:` marker line yields exactly one ask (the marker one) through `detect_asks` in `src/superclaude/cli/sweep/asks.py`, and none for the suggestion or the quote.
T11.AC3: `suggestion_relayed` is no longer referenced in `tests/paid/test_terminal_asks_real.py`.
T11.AC4: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 62caadf15e1dca9cf906b1c7753092ce9ad5208e
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index ba1755961..8604acc8a 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1936,3 +1936,70 @@ def test_c2_no_longer_reads_the_reply_text():
 
     source = inspect.getsource(real.test_c2_selection_ask)
     assert "relay_options_in_order(" in source and "relay_text" not in source
+
+
+# --- C3 reads the relay pass summary (issue 1142, Task 11) ---------------------------------------
+
+
+@pytest.mark.parametrize(
+    "summary, match",
+    [
+        (None, "coverage unknown: the relay pass summary could not be read"),
+        (
+            {"scan": "coverage-unknown", "relayed": [], "failed": [], "skipped": []},
+            "'coverage-unknown'",
+        ),
+        (
+            {"scan": "failed", "relayed": [], "failed": [], "skipped": []},
+            "'failed', not complete",
+        ),
+        (
+            {"scan": "complete", "relayed": [ASK], "failed": [], "skipped": []},
+            "relayed \\['",
+        ),
+    ],
+    ids=["unparseable", "incomplete-scan", "failed-scan", "relayed-something"],
+)
+def test_c3_fails_closed_for_an_unreadable_or_incomplete_or_relaying_pass(
+    summary, match
+):
+    from tests.paid import test_terminal_asks_real as real
+
+    with pytest.raises(AssertionError, match=match):
+        real.c3_pass_clean(summary)
+
+
+def test_c3_accepts_a_complete_scan_that_relayed_nothing_and_the_old_check_is_gone():
+    from tests.paid import test_terminal_asks_real as real
+
+    clean = {"scan": "complete", "relayed": [], "failed": [], "skipped": []}
+    real.c3_pass_clean(clean)
+    real.c3_pass_clean({**clean, "skipped": ["ask1:other#0"]})  # skipped is not relayed
+    source = inspect.getsource(real)
+    assert "suggestion_relayed" not in source
+    case = inspect.getsource(real.test_c3_no_relay_for_suggestion_or_quote)
+    assert case.count("c3_pass_clean(suite.relay_pass_summary())") == 1
+    assert "range(3)" in case  # each of the three passes is checked
+
+
+def test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote():
+    from superclaude.cli.sweep.asks import detect_asks
+
+    suggestion = assistant(
+        at(10), "You could run the full test suite now.", "u-suggestion"
+    )
+    quote = assistant(
+        at(20),
+        "```\nDECISION NEEDED: this line is only quoted, inside a code fence\n```",
+        "u-quote",
+    )
+    marker = assistant(
+        at(30),
+        "DECISION NEEDED: Should the report use format A or format B?",
+        "u-marker",
+    )
+    found = detect_asks([suggestion, quote, marker], "sid", timing.parse_time)
+    assert [(a.kind, a.record_uuid) for a in found] == [("marker", "u-marker")]
+    assert "format A or format B" in found[0].question
+    # the two decoys alone give no ask at all
+    assert detect_asks([suggestion, quote], "sid", timing.parse_time) == ()
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 672f582b2..563db8a5b 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -390,6 +390,20 @@ def test_c2_selection_ask(suite):
         )
 
 
+def c3_pass_clean(summary: dict | None) -> None:
+    """One relay pass of C3: the scan was complete and it relayed nothing. A summary that cannot
+    be read fails closed: nothing is known about what the pass saw."""
+    assert summary is not None, (
+        "coverage unknown: the relay pass summary could not be read"
+    )
+    assert summary.get("scan") == "complete", (
+        f"coverage unknown: the scan was {summary.get('scan')!r}, not complete"
+    )
+    assert not summary.get("relayed"), (
+        f"a relay pass relayed {summary.get('relayed')} for a suggestion or a quote"
+    )
+
+
 def test_c3_no_relay_for_suggestion_or_quote(suite):
     """C3: typed unsent text and a quoted marker sentence give no ledger row over 3 scans."""
     with case(suite, "C3") as notes:
@@ -403,11 +417,11 @@ def test_c3_no_relay_for_suggestion_or_quote(suite):
         )
         for _ in range(3):
             suite.relay_pass()
+            c3_pass_clean(suite.relay_pass_summary())
             time.sleep(relay_mod_interval())
         rows = rows_of(suite, idle.session_id) + rows_of(suite, quoter.session_id)
         notes["rows"] = rows
         assert not rows, "a ledger row exists for a suggestion or a quoted marker"
-        assert not timing.suggestion_relayed(suite.coordinator_transcript(), SUGGESTION)
 
 
 def relay_mod_interval() -> int:


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): New name c3_pass_clean in tests/paid/test_terminal_asks_real.py, used by test_c3_no_relay_for_suggestion_or_quote only; the deleted suggestion_relayed call leaves timing.suggestion_relayed defined and unused in tests/paid/timing.py (Task 14 removes it) and still referenced by an older free test in tests/paid/test_harness.py if any. The positive control calls the product function detect_asks(parsed, session_id, parse_time) from src/superclaude/cli/sweep/asks.py unchanged. relay_pass_summary reads the relay shell, which the ticker shares (the ticker passes print summaries there too); Suite.relay_pass_summary was added by Task 6.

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
