f630407135116da8f9720b2fde15a3aeffd1700e
Review one task for spec compliance.

Task brief: ## Task 1: Add the check-scan reader to tests/paid/timing.py

Source section 3.1 (U1-R1, U1-R5, U1-R8). In `tests/paid/timing.py` add the frozen dataclasses `CheckMessage` and `CheckScan` and the function `check_scan(path: Path) -> CheckScan`, which reads the coordinator transcript through the existing `records(path)` and follows the seven `check_scan` steps of source section 3.1: collect `tool_use` ids of Bash commands matching `re.search(r"\borchestration\s+check\b", command)`; read `tool_result` content (string, or text blocks joined with no separator; any other shape counts as `unparsed_results`); drop leading `{"_keepalive": true}` lines; `json.loads` the remainder; require `ok is True`, a dict `result` and a list `result.messages`; build one `CheckMessage` per message with `message_id` from `result.messages[].id`, never from the top-level request `id`; collect `acknowledged_ids`. It never raises. Add the free tests in `tests/paid/test_harness.py`, with fixtures built in the test from the shape of the attempt-3 coordinator transcript.

Acceptance criteria:
T1.AC1: `check_scan` returns one relay message for transcripts with 22, 10 and 3 leading keepalive lines, and an identical scan for string content and for a list of text blocks.
T1.AC2: Only-keepalive content and `timedOut` with `count: 0` give no message and raise `empty_results`; a broken remainder gives `unparsed_results == 1`; an envelope with only a top-level `id` and an `ok: false` envelope raise `rejected_results`; an `is_error` result and a relay body quoted by a Bash call that is not `orchestration check` are ignored.
T1.AC3: `acknowledged_ids` includes ids from results that carry no messages (an ack-only check).
T1.AC4: Each case of the first six rows of the edge-case table in source section 3.1 has a passing free test in `tests/paid/test_harness.py`, and `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: f630407135116da8f9720b2fde15a3aeffd1700e
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 386850a03..d25714e17 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -719,3 +719,166 @@ def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail
     done: dict = {}
     real.delivered_within_limit(Printed(), when(0), ASK, done)
     assert "coordinator_tail" not in done and done["delivery_seconds"] == 60
+
+
+# --- the check-result reader (issue 1142): fixtures cut from the shape of the attempt-3 transcript ---
+
+CHECK_COMMAND = "orca-ide orchestration check --wait --timeout-ms 500000 --json"
+KEEPALIVE = json.dumps(
+    {"_keepalive": True, "_heartbeat": True, "elapsedMs": 15006, "deadlineMs": 500000}
+)
+
+
+def relay_message(ask_id: str = ASK, msg_id: str | None = "msg_1", **over) -> dict:
+    message = {
+        "subject": "Ask relay",
+        "type": "status",
+        "body": f"{timing.RELAY_PREFIX} {ask_id}\nKind: marker\n\nA or B?",
+    }
+    if msg_id is not None:
+        message["id"] = msg_id
+    message.update(over)
+    return message
+
+
+def check_text(
+    messages: list[dict],
+    delivery: str | None = "delivery_1",
+    ack: str | None = None,
+    keepalives: int = 22,
+    **result_over,
+) -> str:
+    """The text of one `orchestration check` result: keepalive lines, then the pretty envelope."""
+    result = {
+        "runId": "run_1",
+        "deliveryId": delivery,
+        "messages": messages,
+        "count": len(messages),
+        "replayed": False,
+        "acknowledged": ack,
+        "timedOut": False,
+    }
+    result.update(result_over)
+    envelope = {"id": "req-1", "ok": True, "result": result}
+    return "\n".join([KEEPALIVE] * keepalives + [json.dumps(envelope, indent=2)])
+
+
+def check_records(seconds: int, tool_id: str, content, command: str = CHECK_COMMAND):
+    """A Bash `orchestration check` tool use and its tool result (`content` as given)."""
+    block = {"type": "tool_result", "tool_use_id": tool_id, "content": content}
+    result = {
+        "type": "user",
+        "uuid": f"r-{tool_id}-{seconds}",
+        "timestamp": at(seconds),
+        "message": {"content": [block]},
+    }
+    return [bash_use(seconds - 1, tool_id, command), result]
+
+
+def check_file(tmp_path: Path, *calls, name: str = "chk.jsonl") -> Path:
+    """`calls` are `(seconds, tool_id, content)` tuples, written in order."""
+    records = []
+    for seconds, tool_id, content in calls:
+        records += check_records(seconds, tool_id, content)
+    return write_transcript(tmp_path / name, records)
+
+
+@pytest.mark.parametrize("keepalives", [22, 10, 3])
+def test_check_scan_reads_one_relay_message_after_any_number_of_keepalive_lines(
+    tmp_path, keepalives
+):
+    path = check_file(tmp_path, (60, "t1", check_text([relay_message()], keepalives=keepalives)))
+    scan = timing.check_scan(path)
+    assert len(scan.messages) == 1 and scan.results_seen == 1
+    message = scan.messages[0]
+    assert message.message_id == "msg_1" and message.delivery_id == "delivery_1"
+    assert message.time == when(60) and message.tool_use_id == "t1"
+    assert message.subject == "Ask relay" and message.type == "status"
+    assert message.body.startswith(f"{timing.RELAY_PREFIX} {ASK}")
+    assert message.replayed is False and message.run_id == "run_1"
+    assert (scan.empty_results, scan.unparsed_results, scan.rejected_results) == (0, 0, 0)
+
+
+def test_check_scan_gives_an_identical_scan_for_string_content_and_text_blocks(tmp_path):
+    text = check_text([relay_message()])
+    half = len(text) // 2
+    blocks = [
+        {"type": "text", "text": text[:half]},
+        {"type": "text", "text": text[half:]},  # joined with no separator
+    ]
+    as_string = timing.check_scan(check_file(tmp_path, (60, "t1", text), name="s.jsonl"))
+    as_blocks = timing.check_scan(check_file(tmp_path, (60, "t1", blocks), name="b.jsonl"))
+    assert as_string == as_blocks and len(as_string.messages) == 1
+
+
+def test_check_scan_counts_empty_results_for_keepalive_only_and_timed_out_checks(tmp_path):
+    only_keepalive = "\n".join([KEEPALIVE] * 5)
+    timed_out = check_text([], timedOut=True, count=0)
+    scan = timing.check_scan(
+        check_file(tmp_path, (60, "t1", only_keepalive), (120, "t2", timed_out))
+    )
+    assert scan.messages == () and scan.empty_results == 2 and scan.results_seen == 2
+    assert (scan.unparsed_results, scan.rejected_results) == (0, 0)
+
+
+def test_check_scan_counts_a_broken_remainder_as_unparsed_never_as_a_message(tmp_path):
+    broken = "\n".join([KEEPALIVE, KEEPALIVE, '{"id": "req-1", "ok": true, "result": {"mess'])
+    scan = timing.check_scan(check_file(tmp_path, (60, "t1", broken)))
+    assert scan.messages == () and scan.unparsed_results == 1
+    # any other content shape is unparsed too
+    odd = timing.check_scan(check_file(tmp_path, (60, "t1", {"not": "text"}), name="o.jsonl"))
+    assert odd.messages == () and odd.unparsed_results == 1
+
+
+def test_check_scan_rejects_an_envelope_with_only_a_request_id_and_an_ok_false_one(tmp_path):
+    only_id = json.dumps({"id": "dccbe132-c5a7-4070-973a-f57dd0"}, indent=2)
+    failed = json.dumps(
+        {"id": "x", "ok": False, "error": {"message": "boom"}, "result": {"messages": [relay_message()]}},
+        indent=2,
+    )
+    scan = timing.check_scan(check_file(tmp_path, (60, "t1", only_id), (120, "t2", failed)))
+    assert scan.messages == () and scan.rejected_results == 2
+    # the request id is never read as a message id
+    ok_without_id = check_text([relay_message(msg_id=None)])
+    kept = timing.check_scan(check_file(tmp_path, (60, "t1", ok_without_id), name="n.jsonl"))
+    assert [m.message_id for m in kept.messages] == [None]
+
+
+def test_check_scan_ignores_an_error_result_and_a_body_quoted_by_another_bash_call(tmp_path):
+    records = check_records(30, "t1", "The user doesn't want to proceed")
+    records[1]["message"]["content"][0]["is_error"] = True
+    # the relay body shows up in the result of a Bash call that is not `orchestration check`
+    records += check_records(60, "t2", check_text([relay_message()]), command="cat notes.txt")
+    scan = timing.check_scan(write_transcript(tmp_path / "e.jsonl", records))
+    assert scan.messages == () and scan.results_seen == 0
+    assert (scan.empty_results, scan.unparsed_results, scan.rejected_results) == (0, 0, 0)
+
+
+def test_check_scan_collects_the_acknowledged_ids_also_from_results_without_messages(tmp_path):
+    ack_only = check_text([], delivery=None, ack="delivery_1", timedOut=True, count=0)
+    scan = timing.check_scan(
+        check_file(tmp_path, (60, "t1", check_text([relay_message()])), (120, "t2", ack_only))
+    )
+    assert scan.acknowledged_ids == frozenset({"delivery_1"})
+    assert len(scan.messages) == 1 and scan.empty_results == 1
+
+
+def test_check_scan_never_raises_on_a_missing_or_unreadable_transcript(tmp_path):
+    scan = timing.check_scan(tmp_path / "missing.jsonl")
+    assert scan.messages == () and scan.unparsed_results == 1
+    assert timing.check_scan(write_transcript(tmp_path / "x.jsonl", [])) == timing.CheckScan()
+
+
+def test_check_scan_never_raises_on_a_malformed_tool_use_or_tool_result_shape(tmp_path):
+    odd_use = bash_use(10, "t0", CHECK_COMMAND)
+    odd_use["message"]["content"][0]["input"] = "not a dict"
+    odd_result = {
+        "type": "user",
+        "uuid": "r-odd",
+        "timestamp": at(20),
+        "message": {
+            "content": [{"type": "tool_result", "tool_use_id": ["list"], "content": "x"}]
+        },
+    }
+    scan = timing.check_scan(write_transcript(tmp_path / "m.jsonl", [odd_use, odd_result]))
+    assert scan == timing.CheckScan()
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index daed09ec9..2a799eb35 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -10,6 +10,7 @@ from __future__ import annotations
 
 import json
 import re
+from dataclasses import dataclass
 from datetime import datetime
 from pathlib import Path
 
@@ -182,6 +183,182 @@ def bash_ask(path: Path) -> tuple[datetime, str] | None:
     return None
 
 
+# --- the check-result reader (issue 1142): the relay message as the coordinator received it ------
+#
+# The harness reads the coordinator's transcript file only, never the Run mailbox (a second reader
+# would share the replay and the ack). One `CheckMessage` is one message in one tool result of an
+# `orchestration check` call; the diagnostics in `CheckScan` say what could not be read.
+
+
+@dataclass(frozen=True)
+class CheckMessage:
+    time: datetime
+    tool_use_id: str
+    delivery_id: str | None
+    acknowledged: str | None
+    message_id: str | None
+    subject: str
+    type: str
+    body: str
+    replayed: bool | None
+    run_id: str | None
+
+
+@dataclass(frozen=True)
+class CheckScan:
+    messages: tuple[CheckMessage, ...] = ()
+    results_seen: int = 0
+    empty_results: int = 0
+    unparsed_results: int = 0
+    rejected_results: int = 0
+    acknowledged_ids: frozenset[str] = frozenset()
+
+
+_CHECK_COMMAND = re.compile(r"\borchestration\s+check\b")
+
+
+def _result_text(content: object) -> str | None:
+    """A string as is; the ``text`` of a list's text blocks joined with no separator; else None."""
+    if isinstance(content, str):
+        return content
+    if isinstance(content, list):
+        return "".join(
+            b["text"]
+            for b in content
+            if isinstance(b, dict)
+            and b.get("type") == "text"
+            and isinstance(b.get("text"), str)
+        )
+    return None
+
+
+def _without_keepalive(text: str) -> str:
+    """Drop the leading lines that decode to an object whose ``_keepalive`` is true."""
+    lines = text.split("\n")
+    at = 0
+    while at < len(lines):
+        try:
+            obj = json.loads(lines[at])
+        except ValueError:
+            break
+        if not (isinstance(obj, dict) and obj.get("_keepalive") is True):
+            break
+        at += 1
+    return "\n".join(lines[at:]).strip()
+
+
+def _str_or_none(value: object) -> str | None:
+    return value if isinstance(value, str) and value else None
+
+
+def check_scan(path: Path) -> CheckScan:
+    """Every message the coordinator received through ``orchestration check``; never raises."""
+    try:
+        recs = records(path)
+    except (OSError, ValueError):
+        return CheckScan(unparsed_results=1)
+    check_calls: set[str] = set()
+    for rec in recs:
+        message = rec.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        if rec.get("type") != "assistant" or not isinstance(content, list):
+            continue
+        for block in content:
+            if not isinstance(block, dict) or block.get("name") != "Bash":
+                continue
+            args = block.get("input")
+            command = args.get("command") if isinstance(args, dict) else None
+            if (
+                isinstance(command, str)
+                and isinstance(block.get("id"), str)
+                and _CHECK_COMMAND.search(command)
+            ):
+                check_calls.add(block["id"])
+    messages: list[CheckMessage] = []
+    acked: set[str] = set()
+    seen = empty = unparsed = rejected = 0
+    for rec in recs:
+        message = rec.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        if rec.get("type") != "user" or not isinstance(content, list):
+            continue
+        when = parse_time(rec.get("timestamp"))
+        for block in content:
+            if (
+                not isinstance(block, dict)
+                or block.get("type") != "tool_result"
+                or not isinstance(block.get("tool_use_id"), str)
+                or block["tool_use_id"] not in check_calls
+                or block.get("is_error") is True
+            ):
+                continue
+            seen += 1
+            text = _result_text(block.get("content"))
+            if text is None:
+                unparsed += 1
+                continue
+            rest = _without_keepalive(text)
+            if not rest:
+                empty += 1
+                continue
+            try:
+                data = json.loads(rest)
+            except ValueError:
+                unparsed += 1
+                continue
+            result = data.get("result") if isinstance(data, dict) else None
+            raw = result.get("messages") if isinstance(result, dict) else None
+            if (
+                not isinstance(data, dict)
+                or data.get("ok") is not True
+                or not isinstance(raw, list)
+            ):
+                rejected += 1
+                continue
+            ack = _str_or_none(result.get("acknowledged"))
+            if ack:
+                acked.add(ack)
+            if not raw:
+                empty += 1
+                continue
+            built: list[CheckMessage] = []
+            for item in raw:
+                if (
+                    not isinstance(item, dict)
+                    or not all(
+                        isinstance(item.get(k), str) for k in ("subject", "type", "body")
+                    )
+                    or when is None
+                ):
+                    rejected += 1
+                    continue
+                replayed = result.get("replayed")
+                built.append(
+                    CheckMessage(
+                        time=when,
+                        tool_use_id=str(block.get("tool_use_id")),
+                        delivery_id=_str_or_none(result.get("deliveryId")),
+                        acknowledged=ack,
+                        message_id=_str_or_none(item.get("id")),
+                        subject=item["subject"],
+                        type=item["type"],
+                        body=item["body"],
+                        replayed=replayed if isinstance(replayed, bool) else None,
+                        run_id=_str_or_none(result.get("runId"))
+                        or _str_or_none(item.get("run_id")),
+                    )
+                )
+            messages.extend(built)
+    return CheckScan(
+        messages=tuple(messages),
+        results_seen=seen,
+        empty_results=empty,
+        unparsed_results=unparsed,
+        rejected_results=rejected,
+        acknowledged_ids=frozenset(acked),
+    )
+
+
 def mailbox_arrival(path: Path, ask_id: str) -> datetime | None:
     """Time of the first coordinator tool result that holds the relay message of ``ask_id``.
 


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): None: Task 1 only adds new names to tests/paid/timing.py; no existing symbol changed.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 3b9347edb..d25714e17 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -867,3 +867,18 @@ def test_check_scan_never_raises_on_a_missing_or_unreadable_transcript(tmp_path)
     scan = timing.check_scan(tmp_path / "missing.jsonl")
     assert scan.messages == () and scan.unparsed_results == 1
     assert timing.check_scan(write_transcript(tmp_path / "x.jsonl", [])) == timing.CheckScan()
+
+
+def test_check_scan_never_raises_on_a_malformed_tool_use_or_tool_result_shape(tmp_path):
+    odd_use = bash_use(10, "t0", CHECK_COMMAND)
+    odd_use["message"]["content"][0]["input"] = "not a dict"
+    odd_result = {
+        "type": "user",
+        "uuid": "r-odd",
+        "timestamp": at(20),
+        "message": {
+            "content": [{"type": "tool_result", "tool_use_id": ["list"], "content": "x"}]
+        },
+    }
+    scan = timing.check_scan(write_transcript(tmp_path / "m.jsonl", [odd_use, odd_result]))
+    assert scan == timing.CheckScan()
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 699aa4ffa..2a799eb35 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -266,7 +266,8 @@ def check_scan(path: Path) -> CheckScan:
         for block in content:
             if not isinstance(block, dict) or block.get("name") != "Bash":
                 continue
-            command = (block.get("input") or {}).get("command")
+            args = block.get("input")
+            command = args.get("command") if isinstance(args, dict) else None
             if (
                 isinstance(command, str)
                 and isinstance(block.get("id"), str)
@@ -286,7 +287,8 @@ def check_scan(path: Path) -> CheckScan:
             if (
                 not isinstance(block, dict)
                 or block.get("type") != "tool_result"
-                or block.get("tool_use_id") not in check_calls
+                or not isinstance(block.get("tool_use_id"), str)
+                or block["tool_use_id"] not in check_calls
                 or block.get("is_error") is True
             ):
                 continue

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=tests/paid/timing.py:289 anchor=tests/paid/timing.py:255 ("never raises") chk=amiss:n,false:y,harm:n,constraint:n family=never-raises-malformed-shape fix=guard both lookups so a non-hashable `tool_use_id` or a non-dict `input` is skipped: The docstring says "never raises"; `block.get("tool_use_id") not in check_calls` raises TypeError for a list id and `(block.get("input") or {}).get("command")` raises AttributeError for a truthy non-dict input.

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
