0bc39aa221ab5652af9d9a31ae5d405c991f06b5
Review one task for spec compliance.

Task brief: ## Task 4: Count a whole read of a finished job's output file as that command's late result

Depends on: Task 3

In `_bash_answers`, remember the output file of each Bash `orchestration check` and `orchestration ask` that went to the background: from the command's own result (`Output is being written to: <path>.`) and from its `<task-notification>` user record (`<tool-use-id>`, `<output-file>`).

A later result is a late result of that command only when all of these hold: it is a `Read` of exactly that path with no `offset` and no `limit`, or a Bash command that is `cat` of that path alone (quoted or not); it is not an error; and, after removing Read line numbers, `<system-reminder>` blocks and `{"_keepalive"` lines, its last non-blank line is `[exited with code 0]` (S-03). Anything else (`tail`, `grep`, `wc`, `ls`, a partial read, a running or failed job, a placeholder for an empty file) is ignored. Remove the trailer, then handle the text exactly as the original command's own result: the same receipt split for a command that both checks and asks, the same reply rules (`--all` and `--peek` never answer, one reply id answers once) and the Task 3 function for an ask. A reply printed above a send receipt never answers the ask of that same command.

A reply first seen in a late result may answer only asks that were waiting when the job's own start result arrived. A question asked after that is never closed by it (S-05).

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
T4.AC1 Tests in `tests/sweep/test_asks.py` use the record shapes listed under `## Run state` and `## Resolved symbols` of `./artifacts/codegraph-grounding.md`, the `Read` result ending in an empty numbered line after the trailer (S-03): a sent ask, a background `check --wait`, its notice and a whole `Read` of the output holding a `Re: Question` reply (plain, and pretty-printed JSON) leaves no ask; a `cat` of the file does the same; so does a background `ask` whose finished output holds the answer. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
T4.AC2 The ask stays listed after: `tail -n 2`, `ls -l`, `wc -l` and a `Read` with an offset of a finished receipt-only file; a whole read of a receipt-only file; output with only keep-alive lines and the trailer; a trailer with exit code 1; a `--peek` check; another file.
T4.AC3 With two asks, one sent after the job's notice, the late reply settles only the earlier one; the same holds with no notice. A check-then-ask command's late text with an old reply above its receipt leaves its own ask open.
T4.AC4 A test in `tests/asks/test_decision_cursor.py` shows `settled_by` of the dispatch ask is the uuid of the reading result.
T4.AC5 Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110
(The plan is /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/TASK-WF-issueSummary-20261224-200100.md; `./artifacts/` is under /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100.)
Global constraints: ## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the decision ledger's record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there). The reader's own cursor file may hold one more field.
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are.
- Known limit, left for a follow-up issue and not one of the three cases: a printed `DECISION NEEDED:` question and a selection ask are settled exactly as today, so a later background notice still drops a printed one.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout, empty text or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.


Start sha: 0bc39aa221ab5652af9d9a31ae5d405c991f06b5
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index d9f68ed69..4676ece12 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -755,7 +755,8 @@ class ForwardAsk:
     ``asked`` is the ``asked`` event of the ask (written now, or already in the ledger).
     ``settled_by`` is the ``uuid`` of the person-looking reply that ended a marker ask, of the
     ``tool_result`` record of a selection ask, or of the record whose result answered a Dispatch
