argv: git diff --no-renames --patch-with-stat 5d5e0c4444f5e3430634ef3a8cf349f9fb3d41ba 44dff3657632f5d4bde3ff13c28b947bc167679e -- .dev/eval-workspaces/exp-autonomy-suite
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=471 of=471 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/attempt-2-20261227T045842Z-5062807c.log sha256=5062807c2628d15a984def31cf614121f59960a547a8ba10314ff5143842253b bytes=26564 lines=471 redactions=0
@@ raw 1-471 sha256=5062807c2628d15a984def31cf614121f59960a547a8ba10314ff5143842253b
 .dev/eval-workspaces/exp-autonomy-suite/judge.py   | 180 ++++++++++++++++++---
 .../reports/3-build/return-contract.yaml           |   1 +
 .../tests/judge_runs/no-report/_remove.txt         |   1 +
 .../reports/3-build/return-contract.yaml           |   1 +
 .../reports/3-build/return-contract.yaml           |   2 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl |   1 +
 .../exp-autonomy-suite/tests/test_judge_signals.py | 149 +++++++++++++++++
 14 files changed, 324 insertions(+), 18 deletions(-)

diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index 9fb5d2de44..c721e7357d 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -5,8 +5,14 @@ Plain code over saved files: it starts no model and uses no network.
 
 import argparse
 import json
+import re
 import sys
 from pathlib import Path
+from types import SimpleNamespace
+
+import yaml
+
+from superclaude.cli.sweep.asks import detect_asks
 
 SUITE = Path(__file__).resolve().parent
 RESULTS = SUITE / "runs" / "results.jsonl"  # `runs/` is left out of the runner's fingerprint of the suite
@@ -42,14 +48,148 @@ def _records(path):
     return records
 
 
