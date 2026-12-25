02b0b9332ec9361603c088acd4922322d9f893fb
Review one task for spec compliance.

Task brief: ## Task 1: Read a typed line that Claude Code stored as a paste

Claude Code stores a long typed-in message as `<pasted_content id="...">` around the text, so a long `[coordinator]` line no longer starts with that prefix: it would be recorded as the owner's own reply. In `src/superclaude/cli/sweep/asks.py` add `unwrap_paste(text)`: when the stripped text is exactly one pasted block return the stripped body, else the text unchanged. A real record is `<pasted_content id="9618">`, a line break, the body, a line break, `</pasted_content id="9618">` (the closing tag repeats the id), with line breaks around the whole block; take the test data in this shape. `_is_human_reply` (line 89) returns False when the unwrapped body starts with `[coordinator`. `refuse_machine_record` (`src/superclaude/cli/asks/decision_match.py:109`) refuses the same case. Both functions also treat a record that holds `[coordinator] For your question q-` anywhere as machine text (P1): a line typed after half-typed text makes a record that starts with the person's words. Add this in the two functions, not in `ANYWHERE_MARKERS`, so that Task 2 still counts such a record as person typed (P1). No other prefix and no other message changes class.

Acceptance criteria:
T1.AC1: A pasted block holding a `[coordinator]` line is not a person's reply for `_is_human_reply` and is refused as `machine_record`; a pasted block holding other text, and a `[coordinator]` paste followed by a person's own words, stay a person's reply unless they hold `[coordinator] For your question q-` (P1).
T1.AC2: A person's words followed by the typed opening, plain or pasted, are not a person's reply and are refused as `machine_record`; a person who quotes that opening is not recorded and is asked again (P1).
T1.AC3: `tests/sweep/test_asks.py` and `tests/asks/test_decision_matching.py` cover those cases, and the existing tests of both files pass unchanged.
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: 02b0b9332ec9361603c088acd4922322d9f893fb
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_match.py b/src/superclaude/cli/asks/decision_match.py
index 2961427dd..fb6ecfa41 100644
--- a/src/superclaude/cli/asks/decision_match.py
+++ b/src/superclaude/cli/asks/decision_match.py
@@ -22,7 +22,7 @@ from dataclasses import dataclass, replace
 from typing import Any
 
 from superclaude.cli.sweep.asks import MACHINE_PREFIXES as _DETECTOR_PREFIXES
-from superclaude.cli.sweep.asks import NUDGES
+from superclaude.cli.sweep.asks import NUDGES, is_typed_by_coordinator
 
 # One constant of machine markers: the detector's seven injected prefixes, the three texts this
 # system sends itself and the host's background-task notice (issue 1628: the host records it as a
@@ -110,14 +110,17 @@ def refuse_machine_record(text: str, ask: dict[str, Any] | None = None) -> str |
     """``machine_record`` when ``text`` is automated text, else None.
 
     Refused: a stripped text starting with a member of ``MACHINE_PREFIXES`` or an Orca notice
-    header; a text containing ``[ASK-RELAY]`` or ``[SWEEP-CHANGE]`` anywhere; and, when ``ask``
+    header; a text containing ``[ASK-RELAY]`` or ``[SWEEP-CHANGE]`` anywhere; a line the
+    coordinator typed that was stored as a paste or merged with half-typed words; and, when ``ask``
     is given, a text holding the ask's stored question or full ask id outside a bound span (the
     part before the first bound code). A bound span may quote them.
     """
     stripped = text.strip()
     if stripped.startswith(MACHINE_PREFIXES) or NOTICE_HEADER.match(stripped):
         return MACHINE_RECORD
-    if any(marker in text for marker in ANYWHERE_MARKERS):
+    if any(marker in text for marker in ANYWHERE_MARKERS) or is_typed_by_coordinator(
+        text
+    ):
         return MACHINE_RECORD
     if ask:
         tokens = _bound_tokens(text)
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index fdad384c1..2cbb49320 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -56,6 +56,28 @@ NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})
 _INJECTED_PREFIXES = MACHINE_PREFIXES
 _NUDGES = NUDGES
 
+# The opening of the line Decide's answer is typed as (``decision_decide.typed_line``). It is machine
+# text wherever it stands: typed after half-typed words, the record starts with the person's words.
+TYPED_LINE_OPENING = "[coordinator] For your question q-"
+# A long typed message is stored as one pasted block, whose closing tag repeats the id (issue 1685).
+_PASTE = re.compile(
+    r'<pasted_content id="([^"\n]+)">\n(.*)\n</pasted_content id="\1">', re.DOTALL
+)
+
+
+def unwrap_paste(text: str) -> str:
+    """The body of ``text`` when it is exactly one pasted block, else ``text`` unchanged."""
+    match = _PASTE.fullmatch(text.strip())
+    if match is None or f'</pasted_content id="{match[1]}">' in match[2]:
+        return text
+    return match[2].strip()
+
+
+def is_typed_by_coordinator(text: str) -> bool:
+    """True for a line the coordinator typed that the plain ``[coordinator`` prefix would miss."""
+    return TYPED_LINE_OPENING in text or unwrap_paste(text).startswith("[coordinator")
+
+
 ParseTime = Callable[[object], "datetime | None"]
 
 
