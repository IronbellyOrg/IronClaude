5720847ae2bdcd1d4afff70ed27183afc056995c
Review one task for spec compliance.

Task brief: ## Task 4: Type a screen answer and prove it was read

Depends on: Task 3

Add `typed_line` to `src/superclaude/cli/asks/decision_decide.py`: one line, `[coordinator] For your question <q- code> ("<first 80 characters of the question>"): ` plus the lines of `_decide_lines` joined by spaces, without the acknowledgement line, with line breaks and control characters collapsed to spaces and the characters ``$ ` \ ; | & < > !`` removed, so the line runs nothing even if the pane is a bare shell. In `src/superclaude/cli/asks/decide_commands.py`:
- New `asks decide type-answer <ask id> --run-dir <folder>`, for marker rows with a recorded route `answer`. Just before typing it refuses `ask_closed` (row no longer open), `not_dispatch` or `person_typed` (Task 2 proof run again), `no_terminal` (released), `session_moved` (the transcript is not the newest `*.jsonl` of its folder), `moved_on` (the transcript holds an assistant record or a prompt after the record that asked, the `rec:<uuid>` of the ask id: the worker is working or has asked something else, so the line could answer the wrong thing or confirm a permission prompt) and `already_typed` (the run folder holds `typed.json`, or a delivery note). Its last check (A1), just before writing `typed.json`, reads the screen with `terminal read --terminal <handle> --screen --json`, allowed by `ASK_TYPE`, and takes `result.terminal.tail` (a list or a string) as `behind_ccsession` does (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1927`). It goes on only when Claude Code's input box is recognised (a `❯` row alone is not the box: a shell may use that mark after Claude exits, P2), its `❯` row holds nothing else, and no spinner, `esc to interrupt`, permission prompt or selection prompt shows. Anything else (a failed or timed-out read, bad JSON, an empty tail, any text after `❯`, a grey suggestion included) refuses `not_idle`, types nothing and writes no `typed.json`. A short gap between this read and the send remains. Else it writes `typed.json`, then sends with the argument list `terminal send --terminal <handle> --text <line> --enter` through `checked_runner` and a new policy `ASK_TYPE` in `src/superclaude/cli/asks/policy.py`, beside `ASK_SEND` (line 58). A failed send gives `send_failed` and keeps `typed.json`, so it is never typed twice.
- `delivered` accepts exactly one of `--message-id` and the new flag `--read-back`. `--read-back`, for marker rows, finds in the proven transcript a prompt at or after the `typed.json` time whose unwrapped text, with spaces collapsed, equals the typed line, and stores `readback:<record uuid>` as `message_id`. None found: `not_read_back`, nothing written. `--message-id` on a marker row is refused `bad_message_id`.
- The "Routed but not sent" line of `sent` (`_unsent_line`, line 708) says for a marker row: check the worker's terminal, type nothing again, ask the person.
- `reply-text --kind decide` refuses a marker row (`screen_row`); for a dispatch row it also refuses `ask_closed`, and runs the proof again, refusing `not_dispatch` or `person_typed`.

Acceptance criteria:
T4.AC1: Tests in `tests/asks/test_decision_decide_reply.py` show the typed line is one line, starts with `[coordinator] `, names the question's code, says it is Decide's recommendation and not an owner decision, holds none of the removed characters for a rationale that holds them all, and is not a person's reply to `_is_human_reply`, plain or pasted.
T4.AC2: Tests in `tests/asks/test_decision_decide_commands.py` cover each refusal of `type-answer`, that a second call types nothing, that the send is one argument list, a successful read-back (plain and pasted) that `sent` then lists, `not_read_back`, and both or neither of the two `delivered` flags. Tests of that file that pin old behaviour change: the nine-subcommand list (lines 140-157), the "Send it or relay the question" text on marker rows (lines 710-734) and the `reply-text --kind decide` tests (lines 462-489 and 527-544), which need the proof stubbed (B3).
T4.AC3: The send is visible to the call-site inventory: its runner name is added to `RUNNERS` in `tests/engine/callsites.py`, to `CALLS` and `SEND_SITES` in `tests/engine/test_callsite_inventory.py`, `ASK_TYPE` to `POLICIES` there (B4), and `ASK_TYPE` to `ASK_POLICIES` in `tests/engine/test_callsite_static.py`; the tests under `tests/engine/` pass. The screen read is a second Orca call with its own `CALLS` row there, and the terminal handle pattern of `ASK_TYPE` is strict, so it does not match the paid harness's read (`tests/paid/harness.py:521`) (F1).
T4.AC4: A dispatch row's `delivered --message-id` behaves as before.
T4.AC5: The `type-answer` screen cases use real captures (idle, typed text, grey suggestion, busy, permission prompt); only the idle one types. A session that may not read Orca asks the coordinator for the captures (A1).
T4.AC6: Real captures of a bare shell, one of them with `❯` as its prompt mark and one from a pane right after Claude exits, with any leftover input box above the shell prompt (F2), refuse `not_idle` (P2).
T4.AC7: Start state: coordinator session, a routed `type` answer for a worker whose terminal is idle; id: Run id from `orca orchestration run-current` (`src/superclaude/cli/sweep/probes.py:609`), terminal handle from the worker list; expected: the line is typed once and `delivered --read-back` records only after it is in the transcript; evidence: the type-answer and read-back cases of `tests/asks/test_decision_decide_commands.py`
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: 5720847ae2bdcd1d4afff70ed27183afc056995c
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decide_commands.py b/src/superclaude/cli/asks/decide_commands.py
index 694900138..7bbe8af74 100644
--- a/src/superclaude/cli/asks/decide_commands.py
+++ b/src/superclaude/cli/asks/decide_commands.py
@@ -1,7 +1,7 @@
 """``superclaude asks decide``: build a Decide request, route its result, reply, list, and keep the side-by-side results.
 
-Nine subcommands. The coordinator runs them on each newly relayed Dispatch question
-(``refs/watch.md``): five for the Decide step (issue 1623) and four ``shadow-`` ones for the trial
+Ten subcommands. The coordinator runs them on each newly relayed question
+(``refs/watch.md``): six for the Decide step (issues 1623 and 1685) and four ``shadow-`` ones for the trial
 beside the person (issue 917). Each prints one JSON object (``sent`` and ``shadow-status`` print
 plain lines) and uses the exit codes
 of ``asks decided``: 0 applied, 2 refused with a token, 3 failed. The rule itself lives in
@@ -19,6 +19,7 @@ import json
 import os
 import re
 import stat
+import subprocess
 import sys
 from pathlib import Path
 from typing import Any
@@ -26,6 +27,7 @@ from typing import Any
 import click
 
 from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
+from superclaude.cli.engine.orca import orca_runner
 from superclaude.cli.engine.state import LockTimeout, write_atomic
 
 from . import decide_worker, decision_record, decision_shadow, decision_store
@@ -41,7 +43,15 @@ from .decision_commands import (
 )
 from .decision_fold import Fold, fold
 from .decision_store import Failure, coordinator_checkout
+from .policy import ASK_TYPE, checked_runner
 
+# The only runner here that types into a terminal; the policy checks each argv first.
+type_runner = checked_runner(ASK_TYPE, lambda: orca_runner)
+
+TYPED_FILE = (
+    "typed.json"  # written in the run folder by ``type-answer`` before it types
+)
+TYPED_SCHEMA = "decide-typed/1"
 DEFAULT_OUT_ROOT = Path(".dev") / "decide"
 SENT_QUESTION_CHARS = 60
 NO_SENT_LINE = "No Decide answers are waiting for the owner."
@@ -239,13 +249,14 @@ def _finish(run) -> None:
 
 @click.group("decide")
 def decide_group() -> None:
-    """Run Decide on a relayed Dispatch question and apply the written escalation rule (issue 1623).
+    """Run Decide on a relayed question and apply the written escalation rule (issue 1623).
 
     ``shadow-status``, ``shadow-pair``, ``shadow-map`` and ``shadow-record`` run the trial beside
     the person and keep its results (issue 917).
 
     Subcommands: ``build`` (a request, or a refusal and no draft), ``route`` (record the result and
     say answer or escalate; ``answer`` needs ``--live``), ``reply-text`` (the text to send a worker),
+    ``type-answer`` (type the answer to a screen question into the worker's idle terminal),
     ``delivered`` (record that the send succeeded) and ``sent`` (the answers the owner has not yet
     seen). Exit 0 applied, 2 refused, 3 failed.
     """
