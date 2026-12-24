5706387a84ec88507b30b25b56c5a9d2390a6313
Review one task for spec compliance.

Task brief: ## Task 5: Let a resumed ask's result settle the question it resumes

Depends on: Task 4

In `_bash_answers`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). The id is also taken from any whole `Read` or `cat` of that ask's output file that ends in an exit trailer, whatever the exit code; a non-zero one gives only the id and answers nothing (S-08). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask by the Task 3 function. An id no ask reported answers nothing. A resume never becomes a new ask.

Known limit (S-06): a later `check` reply is not compared with an answer a resume returned; a local scan (66 asks that returned an answer, 46 later check results with a reply) found none delivered twice. If one were, it would close another open question (R1:F1).

Update the module's opening description to say what now settles a Bash ask.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
T5.AC1 Tests in `tests/sweep/test_asks.py`: a sent ask followed by `ask --resume` with its id is gone when the result is the plain answer text or an answered JSON result, including a resume run in the background and read from its output file. They fail on the unchanged code; that output is saved in `./artifacts/t5-before.log`.
T5.AC2 The ask stays listed after a resume that returns a timeout, an error, a receipt, a background notice, an Orca give-up text or `(Bash completed with no output)` (S-04), and after a resume of another id. With two open asks only the resumed one is settled.
T5.AC3 A background ask that timed out (its output read with exit code 1), then a successful `ask --resume` with its id, leaves no ask (S-08).
T5.AC4 `test_other_bash_commands_and_resume_waits_are_not_asks` and the two cases fixed by pull request 1690 pass unchanged, and `uv run pytest tests/sweep tests/asks` passes; its output is saved in `./artifacts/t5-after.log`.
T5.AC5 `./artifacts/t5-combined.md` records the tested commit (`git rev-parse HEAD`) and whether that commit's own history holds issue 1685's merged change (`git log <tested commit>`) (S-02). If it does not, the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both.
T5.AC6 Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110
(The plan is /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/TASK-WF-issueSummary-20261224-200100.md; `./artifacts/` is under /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100.)
Global constraints: ## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the decision ledger's record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there). The reader's own cursor file may hold one more field.
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are.
- Known limit, left for a follow-up issue and not one of the three cases: a printed `DECISION NEEDED:` question and a selection ask are settled exactly as today, so a later background notice still drops a printed one.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout, empty text or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.


Start sha: 5706387a84ec88507b30b25b56c5a9d2390a6313
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 9b004bd18..4a2c91c48 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -17,9 +17,10 @@ are read, so a copy can neither mint an ask nor settle one.
 
 What settles an ask: a selection, only its own ``tool_result``; a marker ask, a later human
 user record (not a tool result, not an injected system record, not a bare nudge); a Bash ask,
-its own ``tool_result``, unless that reports a failure or only says the question is still out
-(a send receipt, a background notice, a timeout). A ``Re: Question`` reply in a later ordinary
-``check`` result answers the latest question that was out when the reply's id was first seen
+its own ``tool_result``, unless that is a failure, a send receipt, a background notice, a
+timeout, empty or one of Orca's notices; the result of an ``ask --resume`` of its message id, by
+the same rule; and, for a command that went to the background, a whole read of its output file
+after it exited with 0. A ``Re: Question`` reply in a later ordinary ``check`` result answers the latest question that was out when the reply's id was first seen
 and is still open, once. Orca's own notices under that subject answer nothing, and a refused
 question gets no reply. Elapsed time and a later assistant record settle nothing; a later
 assistant record only sets ``moved_on``.
