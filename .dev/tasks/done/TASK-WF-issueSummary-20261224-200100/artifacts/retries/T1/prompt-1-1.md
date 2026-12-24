93df7dbce75872f517eea9692e12addfe8e1d4c0
Review one task for spec compliance.

Task brief: ## Task 1: Join a question file written around a background notice with the ask that names it

In `src/superclaude/cli/sweep/asks.py`, add `_ends_exchange(record)` beside `_is_human_reply`: true for a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it in four places: the `humans` positions of `_dedupe_announcements`; the later-reply check of `_file_asks` (so a notice does not drop a question file written before it); `is_copy` inside `detect_asks`, in place of its inline test; and `has_human_reply`, so a job notice neither ends the backward read of a long transcript nor makes its coverage known (S-07).

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
T1.AC1 A test in `tests/sweep/test_asks.py`: a Bash ask whose `Evidence:` line names a file, a `<task-notification>` record, then a `Write` of that file with the same block, lists one ask under the write id. It fails on the unchanged code; that output is saved in `./artifacts/t1-before.log`.
T1.AC2 The other order also lists one ask under the write id: the `Write`, the Bash ask that names the file, then the notice. This test fails on the unchanged code too.
T1.AC3 With a person's reply between the two records (the ask first), or with a differing block, both asks stay listed. In the order `Write`, reply, ask only the Bash ask is listed (S-01).
T1.AC4 A test in `tests/sweep/test_asks.py`: in a long transcript with an open question-file `Write`, then a `<task-notification>` record in a later chunk, the backward read goes past the notice and lists the file ask (S-07).
T1.AC5 `test_a_background_task_notice_does_not_split_a_question_in_two`, the reference-loop test of `_dedupe_announcements` and the golden baseline of `detect_asks` pass unchanged; the only caller outside the file, `src/superclaude/cli/sweep/probes.py`, needs no change.
T1.AC6 Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110
(The plan is /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/TASK-WF-issueSummary-20261224-200100.md; `./artifacts/` is under /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100.)
Global constraints: ## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the decision ledger's record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there). The reader's own cursor file may hold one more field.
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are.
- Known limit, left for a follow-up issue and not one of the three cases: a printed `DECISION NEEDED:` question and a selection ask are settled exactly as today, so a later background notice still drops a printed one.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout, empty text or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.


Start sha: 93df7dbce75872f517eea9692e12addfe8e1d4c0
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index fdad384c1..9578abb0f 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -98,6 +98,13 @@ def _is_human_reply(record: dict) -> bool:
     return text.lower().rstrip(".!") not in _NUDGES
 
 
+def _ends_exchange(record: dict) -> bool:
+    """A person's reply. A finished background job is also a user record, and nobody wrote it."""
+    return _is_human_reply(record) and not _text_of(record).lstrip().startswith(
+        "<task-notification>"
+    )
+
+
 # The body moved unchanged to ``ask_format.marker_lines`` (issue 1298); the old name stays an alias.
 _marker_lines = ask_format.marker_lines
 
