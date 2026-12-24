b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167
Review one task for spec compliance.

Task brief: ## Task 3: Judge every Bash ask result with one function

In `_bash_answers` in `src/superclaude/cli/sweep/asks.py`, move the decision whether an ask result answers into one function of the result block and its text:

- An error result never answers. A text holding one of `_ORCA_NOTICES` never answers. Empty or blank text never answers; the exact text `(Bash completed with no output)` counts as empty (S-04).
- After dropping the `{"_keepalive"` lines, a text that parses as a JSON object holding a `result` object answers only when `result.answer` is a non-empty string and `result.timedOut` and `result.cancelled` are not true (today the word `timeoutMs` makes such an answer look pending).
- Every other text, a bare `1` or `true` included, answers when it matches neither `_PENDING_RESULT` nor `_SENT`, as today.

The waiting rule (`sent` or `_RESUMABLE`) is unchanged.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
T3.AC1 Tests in `tests/sweep/test_asks.py`: an ask whose own result is an answered JSON object (with `timeoutMs`, keep-alive lines before it) is gone; this fails on the unchanged code, saved in `./artifacts/t3-before.log`.
T3.AC2 The ask is gone for a plain `1`; it stays listed for empty text, `(Bash completed with no output)` (S-04), a JSON result with `"answer": null` and `"timedOut": true`, a `"pending": true` receipt and an Orca give-up text. The existing tests of what answers a Bash ask pass unchanged.
T3.AC3 The callers `_dispatch_all` and `_settled_by` (`src/superclaude/cli/asks/decision_ingest.py`) need no change.
T3.AC4 Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110
(The plan is /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/TASK-WF-issueSummary-20261224-200100.md; `./artifacts/` is under /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100.)
Global constraints: ## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the decision ledger's record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there). The reader's own cursor file may hold one more field.
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are.
- Known limit, left for a follow-up issue and not one of the three cases: a printed `DECISION NEEDED:` question and a selection ask are settled exactly as today, so a later background notice still drops a printed one.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout, empty text or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.


Start sha: b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 982e9ac92..aae503ce6 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -377,6 +377,31 @@ _ORCA_NOTICES = (
 )
 
 
+def _ask_result_answers(block: dict, text: str) -> bool:
+    """Whether the result of a Bash ask is its answer. When in doubt, the ask stays open."""
+    if block.get("is_error") or any(notice in text for notice in _ORCA_NOTICES):
+        return False
+    rest = "\n".join(
+        ln for ln in text.split("\n") if not ln.startswith('{"_keepalive"')
+    ).strip()
+    if rest in ("", "(Bash completed with no output)"):
+        return False
+    try:
+        data = json.loads(rest)
+    except ValueError:
+        data = None
+    result = data.get("result") if isinstance(data, dict) else None
+    if isinstance(result, dict):  # ``ask --json``: its own fields say what happened
+        answer = result.get("answer")
+        return bool(
+            isinstance(answer, str)
+            and answer.strip()
+            and not result.get("timedOut")
+            and not result.get("cancelled")
+        )
+    return not (_PENDING_RESULT.search(text) or _SENT.search(text))
+
+
 def _reply_ids(text: str) -> list[str]:
     """The message ids of the answering replies in a ``check`` result, JSON or plain text."""
     lines = text.split("\n")
@@ -414,8 +439,7 @@ def _reply_ids(text: str) -> list[str]:
 def _bash_answers(records: list[dict]) -> dict[str, str]:
     """``{tool use id of a Bash ask: uuid of the record that answered it}``.
 
-    The ask's own result answers it, unless it reports a failure or only says the question is
-    still out. A reply can answer only the asks that were out when its id was first seen in any
+    ``_ask_result_answers`` says whether the ask's own result answers it. A reply can answer only the asks that were out when its id was first seen in any
     ``check`` result; an ordinary ``check`` then gives it to the latest of them still open, once.
     """
     asked: dict[str, int] = {}  # tool use id -> order of the ask
@@ -460,8 +484,7 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
                 for mid in _reply_ids(text[: sent.start()]):
                     can_answer.setdefault(mid, set(waiting))
             if tid in asked:
-                failed = b.get("is_error") or _PENDING_RESULT.search(text)
-                if not failed and not sent:
+                if _ask_result_answers(b, text):
                     answered[tid] = record["uuid"]
                 elif sent or _RESUMABLE.search(text):
                     waiting.add(tid)  # a refused ask never waits: no reply is its own
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 38e71e805..159aeb836 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2717,3 +2717,56 @@ def test_the_backward_read_goes_past_a_notice_to_an_open_question_file(
     later = [_text("assistant", "w" * 1000) for _ in range(25)]
     tail = _tail(tmp_path, [*_hold_write(), *busy, _notice(), *later])
     assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_W#0"]
+
+
+# ------------------------------------------- one rule for an ask's own result (issue 1700)
+
+NO_OUTPUT = "(Bash completed with no output)"
+
+
+def _json_answer(answer: str | None = "Use A.", **extra) -> str:
+    """An ``ask --json`` result: keep-alive lines, then the object Orca prints."""
+    result = {"answer": answer, "timedOut": False, "timeoutMs": 1500000, **extra}
+    body = json.dumps({"ok": True, "result": result}, indent=2)
+    return '{"_keepalive":true}\n{"_keepalive":true}\n' + body
+
+
+@pytest.mark.parametrize(
+    "result",
+    [_json_answer(), "1", "true", '{"_keepalive":true}\nUse A.'],
+    ids=["answered-json", "one", "true", "text-after-keepalive"],
+)
+def test_an_asks_own_answer_settles_it(tmp_path, result):
+    assert _open(tmp_path, [_bash("toolu_X", ORCA_ASK), _says("toolu_X", result)]) == []
+
+
+@pytest.mark.parametrize(
+    "result",
+    [
+        "",
+        "  \n",
+        NO_OUTPUT,
+        '{"_keepalive":true}\n',
+        _json_answer(None, timedOut=True),
+        _json_answer(None),
+        _json_answer(""),
+        _json_answer(cancelled=True),
+        RECEIPT_JSON,
+        GAVE_UP,
+    ],
+    ids=[
+        "empty",
+        "blank",
+        "no-output",
+        "keepalive-only",
+        "timed-out",
+        "null-answer",
+        "empty-answer",
+        "cancelled",
+        "receipt",
+        "gave-up",
+    ],
+)
+def test_an_asks_own_result_without_an_answer_keeps_it_open(tmp_path, result):
+    records = [_bash("toolu_X", ORCA_ASK), _says("toolu_X", result)]
+    assert _open(tmp_path, records) == ["toolu_X"]


Codegraph context
index_state: fresh
checked_at: 2026-12-24T20:04:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1700
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1700
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed function outside the diff: _bash_answers is called by _dispatch_all in src/superclaude/cli/sweep/asks.py and by _settled_by in src/superclaude/cli/asks/decision_ingest.py; neither call changed.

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