@@ -380,7 +381,10 @@ _ORCA_NOTICES = (
 
 _BACKGROUND = re.compile(r"\A\s*Command (?:running in|was moved to the) background")
 _OUTPUT_PATH = re.compile(r"Output is being written to: (\S+)\.(?!\S)")
-_EXITED = "[exited with code 0]"
+_EXIT_TRAILER = re.compile(r"^\[exited with code (\d+)\]\Z", re.MULTILINE)
+# The message id an ask was sent under: its receipt, its JSON result or its timeout text.
+_ASK_ID = re.compile(r'(?:Question |"messageId"\s*:\s*"|--resume )(msg_[\w-]+)')
+_RESUMED_ID = re.compile(r"--resume[\s=]+['\"]?(msg_[\w-]+)")
 
 
 def _without_keepalive(text: str) -> str:
@@ -408,15 +412,16 @@ def _whole_read(block: dict) -> str | None:
     return words[1] if len(words) == 2 and words[0] == "cat" else None
 
 
-def _finished_output(text: str, numbered: bool) -> str | None:
-    """What a whole read of a job's output file shows, or None unless the job exited with 0."""
+def _exited_output(text: str, numbered: bool) -> tuple[str, bool] | None:
+    """``(output, exited with 0)`` of a whole read of a finished job's file, else None."""
     text = re.sub(r"(?s)<system-reminder>.*?</system-reminder>", "", text)
     if numbered:  # the line numbers of ``Read``
         text = re.sub(r"(?m)^ *\d+(?:\t|→)", "", text)
     body = _without_keepalive(text).rstrip()
-    if body.split("\n")[-1] != _EXITED:
+    trailer = _EXIT_TRAILER.search(body)
+    if not trailer:
         return None
-    return body[: -len(_EXITED)].rstrip()
+    return body[: trailer.start()].rstrip(), trailer.group(1) == "0"
 
 
 def _ask_result_answers(block: dict, text: str) -> bool:
@@ -486,6 +491,13 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
     A ``check`` or ``ask`` that went to the background has a late result: a whole read of its
     output file after it exited with 0. That text is judged like the command's own result, and a
     reply first seen there can answer only the asks that were out when the command started.
+
+    An ``ask --resume`` belongs to the ask that reported its message id (an exit code other than
+    0 gives only the id); an id no ask reported answers nothing.
+
+    shortcut: a later ``check`` reply is not compared with an answer a resume returned, so one
+    delivered both ways would close another open ask (none seen in a local scan); upgrade by
+    keeping the answered text per message id.
     """
     asked: dict[str, int] = {}  # tool use id -> order of the ask
     checks: dict[
@@ -499,6 +511,13 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
     started: dict[str, set[str]] = {}  # background command -> asks out when it started
     outputs: dict[str, str] = {}  # output file -> the background command writing it
     reading: dict[str, tuple[str, bool]] = {}  # whole read -> (command, numbered)
+    sent_as: dict[str, str] = {}  # message id -> the ask that reported it
+    resumed: dict[str, str] = {}  # an ``ask --resume`` -> the ask it waits for
+
+    def note_ids(tid: str, text: str) -> None:
+        if tid in asked:
+            for mid in _ASK_ID.findall(text):
+                sent_as.setdefault(mid, tid)
 
     def judge(
         tid: str, block: dict, text: str, uuid: str, then: set[str] | None = None
@@ -513,8 +532,13 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
         if tid in asked:
             if _ask_result_answers(block, text):
                 answered.setdefault(tid, uuid)
-            elif sent or _RESUMABLE.search(text):
-                waiting.add(tid)  # a refused ask never waits: no reply is its own
+            else:
+                # a check's messages above the receipt may name another ask's id
+                note_ids(tid, text[sent.start() :] if tid in checks and sent else text)
+                if sent or _RESUMABLE.search(text):
+                    waiting.add(tid)  # a refused ask never waits: no reply is its own
+        if tid in resumed and _ask_result_answers(block, text):
+            answered.setdefault(resumed[tid], uuid)
         if tid in checks:
             for mid in _reply_ids(text):
                 out = waiting if then is None else then | (waiting & {tid})
@@ -546,11 +570,13 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
                     reading[tid] = (source, b.get("name") == "Read")
                 if b.get("name") != "Bash" or not isinstance(command, str):
                     continue
-                if (
-                    _ORCA_ASK.search(command)
-                    and ask_format.read_question_arg(command)[0]
-                ):
-                    asked[tid] = len(asked)
+                if _ORCA_ASK.search(command):
+                    if ask_format.read_question_arg(command)[0]:
+                        asked[tid] = len(asked)
+                    else:
+                        named = _RESUMED_ID.search(command)
+                        if named and named.group(1) in sent_as:
+                            resumed[tid] = sent_as[named.group(1)]
                 if _ORCA_CHECK.search(command):
                     checks[tid] = not _OLD_MESSAGES.search(command)
                 continue
@@ -560,11 +586,17 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
             text = _result_text(b)
             if tid in reading:
                 source, numbered = reading[tid]
-                late = None if b.get("is_error") else _finished_output(text, numbered)
+                late = None if b.get("is_error") else _exited_output(text, numbered)
                 if late is not None:
-                    judge(source, b, late, record["uuid"], started[source])
+                    output, succeeded = late
+                    if succeeded:
+                        judge(source, b, output, record["uuid"], started[source])
+                    else:
+                        note_ids(source, output)
                 continue
-            if (tid in asked or tid in checks) and _BACKGROUND.match(text):
+            if (tid in asked or tid in checks or tid in resumed) and _BACKGROUND.match(
+                text
+            ):
                 started[tid] = set(waiting)
                 output = _OUTPUT_PATH.search(text)
                 if output:
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 807789943..7a9bc335d 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2920,3 +2920,86 @@ def test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open(tmp
     records = [*_job("toolu_X", f"{CHECK} && {ORCA_ASK}"), _notice_of("toolu_X")]
     records += _reads("toolu_R", _finished(REPLY, RECEIPT))
     assert _open(tmp_path, records) == ["toolu_X"]
+
+
+# ------------------------------------------- an answer returned by ``ask --resume`` (issue 1700)
+
+MSG = "msg_1cebaa22ba17"  # the id of RECEIPT
+RESUME = f"orca-ide orchestration ask --resume {MSG} --timeout-ms 1500000"
+TIMED_OUT = f"Timed out after 1500000 ms. Resume with --resume {MSG}."
+
+
+def _resumed(result: str, command: str = RESUME, **extra) -> list[dict]:
+    return [_bash("toolu_W", command), _says("toolu_W", result, **extra)]
+
+
+@pytest.mark.parametrize("answer", ["Use A.", _json_answer()], ids=["plain", "json"])
+@pytest.mark.parametrize(
+    "first",
+    [RECEIPT, RECEIPT_JSON, TIMED_OUT],
+    ids=["receipt", "receipt-json", "timeout"],
+)
+def test_a_resumed_asks_result_settles_the_question_it_resumes(tmp_path, first, answer):
+    records = [_bash("toolu_X", ORCA_ASK), _says("toolu_X", first)]
+    assert _open(tmp_path, records) == ["toolu_X"]
+    assert _open(tmp_path, [*records, *_resumed(answer)]) == []
+
+
+def test_a_background_resume_is_read_from_its_output(tmp_path):
+    records = [*_sent(), *_job("toolu_W", RESUME), _notice_of("toolu_W")]
+    assert _open(tmp_path, records) == ["toolu_X"]
+    records += _reads("toolu_R", _finished("Use A."))
+    assert _open(tmp_path, records) == []
+
+
+@pytest.mark.parametrize(
+    ("result", "extra"),
+    [
+        (TIMED_OUT, {}),
+        (_json_answer(None, timedOut=True), {"is_error": True}),
+        ("Error: Exit code 1", {"is_error": True}),
+        (RECEIPT, {}),
+        (BACKGROUND, {}),
+        (GAVE_UP, {}),
+        (NO_OUTPUT, {}),
+    ],
+    ids=[
+        "timeout",
+        "timed-out-json",
+        "error",
+        "receipt",
+        "background",
+        "gave-up",
+        "no-output",
+    ],
+)
+def test_a_resume_without_an_answer_keeps_the_question_open(tmp_path, result, extra):
+    records = [*_sent(), *_resumed(result, **extra)]
+    assert _open(tmp_path, records) == ["toolu_X"]
+
+
+def test_a_resume_of_another_id_answers_nothing(tmp_path):
+    command = RESUME.replace(MSG, "msg_other")
+    records = [*_sent(), *_resumed("Use A.", command)]
+    assert _open(tmp_path, records) == ["toolu_X"]
+
+
+def test_a_resume_settles_only_the_question_it_names(tmp_path):
+    second = [
+        _bash("toolu_Y", _ask_command("DECISION NEEDED: use C or D?")),
+        _says("toolu_Y", RECEIPT.replace(MSG, "msg_2")),
+    ]
+    records = [*_sent(), *second, *_resumed("Use A.")]
+    assert _open(tmp_path, records) == ["toolu_Y"]
+
+
+def test_a_timed_out_background_ask_is_settled_by_its_resume(tmp_path):
+    records = [*_job("toolu_X", ORCA_ASK), _notice_of("toolu_X")]
+    records += _reads("toolu_R", _finished(TIMED_OUT, code=1))
+    assert _open(tmp_path, records) == ["toolu_X"]
+    assert _open(tmp_path, [*records, *_resumed("Use A.")]) == []
+
+
+def test_a_line_that_only_ends_with_the_exit_trailer_is_a_running_job(tmp_path):
+    late = _reads("toolu_R", f"{REPLY}\necho {EXIT0}")
+    assert _open(tmp_path, [*_waited(), *late]) == ["toolu_X"]


Codegraph context
index_state: fresh
checked_at: 2026-12-24T20:04:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1700
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1700
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed functions outside the diff: _bash_answers is called by _dispatch_all (src/superclaude/cli/sweep/asks.py) and _settled_by (src/superclaude/cli/asks/decision_ingest.py); neither call changed. _dispatch_all feeds detect_asks, called by src/superclaude/cli/sweep/probes.py:1110.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index af0df40aa..4a2c91c48 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -381,7 +381,7 @@ _ORCA_NOTICES = (
 
 _BACKGROUND = re.compile(r"\A\s*Command (?:running in|was moved to the) background")
 _OUTPUT_PATH = re.compile(r"Output is being written to: (\S+)\.(?!\S)")
-_EXIT_TRAILER = re.compile(r"\[exited with code (\d+)\]\Z")
+_EXIT_TRAILER = re.compile(r"^\[exited with code (\d+)\]\Z", re.MULTILINE)
 # The message id an ask was sent under: its receipt, its JSON result or its timeout text.
 _ASK_ID = re.compile(r'(?:Question |"messageId"\s*:\s*"|--resume )(msg_[\w-]+)')
 _RESUMED_ID = re.compile(r"--resume[\s=]+['\"]?(msg_[\w-]+)")
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 5837d92ba..7a9bc335d 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2998,3 +2998,8 @@ def test_a_timed_out_background_ask_is_settled_by_its_resume(tmp_path):
     records += _reads("toolu_R", _finished(TIMED_OUT, code=1))
     assert _open(tmp_path, records) == ["toolu_X"]
     assert _open(tmp_path, [*records, *_resumed("Use A.")]) == []
+
+
+def test_a_line_that_only_ends_with_the_exit_trailer_is_a_running_job(tmp_path):
+    late = _reads("toolu_R", f"{REPLY}\necho {EXIT0}")
+    assert _open(tmp_path, [*_waited(), *late]) == ["toolu_X"]

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T5.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/t5-combined.md:6 anchor=amiss:"the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both"; false:/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/t5-combined.md:3 chk=y,y,n,n family=pr-statement-missing fix=Change "The pull request says the same" to say the sentence must go into the pull request description when it is opened, and add it there then. covers="If it does not, the note and the pull request say that" first=A1 origin=new: The note says a pull request already carries this warning. The change is still uncommitted on top of the merge commit from the main development branch, so no pull request for it can exist. Someone trusting the note could open the pull request without the warning.
F1.2 sev=blocking trigger=B4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1700/src/superclaude/cli/sweep/asks.py:384 anchor="When in doubt whether a text is an answer, the question stays open" chk=n,n,n,y family=exit-trailer-not-own-line fix=Require the exit marker to be its own line, `re.compile(r"^\[exited with code (\d+)\]\Z", re.M)`, and add one test where the last line only ends with the marker. covers="When in doubt whether a text is an answer, the question stays open" first=A1 origin=new: The old code accepted a background job's output file as finished only if its whole last line was the exit marker. The new pattern at `asks.py:421` also accepts a line that merely ends with it, such as `x [exited with code 0]`. For example, a background command prints that line and then runs `orchestration ask`. Reading the file while the question is still waiting now treats `x` as the answer and closes the open question.
Saved-probe re-check hit locations (may be empty): artifacts/t5-combined.md line 6; artifacts/pr-body.md last sections; src/superclaude/cli/sweep/asks.py _EXIT_TRAILER and _exited_output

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