-    ask (its own, or a later ``check``); None while it is open.
+    ask (its own, a later ``check``, or a whole read of a finished job's output); None while it is
+    open.
     """
 
     asked: dict[str, Any]
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index aae503ce6..9b004bd18 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -30,6 +30,7 @@ from __future__ import annotations
 
 import json
 import re
+import shlex
 from bisect import bisect_right
 from collections.abc import Callable
 from dataclasses import replace
@@ -377,13 +378,52 @@ _ORCA_NOTICES = (
 )
 
 
+_BACKGROUND = re.compile(r"\A\s*Command (?:running in|was moved to the) background")
+_OUTPUT_PATH = re.compile(r"Output is being written to: (\S+)\.(?!\S)")
+_EXITED = "[exited with code 0]"
+
+
+def _without_keepalive(text: str) -> str:
+    return "\n".join(
+        ln for ln in text.split("\n") if not ln.startswith('{"_keepalive"')
+    )
+
+
+def _whole_read(block: dict) -> str | None:
+    """The file a tool use reads whole: a ``Read`` with no offset or limit, or ``cat`` of it alone."""
+    tool_input = block.get("input")
+    if not isinstance(tool_input, dict):
+        return None
+    if block.get("name") == "Read":
+        path = tool_input.get("file_path")
+        whole = "offset" not in tool_input and "limit" not in tool_input
+        return path if whole and isinstance(path, str) else None
+    command = tool_input.get("command")
+    if block.get("name") != "Bash" or not isinstance(command, str):
+        return None
+    try:
+        words = shlex.split(command)
+    except ValueError:
+        return None
+    return words[1] if len(words) == 2 and words[0] == "cat" else None
+
+
+def _finished_output(text: str, numbered: bool) -> str | None:
+    """What a whole read of a job's output file shows, or None unless the job exited with 0."""
+    text = re.sub(r"(?s)<system-reminder>.*?</system-reminder>", "", text)
+    if numbered:  # the line numbers of ``Read``
+        text = re.sub(r"(?m)^ *\d+(?:\t|→)", "", text)
+    body = _without_keepalive(text).rstrip()
+    if body.split("\n")[-1] != _EXITED:
+        return None
+    return body[: -len(_EXITED)].rstrip()
+
+
 def _ask_result_answers(block: dict, text: str) -> bool:
     """Whether the result of a Bash ask is its answer. When in doubt, the ask stays open."""
     if block.get("is_error") or any(notice in text for notice in _ORCA_NOTICES):
         return False
-    rest = "\n".join(
-        ln for ln in text.split("\n") if not ln.startswith('{"_keepalive"')
-    ).strip()
+    rest = _without_keepalive(text).strip()
     if rest in ("", "(Bash completed with no output)"):
         return False
     try:
@@ -439,8 +479,13 @@ def _reply_ids(text: str) -> list[str]:
 def _bash_answers(records: list[dict]) -> dict[str, str]:
     """``{tool use id of a Bash ask: uuid of the record that answered it}``.
 
-    ``_ask_result_answers`` says whether the ask's own result answers it. A reply can answer only the asks that were out when its id was first seen in any
-    ``check`` result; an ordinary ``check`` then gives it to the latest of them still open, once.
+    ``_ask_result_answers`` says whether the ask's own result answers it. A reply can answer only
+    the asks that were out when its id was first seen in any ``check`` result; an ordinary
+    ``check`` then gives it to the latest of them still open, once.
+
+    A ``check`` or ``ask`` that went to the background has a late result: a whole read of its
+    output file after it exited with 0. That text is judged like the command's own result, and a
+    reply first seen there can answer only the asks that were out when the command started.
     """
     asked: dict[str, int] = {}  # tool use id -> order of the ask
     checks: dict[
@@ -451,7 +496,42 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
         str, set[str]
     ] = {}  # reply id -> asks waiting when it was first seen
     answered: dict[str, str] = {}
+    started: dict[str, set[str]] = {}  # background command -> asks out when it started
+    outputs: dict[str, str] = {}  # output file -> the background command writing it
+    reading: dict[str, tuple[str, bool]] = {}  # whole read -> (command, numbered)
+
+    def judge(
+        tid: str, block: dict, text: str, uuid: str, then: set[str] | None = None
+    ) -> None:
+        """Read ``text`` as the result of command ``tid``; ``then`` marks a late result."""
+        sent = _SENT.search(text)
+        if tid in asked and tid in checks and sent:
+            # printed above the receipt: read before this question went out
+            before = waiting if then is None else then
+            for mid in _reply_ids(text[: sent.start()]):
+                can_answer.setdefault(mid, before - {tid})
+        if tid in asked:
+            if _ask_result_answers(block, text):
+                answered.setdefault(tid, uuid)
+            elif sent or _RESUMABLE.search(text):
+                waiting.add(tid)  # a refused ask never waits: no reply is its own
+        if tid in checks:
+            for mid in _reply_ids(text):
+                out = waiting if then is None else then | (waiting & {tid})
+                seen_by = can_answer.setdefault(mid, set(out))
+                open_asks = seen_by - answered.keys()
+                if checks[tid] and not block.get("is_error") and open_asks:
+                    can_answer[mid] = set()  # one reply answers once
+                    latest = max(open_asks, key=asked.__getitem__)
+                    answered[latest] = uuid
+
     for record in records:
+        notice = _text_of(record).lstrip() if record["type"] == "user" else ""
+        if notice.startswith("<task-notification>"):
+            job = re.search(r"<tool-use-id>([^<]+)</tool-use-id>", notice)
+            output = re.search(r"<output-file>([^<]+)</output-file>", notice)
+            if job and output and job.group(1) in started:
+                outputs[output.group(1)] = job.group(1)
         for b in _blocks(record):
             if record["type"] == "assistant":
                 tool_input = b.get("input")
@@ -459,12 +539,12 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
                     tool_input.get("command") if isinstance(tool_input, dict) else None
                 )
                 tid = b.get("id")