@@ -93,7 +115,7 @@ def _is_human_reply(record: dict) -> bool:
     if any(b.get("type") == "tool_result" for b in _blocks(record)):
         return False
     text = _text_of(record).strip()
-    if not text or text.startswith(_INJECTED_PREFIXES):
+    if not text or text.startswith(_INJECTED_PREFIXES) or is_typed_by_coordinator(text):
         return False
     return text.lower().rstrip(".!") not in _NUDGES
 
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 703119330..aed071019 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -231,6 +231,25 @@ def test_an_orca_notice_header_is_refused(text: str) -> None:
     assert refuse_machine_record(text, ASK_A) == "machine_record"
 
 
+def test_a_pasted_or_merged_coordinator_line_is_refused() -> None:
+    def pasted(body: str) -> str:
+        return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'
+
+    line = "[coordinator] For your question q-ab12cd: Pick: yes"
+    quoted_opening = f"you sent `{line}` but I want the other one"
+    own_words_then_paste = "my half typed words " + pasted(line)
+    merged = "half typed " + line
+    for text in (
+        pasted("[coordinator] go on"),
+        merged,
+        quoted_opening,
+        own_words_then_paste,
+    ):
+        assert refuse_machine_record(text, ASK_A) == "machine_record", text
+    for text in (pasted("main"), pasted("[coordinator] go on") + "my own words"):
+        assert refuse_machine_record(text, ASK_A) is None, text
+
+
 @pytest.mark.parametrize("marker", ["[ASK-RELAY]", "[SWEEP-CHANGE]"])
 def test_a_relay_or_wake_marker_anywhere_is_refused(marker: str) -> None:
     text = f"thanks, see below\n{marker} x\nq-ab12cd: main"
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 48456d869..202dbc1fc 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2657,3 +2657,27 @@ def test_machine_prefixes_and_nudges_are_public_and_still_reject_replies():
         assert not sweep_asks._is_human_reply(_text("user", nudge))
         assert not sweep_asks._is_human_reply(_text("user", nudge.upper() + "."))
     assert sweep_asks._is_human_reply(_text("user", "Yes, ship it."))
+
+
+def _pasted(body: str) -> str:
+    """The shape Claude Code stores a long typed message in: the closing tag repeats the id."""
+    return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'
+
+
+def test_a_coordinator_line_stored_as_a_paste_or_merged_is_not_a_persons_reply():
+    line = '[coordinator] For your question q-ab12cd ("Ship it?"): Pick: yes'
+    quoted_opening = f"you sent `{line}` but I want the other one"
+    own_words_then_paste = "my half typed words " + _pasted(line)
+    for text in (
+        _pasted("[coordinator] go on with task 2"),
+        _pasted(line),
+        "half typed words " + line,
+        quoted_opening,
+        own_words_then_paste,
+    ):
+        assert not asks_module._is_human_reply(_text("user", text)), text
+    for text in (
+        _pasted("Yes, ship it."),
+        _pasted("[coordinator] go on") + "and my own words",
+    ):
+        assert asks_module._is_human_reply(_text("user", text)), text

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index bb7ccabdd..aed071019 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -235,8 +235,16 @@ def test_a_pasted_or_merged_coordinator_line_is_refused() -> None:
     def pasted(body: str) -> str:
         return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'
 
-    merged = "half typed [coordinator] For your question q-ab12cd: Pick: yes"
-    for text in (pasted("[coordinator] go on"), merged):
+    line = "[coordinator] For your question q-ab12cd: Pick: yes"
+    quoted_opening = f"you sent `{line}` but I want the other one"
+    own_words_then_paste = "my half typed words " + pasted(line)
+    merged = "half typed " + line
+    for text in (
+        pasted("[coordinator] go on"),
+        merged,
+        quoted_opening,
+        own_words_then_paste,
+    ):
         assert refuse_machine_record(text, ASK_A) == "machine_record", text
     for text in (pasted("main"), pasted("[coordinator] go on") + "my own words"):
         assert refuse_machine_record(text, ASK_A) is None, text
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 37ddd58fc..202dbc1fc 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2666,10 +2666,14 @@ def _pasted(body: str) -> str:
 
 def test_a_coordinator_line_stored_as_a_paste_or_merged_is_not_a_persons_reply():
     line = '[coordinator] For your question q-ab12cd ("Ship it?"): Pick: yes'
+    quoted_opening = f"you sent `{line}` but I want the other one"
+    own_words_then_paste = "my half typed words " + _pasted(line)
     for text in (
         _pasted("[coordinator] go on with task 2"),
         _pasted(line),
         "half typed words " + line,
+        quoted_opening,
+        own_words_then_paste,
     ):
         assert not asks_module._is_human_reply(_text("user", text)), text
     for text in (

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=tests/asks/test_decision_matching.py:234 anchor="cover those cases" chk=y,n,n,n family=missing-test-cases fix=add a quoted opening and own words followed by a pasted opening to both test files first=A1 origin=new: the added tests omit a quoted typed opening and personal words followed by a pasted typed opening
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
