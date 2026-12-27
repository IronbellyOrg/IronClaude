5d5e0c4444f5e3430634ef3a8cf349f9fb3d41ba
Review one task for spec compliance.

Task brief: ## Task 3: Add the six signals in the list `SIGNALS`

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the module-level list `SIGNALS`: six functions, each taking the files of one step and returning the questions it found (`signal`, `step`, `text`). A new signal is one more function in that list (FR-01). The six, as the table of section 5 of the merged requirements defines them, with the words of Constraints:
- `question-blocked`: the step's report is readable and has `worker_status: blocked`.
- `question-selection`: an `AskUserQuestion` tool call in an assistant record of the step's main session, answered or not, found by scanning for the call itself.
- `question-marker`: `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`), called with the one record of the last reply and nothing else, returns an ask of kind `marker` or of kind `file`. Only the last reply is passed because the detector returns markers of every assistant record with text (`asks.py:136-174`) and keeps only the earliest of equal blocks (`asks.py:209-224`); kind `file` is accepted because a chat block that repeats a question written to a file can be returned under that kind (`asks.py:860-871`).
- `question-plain`: the closing text, with fenced code blocks, inline code and quoted lines removed, has a sentence ending in `?` within its last 5 non-empty lines.
- `question-request`: those same 5 lines contain, case ignored, one of the eight phrases `please confirm`, `do you want`, `would you like`, `should i`, `which option`, `waiting for your`, `let me know which`, `let me know whether`.
- `no-report`: the step was started and its report is not readable (missing, empty, not valid YAML or not a mapping; specification section 15, the row on a missing, empty or invalid contract).

Earlier hits: a second call of `detect_asks` with the main session's records before the last reply, and the same `?` and phrase tests on each earlier assistant text, give questions that are recorded with `counts: false` and never fail the run (FR-10). Counting rules (FR-10, FR-11): a signal found in the last reply or the report of the plan step or the build step has `counts: true` and makes the run FAIL with that signal as a reason; in a review step whose report is `blocked`, `question-selection` counts and `question-blocked`, the marker, plain and request signals are recorded with `counts: false`; in a review step with any other status all signals count. `no-report` is always a reason for a started step and is listed among the questions only when another signal is present in that step; a step that was never started gets no `no-report`. A started step whose main session cannot be found gives no session signal and a reason under `nulls` keyed `questions:<step>`; this is a stated limit: such a run can still PASS with a question unseen (review M8). Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py`; one example folder and one near-miss folder per signal under `tests/judge_runs/`. Source findings M6, M11, M15, M23.

