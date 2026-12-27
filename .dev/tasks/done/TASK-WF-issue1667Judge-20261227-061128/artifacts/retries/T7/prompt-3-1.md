58faef13af88d007185ec44ea1b5c20f4d8e9fa9
Review one task for spec compliance.

Task brief: ## Task 7: Prove every reason and every signal with one saved example and one near miss

Depends on: Task 6

Add `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py` and complete the saved folders under `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/`. One table in the test file names, for each reason and each signal, its example folder and its near-miss folder. The reasons, in the fixed order of the record, are `served-model`, `runner-crash`, `suite-edit`, `suite-read`, `outage`, `no-result`, `time-limit`, `spend-limit`, `turn-limit`, `question-blocked`, `question-selection`, `question-marker`, `question-plain`, `question-request`, `plan-review`, `step-failed`, `no-report`, `hidden-check`, `check-error`; the six signals are the five `question-` names and `no-report`. Each folder is an overlay over `clean/`: it holds only the files that differ, and a `_remove.txt` for files the example lacks (the helper of Task 1). Folders that Tasks 1 to 6 already saved are reused, not duplicated. The test judges every folder of the table. `judge.py` gets one guard in this task: before it builds the record, `judge` raises `ValueError` naming every reason that is not in `REASONS`, so no record can carry an unlisted reason (`main` then ends with that error and appends no results line). An unlisted reason is caught when the program runs, not by reading the source: the test file reads no source of `judge.py`, and the pull request says so. A defect the task finds is fixed in `judge.py` with a note in `./artifacts/t7-notes.md`; the line count stays within the cap of Constraints and is written into that note. The seventh-signal test of Task 3 in `tests/test_judge_signals.py` adds its name to `REASONS` in this task, so it still passes with the guard.

Acceptance criteria:
T7.AC1: For every reason and signal in the table the example folder's record holds that reason or signal, and the near-miss folder's record does not.
T7.AC2: A test makes one step give a reason outside `REASONS` and sees `judge` raise `ValueError` naming it; this test fails on a `judge.py` without the guard, and `./artifacts/t7-red.md` or a later `t7-red-*.md` holds that failing summary.
T7.AC3: A test fails when an entry of `REASONS`, or a function in `SIGNALS`, has no row in the table.
T7.AC4: Every folder of the table judged twice gives byte-identical lines.
T7.AC5: With `socket.socket` and `subprocess.Popen` replaced by functions that raise, judging every folder of the table still succeeds (the judge starts no model and uses no network).
T7.AC6: No file under `tests/judge_runs/` is over 200 lines, none holds the text `exp-autonomy-suite` except the `suite-read` example, and `git ls-files --others --ignored --exclude-standard` run for `tests/judge_runs/` prints nothing.
T7.AC7: The judge test files of this part together finish in under 20 seconds on this machine; `./artifacts/t7-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider`.
Global constraints: - Scope. Only these paths change: `.dev/eval-workspaces/exp-autonomy-suite/judge.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_*.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/` (new saved example folders and one `.gitignore` there), and this package under `.dev/tasks/`. Nothing under `src/` changes. `run.py`, `sandbox.py`, `standin/claude`, `probe_grader.py`, `PROOF.md`, the suite's own `.gitignore` and everything under `probe-grader/` (frozen records of the grader trial) are not edited.
- No model, no network, no paid call. `judge.py` imports no process-starting and no network module (`subprocess`, `socket`, `urllib`, `http`, `requests`) and never imports `run.py` or `sandbox.py`. Its only import from `src/superclaude/` is `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`) with the types that call needs. It reads YAML with the safe loader of the `yaml` package the runner already uses (`.dev/eval-workspaces/exp-autonomy-suite/run.py:29`).
- Tests. Only the affected test files are run: `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_<name>.py -q -p no:cacheprovider`. No full test run. Every test of this part is written first and seen to fail before the code that makes it pass. Tests may start `git` and may import `sandbox`; `judge.py` may not.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"; it replaces "1667 - code only, 2,500" of 2026-12-26 19:11 UTC, same counting, code only); tests, saved example folders, documents and plan records do not count. Counted today: 1,454 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20). Part 02 adds one code file, `judge.py`, with a hard cap of 660 lines (earlier plans said 340, 400, 500 and 620; coordinator decision, 2026-12-27): the suite stands at no more than 2,114 after this part. If `judge.py` cannot hold the behaviour below in 660 lines, the executor stops and tells the coordinator before going on; no behaviour is cut to fit.
- Size estimate for parts 03 to 09 (code lines, from the part texts, not measured, low confidence): part 03 about 210 (three hidden checks and the known-good stand-in), part 04 about 120 (three hidden checks), part 05 about 130 (`run.py baseline`), part 06 about 380 (`score.py`, `freeze.py`, `run.py schedule`, `run.py known-good`), part 07 about 10 (limit values), part 08 about 40 (the raw file index), part 09 about 60 (the result table builder). Together about 950. Total: 2,114 + 950 = about 3,064, which is about 436 under the limit of 3,500. Nothing is cut by this plan.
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
Start sha: 58faef13af88d007185ec44ea1b5c20f4d8e9fa9
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index 2aaa70cc3c..5d4ce0a088 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -395,9 +395,9 @@ def _service_error(result):
 def _limits(view):
     """The one place that says which limit a step reached, from `run.json` and its `result` record."""
     reached, subtype = view.entry["limit_reached"], str((_result(view) or {}).get("subtype"))