@@ -554,8 +565,9 @@ def reply_text_command(
     ``decide`` needs ``--run-dir`` and the route ``answer`` recorded for that run (so a draft is
     never sent). ``fact`` needs ``--fact`` and at least one ``--source``. ``owner`` quotes the
     answer the ledger applies. Exit 2 (refused): unmatched, not_routed_answer, no_request,
-    request_mismatch, record_changed (the folder no longer gives the recorded answer), or a
-    token of the reply text (no_source, no_fact, not_answered, confidence_not_high, no_pick).
+    request_mismatch, record_changed (the folder no longer gives the recorded answer), screen_row
+    (a screen question is answered by ``type-answer``), ask_closed, not_dispatch, person_typed, or
+    a token of the reply text (no_source, no_fact, not_answered, confidence_not_high, no_pick).
     """
 
     def run() -> dict:
@@ -565,7 +577,13 @@ def reply_text_command(
             raise _Stop(2, "unmatched")
         try:
             if kind == "decide":
-                text = dd.reply_text("decide", **_decide_parts(state, ask_id, run_dir))
+                if row.get("kind") == "marker":
+                    raise _Stop(2, "screen_row")
+                if row.get("status") != "open":
+                    raise _Stop(2, "ask_closed")
+                parts = _decide_parts(state, ask_id, run_dir)
+                _proof_or_stop(row)  # still a worker, and nobody typed meanwhile
+                text = dd.reply_text("decide", **parts)
             elif kind == "fact":
                 text = dd.reply_text("fact", fact=fact, sources=list(sources))
             else:
@@ -600,9 +618,130 @@ def _decide_parts(state: _State, ask_id: str, run_dir: Path | None) -> dict:
     return {"pick": label, "confidence": confidence, "rationale": rationale}
 
 
+# ------------------------------------------------------------------------------ type-answer
+
+
+def _proof_or_stop(row: dict) -> decide_worker.Proof:
+    proof = decide_worker.prove(row)
+    if not proof.dispatch:
+        raise _Stop(2, "not_dispatch", proof.why)
+    if proof.person_typed:
+        raise _Stop(2, "person_typed")
+    return proof
+
+
+def _read_screen(handle: str) -> dict | None:
+    """``result.terminal`` of a screen read, None when it cannot be read."""
+    try:
+        code, out = type_runner(
+            ["terminal", "read", "--terminal", handle, "--screen", "--json"]
+        )
+        reply = json.loads(out) if code == 0 else None
+    except (OSError, ValueError, subprocess.SubprocessError):
+        return None
+    result = reply.get("result") if isinstance(reply, dict) else None
+    terminal = result.get("terminal") if isinstance(result, dict) else None
+    return terminal if isinstance(terminal, dict) else None
+
+
+def _send_line(handle: str, line: str) -> bool:
+    """Type ``line`` and Enter into the terminal; True when Orca reports success."""
+    try:
+        code, _ = type_runner(
+            ["terminal", "send", "--terminal", handle, "--text", line, "--enter"]
+        )
+    except (OSError, subprocess.SubprocessError):
+        return False
+    return code == 0
+
+
+@decide_group.command("type-answer")
+@click.argument("ask_id")
+@click.option(
+    "--run-dir",
+    "run_dir",
+    required=True,
+    type=click.Path(path_type=Path),
+    help="The run folder whose recorded route is answer.",
+)
+def type_answer_command(ask_id: str, run_dir: Path) -> None:
+    """Type the recorded Decide answer of a screen question into the worker's terminal, once.
+
+    Then run ``delivered --read-back``. Exit 2 (nothing typed): unmatched, not_screen_row,
+    ask_closed, not_routed_answer, no_request, request_mismatch, record_changed, already_typed,
+    not_dispatch, person_typed, no_terminal, session_moved, moved_on (the worker went on after it
+    asked) and not_idle (the screen does not show an empty, idle prompt). Exit 3 send_failed: the
+    line may or may not have arrived, and it is never typed again.
+    """
+
+    def run() -> dict:
+        state = _load()
+        row = state.row(ask_id)
+        if row is None:
+            raise _Stop(2, "unmatched")
+        if row.get("kind") != "marker":
+            raise _Stop(2, "not_screen_row")
+        if row.get("status") != "open":
+            raise _Stop(2, "ask_closed")
+        parts = _decide_parts(state, ask_id, run_dir)
+        folder = Path(run_dir)
+        if any(os.path.lexists(folder / n) for n in (TYPED_FILE, DELIVERED_FILE)):
+            raise _Stop(2, "already_typed")
+        proof = _proof_or_stop(row)
+        if proof.released:
+            raise _Stop(2, "no_terminal")
+        if decide_worker.session_moved(proof.transcript):
+            raise _Stop(2, "session_moved")
+        records = decide_worker.read_records(proof.transcript)
+        if decide_worker.moved_on(records, ask_id):
+            raise _Stop(2, "moved_on")
+        try:
+            line = dd.typed_line(
+                str(row.get("code")), str(row.get("question") or ""), **parts
+            )
+        except dd.ReplyRefused as refusal:
+            raise _Stop(2, refusal.reason) from refusal
+        # the last check: nothing runs between this read and the send but the note
+        screen = _read_screen(proof.terminal)
+        if screen is None or not decide_worker.idle_prompt(screen):
+            raise _Stop(2, "not_idle")
+        note = {
+            "schema": TYPED_SCHEMA,
+            "ask_id": ask_id,
+            "attempt": folder.name,
+            "line": line,
+            "at": iso_utc(utc_now()),
+        }
+        try:  # written first, so a send that fails or is cut off is never repeated
+            fd = os.open(folder / TYPED_FILE, _FILE_FLAGS, 0o644)
+        except FileExistsError as exc:
+            raise _Stop(2, "already_typed") from exc
+        with os.fdopen(fd, "w", encoding="utf-8") as handle:
+            json.dump(note, handle)
+        if not _send_line(proof.terminal, line):
+            raise _Stop(3, "send_failed")
+        return {"status": "typed", "ask_id": ask_id, "line": line}
+
+    _finish(run)
+
+
 # ------------------------------------------------------------------------------ delivered
 
 
+def _read_back(row: dict, run_dir: Path) -> str:
+    """``readback:<record id>`` of the typed line in the worker's own saved conversation."""
+    typed = _read_json(Path(run_dir) / TYPED_FILE)
+    if isinstance(typed, dict) and typed.get("ask_id") == row.get("ask_id"):
+        proof = decide_worker.prove(row)
+        line = typed.get("line")
+        if proof.transcript and isinstance(line, str):
+            records = decide_worker.read_records(proof.transcript)
+            found = decide_worker.typed_record(records, line, typed.get("at"))
+            if found:
+                return f"readback:{found}"
+    raise _Stop(2, "not_read_back")
+
+
 def _run_dir_of(state: _State, line: dict) -> Path | None:
     """The run folder a ``decided`` line points at (its ``result_ref`` is ``<folder>/result.json``).
 
@@ -643,24 +782,37 @@ def _is_delivered(state: _State, line: dict) -> bool:
 @click.option(
     "--message-id",
     "message_id",
-    required=True,
-    help="The id of the worker message that the reply answered.",
+    default=None,
+    help="The id of the worker message that the reply answered (a Dispatch ask).",
+)
+@click.option(
+    "--read-back",
+    "read_back",
+    is_flag=True,
+    help="Find the typed line in the worker's saved conversation (a screen question).",
 )
-def delivered_command(ask_id: str, run_dir: Path, message_id: str) -> None:
+def delivered_command(
+    ask_id: str, run_dir: Path, message_id: str | None, read_back: bool
+) -> None:
     """Record that the recorded Decide answer for ASK_ID was sent to the worker.
 
-    Run it only after the send succeeded (``orca orchestration reply`` exited 0). It writes
+    Give exactly one of ``--message-id`` and ``--read-back``. With ``--message-id``, run it only
+    after the send succeeded (``orca orchestration reply`` exited 0). With ``--read-back`` it
+    records only a line that the worker's session shows it received. It writes
     ``delivered.json`` in the run folder (a temporary file renamed into place, so an interrupted
     write leaves no half note: a missing, empty or cut note is simply written again); the same call
     again adds nothing. ``sent`` lists an
     answer as sent only when this note exists. Exit 2 (nothing written): unmatched, no_request,
-    request_mismatch, not_routed_answer (no recorded route ``answer`` for this run), bad_message_id,
-    delivered_conflict (a note of another ask or attempt is in the way).
+    request_mismatch, not_routed_answer (no recorded route ``answer`` for this run), bad_flags,
+    bad_message_id (also ``--message-id`` for a screen question), not_screen_row (``--read-back``
+    for another kind), not_read_back and delivered_conflict (a note of another ask or attempt is in
+    the way).
     """
 
     def run() -> dict:
         state = _load()
-        if state.row(ask_id) is None:
+        row = state.row(ask_id)
+        if row is None:
             raise _Stop(2, "unmatched")
         _request_of(ask_id, run_dir)
         attempt = Path(run_dir).name
@@ -669,9 +821,17 @@ def delivered_command(ask_id: str, run_dir: Path, message_id: str) -> None:
         ]
         if not lines or lines[-1].get("route") != "answer":
             raise _Stop(2, "not_routed_answer")
-        message = message_id.strip()
-        if not message or len(message) > MAX_MESSAGE_ID_CHARS:
-            raise _Stop(2, "bad_message_id")
+        if (message_id is None) != read_back:
+            raise _Stop(2, "bad_flags", "give one of --message-id and --read-back")
+        screen = row.get("kind") == "marker"
+        if read_back:
+            if not screen:
+                raise _Stop(2, "not_screen_row")
+            message = _read_back(row, run_dir)
+        else:
+            message = message_id.strip()
+            if screen or not message or len(message) > MAX_MESSAGE_ID_CHARS:
+                raise _Stop(2, "bad_message_id")
         note = {
             "schema": DELIVERED_SCHEMA,
             "ask_id": ask_id,
@@ -719,10 +879,15 @@ def delivered_command(ask_id: str, run_dir: Path, message_id: str) -> None:
 def _unsent_line(row: dict, line: dict) -> str:
     question = " ".join(str(row.get("question") or "").split())[:SENT_QUESTION_CHARS]
     date = str(line.get("at") or "")[:10]
+    todo = (
+        "Check the worker's terminal, type nothing again, and ask the person."
+        if row.get("kind") == "marker"
+        else "Send it or relay the question, then record the send with "
+        "`superclaude asks decide delivered`."
+    )
     return (
         f'Decide answered {row.get("code")} ({question}) with "{line.get("pick")}" on {date}, '
-        "but no send is recorded, so the worker may still be waiting. Send it or relay the "
-        "question, then record the send with `superclaude asks decide delivered`."
+        f"but no send is recorded, so the worker may still be waiting. {todo}"
     )
 
 
diff --git a/src/superclaude/cli/asks/decide_worker.py b/src/superclaude/cli/asks/decide_worker.py
index 1e9fbee83..03fa31f76 100644
--- a/src/superclaude/cli/asks/decide_worker.py
+++ b/src/superclaude/cli/asks/decide_worker.py
@@ -41,6 +41,12 @@ _INTERRUPT = "[Request interrupted"
 _PEER = "Another Claude session sent a message"
 # Automated text. A typed slash command and an interrupt are a person's, so their prefixes are out.
 _AUTOMATED = tuple(p for p in MACHINE_PREFIXES if p not in ("<command-", _INTERRUPT))
+# The lines around Claude Code's input box: the top rule may carry the session name.
+_TOP_RULE = re.compile(r"─{10,}(?: \S.* ─+)?")
+_RULE = re.compile(r"─{10,}")
+_FOOTER = re.compile(r"\s*(?:⏵⏵|⏸|\? for shortcuts)")
+# A turn that is running, or a prompt that waits for a choice.
+_BUSY = re.compile(r"esc to (?:interrupt|cancel)|^\s*[·✢✳✶✻✽*]\s+\S.*…", re.IGNORECASE)
 
 
 @dataclass(frozen=True)
@@ -179,6 +185,63 @@ def _dispatch_of(records: list[dict]) -> str | None:
     return None
 
 
+def session_moved(transcript: Path) -> bool:
+    """True when another conversation of the same folder was written to after ``transcript``."""
+    newest = max(transcript.parent.glob("*.jsonl"), key=lambda p: p.stat().st_mtime_ns)
+    return newest != transcript
+
+
+def moved_on(records: list[dict], ask_id: str) -> bool:
+    """True when the conversation went on after the record that asked (the ``rec:<uuid>`` of the
+    ask id), or that record cannot be found."""
+    asked = re.search(r":rec:([^#]+)#", ask_id)
+    for index, record in enumerate(records):
+        if asked and record.get("uuid") == asked[1]:
+            return any(
+                r.get("type") == "assistant" or prompt_text(r)
+                for r in records[index + 1 :]
+            )
+    return True
+
+
+def typed_record(records: list[dict], line: str, since: object) -> str | None:
+    """The id of the prompt, at or after ``since``, whose text is the typed ``line``."""
+    start, want = parse_time(since), " ".join(line.split())
+    for record in records:
+        at = parse_time(record.get("timestamp"))
+        if start is None or at is None or at < start:
+            continue
+        if " ".join(unwrap_paste(prompt_text(record)).split()) == want:
+            return record.get("uuid")
+    return None
+
+
+def idle_prompt(terminal: dict) -> bool:
+    """True only when a screen read positively shows Claude Code waiting with an empty prompt.
+
+    Orca reports typed but unsent text in ``draft``, not on the screen lines. The input box is the
+    two rules around a bare ``❯`` with the mode line as the last line: a shell may use ``❯`` too, and
+    a box left over above a shell prompt is not the last thing on the screen. Anything else is False.
+    """
+    tail = terminal.get("tail")
+    if isinstance(tail, str):
+        tail = tail.splitlines()
+    if terminal.get("draft") or not isinstance(tail, list):
+        return False
+    lines = [str(line).rstrip() for line in tail]
+    while lines and not lines[-1]:
+        lines.pop()
+    if len(lines) < 4 or any(_BUSY.search(line) for line in lines):
+        return False
+    top, prompt, bottom, footer = lines[-4:]
+    return bool(
+        _TOP_RULE.fullmatch(top)
+        and prompt == "❯"
+        and _RULE.fullmatch(bottom)
+        and _FOOTER.match(footer)
+    )
+
+
 def default_run() -> str:
     return probes.bind_run(probes.Budget())
 
diff --git a/src/superclaude/cli/asks/decision_decide.py b/src/superclaude/cli/asks/decision_decide.py
index 63d8c49c5..fc9099cbd 100644
--- a/src/superclaude/cli/asks/decision_decide.py
+++ b/src/superclaude/cli/asks/decision_decide.py
@@ -534,6 +534,22 @@ def reply_text(kind: str, **parts: Any) -> str:
     return "\n".join([*lines, ACK_LINE])
 
 
+_SHELL_CHARS = re.compile(r"[$`\\;|&<>!]")
+
+
+def typed_line(code: str, question: str, **parts: Any) -> str:
+    """The one line typed into a worker's terminal for a screen question (parts as for ``decide``).
+
+    It starts with ``[coordinator]`` so it is never read as the person's words, and it holds no line
+    break, control character or character a shell would act on, so it runs nothing if the pane turned
+    out to be a bare shell. Raises ``ReplyRefused``.
+    """
+    short = " ".join(question.split())[:TITLE_CHARS]
+    text = f'[coordinator] For your question {code} ("{short}"): '
+    text = _SHELL_CHARS.sub("", text + " ".join(_decide_lines(parts)))
+    return " ".join("".join(c if c.isprintable() else " " for c in text).split())
+
+
 def _decide_lines(parts: dict) -> list[str]:
     pick = str(parts.get("pick") or "").strip()
     if not pick:
diff --git a/src/superclaude/cli/asks/policy.py b/src/superclaude/cli/asks/policy.py
index 70cc9d8cd..bd8501a72 100644
--- a/src/superclaude/cli/asks/policy.py
+++ b/src/superclaude/cli/asks/policy.py
@@ -76,6 +76,21 @@ ASK_SEND = Policy(
     {"<to>": f"run:{RUN_ID_RE}", "<subject>": r".*", "<body>": r".*"},
 )
 
+TERMINAL_HANDLE_RE = r"term_[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}"
+
+# ``asks decide type-answer``: the screen read of one worker terminal and the one line typed into it.
+# The line starts with ``[coordinator]`` and holds no control character and nothing a shell would run.
+ASK_TYPE = Policy(
+    (
+        ("terminal", "read", "--terminal", "<handle>", "--screen", "--json"),
+        ("terminal", "send", "--terminal", "<handle>", "--text", "<line>", "--enter"),
+    ),
+    {
+        "<handle>": TERMINAL_HANDLE_RE,
+        "<line>": r"\[coordinator\] [^\x00-\x1f\x7f$`\\;|&<>!]*",
+    },
+)
+
 Runner = Callable[[list[str]], tuple[int, str]]
 
 
diff --git a/tests/asks/fixtures/decide_screen/bare-shell-with-arrow-prompt.json b/tests/asks/fixtures/decide_screen/bare-shell-with-arrow-prompt.json
new file mode 100644
index 000000000..19ab2b9b3
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/bare-shell-with-arrow-prompt.json
@@ -0,0 +1,10 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "❯"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/bare-shell.json b/tests/asks/fixtures/decide_screen/bare-shell.json
new file mode 100644
index 000000000..c45f5af08
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/bare-shell.json
@@ -0,0 +1,12 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "aidev: startup-summary reports warns; cat ~/.aidev/status/startup-summary",
+        "Coordinator Coordinator > env PS1='user@host:~$ ' bash --norc --noprofile",
+        "user@host:~$"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/busy-working.json b/tests/asks/fixtures/decide_screen/busy-working.json
new file mode 100644
index 000000000..892325eef
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/busy-working.json
@@ -0,0 +1,23 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        " ▐▛███▛█   Tier 2: GPT 6.1 Sol, GLM 5.3, Grok 4.7, Qwen3.8 Max, Muse Wonder 1.0, Muse Spark 1.3 with high effort",
+        "▝▜██████▀  API Usage Billing",
+        " ▝▝   ▝▝   ~/workspaces/worktrees/IronClaude/Coordinator",
+        "❯ Write a story of about 300 words about a lighthouse. Use no tools.",
+        "✽ Metamorphosing…",
+        "off [ lite ] full ultra                                                             Copy Review Audit Board Compact [-]",
+        "───────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "cost                                  tokens                                agent time",
+        "$0.00                                 0                                     0s",
+        "                                      0 turns",
+        "───────────────────────────────────────────────────────────────────────────────────────── Coordinator-1224-194207-1cef ─",
+        "❯",
+        "────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "  ⏵⏵ auto mode on (shift+tab to cycle) · esc to interrupt · ← 1 agent"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/grey-suggestion.json b/tests/asks/fixtures/decide_screen/grey-suggestion.json
new file mode 100644
index 000000000..b4f06b612
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/grey-suggestion.json
@@ -0,0 +1,22 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "           Claude Code v2.1.358",
+        " ▐▛███▛█   Tier 2: GPT 6.1 Sol, GLM 5.3, Grok 4.7, Qwen3.8 Max, Muse Wonder 1.0, Muse Spark 1.3 with high effort",
+        "▝▜██████▀  API Usage Billing",
+        " ▝▝   ▝▝   ~/workspaces/worktrees/IronClaude/Coordinator",
+        "off [ lite ] full ultra                                                             Copy Review Audit Board Compact [-]",
+        "───────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "cost                                  tokens                                agent time",
+        "$0.00                                 0                                     0s",
+        "                                      0 turns",
+        "───────────────────────────────────────────────────────────────────────────────────────── Coordinator-1224-194207-1cef ─",
+        "❯ Try \"fix typecheck errors\"",
+        "────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "  ⏵⏵ bypass permissions on (shift+tab to cycle) · ← 1 agent"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/idle-empty.json b/tests/asks/fixtures/decide_screen/idle-empty.json
new file mode 100644
index 000000000..a17a5e729
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/idle-empty.json
@@ -0,0 +1,23 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "  ├────────┼─────────────────────────────┤",
+        "  │ NEXT   │ None. No action needed.     │",
+        "  └────────┴─────────────────────────────┘",
+        "  Skipped tools and an exact word count. No practical risks.",
+        "✻ Cooked for 20s · done 7:43 PM",
+        "off [ lite ] full ultra                                                             Copy Review Audit Board Compact [-]",
+        "───────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "cost                                  tokens                                agent time",
+        "$0.32                                 61.9k                                 20s",
+        "last $0.32 · ⌀ $0.32                  1 turn                                ⌀ 20s / turn",
+        "───────────────────────────────────────────────────────────────────────────────────────── Coordinator-1224-194207-1cef ─",
+        "❯",
+        "────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "  ⏵⏵ auto mode on (shift+tab to cycle) · ← 1 agent"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/permission-prompt.json b/tests/asks/fixtures/decide_screen/permission-prompt.json
new file mode 100644
index 000000000..4352143f6
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/permission-prompt.json
@@ -0,0 +1,23 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "  Writing /tmp/coord-claim/cap/x.txt",
+        "────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        " Create file",
+        " ../../../../../../tmp/coord-claim/cap/x.txt",
+        "╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌",
+        "  1 hi",
+        "╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌",
+        " Do you want to create x.txt?",
+        " ❯ 1. Yes",
+        "   2. Yes, and switch to accept edits (auto-approve file edits and common file commands) for this session; Yes, and",
+        "      always allow access to /tmp/coord-claim/cap for this session (shift+tab)",
+        "   3. No",
+        " tab to amend · ctrl+x r to report unwanted prompt · esc to cancel",
+        "───────────────────────────────────────────────────────────────────────────────────────── Coordinator-1224-194207-1cef ─"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/shell-after-agent-exit.json b/tests/asks/fixtures/decide_screen/shell-after-agent-exit.json
new file mode 100644
index 000000000..2734bf27e
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/shell-after-agent-exit.json
@@ -0,0 +1,23 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "s/worktrees/IronClaude/wonsol-default)",
+        "45 more sessions in other worktrees of this repo: type * to list them",
+        "875 agent sessions hidden: type + to list them",
+        "Sessions from other repos and folders: ccsession --list",
+        "Session name (Enter = auto-named, Ctrl+C = cancel; auto-named after 30s):",
+        "[ccsession] tier1b (Tier 1b: claude-sonnet-5-6, gpt-6.1-sol, muse-wonder-full-1.0): model claude-gw-tier1b[1m], context",
+        "850000, auto-compact window 850000",
+        "[ccsession] Shim already running on 127.0.0.1:4013 (reusing)",
+        "[ccsession] Cached 22 curated gateway models before launch",
+        "[ccsession] Starting new session labeled 'Coordinator-1224-194207-1cef'",
+        "Resume this session with:",
+        "claude --resume 5bd2def8-82d3-4fab-925c-7d626b35c12b",
+        "SessionEnd hook [~/.claude/skills/ccsession-tag/hooks/session-name.sh] failed: Hook cancelled",
+        "Coordinator Coordinator >"
+      ]
+    }
+  }
+}
diff --git a/tests/asks/fixtures/decide_screen/typed-unsent-text.json b/tests/asks/fixtures/decide_screen/typed-unsent-text.json
new file mode 100644
index 000000000..93994312a
--- /dev/null
+++ b/tests/asks/fixtures/decide_screen/typed-unsent-text.json
@@ -0,0 +1,24 @@
+{
+  "ok": true,
+  "result": {
+    "terminal": {
+      "tail": [
+        "  ├────────┼─────────────────────────────┤",
+        "  │ NEXT   │ None. No action needed.     │",
+        "  └────────┴─────────────────────────────┘",
+        "  Skipped tools and an exact word count. No practical risks.",
+        "✻ Cooked for 20s · done 7:43 PM",
+        "off [ lite ] full ultra                                                             Copy Review Audit Board Compact [-]",
+        "───────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "cost                                  tokens                                agent time",
+        "$0.32                                 61.9k                                 20s",
+        "last $0.32 · ⌀ $0.32                  1 turn                                ⌀ 20s / turn",
+        "───────────────────────────────────────────────────────────────────────────────────────── Coordinator-1224-194207-1cef ─",
+        "❯",
+        "────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────",
+        "  ⏸ manual mode on"
+      ],
+      "draft": "please check the number of"
+    }
+  }
+}
diff --git a/tests/asks/test_decision_decide_commands.py b/tests/asks/test_decision_decide_commands.py
index ff2007e3d..b75b5d0d3 100644
--- a/tests/asks/test_decision_decide_commands.py
+++ b/tests/asks/test_decision_decide_commands.py
@@ -149,7 +149,7 @@ def decided_of(world) -> list[dict]:
 # ------------------------------------------------------------------------------- help
 
 
-def test_the_group_lists_its_nine_subcommands_and_asks_lists_decide_once():
+def test_the_group_lists_its_ten_subcommands_and_asks_lists_decide_once():
     from superclaude.cli.main import main
 
     code, out = run("--help")
@@ -166,6 +166,7 @@ def test_the_group_lists_its_nine_subcommands_and_asks_lists_decide_once():
         "shadow-pair",
         "shadow-record",
         "shadow-status",
+        "type-answer",
     ]
 
     top = CliRunner().invoke(main, ["asks", "--help"])
@@ -774,10 +775,10 @@ def test_a_bad_since_is_refused(world):
 
 # ------------------------------------------------------------ delivery of a routed answer
 
-UNSENT_LINE = (
+UNSENT_LINE = (  # a screen row: ``real_ask`` makes a marker ask
     'Decide answered q-{n:06x} (Question {n}?) with "disk" on {date}, but no send is recorded, '
-    "so the worker may still be waiting. Send it or relay the question, then record the send "
-    "with `superclaude asks decide delivered`."
+    "so the worker may still be waiting. Check the worker's terminal, type nothing again, and "
+    "ask the person."
 )
 
 
@@ -1277,3 +1278,233 @@ def test_as_shipped_build_takes_no_depth(world, tmp_path, monkeypatch, depth):
 
 def test_as_shipped_both_switches_are_off():
     assert SHIPPED[0] is False and SHIPPED[1] == tuple(contract.CONFIG_DEPTH)
+
+
+# ------------------------------------------------- typing a screen answer (issue 1685)
+
+HANDLE = "term_21a6c802-fac2-4e38-bb22-7de2847ca2ec"
+ASKED_UUID = ask_id(1).split(":rec:")[1].split("#")[0]
+SCREENS = Path(__file__).parent / "fixtures" / "decide_screen"
+
+
+class Terminal:
+    """A fake Orca CLI for one worker: it answers the screen read and records the sends."""
+
+    def __init__(self, screen="idle-empty", send_code=0):
+        self.screen, self.send_code = screen, send_code
+        self.calls: list[list[str]] = []
+
+    def __call__(self, argv):
+        self.calls.append(argv)
+        if argv[1] == "send":
+            return self.send_code, "sent"
+        if isinstance(self.screen, dict):
+            return 0, json.dumps(self.screen)
+        return 0, (SCREENS / f"{self.screen}.json").read_text(encoding="utf-8")
+
+    def sends(self):
+        return [argv for argv in self.calls if argv[1] == "send"]
+
+
+def assistant(uuid: str) -> dict:
+    return {
+        "type": "assistant",
+        "uuid": uuid,
+        "timestamp": "2026-12-18T09:00:00Z",
+        "message": {"content": [{"type": "text", "text": "DECISION NEEDED: x"}]},
+    }
+
+
+class Screen:
+    """A routed screen question of a proven worker, its saved conversation and its terminal."""
+
+    def __init__(self, run_dir: str, transcript: Path, terminal: Terminal, proof: dict):
+        self.run_dir, self.transcript = Path(run_dir), transcript
+        self.terminal, self.proof = terminal, proof
+        self.said()
+
+    def said(self, *records):
+        lines = (assistant(ASKED_UUID), *records)
+        self.transcript.write_text("".join(json.dumps(r) + "\n" for r in lines))
+
+    def type(self):
+        return run_json("type-answer", ask_id(1), "--run-dir", str(self.run_dir))
+
+    def read_back(self):
+        args = ["delivered", ask_id(1), "--run-dir", str(self.run_dir), "--read-back"]
+        return run_json(*args)
+
+
+@pytest.fixture
+def screen_ask(world, tmp_path, monkeypatch, proof):
+    seeded(world, real_ask(1, question=QUESTION, options=OPTIONS), classified(1))
+    built = routed(world, tmp_path)
+    (tmp_path / "project").mkdir()
+    transcript = tmp_path / "project" / "session.jsonl"
+    terminal = Terminal()
+    monkeypatch.setattr(dcm, "orca_runner", terminal)
+    proof.update(terminal=HANDLE, transcript=transcript)
+    return Screen(built["run_dir"], transcript, terminal, proof)
+
+
+def test_type_answer_types_one_line_once_with_an_argument_list(screen_ask):
+    code, out = screen_ask.type()
+    assert (code, out["status"]) == (0, "typed")
+    (send,) = screen_ask.terminal.sends()
+    assert send == [
+        "terminal",
+        "send",
+        "--terminal",
+        HANDLE,
+        "--text",
+        out["line"],
+        "--enter",
+    ]
+    assert out["line"].startswith("[coordinator] For your question q-000001 (")
+    assert [argv[1] for argv in screen_ask.terminal.calls] == ["read", "send"]
+    note = json.loads((screen_ask.run_dir / "typed.json").read_text())
+    assert (note["ask_id"], note["line"]) == (ask_id(1), out["line"])
+    assert screen_ask.type()[1]["reason"] == "already_typed"
+    assert len(screen_ask.terminal.sends()) == 1
+
+
+@pytest.mark.parametrize(
+    "screen",
+    [
+        "typed-unsent-text",
+        "grey-suggestion",
+        "busy-working",
+        "permission-prompt",
+        "bare-shell",
+        "bare-shell-with-arrow-prompt",
+        "shell-after-agent-exit",
+        "box-left-above-a-shell",
+        "empty",
+        "no-terminal",
+    ],
+)
+def test_type_answer_types_nothing_unless_the_prompt_is_idle_and_empty(
+    screen_ask, screen
+):
+    if screen == "box-left-above-a-shell":  # hand-built: the idle box, then a shell
+        held = json.loads((SCREENS / "idle-empty.json").read_text(encoding="utf-8"))
+        held["result"]["terminal"]["tail"].append("user@host:~$")
+        screen = held
+    elif screen == "empty":
+        screen = {"ok": True, "result": {"terminal": {"tail": []}}}
+    elif screen == "no-terminal":
+        screen = {"ok": False}
+    screen_ask.terminal.screen = screen
+    code, out = screen_ask.type()
+    assert (code, out["reason"]) == (2, "not_idle")
+    assert screen_ask.terminal.sends() == []
+    assert not (screen_ask.run_dir / "typed.json").exists()
+
+
+@pytest.mark.parametrize(
+    "change, token",
+    [
+        ({"dispatch": None}, "not_dispatch"),
+        ({"person_typed": True}, "person_typed"),
+        ({"released": True}, "no_terminal"),
+    ],
+)
+def test_type_answer_runs_the_proof_again(screen_ask, change, token):
+    screen_ask.proof.update(change)
+    assert screen_ask.type()[1]["reason"] == token
+    assert screen_ask.terminal.calls == []
+
+
+def test_type_answer_refuses_when_the_session_or_the_folder_moved_on(screen_ask):
+    screen_ask.said(assistant("later"))
+    assert screen_ask.type()[1]["reason"] == "moved_on"
+    screen_ask.said(workers.user("and another thing"))
+    assert screen_ask.type()[1]["reason"] == "moved_on"
+    screen_ask.said()
+    other = screen_ask.transcript.parent / "newer.jsonl"
+    other.write_text("{}\n")
+    os.utime(other, (4_000_000_000, 4_000_000_000))
+    assert screen_ask.type()[1]["reason"] == "session_moved"
+    assert screen_ask.terminal.calls == []
+
+
+def test_type_answer_refuses_an_unrouted_a_closed_and_a_dispatch_ask(world, tmp_path):
+    other = "Another question?"
+    seeded(
+        world,
+        real_ask(1, question=QUESTION, options=OPTIONS),
+        classified(1),
+        dispatch_ask(2, question=other),
+        classified(2, question=other),
+    )
+    draft = routed(world, tmp_path, 1, live=False)
+    args = ("type-answer", ask_id(1), "--run-dir", draft["run_dir"])
+    assert run_json(*args)[1]["reason"] == "not_routed_answer"
+    dispatch = routed(world, tmp_path, 2)
+    out = run_json("type-answer", ask_id(2), "--run-dir", dispatch["run_dir"])[1]
+    assert out["reason"] == "not_screen_row"
+    assert world.say("q-000001", "q-000001: memory")[0] == 0
+    assert run_json(*args)[1]["reason"] == "ask_closed"
+
+
+def test_a_failed_send_is_reported_and_never_typed_again(screen_ask):
+    screen_ask.terminal.send_code = 1
+    code, out = screen_ask.type()
+    assert (code, out["reason"]) == (3, "send_failed")
+    assert screen_ask.type()[1]["reason"] == "already_typed"
+    assert len(screen_ask.terminal.sends()) == 1
+
+
+@pytest.mark.parametrize("stored", ["plain", "pasted"])
+def test_read_back_records_the_typed_line_and_sent_then_lists_it(screen_ask, stored):
+    line = screen_ask.type()[1]["line"]
+    assert screen_ask.read_back()[1]["reason"] == "not_read_back"
+    text = line if stored == "plain" else workers.pasted(line)
+    screen_ask.said(workers.user(text, "2026-12-18T10:00:01Z", uuid="typed-1"))
+    code, out = screen_ask.read_back()
+    assert (code, out["message_id"]) == (0, "readback:typed-1")
+    (listed,) = sent()
+    assert listed.startswith("Decide answered q-000001")
+
+
+def test_a_line_from_before_the_send_is_not_read_back(screen_ask):
+    line = screen_ask.type()[1]["line"]
+    screen_ask.said(workers.user(line, "2026-12-18T09:59:00Z"))
+    assert screen_ask.read_back()[1]["reason"] == "not_read_back"
+    assert not (screen_ask.run_dir / "delivered.json").exists()
+
+
+def test_delivered_takes_exactly_one_flag_and_a_screen_row_no_message_id(screen_ask):
+    args = ("delivered", ask_id(1), "--run-dir", str(screen_ask.run_dir))
+    assert run_json(*args)[1]["reason"] == "bad_flags"
+    both = run_json(*args, "--read-back", "--message-id", "m")[1]
+    assert both["reason"] == "bad_flags"
+    assert run_json(*args, "--message-id", "m")[1]["reason"] == "bad_message_id"
+
+
+def test_an_unsent_screen_answer_is_checked_by_a_person_not_typed_again(screen_ask):
+    heading, line = sent()
+    assert heading == dcm.UNSENT_HEADING
+    assert line.endswith("terminal, type nothing again, and ask the person.")
+
+
+def test_reply_text_decide_refuses_a_screen_row_and_reproves_a_dispatch_row(
+    world, tmp_path, proof
+):
+    other = "Another question?"
+    seeded(
+        world,
+        real_ask(1, question=QUESTION, options=OPTIONS),
+        classified(1),
+        dispatch_ask(2, question=other),
+        classified(2, question=other),
+    )
+    screen = routed(world, tmp_path, 1)
+    dispatch = routed(world, tmp_path, 2)
+    args = ["reply-text", ask_id(1), "--kind", "decide", "--run-dir", screen["run_dir"]]
+    assert run_json(*args)[1]["reason"] == "screen_row"
+    args[1], args[-1] = ask_id(2), dispatch["run_dir"]
+    proof.update(person_typed=True)
+    assert run_json(*args)[1]["reason"] == "person_typed"
+    proof.update(person_typed=False, dispatch=None)
+    assert run_json(*args)[1]["reason"] == "not_dispatch"
diff --git a/tests/asks/test_decision_decide_reply.py b/tests/asks/test_decision_decide_reply.py
index 4e8ed2073..fbac64d8f 100644
--- a/tests/asks/test_decision_decide_reply.py
+++ b/tests/asks/test_decision_decide_reply.py
@@ -13,6 +13,7 @@ from superclaude.cli.asks import decision_decide as dd
 from superclaude.cli.asks.decision_fold import fold
 from superclaude.cli.asks.decision_record import build_event_id
 from superclaude.cli.asks.decision_store import append, read_source
+from superclaude.cli.sweep.asks import _is_human_reply
 from tests.asks.test_decision_append import (
     ASK,
     AT,
@@ -226,3 +227,27 @@ def test_an_unknown_kind_is_refused_and_every_text_ends_with_the_ack_line(tmp_pa
         ("owner", {"resolved": resolved}),
     ):
         assert dd.reply_text(kind, **parts).endswith("\n" + ACK)
+
+
+def test_the_typed_line_is_one_labelled_line_that_runs_nothing_and_is_no_persons_reply():
+    line = dd.typed_line(
+        "q-ab12cd",
+        "Which\nstore should $(hold) it? " + "x" * 100,
+        pick="disk",
+        confidence="high",
+        rationale="a $ ` \\ ; | & < > ! b\nc\x07d",
+    )
+    assert line.startswith('[coordinator] For your question q-ab12cd ("Which store ')
+    assert "Decide recommendation (not an owner decision" in line
+    assert "Pick: disk" in line and "Acknowledge" not in line and "x" * 80 not in line
+    assert not set("$`\\;|&<>!") & set(line)
+    assert line.isprintable() and "  " not in line
+    pasted = f'\n\n<pasted_content id="1">\n{line}\n</pasted_content id="1">\n'
+    for text in (line, pasted):
+        record = {"type": "user", "message": {"role": "user", "content": text}}
+        assert not _is_human_reply(record)
+
+
+def test_the_typed_line_refuses_a_pick_that_is_not_high():
+    with pytest.raises(dd.ReplyRefused):
+        dd.typed_line("q-1", "Q?", pick="a", confidence="moderate", rationale="r")
diff --git a/tests/engine/callsites.py b/tests/engine/callsites.py
index df8574ecd..53e128bbf 100644
--- a/tests/engine/callsites.py
+++ b/tests/engine/callsites.py
@@ -34,6 +34,7 @@ RUNNERS = {
     "read_runner",  # the checked ask runners of ``relay`` and ``commands`` (Task 17)
     "send_runner",
     "control_runner",
+    "type_runner",
     "runner",
     "_call",
 }  # ``_call(runner, argv)`` takes its argv second
diff --git a/tests/engine/test_callsite_inventory.py b/tests/engine/test_callsite_inventory.py
index fb0d2ce38..0bbf507f7 100644
--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -23,6 +23,7 @@ from click.testing import CliRunner
 
 from superclaude.cli.asks import module as ask_module
 from superclaude.cli.asks import net, relay
+from superclaude.cli.asks import policy as ask_policy
 from superclaude.cli.coord_watch import policy as watch_policy
 from superclaude.cli.coord_watch import send as watch_send
 from superclaude.cli.engine import orca as engine_orca
@@ -37,6 +38,7 @@ from .callsites import CLI, ROOT, Site, shape_ok, sites_in
 RUN = "run_0123456789ab"
 READ, GIT = ask_module.ASK_READ_ORCA, ask_module.ASK_READ_GIT
 CONTROL, SEND = ask_module.ASK_CONTROL, ask_module.ASK_SEND
+TYPE = ask_policy.ASK_TYPE
 RUN_LEDGER = sweep_module.RUN_LEDGER_ORCA
 WATCH = watch_policy.WATCH_SEND
 WATCH_READ = watch_policy.WATCH_READ_ORCA
@@ -46,6 +48,7 @@ POLICIES = {
     "git": GIT,
     "control": CONTROL,
     "send": SEND,
+    "type": TYPE,  # ``asks decide type-answer`` (issue 1685)
     "ledger": RUN_LEDGER,
     "watch_send": WATCH,
     "watch_read": WATCH_READ,
@@ -57,11 +60,18 @@ POLICIES = {
 FILES = [*sorted((CLI / "asks").glob("*.py")), CLI / "sweep" / "ledger.py"]
 FILES.append(CLI / "engine" / "orca.py")
 FILES += sorted((CLI / "coord_watch").glob("*.py"))
-# The only two functions that may send: the ask relay and the change watcher's wake.
-SEND_SITES = {("asks/relay.py", "orca_send"), ("coord_watch/send.py", "send_wake")}
+# The only functions that may send: the ask relay, the change watcher's wake and the one line that
+# ``asks decide type-answer`` types into a worker's terminal.
+SEND_SITES = {
+    ("asks/relay.py", "orca_send"),
+    ("coord_watch/send.py", "send_wake"),
+    ("asks/decide_commands.py", "_send_line"),
+}
 
 # (file, function, callee, number of sites): the policy that function's argv must fit
 CALLS = {
+    ("asks/decide_commands.py", "_read_screen", "type_runner", 1): "type",
+    ("asks/decide_commands.py", "_send_line", "type_runner", 1): "type",
     ("asks/net.py", "list_automations", "runner", 1): "control",
     ("asks/net.py", "retire_net", "runner", 1): "control",  # the removal by id
     ("asks/relay.py", "orca_send", "send_runner", 1): "send",
diff --git a/tests/engine/test_callsite_static.py b/tests/engine/test_callsite_static.py
index c6baa6153..4ba08cc50 100644
--- a/tests/engine/test_callsite_static.py
+++ b/tests/engine/test_callsite_static.py
@@ -28,13 +28,14 @@ from .test_callsite_inventory import (
     READ,
     RUN_LEDGER,
     SEND,
+    TYPE,
     WATCH,
     WATCH_GIT,
     WATCH_READ,
 )
 
 VERBS = {"orchestration", "worktree", "terminal", "automations", "git"}
-ASK_POLICIES = {"read": READ, "control": CONTROL, "send": SEND}
+ASK_POLICIES = {"read": READ, "control": CONTROL, "send": SEND, "type": TYPE}
 ASKS = sorted((CLI / "asks").glob("*.py"))
 LEDGER = CLI / "sweep" / "ledger.py"
 WATCHER = sorted((CLI / "coord_watch").glob("*.py"))
diff --git a/tests/engine/test_import_boundaries.py b/tests/engine/test_import_boundaries.py
index f1d62f401..0ec00b6e4 100644
--- a/tests/engine/test_import_boundaries.py
+++ b/tests/engine/test_import_boundaries.py
@@ -28,6 +28,10 @@ ASKS_MAY_IMPORT = {
     # asks/module.py, inside ``process`` (issue 1399): the engine module finds the coordinator Run with the
     # watcher's lookup; imported there because ``coord_watch.target`` imports ``asks.relay``
     "superclaude.cli.coord_watch.target",
+    # asks/decide_worker.py (issue 1685): the worker list and tab records that prove who asked
+    "superclaude.cli.coord_standing.evidence",
+    "superclaude.cli.coord_standing.owned",
+    "superclaude.cli.coord_standing.store",
     "superclaude.cli.engine.allowlist",  # asks/module.py policies (Task 15)
     "superclaude.cli.engine.clock",
     "superclaude.cli.engine.contract",  # asks/module.py (Task 10)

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
