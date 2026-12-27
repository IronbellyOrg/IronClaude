argv: git diff --no-renames --patch-with-stat cac3654997245eaa8a43ad24d7d2bc59a9d7ac34 60eeb4eb78d4e552414195c7912e9c130af86dad -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=191 of=191 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/attempt-2-20261227T165901Z-dbab79ac.log sha256=dbab79ac6910c656a9357878cf3138cfa93d0616f42215a9693f7bf791f2419d bytes=8097 lines=191 redactions=0
@@ raw 1-191 sha256=dbab79ac6910c656a9357878cf3138cfa93d0616f42215a9693f7bf791f2419d
 .../exp-find-then-disprove/ftd/calls.py            | 83 +++++++++++++++++++
 .../exp-find-then-disprove/tests/test_calls.py     | 92 ++++++++++++++++++++++
 2 files changed, 175 insertions(+)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py b/.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py
new file mode 100644
index 0000000000..477ccf05a6
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py
@@ -0,0 +1,83 @@
+"""One model call of one step of one repeat (SPEC.md FR-26, FR-38).
+
+The proxy-log reader, the model-name comparison and the time limit come from `evidence`. Each
+attempt's folder is read back into the call entry of a repeat row (`_CALL` of `ftd/formats.py`).
+"""
+
+import json
+from pathlib import Path
+
+from superclaude.cli.review.decide.eval import evidence
+
+# the counters of a `result` event's usage, by their name in a call entry
+_COUNTERS = {
+    "input": "input_tokens",
+    "cache_read": "cache_read_input_tokens",
+    "cache_write": "cache_creation_input_tokens",
+    "output": "output_tokens",
+}
+
+
+def _json(path):
+    try:
+        return json.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return None
+
+
+def _stream_path(folder):
+    """The stream of an attempt; a stopped call leaves it under its partial name."""
+    path = folder / "stdout.jsonl"
+    return path if path.exists() else folder / "stdout.jsonl.part"
+
+
+def _events(folder):
+    try:
+        lines = _stream_path(folder).read_text(encoding="utf-8", errors="replace").splitlines()
+    except OSError:
+        return
+    for line in lines:
+        try:
+            event = json.loads(line)
+        except ValueError:
+            continue
+        if isinstance(event, dict):
+            yield event
+
+
+def _counted(events):
+    """The four counters (null when unknown, never 0 for it) and the reply's message identifier."""
+    usage, reply_id = {}, None
+    for event in events:
+        message = event.get("message")
+        if event.get("type") == "assistant" and isinstance(message, dict) and isinstance(message.get("id"), str):
+            reply_id = message["id"]
+        if event.get("type") == "result" and isinstance(event.get("usage"), dict):
+            usage = event["usage"]
+    found = {name: usage.get(key) for name, key in _COUNTERS.items()}
+    return {name: value if type(value) is int and value >= 0 else None for name, value in found.items()}, reply_id
+
+
+def _timed_out(returncode, seconds):
+    return returncode == 124 or (seconds is not None and seconds >= evidence.TIMEOUT_S)
+
+
+def attempt_entry(folder, step, ask, model):
+    """The call entry of one attempt folder, `eval/attempt-<n>/` of a unit."""
+    folder = Path(folder)
+    record = _json(folder / "complete.json") or {}  # a stopped attempt has none
+    seconds = record.get("seconds")
+    lines, _ = evidence.read_log(folder / "proxy.log")  # the only proof of which model served
+    differing = [name for name in lines if not evidence.same_model(model, name)]
+    tokens, reply_id = _counted(_events(folder))
+    return {
+        "step": step,
+        "ask": ask,
+        "attempt": int(folder.name.rsplit("-", 1)[1]),
+        "timed_out": _timed_out(record.get("returncode"), seconds),
+        "requested_model": model,
+        "served_model": (differing[0] if differing else model) if lines else None,
+        "tokens": tokens,
+        "seconds": seconds,
+        "reply_id": reply_id,
+    }
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py
new file mode 100644
index 0000000000..771d8d8784
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py
@@ -0,0 +1,92 @@
+"""Reading one call of the runner back into its call entry (`ftd/calls.py`), from hand-written attempt folders."""
+
+import json
+
+import pytest
+from ftd import calls, formats
+from test_verdict import baseline
+
+MODEL = "model-a"
+STAMP = "2026-12-27T10:00:00"
+USAGE = {"input_tokens": 2, "cache_read_input_tokens": 3000, "cache_creation_input_tokens": 2000, "output_tokens": 7}
+
+
+def served(model=MODEL):
+    return f"{STAMP} RESPONSE backend served model={model}\n"
+
+
+def stream(text="reply", usage=USAGE, message_id="msg-1", result=True, error=None):
+    message = {"model": MODEL, "content": []} | ({"id": message_id} if message_id else {})
+    events = [{"type": "system", "subtype": "init", "model": MODEL}, {"type": "assistant", "message": message}]
+    if result:
+        done = {"type": "result", "subtype": "success", "is_error": error is not None, "result": error or text}
+        events.append(done | ({} if usage is None else {"usage": usage}))
+    return "".join(json.dumps(event) + "\n" for event in events)
+
+
+def attempt(tmp_path, text=None, log=None, record=None, number=1, name="stdout.jsonl"):
+    folder = tmp_path / f"attempt-{number}"
+    folder.mkdir(parents=True)
+    if text is not None:
+        (folder / name).write_text(text)
+    (folder / "proxy.log").write_text(served() if log is None else log)
+    if record != {}:
+        (folder / "complete.json").write_text(json.dumps({"returncode": 0, "seconds": 1.5, **(record or {})}))
+    return folder
+
+
+def entry(folder):
+    return calls.attempt_entry(folder, "review", 1, MODEL)
+
+
+def test_the_four_counters_are_read_and_add_up(tmp_path):
+    found = entry(attempt(tmp_path, stream()))
+    assert found == {
+        "step": "review", "ask": 1, "attempt": 1, "timed_out": False, "requested_model": MODEL,
+        "served_model": MODEL, "tokens": {"input": 2, "cache_read": 3000, "cache_write": 2000, "output": 7},
+        "seconds": 1.5, "reply_id": "msg-1",
+    }
+    assert found["tokens"]["input"] + found["tokens"]["cache_read"] + found["tokens"]["cache_write"] == 5002
+
+
+@pytest.mark.parametrize("bad", [None, -1, 1.5, True, "3"])
+def test_an_absent_or_wrong_counter_is_null_and_never_zero(tmp_path, bad):
+    usage = {key: value for key, value in USAGE.items() if key != "output_tokens"}
+    if bad is not None:
+        usage["output_tokens"] = bad
+    assert entry(attempt(tmp_path, stream(usage=usage)))["tokens"] == {
+        "input": 2, "cache_read": 3000, "cache_write": 2000, "output": None,
+    }
+
+
+def test_a_stream_with_no_usage_no_identifier_or_no_file_gives_nulls(tmp_path):
+    nothing = dict.fromkeys(("input", "cache_read", "cache_write", "output"))
+    assert entry(attempt(tmp_path / "a", stream(usage=None, message_id=None)))["tokens"] == nothing
+    assert entry(attempt(tmp_path / "b", stream(message_id=None)))["reply_id"] is None
+    absent = entry(attempt(tmp_path / "c"))
+    assert (absent["tokens"], absent["reply_id"]) == (nothing, None)
+
+
+@pytest.mark.parametrize(
+    ("log", "expected"),
+    [("", None), (served(), MODEL), (served(f"{MODEL}[1m]") + served(), MODEL), (served() + served("other"), "other")],
+)
+def test_the_served_model_comes_only_from_the_proxy_log(tmp_path, log, expected):
+    assert entry(attempt(tmp_path, stream(), log=log))["served_model"] == expected
+
+
+@pytest.mark.parametrize(("record", "timed_out"), [({"returncode": 124}, True), ({"seconds": 600.0}, True)])
+def test_a_call_at_the_time_limit_is_timed_out(tmp_path, record, timed_out):
+    assert entry(attempt(tmp_path, stream(), record=record))["timed_out"] is timed_out
+
+
+def test_a_stopped_attempt_is_read_from_its_partial_stream(tmp_path):
+    folder = attempt(tmp_path, stream(result=False), record={}, number=2, name="stdout.jsonl.part")
+    found = entry(folder)
+    assert (found["attempt"], found["timed_out"], found["seconds"], found["reply_id"]) == (2, False, None, "msg-1")
+
+
+def test_every_entry_passes_the_repeat_row_check(tmp_path):
+    row = baseline().records()[1][0]
+    entries = [entry(attempt(tmp_path, stream())), entry(attempt(tmp_path, record={}, number=2, log=""))]
+    formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": entries}])