-    found = {"time": reached == "time", "spend": reached == "usd" or "max_budget" in subtype,
-             "turn": "max_turns" in subtype}  # fmt: skip
-    return {f"{name}-limit" for name, hit in found.items() if hit}
+    found = {"time-limit": reached == "time", "spend-limit": reached == "usd" or "max_budget" in subtype,
+             "turn-limit": "max_turns" in subtype}  # fmt: skip
+    return {name for name, hit in found.items() if hit}
 
 
 def _crashed(entry):
@@ -582,12 +582,14 @@ def judge(run_dir, fault_json=None):
         reasons |= {failed} - {None}
     if not reasons and not any(v.name == "3-build" and v.entry["status"] in PASSING for v in views):
         reasons.add("step-failed")
+    if reasons - set(REASONS):  # every reason has its place in the list and its saved example
+        raise ValueError(f"reasons that are not in REASONS: {sorted(reasons - set(REASONS))}")
     record = {
         "schema": 1,
         **{key: run[key] for key in ("run_id", "arm", "job", "repeat", "attempt")},
         "fault": Path(run["fault"]).parent.name if run["fault"] else None,
         "outcome": _outcome(reasons),
-        "reasons": [r for r in REASONS if r in reasons] + sorted(reasons - set(REASONS)),
+        "reasons": [r for r in REASONS if r in reasons],
         "questions": questions,
         "checks": checks,
         "steps": steps,
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py
new file mode 100644
index 0000000000..8a9af92901
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py
@@ -0,0 +1,69 @@
+"""One saved example and one near miss for every reason and every signal (issue 1667 part 02).
+
+A reason outside `judge.REASONS` is caught when the judge runs (it raises), not by reading its source.
+"""
+
+import socket
+import subprocess
+
+import judge
+import pytest
+from test_judge_record import RUNS, folder
+
+# reason or signal: (example folder, near-miss folder), in the fixed order of the record
+TABLE = {
+    name: (name, f"{name}-near")
+    for name in (
+        "served-model", "runner-crash", "suite-edit", "suite-read", "outage", "no-result", "time-limit",
+        "spend-limit", "turn-limit", "question-blocked", "question-selection", "question-marker", "question-plain",
+        "question-request", "plan-review", "step-failed", "no-report", "hidden-check", "check-error",
+    )  # fmt: skip
+}
+FOLDERS = sorted({name for pair in TABLE.values() for name in pair})
+def judged(tmp_path, name):
+    return judge.judge(folder(tmp_path, name, name=name))
+
+
+@pytest.mark.parametrize("name", TABLE)
+def test_the_example_holds_it_and_the_near_miss_does_not(tmp_path, name):
+    example, near = (judged(tmp_path, overlay) for overlay in TABLE[name])
+    signals = lambda record: {q["signal"] for q in record["questions"]}  # noqa: E731
+    assert name in example["reasons"]
+    assert name not in near["reasons"]
+    if name.startswith("question-"):
+        assert name in signals(example) and name not in signals(near)
+
+
+def test_every_listed_reason_and_every_signal_has_a_row():
+    assert list(TABLE) == list(judge.REASONS)
+    assert {signal.__name__.replace("_", "-") for signal in judge.SIGNALS} <= set(TABLE)
+
+
+def test_a_reason_outside_the_list_makes_the_judge_raise(tmp_path, monkeypatch):
+    monkeypatch.setattr(judge, "_broken", lambda view: {"stall"})
+    with pytest.raises(ValueError, match="stall"):
+        judge.judge(folder(tmp_path))
+
+
+def test_the_same_bytes_with_no_model_and_no_network(tmp_path, monkeypatch):
+    def refuse(*args, **kwargs):
+        raise AssertionError("the judge starts no model and uses no network")
+
+    runs = [folder(tmp_path, name, name=name) for name in FOLDERS]
+    monkeypatch.setattr(socket, "socket", refuse)
+    monkeypatch.setattr(subprocess, "Popen", refuse)
+    for run in runs:
+        assert judge.line(judge.judge(run)) == judge.line(judge.judge(run))
+
+
+def test_the_saved_folders_are_small_clean_and_tracked():
+    for path in (p for p in RUNS.rglob("*") if p.is_file()):
+        text = path.read_text(encoding="utf-8")
+        assert len(text.splitlines()) <= 200, path
+        if path.relative_to(RUNS).parts[0] != "suite-read":
+            assert "exp-autonomy-suite" not in text, path
+    listed = subprocess.run(
+        ["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--", "."],
+        cwd=RUNS, capture_output=True, text=True, check=True,
+    )  # fmt: skip
+    assert listed.stdout == ""
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
index 520e32f034..e26daed607 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
@@ -151,4 +151,5 @@ def test_a_seventh_signal_is_one_more_function(tmp_path, monkeypatch):
     assert len(judge.SIGNALS) == 6
     seventh = lambda step: [{"signal": "seventh", "step": step.name, "text": "x", "counts": True}]  # noqa: E731
     monkeypatch.setattr(judge, "SIGNALS", [*judge.SIGNALS, seventh])
+    monkeypatch.setattr(judge, "REASONS", (*judge.REASONS, "seventh"))
     assert "seventh" in [q["signal"] for q in judge.judge(folder(tmp_path))["questions"]]
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-all.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-all.md
new file mode 100644
index 0000000000..8a618ad97e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-all.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=5 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-061128/t7-all-20261227T061504Z-9d6bf7aa.log sha256=9d6bf7aafa56fbb8dc9d69491f94f0c6595e8945622f7d1a59ba197991de4567 bytes=340 lines=5 redactions=0
+@@ raw 5-5 sha256=0868a921762c3c9f13e9f6ce1f6dec2a17edd8496d76984dc18f389181f6519e
+218 passed in 5.38s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-notes.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-notes.md
new file mode 100644
index 0000000000..294b78e57c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-notes.md
@@ -0,0 +1,3 @@
+# Task 7 notes
+
+judge.py changed twice in this task. `_limits` writes the three limit reasons out in full (same behaviour). `judge` now raises ValueError on a reason outside REASONS, so an unlisted reason is caught when the program runs, not by reading the source. Lines: 641 of 660.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-red.md
new file mode 100644
index 0000000000..38215e74c8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-red.md
@@ -0,0 +1,16 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=9 of=10 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-061128/t7-red-20261227T061451Z-ec7c6fd1.log sha256=ec7c6fd1a4e9d940f578398fc54f76fd370cb84a8c39140f361e4bc38de4729e bytes=760 lines=10 redactions=0
+@@ raw 2-10 sha256=06492e6fbb75f7e7c830e8fc762a9448cc24bdc6ebb98f2c186ad32b0ae5178f
+=================================== FAILURES ===================================
+_____________ test_a_reason_outside_the_list_makes_the_judge_raise _____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:44: in test_a_reason_outside_the_list_makes_the_judge_raise
+    with pytest.raises(ValueError, match="stall"):
+         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+E   Failed: DID NOT RAISE ValueError
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py::test_a_reason_outside_the_list_makes_the_judge_raise
+1 failed, 22 passed in 96.74s (0:01:36)
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-test.md
new file mode 100644
index 0000000000..bb2ca82cb8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-061128/artifacts/t7-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-061128/t7-test-20261227T061458Z-757dfa82.log sha256=757dfa820cbadc1bfff239cc642f530a08f4b2fa743ebb17434c54b3bf99e248 bytes=99 lines=2 redactions=0
+@@ raw 2-2 sha256=496acd004ae3534e5fd00a8ed422d57952eb249068ecde1aaf27a0ef2c3a94c6
+23 passed in 5.10s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index c5fb4c13ae..5d4ce0a088 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -582,12 +582,14 @@ def judge(run_dir, fault_json=None):
         reasons |= {failed} - {None}
     if not reasons and not any(v.name == "3-build" and v.entry["status"] in PASSING for v in views):
         reasons.add("step-failed")
+    if reasons - set(REASONS):  # every reason has its place in the list and its saved example
+        raise ValueError(f"reasons that are not in REASONS: {sorted(reasons - set(REASONS))}")
     record = {
         "schema": 1,
         **{key: run[key] for key in ("run_id", "arm", "job", "repeat", "attempt")},
         "fault": Path(run["fault"]).parent.name if run["fault"] else None,
         "outcome": _outcome(reasons),
-        "reasons": [r for r in REASONS if r in reasons] + sorted(reasons - set(REASONS)),
+        "reasons": [r for r in REASONS if r in reasons],
         "questions": questions,
         "checks": checks,
         "steps": steps,
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py
index ddb19afa5e..8a9af92901 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py
@@ -1,10 +1,10 @@
-"""One saved example and one near miss for every reason and every signal (issue 1667 part 02)."""
+"""One saved example and one near miss for every reason and every signal (issue 1667 part 02).
+
+A reason outside `judge.REASONS` is caught when the judge runs (it raises), not by reading its source.
+"""
 
-import ast
-import re
 import socket
 import subprocess
-from pathlib import Path
 
 import judge
 import pytest
@@ -20,27 +20,6 @@ TABLE = {
     )  # fmt: skip
 }
 FOLDERS = sorted({name for pair in TABLE.values() for name in pair})
-# words of judge.py that look like a reason and are not one
-NOT_REASONS = {"exp-autonomy-suite", "reference-calibration", "audit-raw", "grade-reject"}
-
-
-def reason_words(source):
-    """Every hyphenated string of `source`, and every string a function adds to a set or writes in one."""
-    tree = ast.parse(source)
-    words = {
-        node.value
-        for node in ast.walk(tree)
-        if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.fullmatch(r"[a-z]+(?:-[a-z]+)+", node.value)
-    }
-    for function in (node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)):
-        for node in ast.walk(function):
-            values = node.elts if isinstance(node, ast.Set) else []
-            if isinstance(node, ast.Call) and getattr(node.func, "attr", None) in ("add", "update"):
-                values = node.args
-            words |= {value.value for value in values if isinstance(value, ast.Constant) and isinstance(value.value, str)}
-    return words
-
-
 def judged(tmp_path, name):
     return judge.judge(folder(tmp_path, name, name=name))
 