@@ -608,7 +615,7 @@ def _file_asks(
     asks: list[AskEvidence] = []
     for k, record in enumerate(records):
         if record["type"] != "assistant" or any(
-            _is_human_reply(r) for r in records[k + 1 :]
+            _ends_exchange(r) for r in records[k + 1 :]
         ):
             continue
         for b in _blocks(record):
@@ -689,7 +696,7 @@ def _dedupe_announcements(
     # replies at or before k. Every announcement and file ask comes from an assistant record (lines 104,
     # 369 and 496) while a person's reply is a user record (line 85), so the strict ``_any_between(humans,
     # lo, hi)`` is false exactly when the two exchange numbers are equal.
-    humans = [k for k, r in enumerate(records) if _is_human_reply(r)]
+    humans = [k for k, r in enumerate(records) if _ends_exchange(r)]
     # slots[(path, exchange)][block] = [an answered announcement has this block, open announcement ids]
     slots: dict[tuple[str, int], dict[str, list]] = {}
     for answered, group in ((False, asks), (True, answered_dispatch)):
@@ -833,7 +840,7 @@ def has_human_reply(parsed: list[object]) -> bool:
     A cut tail with such a reply settles every ask before it and shows every ask after it, so its
     ask coverage is known; a cut tail with none may hide an unsettled ask that began before it.
     """
-    return any(_is_human_reply(r) for r in parsed if _usable(r))
+    return any(_ends_exchange(r) for r in parsed if _usable(r))
 
 
 def detect_asks(
@@ -876,12 +883,7 @@ def detect_asks(
             elif not q or q != key:
                 continue
             low, high = sorted((m, b))
-            # a finished background command is recorded as a user record, but nobody wrote it
-            if not any(
-                _is_human_reply(r)
-                and not _text_of(r).lstrip().startswith("<task-notification>")
-                for r in records[low + 1 : high]
-            ):
+            if not any(_ends_exchange(r) for r in records[low + 1 : high]):
                 return True
         return False
 
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 48456d869..38e71e805 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2657,3 +2657,63 @@ def test_machine_prefixes_and_nudges_are_public_and_still_reject_replies():
         assert not sweep_asks._is_human_reply(_text("user", nudge))
         assert not sweep_asks._is_human_reply(_text("user", nudge.upper() + "."))
     assert sweep_asks._is_human_reply(_text("user", "Yes, ship it."))
+
+
+# ------------------------------------------- a background job notice is no reply (issue 1700)
+
+
+def _notice(tid: str = "toolu_job", path: str = "/tmp/x.output") -> dict:
+    """The record Claude Code writes when a background job finishes."""
+    return _rec(
+        "user",
+        f"<task-notification>\n<tool-use-id>{tid}</tool-use-id>\n"
+        f"<output-file>{path}</output-file>\n<status>completed</status>\n"
+        "</task-notification>",
+        "2026-12-02T10:02:00.000Z",
+    )
+
+
+def _hold_announcement() -> dict:
+    return _bash("toolu_A", _ask_command(BLOCK_NAMING_THE_FILE))
+
+
+def _hold_write() -> list[dict]:
+    return [_write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
+
+
+@pytest.mark.parametrize(
+    "records",
+    [
+        lambda: [_hold_announcement(), _notice(), *_hold_write()],
+        lambda: [*_hold_write(), _hold_announcement(), _notice()],
+    ],
+    ids=["ask-notice-write", "write-ask-notice"],
+)
+def test_a_notice_does_not_keep_a_question_file_from_its_announcement(
+    tmp_path, records
+):
+    (ask,) = _all_asks(tmp_path, records())
+    assert ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"
+
+
+def test_a_persons_reply_or_other_words_still_keep_two_questions(tmp_path):
+    reply = _text("user", "Ask me again.")
+    two = _all_asks(tmp_path, [_hold_announcement(), reply, *_hold_write()])
+    assert sorted(a.kind for a in two) == ["dispatch", "file"]
+    other = _bash(
+        "toolu_A", _ask_command(BLOCK_NAMING_THE_FILE.replace("rollout", "rollback"))
+    )
+    two = _all_asks(tmp_path, [other, _notice(), *_hold_write()])
+    assert sorted(a.kind for a in two) == ["dispatch", "file"]
+    # the reply settles the file written before it
+    (ask,) = _all_asks(tmp_path, [*_hold_write(), reply, _hold_announcement()])
+    assert ask.kind == "dispatch"
+
+
+def test_the_backward_read_goes_past_a_notice_to_an_open_question_file(
+    tmp_path, small_limits
+):
+    busy = [_text("assistant", "w" * 1000) for _ in range(40)]
+    later = [_text("assistant", "w" * 1000) for _ in range(25)]
+    tail = _tail(tmp_path, [*_hold_write(), *busy, _notice(), *later])
+    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_W#0"]


Codegraph context
index_state: fresh
checked_at: 2026-12-24T20:04:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1700
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1700
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: has_human_reply is called by src/superclaude/cli/sweep/probes.py:1113 and :1174; detect_asks by src/superclaude/cli/sweep/probes.py:1110 and src/superclaude/cli/asks/decision_ingest.py:825.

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