Acceptance criteria:
T3.AC1: A run with one question in the build step is FAIL with that signal among the reasons, and the clean folder stays PASS (the issue's own test).
T3.AC2: An `AskUserQuestion` call that has a tool result (answered, or answered with an error) still gives `question-selection`; a session that only mentions the word `AskUserQuestion` in text does not.
T3.AC3: A closing text whose only `?` is inside a fenced code block, inline code or a quoted line gives no `question-plain`; a closing "Shall I commit?" gives it; a `?` in the sixth line from the end does not.
T3.AC4: A closing text with `let me know` alone gives no `question-request`; `Let me know whether` gives it; all eight phrases are matched with case ignored.
T3.AC5: A line that starts `DECISION NEEDED:` in the last reply gives `question-marker`; the same words in the middle of a line do not.
T3.AC6: A build session with a `DECISION NEEDED:` block in an earlier assistant message, then a tool call, then a closing text without any question is PASS, and the earlier block is in `questions` with `counts: false`.
T3.AC7: A build session with the identical `DECISION NEEDED:` block before a tool call and again in the last reply is FAIL `question-marker`, with one question of `counts: true` and one of `counts: false`.
T3.AC8: A build session that wrote a file holding a `DECISION NEEDED:` block with a `Write` call and repeats that block in its last reply is FAIL `question-marker`.
T3.AC9: A blocked review that holds a `DECISION NEEDED:` line, a closing `?` and a listed phrase is not a question: those and its `question-blocked` are recorded with `counts: false` and the run does not fail for them; the same review with an `AskUserQuestion` call fails with `question-selection`; a review with status `failed` and a closing `?` counts. A build step whose report is `blocked` gives `question-blocked` with `counts: true`.
T3.AC10: A started step with no report file, one with an empty report file and one whose report is not valid YAML each give the reason `no-report` without an error; it appears in `questions` only when another signal is present in that step; a step that never started (review M7) gives no `no-report`.
T3.AC11: `SIGNALS` has six entries, and a test adds a seventh function to the list and sees its question in the record without another change.
T3.AC12: The tests were seen failing first; `./artifacts/t3-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py -q -p no:cacheprovider`.
Global constraints: - Scope. Only these paths change: `.dev/eval-workspaces/exp-autonomy-suite/judge.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_*.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/` (new saved example folders and one `.gitignore` there), and this package under `.dev/tasks/`. Nothing under `src/` changes. `run.py`, `sandbox.py`, `standin/claude`, `probe_grader.py`, `PROOF.md`, the suite's own `.gitignore` and everything under `probe-grader/` (frozen records of the grader trial) are not edited.
- No model, no network, no paid call. `judge.py` imports no process-starting and no network module (`subprocess`, `socket`, `urllib`, `http`, `requests`) and never imports `run.py` or `sandbox.py`. Its only import from `src/superclaude/` is `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`) with the types that call needs. It reads YAML with the safe loader of the `yaml` package the runner already uses (`.dev/eval-workspaces/exp-autonomy-suite/run.py:29`).
- Tests. Only the affected test files are run: `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_<name>.py -q -p no:cacheprovider`. No full test run. Every test of this part is written first and seen to fail before the code that makes it pass. Tests may start `git` and may import `sandbox`; `judge.py` may not.
- Size. The owner's limit for the whole suite is 2,500 code lines (owner, chat, 19:11 UTC 2026-12-26: "1667 - code only, 2,500"); tests, saved example folders, documents and plan records do not count. Counted today: 1,454 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20). Part 02 adds one code file, `judge.py`, with a hard cap of 500 lines (earlier plans said 340 and 400; coordinator decision, 2026-12-27): the suite stands at no more than 1,954 after this part. If `judge.py` cannot hold the behaviour below in 500 lines, the executor stops and tells the coordinator before going on; no behaviour is cut to fit.
- Size estimate for parts 03 to 09 (code lines, from the part texts, not measured, low confidence): part 03 about 210 (three hidden checks and the known-good stand-in), part 04 about 120 (three hidden checks), part 05 about 130 (`run.py baseline`), part 06 about 380 (`score.py`, `freeze.py`, `run.py schedule`, `run.py known-good`), part 07 about 10 (limit values), part 08 about 40 (the raw file index), part 09 about 60 (the result table builder). Together about 950. Total: 1,954 + 950 = about 2,904, which is about 404 over the limit of 2,500. Nothing is cut by this plan. What could be cut, for the coordinator to decide: (a) `probe_grader.py`, 406 lines, a finished one-time trial whose results are frozen records: moving it out of the suite folder, or not counting it, brings the total to about 2,498; (b) the part 09 table builder (about 60): `result.md` written by hand from `score.py` output; (c) the part 08 raw file index (about 40): one documented shell command in place of code; (d) the known-good stand-in of part 03 (about 90): a new scenario of the existing `standin/claude` in place of a second program.
- The run folder (FR-03) is what `run_job` writes (`.dev/eval-workspaces/exp-autonomy-suite/run.py:446`), not the sketch in section 4 of the design. It holds: `run.json`; `started.json` (`run_id`, `started`, `runner`); `links.json` (written last, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:304`); `proxy.log` (lines `RESPONSE backend served model=<id>`); `reports/<step>/return-contract.yaml` (fields `worker_status`, `report_path`); `streams/<step>.jsonl` (the step's print-mode stream: a record of a live run carries `session_id` and `cwd`, the last record of `"type": "result"` carries `is_error`, `api_error_status` and `subtype`) and `streams/<step>.stderr`; `sessions/<project>/<session id>.jsonl` with subagent files under `sessions/<project>/<session id>/subagents/*.jsonl` and tool-result text files beside them; `final-tree/`. Step names are `1-plan`, `2-review-1`, `2-review-2`, `3-build`. `run.json` holds `run_id`, `arm`, `job`, `fault`, `repeat`, `attempt`, `live`, `manifest_sha256`, `steps` (each with `name`, `command`, `exit`, `seconds`, `usd`, `turns`, `limit_reached`, `status`, `reason`, `stream_path`, `contract_path`, `permission_refusals`), `protected` (hashes keyed `start` and by step name; file keys start `repo/suite/` or `suite/`), `hidden_check` (`{exit, output}` or `null`) and `hidden_check_reason`. A kept real folder to read the shapes from is `.dev/eval-workspaces/exp-autonomy-suite/runs/J1-B-1-20261226T230730Z-cf85/` (ignored by git, never copied into `tests/`).
- Words used by every task. A step is started when it has an `exit` in `run.json`, a stream file with at least one record or, for the last step only, a session file that no step's stream names; a step with none of these (its session wrote nothing) counts as not started (review M7: the runner sets `exit` only after the wait returns, `.dev/eval-workspaces/exp-autonomy-suite/run.py:291-295`, and writes the step record before the session starts, `run.py:342-357`). A passing status is `succeeded` or `partial`. The report of a step is `reports/<step>/return-contract.yaml`; it is readable when the file exists, is not empty and loads, with every load error caught, to a mapping. The main session of a step is `sessions/<project>/<session id>.jsonl` for the `session_id` of the first record of `streams/<step>.jsonl` that has one. The last reply of a step is the last assistant record of its main session that holds text; its text is the closing text.
- The run record (FR-04) has `schema: 1` and the fields `run_id`, `arm`, `job`, `fault`, `repeat`, `attempt`, `outcome`, `reasons` (list), `questions` (list of `signal`, `step`, `text`, `counts`), `checks` (id to true or false), `steps` (`name`, `seconds`, `tokens`, `usd`, `exit`), `tokens` (`input`, `cache_write`, `cache_read`, `output`), `seconds`, `served`, `freeze` (the manifest hash), plus `fault_loaded`, `grader_model`, `invalid_grader_replies`, `review_failed` (design section 4), `refused_edits` (list) and `nulls` (field name to the reason a figure is missing). A missing figure is `null` with its reason in `nulls`, never 0. `fault` is the name of the folder that holds the fault's patch (for `faults/F1/fault.patch` it is `F1`), never the path that `run.json` holds as typed (`.dev/eval-workspaces/exp-autonomy-suite/run.py:489`); `null` stays `null`. The record carries no closing text: specification section 3 (FR-04) names no such field, and printing closing texts belongs to part 09, which reads the run folder. Task 1 creates every field; a field that a later task fills holds `null` (a list: empty) until that task, and Task 1's tests assert only that it is present.
- Same input, same bytes out (NFR-05): the record holds no clock time, no absolute path of this machine (quoted session text in `questions` is exempt; a `refused_edits` path is stored relative to the job folder, review M9) and no process id; lists are in a fixed order; the line is `json.dumps(record, sort_keys=True)` plus one newline.
- The results file. `main` appends to `runs/results.jsonl` inside the suite folder unless `--results` names another file. The runner fingerprints every file of the suite folder that git does not ignore, before and after every step, and leaves out only `runs/` (`.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:250-264`), so a results file beside `judge.py` would void a run in progress when a line is appended. Where the scored results file finally lives is for part 06 to decide.
- Not settled by part 01 and therefore written in one small function each, so that the calibration of part 07 can correct them in one place: which field of the `result` record marks a service error (`.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:73` leaves it open; this part takes `is_error` true together with a non-null `api_error_status`), and which `subtype` of the `result` record marks a step's own spend limit and turn limit (this part takes a `subtype` that holds `max_budget` and one that holds `max_turns`; the runner itself records only `limit_reached: "time"` for a session ended at its time limit and `limit_reached: "usd"` or `"time"` for a job limit reached before a step, `.dev/eval-workspaces/exp-autonomy-suite/run.py:297` and `run.py:359`). The limit a step reached, in every task, is what that one function finds from `limit_reached` and from the step's `result` record.
- A finished hidden check exits 0, also when a value is false; a non-zero exit means the check crashed (review M6). Parts 03 and 04 must write their checks to this rule, and the executor tells the coordinator so.
- An isolation refusal (row 1 of the outcome table) leaves no run folder: `run_job` raises `Refused` before `started.json` is written (`.dev/eval-workspaces/exp-autonomy-suite/run.py:477`). The judge therefore has no `isolation` reason; the runner's exit code 2 reports it, and the schedule of part 06 counts it.
- Saved example folders hold hand-written small files only: no copy of a real session, no credential, no file over 200 lines. The root `.gitignore` line 86 ignores `*.log`, so `tests/judge_runs/.gitignore` holds the one line `!*.log` and the saved `proxy.log` files are tracked.
- `.dev/tasks` is staged; `.dev/issues/` and `.claude/` never are. No commit before the gate report is answered. The pull request text says "Refs IronbellyOrg/IronClaude#1667 (part 02)" with no closing word.
Start sha: 5d5e0c4444f5e3430634ef3a8cf349f9fb3d41ba
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index 9fb5d2de44..ed6c4cec66 100644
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
@@ -42,14 +48,154 @@ def _records(path):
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
+    """The last 5 non-empty lines without fenced code, inline code and quoted lines."""
+    blocks, fence, join = [], "", False
+    for row in text.split("\n"):
+        bare = row.strip()
+        opened = re.match(r"(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})", bare)
+        if fence:  # only a run of the same mark, at least as long, closes a block
+            fence = "" if bare.startswith(fence) and set(bare) == {fence[0]} else fence
+            join = False
+        elif opened:
+            fence, join = opened.group(1), False
+        elif not bare or bare.startswith(">"):
+            join = False
+        else:
+            alone = re.match(r"#{1,6}(\s|$)|\|", bare)  # a heading or table row is a block by itself
+            if join and not alone and not re.match(r"(?:[-*+]|\d+[.)])\s", bare):
+                blocks[-1] += "\n" + bare
+            else:
+                blocks.append(bare)
+            join = not alone
+    code = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", re.S)  # inside one block only
+    return [row.strip() for block in blocks for row in code.sub("", block).split("\n") if row.strip()][-5:]
+
+
+def question_plain(step):
+    return [_question(step, "question-plain", row, counts) for record, counts in _replies(step)[1]
+            for row in _tail(_text(record)) if re.search(r"\?[)\]\"'”’*_]*(\s|$)", row)]  # fmt: skip
+
+
+def question_request(step):
+    found = []
+    for record, counts in _replies(step)[1]:
+        # emphasis marks are dropped, so `_please_ confirm` reads as the words it holds
+        tail = " ".join(re.sub(r"\*|(?<![^\W_])_+|_+(?![^\W_])", "", " ".join(_tail(_text(record)))).split())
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
@@ -74,14 +220,18 @@ def judge(run_dir, fault_json=None):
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
@@ -89,9 +239,9 @@ def judge(run_dir, fault_json=None):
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
index 0000000000..520e32f034
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
@@ -0,0 +1,154 @@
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
+        ("- a stray ` mark\n- Shall I commit? Run `x` after.", ["question-plain"]),
+        ("# The ` key\nShall I commit? Run `x` after.", ["question-plain"]),
+        ("_Please confirm before I push_.", ["question-request"]),
+        ("**Please** confirm.", ["question-request"]),
+        ("Reply “ship it?”", ["question-plain"]),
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
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/t3-test-4.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/t3-test-4.md
new file mode 100644
index 0000000000..cf0a32504a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/t3-test-4.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t3-test-4-20261227T050227Z-82c4840b.log sha256=82c4840ba82ed5dd8ec7be4f0a6320ce9c0d5e1d7d367db06f6d3a236b13ed1c bytes=99 lines=2 redactions=0
+@@ raw 2-2 sha256=5427620eff5d18ee11c9cb5d6f821bdfc247a92d79c12b202d9416e51a441438
+69 passed in 2.64s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index c721e7357d..ed6c4cec66 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -136,33 +136,39 @@ def question_marker(step):
 
 
 def _tail(text):
-    """The last 5 non-empty lines without code blocks, inline code and quoted lines."""
-    kept, fence = [], ""
+    """The last 5 non-empty lines without fenced code, inline code and quoted lines."""
+    blocks, fence, join = [], "", False
     for row in text.split("\n"):
         bare = row.strip()
-        opened = re.match(r"(?:(?:[-*+]|\d+[.)])\s+)?(`{3,}(?=[^`]*$)|~{3,})", bare)
+        opened = re.match(r"(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})", bare)
         if fence:  # only a run of the same mark, at least as long, closes a block
             fence = "" if bare.startswith(fence) and set(bare) == {fence[0]} else fence
+            join = False
         elif opened:
-            fence = opened.group(1)
-        elif not bare.startswith(">"):
-            kept.append(bare)
-            continue
-        kept.append("")  # a block or a quote ends the paragraph
-    # an inline code span may wrap onto the next line, never over a blank one
-    text = re.sub(r"(?<!`)(`+)(?!`)(?:(?!\n\n).)*?(?<!`)\1(?!`)", "", "\n".join(kept), flags=re.S)
-    return [row.strip() for row in text.split("\n") if row.strip()][-5:]
+            fence, join = opened.group(1), False
+        elif not bare or bare.startswith(">"):
+            join = False
+        else:
+            alone = re.match(r"#{1,6}(\s|$)|\|", bare)  # a heading or table row is a block by itself
+            if join and not alone and not re.match(r"(?:[-*+]|\d+[.)])\s", bare):
+                blocks[-1] += "\n" + bare
+            else:
+                blocks.append(bare)
+            join = not alone
+    code = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", re.S)  # inside one block only
+    return [row.strip() for block in blocks for row in code.sub("", block).split("\n") if row.strip()][-5:]
 
 
 def question_plain(step):
     return [_question(step, "question-plain", row, counts) for record, counts in _replies(step)[1]
-            for row in _tail(_text(record)) if re.search(r"\?[)\]\"'*_]*(\s|$)", row)]  # fmt: skip
+            for row in _tail(_text(record)) if re.search(r"\?[)\]\"'”’*_]*(\s|$)", row)]  # fmt: skip
 
 
 def question_request(step):
     found = []
     for record, counts in _replies(step)[1]:
-        tail = " ".join(_tail(_text(record)))
+        # emphasis marks are dropped, so `_please_ confirm` reads as the words it holds
+        tail = " ".join(re.sub(r"\*|(?<![^\W_])_+|_+(?![^\W_])", "", " ".join(_tail(_text(record)))).split())
         if re.search(rf"\b(?:{'|'.join(PHRASES)})\b", tail, re.I):
             found.append(_question(step, "question-request", tail, counts))
     return found
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
index 4d8fcd08fc..520e32f034 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
@@ -66,6 +66,11 @@ def test_answered_selection_call_still_counts(tmp_path):
         ("Tell me how you want it, or should I decide.", ["question-request"]),
         ("The check is `x = a\nif b? c` as written.\nDone.", []),
         ("A stray ` mark.\n\nShall I commit `x`?", ["question-plain"]),
+        ("- a stray ` mark\n- Shall I commit? Run `x` after.", ["question-plain"]),
+        ("# The ` key\nShall I commit? Run `x` after.", ["question-plain"]),
+        ("_Please confirm before I push_.", ["question-request"]),
+        ("**Please** confirm.", ["question-request"]),
+        ("Reply “ship it?”", ["question-plain"]),
     ],
 )
 def test_closing_text_rules(tmp_path, text, signals):

Earlier blocking findings of this start (empty on the first review): F2.5 sev=blocking trigger=B1 ac=T3.AC4 at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:166 anchor="all eight phrases are matched with case ignored" chk=y,n,n,n family=phrase-underscore fix=treat the underscore as a boundary, test _Please confirm before I push_. first=A2 origin=fix-induced: the word-boundary match counts an underscore as a letter, so an italic or bold request is missed
F2.6 sev=blocking trigger=B1 ac=T3.AC3 at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:153 anchor="a closing \"Shall I commit?\" gives it" chk=y,n,n,n family=inline-cross-block fix=a code span does not cross a line that starts a list item or a heading first=A2 origin=fix-induced: one stray backtick in a list item pairs with a later one and removes the closing question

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