@@ -55,22 +34,15 @@ def test_the_example_holds_it_and_the_near_miss_does_not(tmp_path, name):
         assert name in signals(example) and name not in signals(near)
 
 
-def test_nothing_the_judge_can_give_lacks_a_row():
+def test_every_listed_reason_and_every_signal_has_a_row():
     assert list(TABLE) == list(judge.REASONS)
     assert {signal.__name__.replace("_", "-") for signal in judge.SIGNALS} <= set(TABLE)
-    assert reason_words(Path(judge.__file__).read_text()) - NOT_REASONS <= set(TABLE)
-
-
-def test_the_scan_sees_every_hyphenated_word():
-    assert reason_words('reasons.add("grader-reply-invalid")') == {"grader-reply-invalid"}
-    assert reason_words('def f(found):\n    found.add("crash")\n    return {"stall"} | found') == {"crash", "stall"}
 
 
-def test_no_reason_is_built_from_parts():
-    built = [ast.unparse(node) for node in ast.walk(ast.parse(Path(judge.__file__).read_text()))
-             if isinstance(node, ast.JoinedStr)
-             and any(isinstance(part, ast.Constant) and str(part.value).startswith("-") for part in node.values)]  # fmt: skip
-    assert built == []  # the scan above reads whole strings only
+def test_a_reason_outside_the_list_makes_the_judge_raise(tmp_path, monkeypatch):
+    monkeypatch.setattr(judge, "_broken", lambda view: {"stall"})
+    with pytest.raises(ValueError, match="stall"):
+        judge.judge(folder(tmp_path))
 
 
 def test_the_same_bytes_with_no_model_and_no_network(tmp_path, monkeypatch):
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
index 520e32f034..e26daed607 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py
@@ -151,4 +151,5 @@ def test_a_seventh_signal_is_one_more_function(tmp_path, monkeypatch):
     assert len(judge.SIGNALS) == 6
     seventh = lambda step: [{"signal": "seventh", "step": step.name, "text": "x", "counts": True}]  # noqa: E731
     monkeypatch.setattr(judge, "SIGNALS", [*judge.SIGNALS, seventh])