-                if (
-                    b.get("type") != "tool_use"
-                    or b.get("name") != "Bash"
-                    or not isinstance(tid, str)
-                    or not isinstance(command, str)
-                ):
+                if b.get("type") != "tool_use" or not isinstance(tid, str):
+                    continue
+                source = outputs.get(_whole_read(b) or "")
+                if source:
+                    reading[tid] = (source, b.get("name") == "Read")
+                if b.get("name") != "Bash" or not isinstance(command, str):
                     continue
                 if (
                     _ORCA_ASK.search(command)
@@ -478,24 +558,18 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
             if b.get("type") != "tool_result":
                 continue
             text = _result_text(b)
-            sent = _SENT.search(text)
-            if tid in asked and tid in checks and sent:
-                # printed above the receipt: read before this question went out
-                for mid in _reply_ids(text[: sent.start()]):
-                    can_answer.setdefault(mid, set(waiting))
-            if tid in asked:
-                if _ask_result_answers(b, text):
-                    answered[tid] = record["uuid"]
-                elif sent or _RESUMABLE.search(text):
-                    waiting.add(tid)  # a refused ask never waits: no reply is its own
-            if tid in checks:
-                for mid in _reply_ids(text):
-                    seen_by = can_answer.setdefault(mid, set(waiting))
-                    open_asks = seen_by - answered.keys()
-                    if checks[tid] and not b.get("is_error") and open_asks:
-                        can_answer[mid] = set()  # one reply answers once
-                        latest = max(open_asks, key=asked.__getitem__)
-                        answered[latest] = record["uuid"]
+            if tid in reading:
+                source, numbered = reading[tid]
+                late = None if b.get("is_error") else _finished_output(text, numbered)
+                if late is not None:
+                    judge(source, b, late, record["uuid"], started[source])
+                continue
+            if (tid in asked or tid in checks) and _BACKGROUND.match(text):
+                started[tid] = set(waiting)
+                output = _OUTPUT_PATH.search(text)
+                if output:
+                    outputs[output.group(1)] = tid
+            judge(tid, b, text, record["uuid"])
     return answered
 
 
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
index 372f2ca51..a5c79f717 100644
--- a/tests/asks/test_decision_cursor.py
+++ b/tests/asks/test_decision_cursor.py
@@ -1538,3 +1538,20 @@ def test_a_failed_write_does_not_save_the_reply_it_did_not_record(world, tmp_pat
         tick(world, tmp_path, [tape, other], lock_timeout=0.2)
     tick(world, tmp_path, tape)
     assert [e["kind"] for e in asked_events(world.w1_file)] == ["dispatch"]
+
+
+@pytest.mark.stand_in
+def test_an_ask_answered_in_a_read_output_file_is_settled_by_that_read(world, tmp_path):
+    ask = "orca orchestration ask --question 'Use A or B?'"
+    moved = "Command running in background with ID: b1. Output is being written to: /tmp/b1.output."
+    output = "1\tUse A.\n2\t[exited with code 0]\n3\t"
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        tm.uses("d1", "toolu_dsp", "Bash", {"command": ask}, 1),
+        tm.returns("u1", "toolu_dsp", moved, 2),
+        tm.uses("d2", "toolu_read", "Read", {"file_path": "/tmp/b1.output"}, 3),
+        tm.returns("u2", "toolu_read", output, 4),
+    )
+    out = tick(world, tmp_path, tape)
+    assert [(a.asked["kind"], a.settled_by) for a in out.asks] == [("dispatch", "u2")]
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 159aeb836..807789943 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2770,3 +2770,153 @@ def test_an_asks_own_answer_settles_it(tmp_path, result):
 def test_an_asks_own_result_without_an_answer_keeps_it_open(tmp_path, result):
     records = [_bash("toolu_X", ORCA_ASK), _says("toolu_X", result)]
     assert _open(tmp_path, records) == ["toolu_X"]
+
+
+# ------------------------------------------- a late result read from a job's output (issue 1700)
+
+OUTPUT = "/tmp/x.output"  # the file BACKGROUND names
+EXIT0 = "[exited with code 0]"
+
+
+def _numbered(text: str) -> str:
+    """A whole ``Read`` of a finished job's file: numbered lines, then one empty numbered line."""
+    return "".join(f"{n}\t{line}\n" for n, line in enumerate(text.split("\n"), 1)) + (
+        f"{text.count(chr(10)) + 2}\t"
+    )
+
+
+def _finished(*lines: str, code: int = 0) -> str:
+    return "\n".join(['{"_keepalive":true}', *lines, f"[exited with code {code}]"])
+
+
+def _read(tid: str, path: str = OUTPUT, **extra) -> dict:
+    block = {
+        "type": "tool_use",
+        "id": tid,
+        "name": "Read",
+        "input": {"file_path": path, **extra},
+    }
+    return _rec("assistant", [block], "2026-12-02T10:00:00.000Z")
+
+
+def _reads(tid: str, text: str, path: str = OUTPUT, **extra) -> list[dict]:
+    return [_read(tid, path, **extra), _says(tid, _numbered(text))]
+
+
+def _job(tid: str, command: str) -> list[dict]:
+    return [_bash(tid, command), _says(tid, BACKGROUND)]
+
+
+def _notice_of(tid: str, path: str = OUTPUT) -> dict:
+    text = (
+        f"<task-notification>\n<task-id>b1</task-id>\n<tool-use-id>{tid}</tool-use-id>\n"
+        f"<output-file>{path}</output-file>\n<status>completed</status>\n"
+        "</task-notification>"
+    )
+    return _rec("user", text, "2026-12-02T10:01:00.000Z")
+
+
+PRETTY = json.dumps(json.loads(_json_check(("msg_1", "A")).split("\n", 1)[1]), indent=2)
+
+
+def _waited() -> list[dict]:
+    """A sent ask, then a background ``check --wait`` and its notice."""
+    return [*_sent(), *_job("toolu_C", CHECK), _notice_of("toolu_C")]
+
+
+@pytest.mark.parametrize("output", [REPLY, PRETTY], ids=["plain", "pretty-json"])
+@pytest.mark.parametrize("how", ["read", "cat", "cat-quoted"])
+def test_a_reply_read_from_a_background_checks_output_settles_the_ask(
+    tmp_path, how, output
+):
+    text = _finished(output)
+    command = f"cat {OUTPUT}" if how == "cat" else f"cat '{OUTPUT}'"
+    late = (
+        _reads("toolu_R", text) if how == "read" else _checked("toolu_R", text, command)
+    )
+    assert _open(tmp_path, _waited()) == ["toolu_X"]
+    assert _open(tmp_path, [*_waited(), *late]) == []
+
+
+def test_a_read_with_a_reminder_block_is_still_whole(tmp_path):
+    body = _numbered(_finished(REPLY)) + "\n<system-reminder>\nnote\n</system-reminder>"
+    late = [_read("toolu_R"), _says("toolu_R", body)]
+    assert _open(tmp_path, [*_waited(), *late]) == []
+
+
+def test_a_job_moved_to_the_background_is_found_by_its_notice(tmp_path):
+    records = [*_sent(), _bash("toolu_C", CHECK), _says("toolu_C", MOVED)]
+    records += [_notice_of("toolu_C"), *_reads("toolu_R", _finished(REPLY))]
+    assert _open(tmp_path, records) == []
+
+
+@pytest.mark.parametrize(
+    "output",
+    ["Use A.", _json_answer()],
+    ids=["plain", "json"],
+)
+def test_a_background_asks_own_finished_output_settles_it(tmp_path, output):
+    records = [*_job("toolu_X", ORCA_ASK), _notice_of("toolu_X")]
+    assert _open(tmp_path, records) == ["toolu_X"]
+    assert _open(tmp_path, [*records, *_reads("toolu_R", _finished(output))]) == []
+
+
+@pytest.mark.parametrize(
+    "late",
+    [
+        lambda: _checked("toolu_R", _finished(REPLY), f"tail -n 2 {OUTPUT}"),
+        lambda: _checked("toolu_R", _finished(REPLY), f"ls -l {OUTPUT}"),
+        lambda: _checked("toolu_R", _finished(REPLY), f"wc -l {OUTPUT}"),
+        lambda: _checked("toolu_R", _finished(REPLY), f"cat {OUTPUT} /tmp/y"),
+        lambda: _reads("toolu_R", _finished(REPLY), offset=2),
+        lambda: _reads("toolu_R", _finished(REPLY), limit=9),
+        lambda: _reads("toolu_R", _finished(REPLY), path="/tmp/y.output"),
+        lambda: _reads("toolu_R", _finished(RECEIPT)),
+        lambda: _reads("toolu_R", _finished()),
+        lambda: _reads("toolu_R", _finished(REPLY, code=1)),
+        lambda: _reads("toolu_R", '{"_keepalive":true}\n' + REPLY),
+        lambda: [
+            _read("toolu_R"),
+            _says("toolu_R", _numbered(_finished(REPLY)), is_error=True),
+        ],
+    ],
+    ids=[
+        "tail",
+        "ls",
+        "wc",
+        "cat-two-files",
+        "offset",
+        "limit",
+        "other-file",
+        "receipt-only",
+        "keepalive-only",
+        "exit-1",
+        "still-running",
+        "read-error",
+    ],
+)
+def test_anything_but_a_whole_read_of_a_finished_answer_keeps_the_ask_open(
+    tmp_path, late
+):
+    assert _open(tmp_path, [*_waited(), *late()]) == ["toolu_X"]
+
+
+def test_a_background_peek_check_answers_nothing(tmp_path):
+    records = [*_sent(), *_job("toolu_C", CHECK + " --peek"), _notice_of("toolu_C")]
+    assert _open(tmp_path, [*records, *_reads("toolu_R", _finished(REPLY))]) == [
+        "toolu_X"
+    ]
+
+
+@pytest.mark.parametrize("notice", [True, False], ids=["notice", "no-notice"])
+def test_a_late_reply_never_closes_an_ask_sent_after_the_job_started(tmp_path, notice):
+    records = [*_sent("toolu_1"), *_job("toolu_C", CHECK)]
+    records += [_notice_of("toolu_C")] if notice else []
+    records += [*_sent("toolu_2"), *_reads("toolu_R", _finished(REPLY))]
+    assert _open(tmp_path, records) == ["toolu_2"]
+
+
+def test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open(tmp_path):
+    records = [*_job("toolu_X", f"{CHECK} && {ORCA_ASK}"), _notice_of("toolu_X")]
+    records += _reads("toolu_R", _finished(REPLY, RECEIPT))
+    assert _open(tmp_path, records) == ["toolu_X"]


Codegraph context
index_state: fresh
checked_at: 2026-12-24T20:04:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1700
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1700
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed functions outside the diff: _bash_answers is called by _dispatch_all (src/superclaude/cli/sweep/asks.py) and _settled_by (src/superclaude/cli/asks/decision_ingest.py); neither call changed. _dispatch_all feeds detect_asks, called by src/superclaude/cli/sweep/probes.py:1110.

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