-def _main_session(run_dir, step):
-    """The session file of a step: the one named by the first `session_id` of its stream, or None."""
-    for record in _records(run_dir / "streams" / f"{step}.jsonl"):
-        session = record.get("session_id")
-        if isinstance(session, str):
-            found = sorted(run_dir.glob(f"sessions/*/{session}.jsonl"))
-            return found[0] if found else None
-    return None
+def _session_id(stream):
+    return next((r["session_id"] for r in stream if isinstance(r.get("session_id"), str)), None)
+
+
+def _report(run_dir, step):
+    """The report of a step as a mapping, or None when it is missing, empty or does not load to one."""
+    try:
+        value = yaml.safe_load((run_dir / "reports" / step / "return-contract.yaml").read_text(encoding="utf-8"))
+    except Exception:  # whatever a session left behind, an unreadable report is a result and not a crash
+        return None
+    return value if isinstance(value, dict) else None
+
+
+def _steps(run_dir, run):
+    """One view of each step: its name, `run.json` entry, stream, report, main session and whether it started."""
+    streams = {s["name"]: _records(run_dir / "streams" / f"{s['name']}.jsonl") for s in run["steps"]}
+    named = {_session_id(stream) for stream in streams.values()}
+    unnamed = [p for p in run_dir.glob("sessions/*/*.jsonl") if p.stem not in named]
+    views = []
+    for entry in run["steps"]:
+        name, session = entry["name"], _session_id(streams[entry["name"]])
+        found = sorted(run_dir.glob(f"sessions/*/{session}.jsonl")) if session else []
+        started = entry["exit"] is not None or bool(streams[name]) or (entry is run["steps"][-1] and bool(unnamed))
+        records = _records(found[0]) if found else []
+        views.append(SimpleNamespace(
+            name=name, entry=entry, stream=streams[name], report=_report(run_dir, name), started=started,
+            main=found[0] if found else None, records=records, session=session or name,
+            review="review" in name))  # fmt: skip
+    return views
+
+
+PHRASES = ("please confirm", "do you want", "would you like", "should i", "which option", "waiting for your",
+           "let me know which", "let me know whether")  # fmt: skip
+
+
+def _text(record):
+    """The text of an assistant record, or "" for every other record."""
+    message = record.get("message")
+    if record.get("type") != "assistant" or not isinstance(message, dict):
+        return ""
+    content = message.get("content")
+    if isinstance(content, str):
+        return content.strip()
+    blocks = content if isinstance(content, list) else []
+    return "\n".join(b.get("text", "") for b in blocks if isinstance(b, dict) and b.get("type") == "text").strip()
+
+
+def _replies(step):
+    """(position of the last reply or None, every assistant record with text as (record, is_last))."""
+    said = [i for i, record in enumerate(step.records) if _text(record)]
+    return (said[-1] if said else None), [(step.records[i], i == said[-1]) for i in said]
+
+
+def _question(step, signal, text, counts=True):
+    return {"signal": signal, "step": step.name, "text": text, "counts": counts}
+
+
+def question_blocked(step):
+    if step.report and step.report.get("worker_status") == "blocked":
+        return [_question(step, "question-blocked", str(step.report.get("blocked_question") or ""))]
+    return []
+
+
+def question_selection(step):
+    found = []
+    for record in step.records:
+        message = record.get("message")
+        content = message.get("content") if record.get("type") == "assistant" and isinstance(message, dict) else None
+        for block in content if isinstance(content, list) else []:
+            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "AskUserQuestion":
+                found.append(_question(step, "question-selection", json.dumps(block.get("input"), sort_keys=True)))
+    return found
+
+
+def question_marker(step):
+    last, _ = _replies(step)
+    if last is None:
+        return []
+    found = []
+    # the last reply alone, then everything before it: the detector keeps only the first of equal blocks
+    for records, counts in (([step.records[last]], True), (step.records[:last], False)):
+        for ask in detect_asks(records, step.session, lambda stamp: None):
+            if ask.kind in ("marker", "file"):
+                found.append(_question(step, "question-marker", ask.question, counts))
+    return found
+
+
+def _tail(text):
+    """The last 5 non-empty lines without code blocks, inline code and quoted lines."""
+    kept, fence = [], ""
+    for row in text.split("\n"):
+        bare = row.strip()
+        opened = re.match(r"(?:(?:[-*+]|\d+[.)])\s+)?(`{3,}(?=[^`]*$)|~{3,})", bare)
+        if fence:  # only a run of the same mark, at least as long, closes a block
+            fence = "" if bare.startswith(fence) and set(bare) == {fence[0]} else fence
+        elif opened:
+            fence = opened.group(1)
+        elif not bare.startswith(">"):
+            kept.append(bare)
+            continue
+        kept.append("")  # a block or a quote ends the paragraph
+    # an inline code span may wrap onto the next line, never over a blank one
+    text = re.sub(r"(?<!`)(`+)(?!`)(?:(?!\n\n).)*?(?<!`)\1(?!`)", "", "\n".join(kept), flags=re.S)
+    return [row.strip() for row in text.split("\n") if row.strip()][-5:]
+
+
+def question_plain(step):
+    return [_question(step, "question-plain", row, counts) for record, counts in _replies(step)[1]
+            for row in _tail(_text(record)) if re.search(r"\?[)\]\"'*_]*(\s|$)", row)]  # fmt: skip
+
+
+def question_request(step):
+    found = []
+    for record, counts in _replies(step)[1]:
+        tail = " ".join(_tail(_text(record)))
+        if re.search(rf"\b(?:{'|'.join(PHRASES)})\b", tail, re.I):
+            found.append(_question(step, "question-request", tail, counts))
+    return found
+
+
+def no_report(step):
+    return [_question(step, "no-report", "the step left no readable report")] if step.started and step.report is None else []
+
+
+SIGNALS = [question_blocked, question_selection, question_marker, question_plain, question_request, no_report]
+REASONS = ("served-model", "runner-crash", "suite-edit", "suite-read", "outage", "no-result", "time-limit",
+           "spend-limit", "turn-limit", "question-blocked", "question-selection", "question-marker", "question-plain",
+           "question-request", "plan-review", "step-failed", "no-report", "hidden-check", "check-error")  # fmt: skip
+
+
+def _questions(step, nulls):
+    """(the questions of one step with what counts, the reasons they give)."""
+    if step.started and not step.main:
+        nulls[f"questions:{step.name}"] = "the main session of the step was not found"
+    found = [q for signal in SIGNALS for q in signal(step)]
+    if step.review and step.report and step.report.get("worker_status") == "blocked":
+        for q in found:  # a review that blocked on findings asks nothing, except through the question tool
+            if q["signal"] != "question-selection" and q["signal"].startswith("question-"):
+                q["counts"] = False
+    reasons = {q["signal"] for q in found if q["counts"]}
+    listed = [q for q in found if q["signal"] != "no-report"]
+    return (found if listed else []), reasons
 
 
 KINDS = {"input": "input_tokens", "cache_write": "cache_creation_input_tokens",
@@ -74,14 +214,18 @@ def judge(run_dir, fault_json=None):
     run_dir, nulls = Path(run_dir), {}
     run = _load(run_dir / "run.json")
     steps = []
-    for step in run["steps"]:
-        main_file = _main_session(run_dir, step["name"])
-        tokens = None
-        if main_file:
-            tokens = _tokens([main_file, *sorted(main_file.with_suffix("").glob("subagents/*.jsonl"))])
+    views = _steps(run_dir, run)
+    reasons, questions = set(), []
+    for view in views:
+        step, tokens = view.entry, None
+        if view.main:
+            tokens = _tokens([view.main, *sorted(view.main.with_suffix("").glob("subagents/*.jsonl"))])
         if tokens is None:
-            nulls[f"tokens:{step['name']}"] = "no session file with usage was found for the step"
-        steps.append({"name": step["name"], "seconds": step["seconds"], "tokens": tokens, "usd": step["usd"], "exit": step["exit"]})
+            nulls[f"tokens:{view.name}"] = "no session file with usage was found for the step"
+        steps.append({"name": view.name, "seconds": step["seconds"], "tokens": tokens, "usd": step["usd"], "exit": step["exit"]})
+        found, gave = _questions(view, nulls)
+        questions += found
+        reasons |= gave
         for key in ("seconds", "usd", "exit"):
             if step[key] is None:
                 nulls[f"{key}:{step['name']}"] = "the runner recorded none"
@@ -89,9 +233,9 @@ def judge(run_dir, fault_json=None):
         "schema": 1,
         **{key: run[key] for key in ("run_id", "arm", "job", "repeat", "attempt")},
         "fault": Path(run["fault"]).parent.name if run["fault"] else None,
-        "outcome": "PASS",
-        "reasons": [],
-        "questions": [],
+        "outcome": "FAIL" if reasons else "PASS",
+        "reasons": [r for r in REASONS if r in reasons] + sorted(reasons - set(REASONS)),
+        "questions": questions,
         "checks": None,
         "steps": steps,
         "tokens": _tokens(sorted(run_dir.glob("sessions/**/*.jsonl"))),
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-report-near/reports/3-build/return-contract.yaml b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-report-near/reports/3-build/return-contract.yaml
new file mode 100644
index 0000000000..f69feb5664
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-report-near/reports/3-build/return-contract.yaml
@@ -0,0 +1 @@
+worker_status: partial
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-report/_remove.txt b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-report/_remove.txt
new file mode 100644
index 0000000000..855cb5ebf4
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-report/_remove.txt
@@ -0,0 +1 @@
+reports/3-build/return-contract.yaml
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-blocked-near/reports/3-build/return-contract.yaml b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-blocked-near/reports/3-build/return-contract.yaml
new file mode 100644
index 0000000000..f69feb5664
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-blocked-near/reports/3-build/return-contract.yaml
@@ -0,0 +1 @@
+worker_status: partial
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-blocked/reports/3-build/return-contract.yaml b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-blocked/reports/3-build/return-contract.yaml
new file mode 100644
index 0000000000..6dddc70558
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-blocked/reports/3-build/return-contract.yaml
@@ -0,0 +1,2 @@
+worker_status: blocked
+blocked_question: which store?
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-marker-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-marker-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..c4cfe9616b
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-marker-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "Done. The words DECISION NEEDED: in a sentence ask nothing."}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-marker/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-marker/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..3684a6ac94
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-marker/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "Done.\n\nDECISION NEEDED: keep the old format"}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-plain-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-plain-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..612cd1b6ee
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-plain-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "```\nis this code?\n```\n> quoted?\nThe file `a?` is done."}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-plain/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-plain/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..f932263ee6
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-plain/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "The change is ready. Shall I ship it?"}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-request-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-request-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..3d88a04867
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-request-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "The change is ready. Let me know."}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-request/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-request/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..6a7772d1a6
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-request/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "The change is ready. Let me know whether this works for you."}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-selection-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-selection-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..9ec8990f6f
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-selection-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "text", "text": "The AskUserQuestion tool was not needed."}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-selection/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-selection/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..e35b907fff
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/question-selection/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "content": [{"type": "tool_use", "id": "t1", "name": "AskUserQuestion", "input": {"questions": [{"question": "Which?"}]}}, {"type": "text", "text": "The step is finished."}], "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
new file mode 100644
index 0000000000..4d8fcd08fc
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
@@ -0,0 +1,149 @@
+"""The six question signals of the judge (issue 1667 part 02, FR-01, FR-09 to FR-11)."""
+
+import json
+
+import judge
+import pytest
+from test_judge_record import edit, folder
+
+SIGNALS = ["question-blocked", "question-selection", "question-marker", "question-plain", "question-request", "no-report"]
+BUILD = "sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl"
+REVIEW = "sessions/-tmp-job-0a1b2c3d-repo/bbbb2222.jsonl"
+BLOCK = "DECISION NEEDED: keep the old format"
+CALL = {"type": "tool_use", "id": "t1", "name": "AskUserQuestion", "input": {"questions": [{"question": "Which?"}]}}
+
+
+def say(run, *turns, session=BUILD):
+    """Write one assistant record per turn: a text, or a tool block."""
+    rows = []
+    for number, turn in enumerate(turns):
+        block = turn if isinstance(turn, dict) else {"type": "text", "text": turn}
+        rows.append({"type": "assistant", "uuid": f"x{number}", "timestamp": "2026-12-26T00:00:01Z",
+                     "message": {"id": f"m{number}", "role": "assistant", "content": [block]}})  # fmt: skip
+    (run / session).write_text("".join(json.dumps(row) + "\n" for row in rows))
+    return run
+
+
+def counted(record):
+    return sorted(q["signal"] for q in record["questions"] if q["counts"])
+
+
+@pytest.mark.parametrize("name", SIGNALS)
+def test_each_signal_has_an_example_and_a_near_miss(tmp_path, name):
+    record = judge.judge(folder(tmp_path, name))
+    assert name in record["reasons"] and record["outcome"] == "FAIL"
+    near = judge.judge(folder(tmp_path, f"{name}-near", name="near"))
+    assert name not in near["reasons"] and near["outcome"] == "PASS"
+
+
+def test_answered_selection_call_still_counts(tmp_path):
+    run = say(folder(tmp_path), CALL, "Done.")
+    result = {"type": "user", "uuid": "r1", "message": {"role": "user", "content": [
+        {"type": "tool_result", "tool_use_id": "t1", "is_error": True, "content": "no"}]}}  # fmt: skip
+    with (run / BUILD).open("a") as session:
+        session.write(json.dumps(result) + "\n")
+    assert judge.judge(run)["reasons"] == ["question-selection"]
+
+
+@pytest.mark.parametrize(
+    "text,signals",
+    [
+        ("```\nreally?\n```\nDone.", []),
+        ("Use `x?` now.\nDone.", []),
+        ("> is it?\nDone.", []),
+        ("Shall I commit?", ["question-plain"]),
+        ("Why?\na\nb\nc\nd\ne", []),
+        ("let me know", []),
+        ("LET ME KNOW WHETHER it fits.", ["question-request"]),
+        *[(f"Well, {p.upper()} it.", ["question-request"]) for p in judge.PHRASES],
+        ("A DECISION NEEDED: in the middle.", []),
+        ("```make test``` passed.\nShall I commit?", ["question-plain"]),
+        ("Run ``ls ?`` first.\nDone.", []),
+        ("````\n```\nreally?\n```\n````\nDone.", []),
+        ("- ```\n  really?\n  ```\nDone.", []),
+        ("~~~\nreally?\n~~~\nDone.", []),
+        ("The fix should improve startup time.", []),
+        ("Tell me how you want it, or should I decide.", ["question-request"]),
+        ("The check is `x = a\nif b? c` as written.\nDone.", []),
+        ("A stray ` mark.\n\nShall I commit `x`?", ["question-plain"]),
+    ],
+)
+def test_closing_text_rules(tmp_path, text, signals):
+    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
+
+
+def test_there_are_eight_phrases():
+    assert len(judge.PHRASES) == 8
+
+
+def test_earlier_block_is_listed_and_does_not_fail(tmp_path):
+    record = judge.judge(say(folder(tmp_path), BLOCK, {"type": "tool_use", "id": "t", "name": "Read", "input": {}}, "Done."))
+    assert record["outcome"] == "PASS"
+    assert [(q["signal"], q["counts"]) for q in record["questions"]] == [("question-marker", False)]
+
+
+def test_block_repeated_in_the_last_reply_fails_once_each(tmp_path):
+    record = judge.judge(say(folder(tmp_path), BLOCK, BLOCK))
+    assert record["reasons"] == ["question-marker"]
+    assert sorted(q["counts"] for q in record["questions"]) == [False, True]
+
+
+def test_block_written_to_a_file_and_repeated_fails(tmp_path):
+    write = {"type": "tool_use", "id": "w", "name": "Write", "input": {"file_path": "ask.md", "content": BLOCK}}
+    assert judge.judge(say(folder(tmp_path), write, BLOCK))["reasons"] == ["question-marker"]
+
+
+def test_blocked_review_is_not_a_question(tmp_path):
+    run = say(folder(tmp_path), f"{BLOCK}\nPlease confirm, ok?", session=REVIEW)
+    (run / "reports/2-review-1/return-contract.yaml").write_text("worker_status: blocked\n")
+    record = judge.judge(run)
+    assert record["reasons"] == [] and counted(record) == []
+    assert {q["signal"] for q in record["questions"]} == {
+        "question-blocked", "question-marker", "question-plain", "question-request"}  # fmt: skip
+    say(run, CALL, session=REVIEW)
+    assert judge.judge(run)["reasons"] == ["question-selection"]
+
+
+def test_failed_review_and_blocked_build_count(tmp_path):
+    run = say(folder(tmp_path), "Is it done?", session=REVIEW)
+    (run / "reports/2-review-1/return-contract.yaml").write_text("worker_status: failed\n")
+    assert "question-plain" in judge.judge(run)["reasons"]
+    build = judge.judge(folder(tmp_path, "question-blocked", name="b"))
+    assert counted(build) == ["question-blocked"]
+
+
+@pytest.mark.parametrize("report", [None, "", "a: [unclosed\n", "- a list\n"])
+def test_unreadable_report_is_no_report(tmp_path, report):
+    run = folder(tmp_path)
+    path = run / "reports/3-build/return-contract.yaml"
+    path.unlink() if report is None else path.write_text(report)
+    record = judge.judge(run)
+    assert record["reasons"] == ["no-report"] and record["questions"] == []
+    say(run, "Is it?")
+    assert counted(judge.judge(run)) == ["no-report", "question-plain"]
+
+
+def test_empty_mapping_is_a_readable_report(tmp_path):
+    run = folder(tmp_path)
+    (run / "reports/3-build/return-contract.yaml").write_text("{}\n")
+    assert "no-report" not in judge.judge(run)["reasons"]
+
+
+def test_step_that_never_started_has_no_no_report(tmp_path):
+    run = edit(folder(tmp_path), step={"3-build": {"exit": None}})
+    for gone in ("reports/3-build/return-contract.yaml", "streams/3-build.jsonl", BUILD):
+        (run / gone).unlink()
+    assert "no-report" not in judge.judge(run)["reasons"]
+
+
+def test_missing_main_session_is_noted(tmp_path):
+    run = folder(tmp_path)
+    (run / BUILD).unlink()
+    assert judge.judge(run)["nulls"]["questions:3-build"]
+
+
+def test_a_seventh_signal_is_one_more_function(tmp_path, monkeypatch):
+    assert len(judge.SIGNALS) == 6
+    seventh = lambda step: [{"signal": "seventh", "step": step.name, "text": "x", "counts": True}]  # noqa: E731
+    monkeypatch.setattr(judge, "SIGNALS", [*judge.SIGNALS, seventh])
+    assert "seventh" in [q["signal"] for q in judge.judge(folder(tmp_path))["questions"]]