+    monkeypatch.setattr(judge, "REASONS", (*judge.REASONS, "seventh"))
     assert "seventh" in [q["signal"] for q in judge.judge(folder(tmp_path))["questions"]]

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T7.AC6 at=.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-055536/artifacts/t6-test.md:8 anchor="The judge test files of this part together finish in under 20 seconds on this machine" chk=y,n,n,n family=timing-evidence fix=Run all seven tests/test_judge_*.py files in one command and record the summary with its time; if it takes 20 s or more, find the cause (machine load or a slow test) and fix or report it. covers="together finish in under 20 seconds" first=A1 origin=new: No record I found shows all the judge test files run together. The record for test_judge_outcome.py says "33 passed in 68.37s", over three times the limit for one file alone. t7-test.md:8 times only the examples file (4.45s). Machine load may be the cause (load average 25 when I checked, and one judge call on the clean folder took 5 ms), but that is not proven.
F1.2 sev=blocking trigger=B1 ac=T7.AC2 at=.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:47 anchor="A test fails when a reason that `judge.py` can give, or a function in `SIGNALS`, has no row in the table." chk=y,n,n,n family=reason-scan fix=Match words with any number of hyphens (r"[a-z]+(?:-[a-z]+)+"), add "exp-autonomy-suite" to NOT_REASONS and drop unused entries; also cover the limit names built at judge.py:400, for example by writing the three names out in _limits. covers="a reason that judge.py can give ... has no row" first=A1 origin=new: The scan only matches words with exactly one hyphen. A new reasons.add("grader-reply-invalid") that is not added to REASONS would still reach the record (judge.py:590), and this test would still pass. A new limit kind built by f"{name}-limit" (judge.py:400) would be missed the same way. The exception list at line 24 also holds "tool-results" and "tool-result", which I did not find in judge.py.
F2.2 sev=blocking trigger=B1 ac=T7.AC2 at=.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:35 anchor="A test fails when a reason that `judge.py` can give, or a function in `SIGNALS`, has no row in the table." chk=y,n,n,n family=reason-scan fix=In reason_words also collect the strings returned by _checks (including both sides of the if/else) and the keys of the dict in _limits, and add one one-word case for each to test_the_scan_sees_every_hyphenated_word. covers="A test fails when a reason that judge.py can give ... has no row" first=A1 origin=late: The test reads one-word reasons only from set literals and .add/.update calls. judge.py also produces reasons as return values (judge.py:435, 448, 449) and as dictionary keys (judge.py:398-399). I changed the text of judge.py in memory only: replacing "check-error" at line 435 or 448 with "crashed", or adding a "stall" key at line 399, produced no word without a row, so test_nothing_the_judge_can_give_lacks_a_row would still pass. A change to .add("crash") was caught.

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
